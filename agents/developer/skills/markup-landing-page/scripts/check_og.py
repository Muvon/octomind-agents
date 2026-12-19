#!/usr/bin/env python3
"""Check the Open Graph and X preview a published page exposes in its initial HTML.

One public URL in, one verdict out:

    check_og.py https://example.com/blog/two-calendars

The page is fetched once, without running JavaScript. Preview titles and descriptions resolve
og: -> twitter: -> <title> / meta description. The declared image is fetched and must be an
absolute public http(s) URL in a raster format that preview crawlers render, with real pixel
dimensions that match og:image:width/height, and og:image:alt describing the picture. SVG, AVIF
and unrecognised bytes are reported as unsupported, never passed silently.

Exit 0 when every automated check passes (warnings allowed), 1 on any failure, 2 on a usage
error. Alt text is printed for human review: presence and shape are automated, accuracy against
the picture is not. Fetching refuses loopback, private, link-local and reserved addresses on the
first request and on every redirect hop.

Stdlib only, Python 3.9+.
"""

import argparse
import http.client
import ipaddress
import re
import socket
import struct
import sys
import ssl
import math
import urllib.parse
from html.parser import HTMLParser

USER_AGENT = "octomind-check-og/1.0 (+https://github.com/muvon/octomind-tap)"
DEFAULT_TIMEOUT = 10.0
MAX_HTML_BYTES = 2 * 1024 * 1024
MAX_IMAGE_BYTES = 8 * 1024 * 1024
MAX_REDIRECTS = 5
LARGE_CARD = (1200, 630)
MIN_SIDE = 200
RASTER = ("png", "jpeg", "gif", "webp")
GENERIC_ALT = {
    "image", "og image", "preview", "preview image", "social preview", "share image",
    "banner", "cover", "cover image", "hero image", "screenshot", "thumbnail", "logo",
    "card", "photo", "picture", "graphic",
}
FORMAT_PROBLEM = {
    "svg": "SVG; this raster checker does not validate SVG - publish a PNG or JPEG for this check",
    "avif": "AVIF; LinkedIn and Facebook often reject AVIF - publish a PNG or JPEG",
    "heic": "HEIC; preview crawlers do not decode HEIC - publish a PNG or JPEG",
    "bmp": "BMP; not a web preview format - publish PNG, JPEG, GIF or WebP",
    "tiff": "TIFF; not a web preview format - publish PNG, JPEG, GIF or WebP",
    "ico": "ICO; not a web preview format - publish PNG, JPEG, GIF or WebP",
}
_BLOCKED_NETWORKS = tuple(
    ipaddress.ip_network(net)
    for net in (
        "0.0.0.0/8", "10.0.0.0/8", "100.64.0.0/10", "127.0.0.0/8", "169.254.0.0/16",
        "172.16.0.0/12", "192.0.0.0/24", "192.168.0.0/16", "198.18.0.0/15",
        "224.0.0.0/4", "240.0.0.0/4", "::/128", "::1/128", "fc00::/7", "fe80::/10", "ff00::/8",
    )
)
_SOF_MARKERS = frozenset(range(0xC0, 0xD0)) - {0xC4, 0xC8, 0xCC}


class CheckError(Exception):
    """A page or image could not be checked; the message is the finding."""


class Response:
    __slots__ = ("url", "status", "content_type", "body", "chain")

    def __init__(self, url, status, content_type, body, chain):
        self.url = url
        self.status = status
        self.content_type = content_type
        self.body = body
        self.chain = chain


def _public(ip):
    if ip.version == 6 and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    if not ip.is_global:
        return False
    return not any(ip.version == net.version and ip in net for net in _BLOCKED_NETWORKS)


class Fetcher:
    """A small HTTP client that refuses non-public addresses on every hop."""

    def __init__(self, allow_private=False, timeout=DEFAULT_TIMEOUT, max_redirects=MAX_REDIRECTS):
        self.allow_private = allow_private
        self.timeout = timeout
        self.max_redirects = max_redirects

    def check_host(self, host, port):
        try:
            infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
        except (OSError, UnicodeError) as exc:
            raise CheckError("cannot resolve host %r: %s" % (host, exc)) from exc
        for info in infos:
            text = info[4][0].split("%", 1)[0]
            try:
                ip = ipaddress.ip_address(text)
            except ValueError:
                raise CheckError("host %r resolved to an unparsable address %r" % (host, text))
            if not self.allow_private and not _public(ip):
                raise CheckError(
                    "%s resolves to the non-public address %s; refusing to fetch it "
                    "(this check accepts public pages only)" % (host, text)
                )

        return infos

    def resolve(self, url):
        parts = urllib.parse.urlsplit(url)
        if parts.scheme not in ("http", "https"):
            raise CheckError(
                "unsupported URL scheme %r: use http or https" % (parts.scheme or "(none)")
            )
        if not parts.hostname:
            raise CheckError("URL has no host: %r" % url)
        try:
            port = parts.port or (443 if parts.scheme == "https" else 80)
        except ValueError:
            raise CheckError("invalid port in %r" % url)
        host = parts.hostname
        try:
            host = host.encode("idna").decode("ascii")
        except UnicodeError as exc:
            raise CheckError("invalid host in %r: %s" % (url, exc)) from exc
        if parts.username is not None or parts.password is not None:
            raise CheckError('use a public URL without credentials')
        return parts, host, port, self.check_host(host, port)

    def get(self, url, max_bytes):
        chain, seen = [], set()
        current = url
        while True:
            try:
                parts, host, port, addresses = self.resolve(current)
            except ValueError as exc:
                raise CheckError("malformed URL: %s" % exc) from exc
            key = parts._replace(fragment="").geturl()
            if key in seen:
                raise CheckError("redirect loop at %s" % key)
            seen.add(key)

            # Connect to the validated address itself. Keep the original hostname
            # for HTTP Host, TLS SNI and certificate verification, not a second lookup.
            conn = http.client.HTTPConnection(host, port, timeout=self.timeout)
            try:
                last_error = None
                for family, kind, proto, _, addr in addresses:
                    sock = socket.socket(family, kind, proto)
                    try:
                        sock.settimeout(self.timeout)
                        sock.connect(addr)
                        conn.sock = sock
                        break
                    except OSError as exc:
                        last_error = exc
                        sock.close()
                if conn.sock is None:
                    raise CheckError("cannot connect to %s: %s" % (host, last_error))
                if parts.scheme == "https":
                    conn.sock = ssl.create_default_context().wrap_socket(conn.sock, server_hostname=host)
                    conn.default_port = 443
                target = urllib.parse.urlunsplit(("", "", parts.path or "/", parts.query, ""))
                conn.request("GET", target, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
                with conn.getresponse() as response:
                    status = response.status
                    location = response.getheader("Location")
                    if status in (301, 302, 303, 307, 308) and location:
                        if len(chain) >= self.max_redirects:
                            raise CheckError("more than %d redirects" % self.max_redirects)
                        current = urllib.parse.urljoin(key, location)
                        chain.append((status, current))
                        continue
                    if not 200 <= status < 300:
                        raise CheckError("HTTP %d %s at %s" % (status, response.reason, key))
                    ctype = response.getheader("Content-Type", "")
                    length = response.getheader("Content-Length", "")
                    if length.isdigit() and int(length) > max_bytes:
                        raise CheckError("response from %s is over the %d byte limit" % (key, max_bytes))
                    body = response.read(max_bytes + 1)
                    if len(body) > max_bytes:
                        raise CheckError("response from %s exceeds the %d byte limit" % (key, max_bytes))
                    return Response(key, status, ctype, body, list(chain))
            except (http.client.HTTPException, OSError, ValueError) as exc:
                raise CheckError("cannot fetch %s: %s" % (key, exc)) from exc
            finally:
                conn.close()


class _Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta = []
        self.title_parts = []
        self.script_tags = 0
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        values = {name.lower(): (value or "") for name, value in attrs}
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            key = values.get("property") or values.get("name") or values.get("itemprop") or ""
            if key.strip() and "content" in values:
                self.meta.append((key.strip().lower(), values["content"]))
        elif tag == "script":
            self.script_tags += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_title:
            self.title_parts.append(data)

    @property
    def title_text(self):
        return _clean(" ".join(self.title_parts))


def _clean(value):
    return re.sub(r"\s+", " ", value or "").strip()


def _values(meta, key):
    return [content for name, content in meta if name == key]


def _first(meta, *keys):
    for key in keys:
        for value in _values(meta, key):
            cleaned = _clean(value)
            if cleaned:
                return key, cleaned
    return None, None


def _empty(meta, *keys):
    return any(not _clean(value) for name, value in meta if name in keys)


def sniff_image(data):
    """Return (format, (width, height) or None) from the bytes, or ('unknown', None)."""
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) >= 24:
        return "png", struct.unpack(">II", data[16:24])
    if data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 10:
        return "gif", struct.unpack("<HH", data[6:10])
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP" and len(data) >= 30:
        chunk = data[12:16]
        if chunk == b"VP8X":
            return "webp", (
                1 + int.from_bytes(data[24:27], "little"),
                1 + int.from_bytes(data[27:30], "little"),
            )
        if chunk == b"VP8 ":
            return "webp", (
                int.from_bytes(data[26:28], "little") & 0x3FFF,
                int.from_bytes(data[28:30], "little") & 0x3FFF,
            )
        if chunk == b"VP8L" and len(data) >= 25:
            bits = int.from_bytes(data[21:25], "little")
            return "webp", ((bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1)
        return "webp", None
    if data[:3] == b"\xff\xd8\xff":
        return "jpeg", _jpeg_size(data)
    if data[:2] == b"BM":
        return "bmp", None
    if data[:4] in (b"II*\x00", b"MM\x00*"):
        return "tiff", None
    if data[:4] == b"\x00\x00\x01\x00":
        return "ico", None
    if data[4:12] in (b"ftypavif", b"ftypavis"):
        return "avif", None
    if data[4:8] == b"ftyp" and data[8:12] in (b"heic", b"heix", b"hevc", b"mif1", b"msf1"):
        return "heic", None
    head = data[:512].lstrip().lower()
    if head.startswith(b"<svg") or (head.startswith(b"<?xml") and b"<svg" in data[:4096].lower()):
        return "svg", None
    return "unknown", None


def _jpeg_size(data):
    index = 2
    while index + 4 <= len(data):
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker == 0xFF:
            index += 1
            continue
        if 0xD0 <= marker <= 0xD9 or marker == 0x01:
            index += 2
            continue
        length = int.from_bytes(data[index + 2:index + 4], "big")
        if marker == 0xDA or length < 2:
            return None
        if marker in _SOF_MARKERS:
            if index + 9 <= len(data):
                height = int.from_bytes(data[index + 5:index + 7], "big")
                width = int.from_bytes(data[index + 7:index + 9], "big")
                return (width, height)
            return None
        index += 2 + length
    return None


def alt_problem(alt):
    """Return why the alt text cannot describe a picture, or None when it looks usable."""
    text = _clean(alt)
    if not text:
        return "is empty"
    if re.search(r"\.(png|jpe?g|webp|gif|svg)$", text, re.I) or re.fullmatch(r"[\w-]+\.\w{2,4}", text):
        return "looks like a filename (%r), not a description of the picture" % text
    words = re.findall(r"[^\W_]+", text.lower())
    normalised = " ".join(words)
    if normalised in GENERIC_ALT:
        return "is a generic label (%r); say what the picture shows" % text
    if len(words) > 4 and len(set(words)) <= len(words) // 2:
        return "repeats a few words; write one sentence about the picture"
    return None


class Report:
    def __init__(self, url):
        self.url = url
        self.facts = []
        self.failures = []
        self.warnings = []

    def fact(self, label, text):
        self.facts.append((label, text))

    def fail(self, message):
        self.failures.append(message)

    def warn(self, message):
        self.warnings.append(message)

    @property
    def ok(self):
        return not self.failures


def decode_html(body, content_type):
    charset = None
    for part in content_type.split(";")[1:]:
        name, _, value = part.partition("=")
        if name.strip().lower() == "charset":
            charset = value.strip().strip("'\"")
    if not charset:
        match = re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", body[:4096], re.I)
        if match:
            charset = match.group(1).decode("ascii", "replace")
    try:
        return body.decode(charset or "utf-8", errors="replace")
    except LookupError:
        return body.decode("utf-8", errors="replace")


def check(url, fetcher=None):
    fetcher = fetcher or Fetcher()
    report = Report(url)

    try:
        page = fetcher.get(url, MAX_HTML_BYTES)
    except CheckError as exc:
        report.fail(str(exc))
        return report

    if page.chain:
        report.fact(
            "fetch",
            "%d after %d redirect(s), final %s" % (page.status, len(page.chain), page.url),
        )
    else:
        report.fact("fetch", "%d %s" % (page.status, page.url))
    if page.url.startswith("http://"):
        report.warn("the page is served over http; use https for the canonical preview URL")
    if not page.body:
        report.fail("the response body is empty; preview crawlers need the HTML")
        return report

    ctype = page.content_type.split(";")[0].strip().lower()
    if ctype and ctype not in ("text/html", "application/xhtml+xml", "application/xml"):
        report.fail("the page is served as %s, not HTML; preview crawlers read HTML only" % ctype)
        return report

    parser = _Page()
    parser.feed(decode_html(page.body, page.content_type))
    parser.close()
    meta = parser.meta
    report.fact(
        "html",
        "%d KiB, %d script tag(s) not executed" % (max(1, round(len(page.body) / 1024)), parser.script_tags),
    )

    for label, value in (("<title>", parser.title_text), ("meta description", _first(meta, "description")[1])):
        if value:
            report.fact("page-copy", "%s: %r" % (label, value))
        else:
            report.warn("%s is missing in the initial HTML; review page metadata separately" % label)

    title_key, title = _first(meta, "og:title", "twitter:title")
    if _empty(meta, "og:title"):
        report.fail("og:title is present but empty; fill it or remove the tag")
    if title is None:
        fallback = parser.title_text
        if fallback:
            title_key, title = "<title>", fallback
    if title is None:
        report.fail("no preview title: set og:title (or twitter:title, or a <title>)")
    else:
        if title_key != "og:title":
            report.warn("the title only comes from %s; most previews read og:title" % title_key)
        report.fact("title", "%s: %r (%d chars)" % (title_key, title, len(title)))
        if len(title) > 70:
            report.warn("the title is %d characters; feeds truncate near 60-70" % len(title))

    description_key, description = _first(
        meta, "og:description", "twitter:description", "description"
    )
    if _empty(meta, "og:description"):
        report.fail("og:description is present but empty; fill it or remove the tag")
    if description is None:
        report.fail("no preview description: set og:description (or twitter:description, or meta description)")
    else:
        if description_key != "og:description":
            report.warn(
                "the description only comes from %s; most previews read og:description"
                % description_key
            )
        report.fact(
            "description", "%s: %r (%d chars)" % (description_key, description, len(description))
        )
        if len(description) > 200:
            report.warn(
                "the description is %d characters; feeds truncate near 125-200"
                % len(description)
            )

    if len(_values(meta, "og:image")) > 1:
        report.warn("og:image is declared more than once; crawlers use the first value")

    if _empty(meta, "og:image", "og:image:url"):
        report.fail("og:image is present but empty; fill it or remove the tag")
    # Structured properties belong to the preceding image, not any image on the page.
    roots = [i for i, (key, _) in enumerate(meta) if key in ("og:image", "og:image:url")]
    image_meta = meta[roots[0]:roots[1] if len(roots) > 1 else None] if roots else []
    image_key, image = _first(image_meta, "og:image", "og:image:url")
    if image is None:
        report.fail(
            "og:image is missing; preview selection is not specified "
            "(set an absolute public image URL)"
        )
    else:
        _check_image(report, image_meta, fetcher, "og:image", image_key, image, title)

    twitter_key, twitter_image = _first(meta, "twitter:image", "twitter:image:src")
    if twitter_image and twitter_image != image:
        report.fact("x-image", "%s: %s" % (twitter_key, twitter_image))
        _check_image(report, meta, fetcher, "twitter:image", twitter_key, twitter_image, title)

    return report


def _check_image(report, meta, fetcher, prefix, key, value, title):
    try:
        parts = urllib.parse.urlsplit(value)
    except ValueError:
        report.fail("%s is not a valid URL" % key)
        return
    if parts.scheme not in ("http", "https") or not parts.netloc:
        report.fail(
            "%s is %r, not an absolute http(s) URL; preview crawlers skip relative image paths"
            % (key, value)
        )
        return

    try:
        response = fetcher.get(value, MAX_IMAGE_BYTES)
    except CheckError as exc:
        report.fail("%s cannot be fetched: %s" % (key, exc))
        return

    ctype = response.content_type.split(";")[0].strip().lower()
    kind, size = sniff_image(response.body)
    kib = max(1, round(len(response.body) / 1024))

    if kind not in RASTER:
        if kind == "unknown":
            report.fail(
                "%s bytes are not a recognised image format (Content-Type: %s); "
                "publish PNG, JPEG, GIF or WebP"
                % (key, ctype or "missing")
            )
        else:
            report.fail(
                "%s is %s (%s)"
                % (key, kind.upper(), FORMAT_PROBLEM.get(kind, "not a web preview format"))
            )
        return

    if ctype and ctype not in ("image/" + kind, "image/jpg" if kind == "jpeg" else ""):
        report.warn(
            "%s is served as %s but the bytes are %s; fix the Content-Type"
            % (key, ctype, kind.upper())
        )
    if size is None:
        report.fail(
            "%s is %s but its pixel dimensions cannot be read; re-export the file"
            % (key, kind.upper())
        )
        return
    width, height = size

    declared_type_key, declared_type = _first(meta, prefix + ":type")
    if declared_type and declared_type.split(";")[0].strip().lower() != "image/" + kind:
        report.fail(
            "%s is %r but the bytes are %s" % (declared_type_key, declared_type, kind.upper())
        )

    report.fact(
        "image",
        "%s: %s - %s %dx%d, %d KiB" % (key, response.url, kind.upper(), width, height, kib),
    )

    if width < MIN_SIDE or height < MIN_SIDE:
        report.fail(
            "the image is %dx%d, under %dpx on a side; Facebook and LinkedIn drop it"
            % (width, height, MIN_SIDE)
        )
    if (width, height) != LARGE_CARD:
        report.warn(
            "the image is %dx%d; the recommended large card is 1200x630 (1.91:1)"
            % (width, height)
        )
    if height and abs(width / height - 1.91) > 0.12:
        report.warn(
            "the image is %.2f:1; large cards crop to 1.91:1 in some placements - check the crop in the platform preview"
            % (width / height)
        )

    declared = {}
    for axis in ("width", "height"):
        axis_key, raw = _first(meta, "%s:%s" % (prefix, axis))
        if raw is not None:
            if re.fullmatch(r"[0-9]{1,10}", raw):
                declared[axis] = int(raw)
            else:
                report.fail("%s is %r, not a whole number of pixels" % (axis_key, raw))
    if len(declared) == 2:
        if (declared["width"], declared["height"]) != (width, height):
            report.fail(
                "%s:width/height declare %dx%d but the image is %dx%d"
                % (prefix, declared["width"], declared["height"], width, height)
            )
        else:
            report.fact(
                "dimensions",
                "%s:width/height %dx%d match the image"
                % (prefix, declared["width"], declared["height"]),
            )
    elif declared:
        axis, value = next(iter(declared.items()))
        measured = width if axis == "width" else height
        if value != measured:
            report.fail("%s:%s declares %d but the image measures %d" % (prefix, axis, value, measured))
        report.warn("%s declares only one of :width/:height; set both or neither" % prefix)
    else:
        report.warn(
            "%s:width/height are not declared; crawlers download the image to learn its size"
            % prefix
        )

    alt_key, alt = _first(meta, prefix + ":alt")
    if alt is None:
        report.fail(
            "%s:alt is missing; write one sentence on what the picture shows" % prefix
        )
        return
    problem = alt_problem(alt)
    if problem:
        report.fail("%s %s" % (alt_key, problem))
        return
    if title and _clean(title).lower() == alt.lower():
        report.warn("%s:alt repeats the title; describe the picture instead" % alt_key)
    report.fact("alt", "%s: %r" % (alt_key, alt))
    report.fact("alt-review", "read the alt against the picture; automated checks cover presence and shape only")


def format_report(report):
    lines = ["check_og: %s" % report.url]
    for label, text in report.facts:
        lines.append("  %-11s %s" % (label, text))
    for warning in report.warnings:
        lines.append("  WARN        %s" % warning)
    for failure in report.failures:
        lines.append("  FAIL        %s" % failure)
    lines.append(
        "%s - %d failure(s), %d warning(s)"
        % ("PASS" if report.ok else "FAILED", len(report.failures), len(report.warnings))
    )
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="check_og.py",
        description="Check the Open Graph and X preview of a published page from its initial HTML.",
        epilog="Exit 0 when every automated check passes, 1 on a failure, 2 on a usage error.",
    )
    parser.add_argument("url", help="published page URL, e.g. https://example.com/blog/post")
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT,
        metavar="SECONDS",
        help="per-request timeout (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    url = args.url.strip()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be a positive finite number")
    if not re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*://", url):
        url = "https://" + url
    report = check(url, Fetcher(timeout=args.timeout))
    print(format_report(report))
    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())

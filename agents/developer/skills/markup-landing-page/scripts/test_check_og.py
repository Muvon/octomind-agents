#!/usr/bin/env python3
"""Self-test for check_og.py. Stdlib only; every request stays on 127.0.0.1.

    python3 test_check_og.py
"""

import http.server
import importlib.util
import io
import struct
import threading
import unittest
import zlib
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "fixtures"


def load_checker():
    spec = importlib.util.spec_from_file_location("check_og", HERE / "check_og.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


og = load_checker()


def png(width, height):
    """A valid PNG of the given size, built with zlib."""

    def chunk(tag, payload):
        return (
            struct.pack(">I", len(payload))
            + tag
            + payload
            + struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)
        )

    raw = b"".join(b"\x00" + b"\x80\x80\x80" * width for _ in range(height))
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


def gif(width, height):
    return b"GIF89a" + struct.pack("<HH", width, height) + b"\x00" * 10


def jpeg(width, height):
    segment = (
        b"\xff\xc0"
        + struct.pack(">H", 17)
        + b"\x08"
        + struct.pack(">HH", height, width)
        + b"\x03\x01\x11\x00\x02\x11\x01\x03\x11\x01"
    )
    return b"\xff\xd8" + segment + b"\xff\xd9"


def webp(width, height):
    payload = (
        b"\x00\x00\x00\x00"
        + (width - 1).to_bytes(3, "little")
        + (height - 1).to_bytes(3, "little")
    )
    chunk = b"VP8X" + struct.pack("<I", len(payload)) + payload
    body = b"WEBP" + chunk
    return b"RIFF" + struct.pack("<I", len(body)) + body


ROUTES = {}


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        route = ROUTES.get(self.path.split("?", 1)[0])
        if route is None:
            self.send_error(404)
            return
        status, ctype, body, headers = route
        self.send_response(status)
        if ctype:
            self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for name, value in headers.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class FirstHopFetcher(og.Fetcher):
    """Let the loopback test server answer the first hop, then apply the public-only guard."""

    def __init__(self, **kwargs):
        super().__init__(allow_private=False, **kwargs)
        self.hops = 0

    def check_host(self, host, port):
        self.hops += 1
        if self.hops == 1:
            return og.socket.getaddrinfo(host, port, type=og.socket.SOCK_STREAM)
        return super().check_host(host, port)


class PreviewCheck(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.server.daemon_threads = True
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = "http://127.0.0.1:%d" % cls.server.server_address[1]
        cls.fetcher = og.Fetcher(allow_private=True, timeout=10)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        ROUTES.clear()

    # helpers

    def html(self, name):
        text = (FIXTURES / (name if name.endswith(".html") else name + ".html")).read_text(
            encoding="utf-8"
        )
        return text.replace("{{IMAGE}}", self.base + "/og.png").encode("utf-8")

    def page(self, name, **extra):
        ROUTES["/"] = (200, "text/html; charset=utf-8", self.html(name), {})
        ROUTES.update(extra)

    def png_route(self, width=1200, height=630, path="/og.png", body=None, ctype="image/png"):
        ROUTES[path] = (200, ctype, body if body is not None else png(width, height), {})

    def check(self, path="/"):
        return og.check(self.base + path, self.fetcher)

    def assertFails(self, report, *needles):
        text = og.format_report(report)
        self.assertFalse(report.ok, text)
        for needle in needles:
            self.assertIn(needle, text)

    # positive

    def test_good_page_passes(self):
        self.page("good")
        self.png_route()
        report = self.check()
        text = og.format_report(report)
        self.assertTrue(report.ok, text)
        self.assertEqual(len(report.warnings), 1, text)
        self.assertIn("served over http", report.warnings[0])
        self.assertIn("page-copy", text)
        self.assertIn("Two calendars, one schedule - Acme", text)
        self.assertNotIn("Hydrated title", text)
        self.assertIn("PNG 1200x630", text)
        self.assertIn("match the image", text)
        self.assertIn("read the alt against the picture", text)
        self.assertIn("PASS - 0 failure(s), 1 warning(s)", text)

    def test_fallback_title_and_description_pass_with_warning(self):
        self.page("fallback")
        self.png_route()
        report = self.check()
        self.assertTrue(report.ok, og.format_report(report))
        joined = " ".join(report.warnings)
        self.assertIn("the title only comes from <title>", joined)
        self.assertIn("the description only comes from description", joined)

    def test_small_matching_image_warns_but_passes(self):
        self.page("small-card")
        self.png_route(600, 315)
        report = self.check()
        self.assertTrue(report.ok, og.format_report(report))
        self.assertIn("recommended large card is 1200x630", " ".join(report.warnings))

    def test_distinct_images_do_not_share_alt_or_dimensions(self):
        self.page("missing-alt")
        status, ctype, body, headers = ROUTES["/"]
        other = b'<meta property="og:image" content="https://example.org/other.png"><meta property="og:image:alt" content="Other image">'
        ROUTES["/"] = status, ctype, body.replace(b"</head>", other + b"</head>"), headers
        self.png_route()
        self.assertIn(other, ROUTES["/"][2])
        self.assertFails(self.check(), "og:image:alt is missing")

    def test_even_a_single_declared_dimension_must_match(self):
        self.page("good")
        status, ctype, body, headers = ROUTES["/"]
        ROUTES["/"] = status, ctype, body.replace(b'og:image:height', b'unused'), headers
        self.png_route(600, 315)
        self.assertFails(self.check(), "declares 1200 but the image measures 600")

    def test_redirect_is_followed(self):
        self.page("good")
        self.png_route()
        ROUTES["/old"] = (301, "text/html", b"", {"Location": "/"})
        report = self.check("/old")
        self.assertTrue(report.ok, og.format_report(report))
        self.assertIn("1 redirect", " ".join(text for _, text in report.facts))

    # negative: markup

    def test_relative_image_fails(self):
        self.page("relative-image")
        self.png_route()
        self.assertFails(self.check(), "not an absolute http(s) URL")

    def test_missing_alt_fails(self):
        self.page("missing-alt")
        self.png_route()
        self.assertFails(self.check(), "og:image:alt is missing")

    def test_generic_alt_fails(self):
        self.page("generic-alt")
        self.png_route()
        self.assertFails(self.check(), "og:image:alt is a generic label")

    def test_dimension_mismatch_fails(self):
        self.page("dimension-mismatch")
        self.png_route(600, 315)
        self.assertFails(self.check(), "declare 1200x630 but the image is 600x315")

    def test_broken_image_fails(self):
        self.page("broken-image")
        self.assertFails(self.check(), "og:image cannot be fetched", "HTTP 404")

    def test_no_title_or_description_fails(self):
        self.page("no-title")
        self.png_route()
        self.assertFails(self.check(), "no preview title", "no preview description")

    def test_missing_og_image_fails_even_with_twitter_image(self):
        ROUTES["/"] = (
            200,
            "text/html",
            b'<title>Two calendars</title><meta name="description" content="Share availability.">'
            b'<meta name="twitter:image" content="' + self.base.encode() + b'/og.png">',
            {},
        )
        self.png_route()
        self.assertFails(self.check(), "og:image is missing")

    def test_empty_og_title_fails(self):
        ROUTES["/"] = (
            200,
            "text/html",
            b'<title>Fallback</title><meta property="og:title" content="">'
            b'<meta property="og:description" content="Share availability without a call.">'
            b'<meta property="og:image" content="' + self.base.encode() + b'/og.png">'
            b'<meta property="og:image:alt" content="Two calendars side by side with overlapping meetings">',
            {},
        )
        self.png_route()
        self.assertFails(self.check(), "og:title is present but empty")

    def test_non_html_response_fails(self):
        ROUTES["/"] = (200, "application/json", b'{"ok": true}', {})
        self.assertFails(self.check(), "not HTML")

    # negative: unsupported image formats

    def test_svg_is_reported_as_unsupported(self):
        self.page("unsupported-image")
        self.png_route(
            body=b'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"></svg>',
            ctype="image/svg+xml",
        )
        self.assertFails(self.check(), "og:image is SVG", "publish a PNG or JPEG")

    def test_avif_is_reported_as_unsupported(self):
        self.page("unsupported-image")
        self.png_route(body=b"\x00\x00\x00\x20ftypavif" + b"\x00" * 40, ctype="image/avif")
        self.assertFails(self.check(), "og:image is AVIF", "publish a PNG or JPEG")

    def test_unknown_bytes_are_reported_as_unsupported(self):
        self.page("unsupported-image")
        self.png_route(body=b"<html>not an image</html>", ctype="image/png")
        self.assertFails(self.check(), "not a recognised image format")

    # safety

    def test_private_page_url_is_refused(self):
        report = og.check(self.base + "/", og.Fetcher(timeout=2))
        self.assertFails(report, "non-public address")

    def test_non_public_addresses_are_refused(self):
        fetcher = og.Fetcher(timeout=2)
        for url in (
            "http://127.0.0.1:8000/",
            "http://169.254.169.254/latest/meta-data/",
            "http://10.1.2.3/og.png",
            "http://192.168.1.10/",
            "http://[::1]/",
            "http://0.0.0.0/",
        ):
            with self.subTest(url=url), self.assertRaises(og.CheckError) as caught:
                fetcher.get(url, 1024)
            self.assertIn("non-public", str(caught.exception))
        with self.assertRaises(og.CheckError) as caught:
            fetcher.get("file:///etc/passwd", 1024)
        self.assertIn("scheme", str(caught.exception))

    def test_redirect_to_non_public_address_is_refused(self):
        ROUTES["/"] = (302, "text/html", b"", {"Location": "http://169.254.169.254/latest/meta-data/"})
        fetcher = FirstHopFetcher(timeout=2)
        with self.assertRaises(og.CheckError) as caught:
            fetcher.get(self.base + "/", 1024)
        self.assertIn("non-public", str(caught.exception))

    def test_redirect_loop_is_refused(self):
        ROUTES["/a"] = (302, "text/html", b"", {"Location": "/b"})
        ROUTES["/b"] = (302, "text/html", b"", {"Location": "/a"})
        with self.assertRaises(og.CheckError) as caught:
            self.fetcher.get(self.base + "/a", 1024)
        self.assertIn("redirect loop", str(caught.exception))

    def test_redirect_limit_is_enforced(self):
        for index in range(6):
            ROUTES["/r%d" % index] = (302, "text/html", b"", {"Location": "/r%d" % (index + 1)})
        ROUTES["/r6"] = (200, "text/html", b"ok", {})
        fetcher = og.Fetcher(allow_private=True, timeout=5, max_redirects=3)
        with self.assertRaises(og.CheckError) as caught:
            fetcher.get(self.base + "/r0", 1024)
        self.assertIn("more than 3 redirects", str(caught.exception))

    def test_byte_limit_is_enforced(self):
        ROUTES["/big"] = (200, "text/html", b"x" * 4096, {})
        with self.assertRaises(og.CheckError) as caught:
            self.fetcher.get(self.base + "/big", 1024)
        self.assertIn("limit", str(caught.exception))

    # units

    def test_image_size_parsers(self):
        self.assertEqual(og.sniff_image(png(1200, 630)), ("png", (1200, 630)))
        self.assertEqual(og.sniff_image(gif(600, 315)), ("gif", (600, 315)))
        self.assertEqual(og.sniff_image(jpeg(640, 480)), ("jpeg", (640, 480)))
        self.assertEqual(og.sniff_image(webp(1200, 630)), ("webp", (1200, 630)))
        self.assertEqual(og.sniff_image(b'<svg xmlns="http://www.w3.org/2000/svg"></svg>')[0], "svg")
        self.assertEqual(og.sniff_image(b"\x00\x00\x00\x20ftypavif" + b"\x00" * 40)[0], "avif")
        self.assertEqual(og.sniff_image(b"<html>not an image</html>")[0], "unknown")
        self.assertEqual(og.sniff_image(b"\x89PNG\r\n\x1a\nshort")[0], "unknown")

    def test_alt_shape(self):
        self.assertIsNone(
            og.alt_problem("Two calendars side by side with their overlapping appointments highlighted")
        )
        self.assertIn("filename", og.alt_problem("hero.png"))
        self.assertIn("generic label", og.alt_problem("OG image"))
        self.assertIn("generic label", og.alt_problem("image"))
        self.assertIsNone(og.alt_problem("Two calendars"))
        self.assertIsNone(og.alt_problem("两本日历"))
        self.assertIn("repeats", og.alt_problem("calendar calendar calendar calendar calendar"))
        self.assertIn("empty", og.alt_problem("   "))

    def test_meta_parsing_ignores_order_and_case(self):
        parser = og._Page()
        parser.feed(
            '<TITLE> Two &amp; three\n calendars </TITLE>'
            '<META CONTENT="first" PROPERTY="OG:TITLE">'
            '<meta property="og:title" content="second">'
        )
        self.assertEqual(parser.title_text, "Two & three calendars")
        self.assertEqual(og._first(parser.meta, "og:title"), ("og:title", "first"))

    def test_og_image_url_counts_as_og_image(self):
        ROUTES["/"] = (
            200,
            "text/html",
            b'<meta property="og:title" content="Two calendars">'
            b'<meta property="og:description" content="Share availability without a call.">'
            b'<meta property="og:image:url" content="' + self.base.encode() + b'/og.png">'
            b'<meta property="og:image:alt" content="Two calendars side by side with overlapping meetings">',
            {},
        )
        self.png_route()
        report = self.check()
        self.assertTrue(report.ok, og.format_report(report))
        self.assertIn("og:image:url", og.format_report(report))

    # CLI

    def test_main_exit_codes(self):
        real = og.Fetcher
        with mock.patch.object(og, "Fetcher", lambda **kwargs: real(allow_private=True, **kwargs)):
            self.page("good")
            self.png_route()
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(og.main([self.base + "/"]), 0)
            self.assertIn("PASS", out.getvalue())

            self.page("missing-alt")
            with redirect_stdout(io.StringIO()) as out:
                self.assertEqual(og.main([self.base + "/"]), 1)
            self.assertIn("FAILED", out.getvalue())

            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as caught:
                og.main([])
            self.assertEqual(caught.exception.code, 2)

    def test_bare_host_gets_https(self):
        seen = {}

        def fake_check(url, fetcher=None):
            seen["url"] = url
            return og.Report(url)

        with mock.patch.object(og, "check", fake_check), redirect_stdout(io.StringIO()):
            og.main(["example.com/blog/post"])
        self.assertEqual(seen["url"], "https://example.com/blog/post")


if __name__ == "__main__":
    unittest.main()

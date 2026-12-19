#!/usr/bin/env node
// html-render: render an HTML file or URL to PNG/JPEG at several sizes in headless
// Chromium, and check the layout of every size. Playwright comes from the private
// prefix installed by the microsoft/playwright-chromium dep; this file has no
// npm dependencies of its own.

import { createRequire } from 'node:module';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const PLAYWRIGHT_DIR =
  process.env.OCTOMIND_PLAYWRIGHT_DIR ||
  path.join(os.homedir(), '.local', 'share', 'octomind', 'playwright');
const DEP_NAME = 'microsoft/playwright-chromium';
// The dep writes this launcher on a Linux machine that lacks Chromium's shared
// libraries: it starts Chromium with the copies installed for the user.
const CHROMIUM_LAUNCHER = path.join(PLAYWRIGHT_DIR, 'chromium');

const DEFAULT_SCALE = 2;
const DEFAULT_JPEG_QUALITY = 90;
const NETWORK_IDLE_TIMEOUT_MS = 10000;
const IMAGE_DECODE_TIMEOUT_MS = 10000;
const FINDING_TEXT_CHARS = 40;
const SLIDE_NUMBER_MIN_DIGITS = 2;

const HTTP_ERROR_MIN_STATUS = 400;
const EXIT_CHECK_ERRORS = 1;
const EXIT_USAGE = 2;

// Tolerances for the in-page checks. A text box from the browser is the font's
// content area, which is taller than a tight line-height, so vertical limits scale
// with the font size.
const CHECK_TOLERANCE = {
  px: 2,
  contentAreaEm: 0.2,
  inkInsetEm: 0.15,
};

// WCAG 2.x contrast thresholds and the sizes that count as large text.
const CONTRAST = {
  normalMin: 4.5,
  largeMin: 3,
  largePx: 24,
  largeBoldPx: 18.66,
  boldWeight: 700,
};

const PNG_SIGNATURE = 0x89504e47;
const PNG_WIDTH_OFFSET = 16;
const PNG_HEIGHT_OFFSET = 20;
const JPEG_MARKER_PREFIX = 0xff;
const JPEG_FIRST_FRAME_MARKER = 0xc0;
const JPEG_LAST_FRAME_MARKER = 0xcf;
const JPEG_NON_FRAME_MARKERS = [0xc4, 0xc8, 0xcc];

const HELP = `html-render - render HTML to PNG or JPEG at several sizes, with layout checks

Usage:
  html-render shot <input> -o <dir> --size WxH [--size WxH ...] [options]
  html-render browser    Print the path of the Chromium this tool uses, for
                         another tool that needs a browser.

<input> is a local .html file or an http(s) URL.

Options:
  -o, --output <dir>     Output directory (created if missing). Required.
      --size WxH         Viewport size in CSS pixels. Required; repeat for more sizes.
      --scale N          Device scale factor (default ${DEFAULT_SCALE}); 1080x1350 at 2 writes 2160x2700.
      --each <selector>  Write one file per element matching the CSS selector
                         (<stem>-<W>x<H>-01.<ext>), e.g. one file per carousel slide.
      --format png|jpeg  File format (default png).
      --quality N        JPEG quality 0-100 (default ${DEFAULT_JPEG_QUALITY}); jpeg only.
      --transparent      Transparent background (png only).
      --wait-ms N        Extra wait after the page is ready, before the screenshot.
      --name <stem>      File name stem (default: the input file name).
      --style <css>      CSS injected into the page before the checks and the screenshot,
                         e.g. --style '#cookie{display:none} .email{filter:blur(8px)}'.
      --no-check         Skip the layout checks.
  -h, --help             Show this help.

Per size the page waits for fonts, images and network idle (${NETWORK_IDLE_TIMEOUT_MS} ms limit),
then writes <stem>-<W>x<H>.<ext> with CSS animations disabled and the caret hidden.

Checks print one line each: ERROR|WARN <WxH> <check>: <text> (<detail>)
  ERROR clipped-text   text overflows a box that hides overflow (WARN when text-overflow: ellipsis is set)
  ERROR off-canvas     text extends outside the viewport (or its --each element)
  ERROR broken-image   an <img> failed to load
  WARN  overlap        two text elements, neither inside the other, intersect
  WARN  font-fallback  the first font-family of a text element is not available
  WARN  low-contrast   text on a solid background is below WCAG ${CONTRAST.normalMin}:1 (${CONTRAST.largeMin}:1 for large text)
  WARN  network-idle   the network was still busy after the time limit
Text over gradients and images, and text with opacity below 1, is not contrast-checked.
Visually hidden text (the .sr-only pattern) is skipped by every check.
A URL that answers with an HTTP error status fails with exit 1 and writes no file.

Exit status: 1 if any ERROR was reported (files are still written), 2 on bad usage, else 0.
Playwright is loaded from ${PLAYWRIGHT_DIR} (override with OCTOMIND_PLAYWRIGHT_DIR).
`;

function fail(code, message) {
  console.error(`html-render: ${message}`);
  process.exit(code);
}

function usage(message) {
  fail(EXIT_USAGE, `${message} (see html-render --help)`);
}

function parseArgs(argv) {
  const opts = {
    input: null,
    output: null,
    sizes: [],
    scale: DEFAULT_SCALE,
    each: null,
    format: 'png',
    quality: null,
    transparent: false,
    waitMs: 0,
    name: null,
    style: null,
    check: true,
  };
  const args = argv.slice();
  if (args.length === 0 || args.includes('-h') || args.includes('--help')) {
    process.stdout.write(HELP);
    process.exit(0);
  }
  const command = args.shift();
  if (command === 'browser') {
    const launcher = fs.existsSync(CHROMIUM_LAUNCHER) ? CHROMIUM_LAUNCHER : loadPlaywright().chromium.executablePath();
    process.stdout.write(`${launcher}\n`);
    process.exit(0);
  }
  if (command !== 'shot') usage(`unknown command "${command}"`);

  const valueOf = (flag) => {
    if (args.length === 0) usage(`${flag} needs a value`);
    return args.shift();
  };
  const numberOf = (flag, { min, max }) => {
    const raw = valueOf(flag);
    const value = Number(raw);
    if (!Number.isFinite(value) || value < min || (max !== undefined && value > max)) {
      usage(`${flag} must be a number from ${min}${max === undefined ? '' : ` to ${max}`}, got "${raw}"`);
    }
    return value;
  };

  while (args.length > 0) {
    const arg = args.shift();
    switch (arg) {
      case '-o':
      case '--output':
        opts.output = valueOf(arg);
        break;
      case '--size': {
        const raw = valueOf(arg);
        const match = /^(\d+)x(\d+)$/i.exec(raw);
        if (!match || Number(match[1]) < 1 || Number(match[2]) < 1) usage(`--size must look like 1080x1350, got "${raw}"`);
        opts.sizes.push({ width: Number(match[1]), height: Number(match[2]) });
        break;
      }
      case '--scale':
        opts.scale = numberOf(arg, { min: 0.1, max: 8 });
        break;
      case '--each':
        opts.each = valueOf(arg);
        break;
      case '--format': {
        const raw = valueOf(arg);
        if (raw !== 'png' && raw !== 'jpeg') usage(`--format must be png or jpeg, got "${raw}"`);
        opts.format = raw;
        break;
      }
      case '--quality':
        opts.quality = numberOf(arg, { min: 0, max: 100 });
        break;
      case '--transparent':
        opts.transparent = true;
        break;
      case '--wait-ms':
        opts.waitMs = numberOf(arg, { min: 0 });
        break;
      case '--name':
        opts.name = valueOf(arg);
        if (/[\\/]/.test(opts.name) || opts.name.includes('..')) usage(`--name must be a plain file name stem, got "${opts.name}"`);
        break;
      case '--style':
        opts.style = valueOf(arg);
        break;
      case '--no-check':
        opts.check = false;
        break;
      default:
        if (arg.startsWith('-')) usage(`unknown option "${arg}"`);
        if (opts.input !== null) usage(`unexpected extra argument "${arg}"`);
        opts.input = arg;
    }
  }

  if (opts.input === null) usage('missing <input>');
  if (opts.output === null) usage('missing -o <dir>');
  if (opts.sizes.length === 0) usage('at least one --size WxH is required');
  if (opts.transparent && opts.format !== 'png') usage('--transparent needs --format png');
  if (opts.quality !== null && opts.format !== 'jpeg') usage('--quality needs --format jpeg');
  if (opts.quality === null) opts.quality = DEFAULT_JPEG_QUALITY;
  return opts;
}

function loadPlaywright() {
  const requireFromPrefix = createRequire(path.join(PLAYWRIGHT_DIR, 'resolve.js'));
  try {
    return requireFromPrefix('playwright');
  } catch (error) {
    if (error.code !== 'MODULE_NOT_FOUND') throw error;
    return fail(1, `Playwright not found in ${PLAYWRIGHT_DIR}; install the dep ${DEP_NAME} (bash deps/${DEP_NAME}.sh)`);
  }
}

function resolveInput(input) {
  if (/^https?:\/\//i.test(input)) return { url: input, defaultStem: stemOfUrl(input) };
  const file = path.resolve(input);
  if (!fs.existsSync(file)) usage(`input file not found: ${input}`);
  return { url: pathToFileURL(file).href, defaultStem: path.basename(file, path.extname(file)) };
}

function stemOfUrl(input) {
  const url = new URL(input);
  const last = url.pathname.split('/').filter(Boolean).pop();
  return last ? path.basename(last, path.extname(last)) : url.hostname;
}

function imagePixelSize(file) {
  const buf = fs.readFileSync(file);
  if (buf.readUInt32BE(0) === PNG_SIGNATURE) {
    return { width: buf.readUInt32BE(PNG_WIDTH_OFFSET), height: buf.readUInt32BE(PNG_HEIGHT_OFFSET) };
  }
  let offset = 2;
  while (offset + 9 < buf.length) {
    if (buf[offset] !== JPEG_MARKER_PREFIX) break;
    const marker = buf[offset + 1];
    const isFrame =
      marker >= JPEG_FIRST_FRAME_MARKER && marker <= JPEG_LAST_FRAME_MARKER && !JPEG_NON_FRAME_MARKERS.includes(marker);
    if (isFrame) return { height: buf.readUInt16BE(offset + 5), width: buf.readUInt16BE(offset + 7) };
    offset += 2 + buf.readUInt16BE(offset + 2);
  }
  return fail(1, `cannot read the pixel size of ${file}`);
}

// Runs inside the page: must not reference anything outside this function.
function inPageChecks({ eachSelector, viewport, tolerance, contrast }) {
  const findings = [];
  const SKIPPED_TAGS = new Set(['SCRIPT', 'STYLE', 'NOSCRIPT', 'TITLE', 'TEMPLATE', 'HEAD']);
  const GENERIC_FAMILIES = new Set([
    'serif', 'sans-serif', 'monospace', 'cursive', 'fantasy', 'system-ui', 'ui-serif', 'ui-sans-serif',
    'ui-monospace', 'ui-rounded', 'emoji', 'math', 'fangsong', '-apple-system', 'blinkmacsystemfont',
  ]);
  const PROBE_BASES = ['monospace', 'serif', 'sans-serif'];
  const PROBE_TEXT = 'mmmmmmmmmmlli0Oq@';
  const PROBE_PX = 72;
  const MAX_RGB = 255;

  const slides = eachSelector ? [...document.querySelectorAll(eachSelector)] : [];
  const slideOf = (el) => (eachSelector ? el.closest(eachSelector) : null);
  const slideLabel = (slide) => (slide ? `slide ${String(slides.indexOf(slide) + 1)}` : null);
  const short = (text, max) => text.slice(0, max);
  const add = (level, check, text, detail) => findings.push({ level, check, text: short(text, 40), detail });

  const colorCanvas = document.createElement('canvas');
  colorCanvas.width = 1;
  colorCanvas.height = 1;
  const colorContext = colorCanvas.getContext('2d', { willReadFrequently: true });
  const colorCache = new Map();
  // Canvas normalises any CSS colour syntax (rgb, oklch, named) to bytes.
  const parseColor = (css) => {
    if (!colorCache.has(css)) {
      colorContext.clearRect(0, 0, 1, 1);
      colorContext.fillStyle = css;
      colorContext.fillRect(0, 0, 1, 1);
      const [r, g, b, a] = colorContext.getImageData(0, 0, 1, 1).data;
      colorCache.set(css, [r, g, b, a / MAX_RGB]);
    }
    return colorCache.get(css);
  };
  const channel = (c) => {
    const v = c / MAX_RGB;
    return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4;
  };
  const luminance = ([r, g, b]) => 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b);
  const over = (top, bottom) => {
    const a = top[3];
    return [0, 1, 2].map((i) => top[i] * a + bottom[i] * (1 - a));
  };

  // The .sr-only pattern: text kept for screen readers but not painted.
  const isVisuallyHidden = (el) => {
    for (let n = el; n && n !== document.documentElement; n = n.parentElement) {
      const s = getComputedStyle(n);
      const positioned = s.position === 'absolute' || s.position === 'fixed';
      if (positioned && s.clip !== 'auto') return true;
      if (/^inset\(\s*(50%|100%)/.test(s.clipPath)) return true;
      const box = n.getBoundingClientRect();
      const hidesOverflow = s.overflowX !== 'visible' || s.overflowY !== 'visible';
      if (hidesOverflow && box.width <= 1 && box.height <= 1) return true;
    }
    return false;
  };

  const textItems = [];
  for (const el of [document.body, ...document.body.querySelectorAll('*')]) {
    if (SKIPPED_TAGS.has(el.tagName.toUpperCase())) continue;
    const nodes = [...el.childNodes].filter((n) => n.nodeType === Node.TEXT_NODE && n.textContent.trim());
    if (nodes.length === 0) continue;
    if (!el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) continue;
    if (isVisuallyHidden(el)) continue;
    const range = document.createRange();
    let rect = null;
    for (const node of nodes) {
      range.selectNodeContents(node);
      for (const r of range.getClientRects()) {
        if (r.width <= 0 || r.height <= 0) continue;
        rect = rect
          ? { left: Math.min(rect.left, r.left), top: Math.min(rect.top, r.top), right: Math.max(rect.right, r.right), bottom: Math.max(rect.bottom, r.bottom) }
          : { left: r.left, top: r.top, right: r.right, bottom: r.bottom };
      }
    }
    if (!rect) continue;
    const style = getComputedStyle(el);
    const box = el.getBoundingClientRect();
    textItems.push({
      el,
      rect,
      origin: { left: box.left, top: box.top },
      style,
      fontSize: parseFloat(style.fontSize),
      text: nodes.map((n) => n.textContent).join(' ').replace(/\s+/g, ' ').trim(),
    });
  }

  // clipped-text and off-canvas
  for (const item of textItems) {
    const { el, rect, fontSize, text } = item;
    const slide = slideOf(el);
    const tolX = tolerance.px;
    const tolY = Math.max(tolerance.px, tolerance.contentAreaEm * fontSize);
    const where = slideLabel(slide);
    const prefix = where ? `${where}: ` : '';

    const scope = eachSelector
      ? slide && slide.getBoundingClientRect()
      : { left: 0, top: 0, right: viewport.width, bottom: viewport.height };
    if (scope) {
      const sides = [];
      if (rect.left < scope.left - tolX) sides.push(`left ${Math.round(scope.left - rect.left)}px`);
      if (rect.right > scope.right + tolX) sides.push(`right ${Math.round(rect.right - scope.right)}px`);
      if (rect.top < scope.top - tolY) sides.push(`top ${Math.round(scope.top - rect.top)}px`);
      if (rect.bottom > scope.bottom + tolY) sides.push(`bottom ${Math.round(rect.bottom - scope.bottom)}px`);
      if (sides.length > 0) add('ERROR', 'off-canvas', text, `${prefix}outside by ${sides.join(', ')}`);
    }

    for (let a = el; a && a !== document.body && a !== document.documentElement; a = a.parentElement) {
      if (a === slide) break;
      const s = getComputedStyle(a);
      const hidesX = s.overflowX === 'hidden' || s.overflowX === 'clip';
      const hidesY = s.overflowY === 'hidden' || s.overflowY === 'clip';
      if (!hidesX && !hidesY) continue;
      const box = a.getBoundingClientRect();
      const inner = {
        left: box.left + a.clientLeft,
        top: box.top + a.clientTop,
        right: box.left + a.clientLeft + a.clientWidth,
        bottom: box.top + a.clientTop + a.clientHeight,
      };
      const sides = [];
      if (hidesX && rect.right > inner.right + tolX) sides.push(`right ${Math.round(rect.right - inner.right)}px`);
      if (hidesX && rect.left < inner.left - tolX) sides.push(`left ${Math.round(inner.left - rect.left)}px`);
      if (hidesY && rect.bottom > inner.bottom + tolY) sides.push(`bottom ${Math.round(rect.bottom - inner.bottom)}px`);
      if (hidesY && rect.top < inner.top - tolY) sides.push(`top ${Math.round(inner.top - rect.top)}px`);
      if (sides.length > 0) {
        const name = a.tagName.toLowerCase() + (a.classList.length ? `.${a.classList[0]}` : '');
        const ellipsis = s.textOverflow === 'ellipsis' || item.style.textOverflow === 'ellipsis';
        add(ellipsis ? 'WARN' : 'ERROR', 'clipped-text', text, `${prefix}cut off by ${name} on ${sides.join(', ')}${ellipsis ? ' (ellipsis)' : ''}`);
        break;
      }
    }
  }

  // broken-image
  for (const img of document.querySelectorAll('img')) {
    if (!img.checkVisibility({ checkOpacity: false, checkVisibilityCSS: false })) continue;
    if (img.complete && img.naturalWidth === 0) {
      add('ERROR', 'broken-image', img.alt || img.currentSrc || img.getAttribute('src') || '<img>', short(img.getAttribute('src') || 'no src', 80));
    }
  }

  // overlap
  const inked = (item) => ({
    left: item.rect.left,
    right: item.rect.right,
    top: item.rect.top + tolerance.inkInsetEm * item.fontSize,
    bottom: item.rect.bottom - tolerance.inkInsetEm * item.fontSize,
  });
  for (let i = 0; i < textItems.length; i++) {
    for (let j = i + 1; j < textItems.length; j++) {
      const first = textItems[i];
      const second = textItems[j];
      if (first.el.contains(second.el) || second.el.contains(first.el)) continue;
      if (slideOf(first.el) !== slideOf(second.el)) continue;
      const a = inked(first);
      const b = inked(second);
      const width = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const height = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (width > tolerance.px && height > tolerance.px) {
        const where = slideLabel(slideOf(first.el));
        add('WARN', 'overlap', first.text, `${where ? `${where}: ` : ''}intersects "${short(second.text, 20)}" by ${Math.round(width)}x${Math.round(height)}px`);
      }
    }
  }

  // font-fallback
  const probe = document.createElement('canvas').getContext('2d');
  const installed = (family) =>
    PROBE_BASES.some((base) => {
      probe.font = `${PROBE_PX}px ${base}`;
      const baseline = probe.measureText(PROBE_TEXT).width;
      probe.font = `${PROBE_PX}px "${family}", ${base}`;
      return probe.measureText(PROBE_TEXT).width !== baseline;
    });
  const declaredFamilies = new Set([...document.fonts].map((f) => f.family.replace(/^["']|["']$/g, '')));
  const fontChecked = new Map();
  for (const item of textItems) {
    const match = /^\s*(?:"([^"]+)"|'([^']+)'|([^,]+))/.exec(item.style.fontFamily);
    if (!match) continue;
    const family = (match[1] || match[2] || match[3]).trim();
    if (GENERIC_FAMILIES.has(family.toLowerCase())) continue;
    // document.fonts.check() answers true for any family that no @font-face declares,
    // so declared families use it and system families are detected by text width.
    const key = `${family}|${item.style.fontWeight}|${item.style.fontStyle}`;
    if (!fontChecked.has(key)) {
      const spec = `${item.style.fontStyle} ${item.style.fontWeight} ${PROBE_PX}px "${family}"`;
      fontChecked.set(key, declaredFamilies.has(family) ? document.fonts.check(spec, item.text) : installed(family));
    }
    if (!fontChecked.get(key)) add('WARN', 'font-fallback', item.text, `"${family}" is not available`);
  }

  // low-contrast
  for (const item of textItems) {
    const { el, style, fontSize } = item;
    if (style.backgroundClip === 'text' || style.webkitBackgroundClip === 'text') continue;
    const textColor = parseColor(style.color);
    if (textColor[3] === 0) continue;
    let translucent = false;
    for (let n = el; n; n = n.parentElement) {
      if (parseFloat(getComputedStyle(n).opacity) < 1) translucent = true;
    }
    if (translucent) continue;

    // Sample the element painted behind the text centre; scroll first when the
    // text sits outside the viewport (for example a carousel slide). item.rect was
    // measured before any scrolling, and an earlier item may have scrolled the page,
    // so shift it by how far the element has moved since.
    const centre = () => {
      const now = el.getBoundingClientRect();
      return [
        (item.rect.left + item.rect.right) / 2 + now.left - item.origin.left,
        (item.rect.top + item.rect.bottom) / 2 + now.top - item.origin.top,
      ];
    };
    let [cx, cy] = centre();
    if (cx < 0 || cy < 0 || cx >= viewport.width || cy >= viewport.height) {
      el.scrollIntoView({ block: 'center', inline: 'center' });
      [cx, cy] = centre();
    }
    const stack = document.elementsFromPoint(cx, cy);
    const own = stack.indexOf(el);
    const behind = own >= 0 ? stack.slice(own) : stack.filter((n) => !el.contains(n));
    const layers = [];
    let solid = true;
    for (const n of behind) {
      const s = getComputedStyle(n);
      if (s.backgroundImage !== 'none' || ['IMG', 'VIDEO', 'CANVAS', 'PICTURE'].includes(n.tagName.toUpperCase())) {
        solid = false;
        break;
      }
      const c = parseColor(s.backgroundColor);
      if (c[3] > 0) layers.push(c);
      if (c[3] >= 1) break;
    }
    if (!solid) continue;
    let background = [MAX_RGB, MAX_RGB, MAX_RGB];
    for (const layer of layers.reverse()) background = over(layer, background);
    const foreground = over(textColor, background);
    const l1 = luminance(foreground);
    const l2 = luminance(background);
    const ratio = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
    const bold = Number(style.fontWeight) >= contrast.boldWeight;
    const large = fontSize >= contrast.largePx || (bold && fontSize >= contrast.largeBoldPx);
    const minimum = large ? contrast.largeMin : contrast.normalMin;
    if (ratio < minimum) {
      const where = slideLabel(slideOf(el));
      add('WARN', 'low-contrast', item.text, `${where ? `${where}: ` : ''}${ratio.toFixed(2)}:1, needs ${minimum}:1`);
    }
  }

  window.scrollTo(0, 0);
  return findings;
}

// Runs inside the page: waits until every image has loaded or failed.
async function waitForImages(timeoutMs) {
  const images = [...document.images];
  for (const img of images) img.loading = 'eager';
  const timeout = new Promise((resolve) => setTimeout(resolve, timeoutMs));
  await Promise.race([Promise.all(images.map((img) => img.decode().catch(() => {}))), timeout]);
}

function sizeLabel({ width, height }) {
  return `${width}x${height}`;
}

function reportFinding(label, finding) {
  const text = finding.text.replace(/\s+/g, ' ');
  console.log(`${finding.level} ${label} ${finding.check}: ${text.slice(0, FINDING_TEXT_CHARS)} (${finding.detail})`);
}

async function renderSize(browser, opts, source, size, stem) {
  const label = sizeLabel(size);
  const context = await browser.newContext({ viewport: size, deviceScaleFactor: opts.scale });
  let errors = 0;
  try {
    const page = await context.newPage();
    const response = await page.goto(source.url, { waitUntil: 'load' });
    if (response && response.status() >= HTTP_ERROR_MIN_STATUS) {
      fail(1, `${source.url} answered HTTP ${response.status()}; no file written`);
    }
    if (opts.style) await page.addStyleTag({ content: opts.style });
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate(waitForImages, IMAGE_DECODE_TIMEOUT_MS);
    const idle = await page
      .waitForLoadState('networkidle', { timeout: NETWORK_IDLE_TIMEOUT_MS })
      .then(() => true, () => false);
    if (!idle) console.log(`WARN ${label} network-idle: page (still loading after ${NETWORK_IDLE_TIMEOUT_MS} ms)`);
    if (opts.waitMs > 0) await page.waitForTimeout(opts.waitMs);

    if (opts.check) {
      const findings = await page.evaluate(inPageChecks, {
        eachSelector: opts.each,
        viewport: size,
        tolerance: CHECK_TOLERANCE,
        contrast: CONTRAST,
      });
      for (const finding of findings) {
        reportFinding(label, finding);
        if (finding.level === 'ERROR') errors += 1;
      }
    }

    const ext = opts.format === 'jpeg' ? 'jpg' : 'png';
    const shotOptions = {
      type: opts.format,
      animations: 'disabled',
      caret: 'hide',
      scale: 'device',
      omitBackground: opts.transparent,
    };
    if (opts.format === 'jpeg') shotOptions.quality = opts.quality;

    const targets = [];
    if (opts.each) {
      const slides = page.locator(opts.each);
      const count = await slides.count();
      if (count === 0) fail(1, `--each "${opts.each}" matched no element at ${label}`);
      const digits = Math.max(SLIDE_NUMBER_MIN_DIGITS, String(count).length);
      for (let i = 0; i < count; i++) {
        targets.push({ locator: slides.nth(i), file: `${stem}-${label}-${String(i + 1).padStart(digits, '0')}.${ext}` });
      }
    } else {
      targets.push({ locator: null, file: `${stem}-${label}.${ext}` });
    }

    for (const target of targets) {
      const file = path.join(opts.output, target.file);
      if (target.locator) await target.locator.screenshot({ ...shotOptions, path: file });
      else await page.screenshot({ ...shotOptions, path: file });
      const pixels = imagePixelSize(file);
      console.log(`wrote ${file} ${pixels.width}x${pixels.height}`);
    }
  } finally {
    await context.close();
  }
  return errors;
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  const source = resolveInput(opts.input);
  const stem = opts.name || source.defaultStem;
  const { chromium } = loadPlaywright();
  fs.mkdirSync(opts.output, { recursive: true });

  const browser = await chromium.launch(fs.existsSync(CHROMIUM_LAUNCHER) ? { executablePath: CHROMIUM_LAUNCHER } : {});
  let errors = 0;
  try {
    for (const size of opts.sizes) errors += await renderSize(browser, opts, source, size, stem);
  } finally {
    await browser.close();
  }
  if (errors > 0) {
    console.error(`html-render: ${errors} ERROR finding${errors === 1 ? '' : 's'}; files were written for inspection`);
    process.exit(EXIT_CHECK_ERRORS);
  }
}

main().catch((error) => fail(1, error.message));

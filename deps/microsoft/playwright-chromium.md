# microsoft/playwright-chromium

Playwright's Node library, pinned to version 1.65.1, with the Chromium build that version needs. It is installed into a private folder, `~/.local/share/octomind/playwright` (or the folder named by `OCTOMIND_PLAYWRIGHT_DIR`), so it does not touch global npm packages or a project's `node_modules`. The `html-render` command loads Playwright from this folder. Chromium loads shared libraries and fonts that a Linux server or container image often lacks. Root on an apt system gets them from Playwright. Any other user gets them with no sudo: the libraries from conda-forge under `~/.local/share/octomind/pkgs/chromium-libs`, the Liberation fonts through `muvon/office-fonts`, and a launcher, `~/.local/share/octomind/playwright/chromium`, that starts Chromium with both. `html-render` and `slide-deck` use the launcher when it exists. Needs Node.js, which the installer adds through `nodejs/node` when missing.

## Key Commands

| Command | Description |
|---------|-------------|
| `bash deps/microsoft/playwright-chromium.sh` | Install or verify the pinned package and its Chromium; exits 0 at once when both are present |
| `node ~/.local/share/octomind/playwright/node_modules/playwright/cli.js install chromium` | Re-download Chromium by hand |
| `node ~/.local/share/octomind/playwright/node_modules/playwright/cli.js install-deps chromium` | Install Chromium's system libraries on Linux (needs root) |

## Common Usage

```bash
# Load Playwright from the private folder in a Node script
node -e "const { createRequire } = require('module'); const r = createRequire(process.env.HOME + '/.local/share/octomind/playwright/'); console.log(r('playwright').chromium.executablePath())"
```

Browsers are cached where Playwright keeps them by default (`~/Library/Caches/ms-playwright` on macOS, `~/.cache/ms-playwright` on Linux); `PLAYWRIGHT_BROWSERS_PATH` moves them.

## Links

- [Homepage](https://playwright.dev)
- [Browsers](https://playwright.dev/docs/browsers)

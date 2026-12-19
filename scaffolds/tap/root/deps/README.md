# Dependencies

Dependency installers live at `deps/<org>/<tool>.sh` with a required companion
document at `deps/<org>/<tool>.md`.

Copy `templates/dep.sh`, source `deps/lib/platform.sh`, implement every
supported platform branch, and verify the installed command before returning
success. Use the system package manager only for root (`is_root`); every other
user gets a per-user install (the tool's own installer or `user_install`), so no
script calls `sudo` or waits for a password. Use the MCP or plain-tool documentation template as appropriate.

# Requirements of the board check

`scripts/board-check.py` runs inside WSL and invokes draw.io Desktop for Windows to export PNG previews. The checks on the board run before the export step, so the script still prints their findings even when PNG export fails.

## Requirements

- Execution inside WSL on Windows.
- `python3` installed in WSL. The script uses only the Python standard library.
- draw.io Desktop for Windows installed at either of the following standard paths:
  - Per-user default: `%LOCALAPPDATA%\Programs\draw.io\draw.io.exe`
  - Machine-wide default: `C:\Program Files\draw.io\draw.io.exe`

  When multiple Windows user profiles have per-user installations, the script uses the first match found.
- The Windows `C:` drive mounted at `/mnt/c` (the WSL default).
- WSL Windows interop enabled. It is enabled by default unless disabled under `[interop]` in `/etc/wsl.conf`.
- Execution outside any agent shell sandbox that blocks WSL interop sockets. A blocked socket causes PNG export to fail with errors such as `UtilBindVsockAnyPort:317: socket failed 1`.

When the agent cannot satisfy a missing requirement itself (such as installing host software or changing WSL configuration), report the missing requirement to the user.

## Confirmation

Run the script against an uncompressed `.drawio` file. Export succeeds when output ends with `png: <path>` and the PNG file exists at that path.

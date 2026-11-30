# Requirements of the board check

`scripts/board-check.py` runs in WSL and exports the board to PNG with draw.io Desktop for Windows. The checks of the board run before the export, so they report their results even when the export fails.

## Requirements

- The agent runs in WSL on Windows.
- `python3` is available in WSL. The script uses only the standard library.
- draw.io Desktop for Windows is installed at one of the following locations. If several Windows users have a per-user installation, the script uses the first one that it finds.
  - The default per-user location, `%LOCALAPPDATA%\Programs\draw.io\draw.io.exe`.
  - The machine-wide location, `C:\Program Files\draw.io\draw.io.exe`.
- The C: drive is mounted at `/mnt/c`, the default location in WSL.
- WSL can run Windows programs. This is enabled by default, and the `[interop]` section of `/etc/wsl.conf` can disable it.
- The script runs outside any sandbox of the agent's shell. A sandbox can block the socket that WSL uses to start a Windows program. The export then fails with an error such as `UtilBindVsockAnyPort:317: socket failed 1`.

The agent usually cannot meet a missing requirement by itself. In that case, tell the user which requirement is missing.

## Confirmation

Run the script on a board file. The export has succeeded when the last line of the output is `png: <path>` and the PNG exists at that path.

"""Install a launcher pointing at this checkout. Preserve the private profile."""
from pathlib import Path
import os
import secrets
import shlex

here = Path(__file__).resolve().parent
folder = Path.home() / ".config/dev-station"
bin_dir = Path.home() / ".local/bin"
for directory in (folder, bin_dir):
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)

config = folder / "config.json"
if not config.exists():
    sample = (here / "config.example.json").read_text()
    with config.open("x") as output:
        output.write(sample.replace("REPLACE_CLIENT", secrets.token_hex(12)))
    config.chmod(0o600)

script = here / "station.py"
if os.name == "nt":
    launcher = bin_dir / "station.cmd"
    command = f'@py -3 -B "{script}" %*'
else:
    launcher = bin_dir / "station"
    command = '#!/bin/sh\nexec python3 -B ' + shlex.quote(str(script)) + ' "$@"'
if launcher.exists():
    if os.path.expandvars(launcher.read_text().strip()) != command:
        raise SystemExit(f"Different launcher exists at {launcher}. Inspect it before changing it.")
else:
    with launcher.open("x") as output:
        output.write(command + "\n")
    launcher.chmod(0o700)
print(f"Check the private settings in {config}")
print(f"Add {bin_dir} to PATH if needed, then run station status")

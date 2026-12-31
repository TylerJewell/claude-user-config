"""Install shared wmux preferences without copying a machine's profile."""

import argparse
import json
import os
import shutil
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile


SOURCE = Path(__file__).resolve().parent


def chord(binding):
    return (binding["key"].lower(), *(bool(binding.get(k)) for k in ("ctrl", "alt", "shift")))


def update_shortcuts(path, shared, dry_run):
    settings = json.loads(path.read_bytes()) if path.exists() else {}
    if not isinstance(settings, dict) or not isinstance(settings.get("wmux-shortcuts", {}), dict):
        raise ValueError(f"Unexpected wmux settings format in {path}")
    shortcuts = settings.setdefault("wmux-shortcuts", {})
    for action, binding in shortcuts.items():
        if action not in shared and any(chord(binding) == chord(b) for b in shared.values()):
            raise ValueError(f"Shortcut already assigned to {action} in {path}")

    # Replace each entire binding so an old Shift modifier cannot survive.
    if all(shortcuts.get(action) == binding for action, binding in shared.items()):
        return
    if dry_run:
        print(f"Would update shortcuts in {path}")
        return
    shortcuts.update(shared)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        shutil.copy2(path, path.with_name(f"{path.name}.bak.{stamp}"))
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(json.dumps(settings, indent=2, ensure_ascii=False).encode("utf-8"))
    try:
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)
    print(f"Updated shortcuts in {path}. Restart wmux if it is running.")


def install(home, appdata, dry_run=False):
    shared = json.loads((SOURCE / "shortcuts.json").read_bytes())
    for profile in ("wmux", "wmux-efforts"):
        update_shortcuts(appdata / profile / "settings.json", shared, dry_run)

    config = home / ".wmux" / "config.toml"
    if not config.exists():
        if dry_run:
            print(f"Would install {config}")
        else:
            config.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / "config.toml", config)
            print(f"Installed {config}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if os.name == "nt":
        install(Path.home(), Path(os.environ["APPDATA"]), args.dry_run)

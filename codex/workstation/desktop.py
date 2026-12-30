"""Windows Terminal grids, each Codex pane in a separate workstation project."""
import os
from pathlib import Path
import shutil
import subprocess as sp

import projects


def layouts(entries, windows):
    half = (len(entries) + 1) // 2
    result = []
    for index, group in enumerate((entries[:half], entries[half:])):
        if windows == 2 or index == 0:
            result.append(["wt.exe", "-w", "new", "-M"])
        else:
            result[-1].append(";")
        args = result[-1]
        for n, (name, folder) in enumerate(group):
            args += [["new-tab"], [";", "split-pane", "-V"], [";", "split-pane", "-H"],
                     [";", "move-focus", "left", ";", "split-pane", "-H"]][n]
            args += ["--title", name, "--suppressApplicationTitle", "-d", str(folder),
                     "cmd.exe", "/d", "/k", "codex.cmd"]
    return result


def prepare(proc, catalog, args):
    if not catalog[args.name]["managed"]:
        raise ValueError("Select a managed parent project")
    if args.launch and (os.name != "nt" or not shutil.which("wt.exe") or not shutil.which("codex.cmd")):
        raise RuntimeError("Windows Terminal and codex.cmd are required")
    names = [projects.valid(f"{args.name}-{i:02d}") for i in range(1, args.count + 1)]
    entries = []
    for name in names:
        if name not in catalog:
            projects.fork(proc, catalog, args.name, name)
        mapped = projects.config(args.config)["projects"].get(name)
        if not mapped or not Path(mapped["root"]).exists():
            folder = projects.pull(proc, catalog, args.config, name)
        else:
            folder = Path(mapped["root"])
            status = projects.state(mapped, catalog[name]["head"])
            if status not in ("current", "local ahead", "current + edits", "local ahead + edits"):
                raise RuntimeError(f"Check {name} before launch ({status})")
            print("Reusing", name, status, folder)
        entries.append((name, folder.resolve()))
    if len(set(folder for _, folder in entries)) != len(entries):
        raise ValueError("Overlapping local project mappings")
    for command in layouts(entries, args.windows):
        if args.launch:
            sp.run(command, check=True)
        else:
            print(sp.list2cmdline(command))
    if not args.launch:
        print("Prepared isolated projects. Add --launch to open Codex.")

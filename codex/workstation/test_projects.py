"""Local protocol and Windows layout tests. No account or live station required."""
from contextlib import ExitStack
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import desktop
import projects


class TransferTest(unittest.TestCase):
    def setUp(self):
        stack = ExitStack()
        self.addCleanup(stack.close)
        self.base = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        self.source = self.base / "source"
        self.other = self.base / "copy"
        self.a = self.base / "a.json"
        self.b = self.base / "b.json"
        for cfg in (self.a, self.b):
            projects.write(cfg, {"projects": {}})
        subprocess.run(["git", "init", "-q", "-b", "main", self.source], check=True)
        self.commit("one")
        server = """import sys,library,json
library.LIB=library.Path(sys.argv[1])
for line in sys.stdin.buffer:
    library.dispatch(json.loads(line),sys.stdin.buffer)
"""
        self.worker = subprocess.Popen([sys.executable, "-B", "-u", "-c", server,
                                        str(self.base / "library")], cwd=Path(__file__).parent,
                                       stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        stack.callback(self.stop)
        self.projects = {}

    def stop(self):
        self.worker.stdin.close()
        self.worker.wait(timeout=10)
        self.worker.stdout.close()

    def commit(self, value, root=None):
        path = root or self.source
        (path / "note").write_text(value)
        projects.read_git(path, "add", "note")
        projects.read_git(path, "-c", "user.name=Test", "-c", "user.email=test@localhost",
                          "commit", "-qm", value)

    def test_initial_then_fast_forward_and_divergence(self):
        projects.save(self.worker, self.projects, self.a, "sample", self.source)
        projects.pull(self.worker, self.projects, self.b, "sample", self.other)
        self.assertEqual(projects.read_git(self.other, "remote"), "")
        self.commit("two")
        projects.save(self.worker, self.projects, self.a, "sample")
        mapped = projects.config(self.b)["projects"]["sample"]
        self.assertEqual(projects.state(mapped, self.projects["sample"]["head"]), "pull available")
        (self.other / "untracked").write_text("keep")
        with self.assertRaises(ValueError):
            projects.pull(self.worker, self.projects, self.b, "sample")
        self.assertEqual((self.other / "note").read_text(), "one")
        (self.other / "untracked").unlink()
        projects.pull(self.worker, self.projects, self.b, "sample")
        self.assertEqual((self.other / "note").read_text(), "two")
        self.commit("other change", self.other)
        self.commit("third")
        projects.save(self.worker, self.projects, self.a, "sample")
        with self.assertRaises(ValueError):
            projects.save(self.worker, self.projects, self.b, "sample")
        with self.assertRaises(ValueError):
            projects.pull(self.worker, self.projects, self.b, "sample")
        self.assertEqual((self.other / "note").read_text(), "other change")

    def test_fork_does_not_advance_parent(self):
        projects.save(self.worker, self.projects, self.a, "sample", self.source)
        projects.fork(self.worker, self.projects, "sample", "copy")
        projects.pull(self.worker, self.projects, self.b, "copy", self.other)
        self.commit("fork edit", self.other)
        projects.save(self.worker, self.projects, self.b, "copy")
        self.assertNotEqual(self.projects["sample"]["head"], self.projects["copy"]["head"])
        self.assertEqual((self.source / "note").read_text(), "one")

    def test_no_takeover(self):
        projects.save(self.worker, self.projects, self.a, "sample", self.source)
        self.other.mkdir()
        with self.assertRaises(ValueError):
            projects.pull(self.worker, self.projects, self.b, "sample", self.other)
        for name in ["..", "x/y", "nul", "bad;name"]:
            with self.assertRaises(ValueError):
                projects.valid(name)


class LayoutTest(unittest.TestCase):
    def test_windows(self):
        for size in [6, 7, 8]:
            entries = [(f"demo-{i}", f"C:/my projects/{i}") for i in range(size)]
            for count in (1, 2):
                grid = desktop.layouts(entries, count)
                self.assertEqual(len(grid), count)
                flat = sum(grid, [])
                self.assertEqual(flat.count("codex.cmd"), size)
                self.assertEqual(flat.count("new-tab"), 2)
                self.assertEqual(flat.count("split-pane"), size - 2)
                for name, path in entries:
                    self.assertEqual(flat.count(path), 1)


if __name__ == "__main__":
    unittest.main()

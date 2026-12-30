"""Offline tests. No AWS account required."""
import os
from pathlib import Path
import subprocess as sp
import tempfile
import unittest
from unittest.mock import patch

import station


class SourceTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.file = self.root / "tracked"
        self.file.write_text("original")
        self.git("add", "tracked")

    def git(self, *args):
        return station.git(self.root, *args).decode().strip()

    def test_tracked_edits_only(self):
        original = self.git("write-tree")
        self.file.write_text("edit")
        (self.root / ".env").write_text("excluded")
        tree = station.snapshot(self.root)
        self.assertNotEqual(original, tree)
        self.assertEqual(self.git("write-tree"), original)
        self.assertEqual(self.git("ls-tree", "--name-only", tree), "tracked")
        self.assertEqual(self.git("show", tree + ":tracked"), "edit")
        self.assertEqual(station.pack(self.root, tree, tree), b"")
        self.assertTrue(station.pack(self.root, original, tree).startswith(b"PACK"))

    def test_added_and_deleted(self):
        self.file.unlink()
        (self.root / "new").write_text("new")
        self.git("add", "new")
        self.assertEqual(self.git("ls-tree", "--name-only", station.snapshot(self.root)), "new")

    def test_sensitive_staged_file(self):
        (self.root / ".env").write_text("placeholder")
        self.git("add", ".env")
        with self.assertRaises(ValueError):
            station.snapshot(self.root)

    def test_invalid_remote_tree(self):
        with self.assertRaises(ValueError):
            station.pack(self.root, "--all", self.git("write-tree"))


@unittest.skipUnless(os.name == "posix", "Linux worker only")
class IdleTest(unittest.TestCase):
    def test_idle_boundary_and_quiet_job(self):
        import worker
        with tempfile.TemporaryDirectory() as tmp, patch.object(sp, "run") as shutdown:
            clock = Path(tmp) / "clock"
            clock.touch()
            os.utime(clock, (100, 100))
            with patch("time.time", return_value=1899):
                worker.check_idle(clock)
            shutdown.assert_not_called()
            with patch("time.time", return_value=1900):
                worker.check_idle(clock)
            shutdown.assert_called_once_with(("systemctl", "poweroff"), check=True)
            shutdown.reset_mock()
            with worker.active(clock):
                os.utime(clock, (100, 100))
                worker.check_idle(clock)
            worker.check_idle(clock)
            shutdown.assert_not_called()

    def test_remote_edits_block_sync(self):
        import worker
        with tempfile.TemporaryDirectory() as tmp:
            old = Path.cwd()
            try:
                os.chdir(tmp)
                worker.git("init", "-q")
                Path("file").write_text("one")
                worker.git("add", "file")
                worker.git("update-ref", "refs/station/source", worker.current_tree())
                Path("file").write_text("changed")
                with self.assertRaises(RuntimeError):
                    worker.current_tree()
                worker.git("add", "file")
                with self.assertRaises(RuntimeError):
                    worker.current_tree()
            finally:
                os.chdir(old)


if __name__ == "__main__":
    unittest.main()

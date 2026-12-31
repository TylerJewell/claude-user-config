import json
import tempfile
import unittest
from pathlib import Path

from install import SOURCE, install


class WmuxInstallTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.appdata = self.home / "Roaming"
        self.config = self.home / ".wmux" / "config.toml"
        self.profile = self.appdata / "wmux-efforts" / "settings.json"

    def test_fresh_install_and_repeat(self):
        install(self.home, self.appdata, dry_run=True)
        self.assertEqual(list(self.home.iterdir()), [])
        install(self.home, self.appdata)
        self.assertEqual(self.config.read_bytes(), (SOURCE / "config.toml").read_bytes())
        for name in ("wmux", "wmux-efforts"):
            path = self.appdata / name / "settings.json"
            self.assertEqual(json.loads(path.read_bytes()), {
                "wmux-shortcuts": {"toggleZoom": {"key": "Enter", "ctrl": True, "shift": True}}
            })
        install(self.home, self.appdata)
        self.assertEqual(list(self.home.rglob("*.bak.*")), [])

    def test_existing_profile(self):
        self.config.parent.mkdir()
        self.config.write_bytes(b"[terminal]\nfont-size = 15\n")
        self.profile.parent.mkdir(parents=True)
        local = {"theme": "light", "wmux-shortcuts": {
            "toggleZoom": {"key": "Enter", "ctrl": True, "alt": True},
            "copy": {"key": "c", "ctrl": True},
        }}
        original = json.dumps(local).encode()
        self.profile.write_bytes(original)
        install(self.home, self.appdata)
        install(self.home, self.appdata)
        local["wmux-shortcuts"]["toggleZoom"] = {"key": "Enter", "ctrl": True, "shift": True}
        self.assertEqual(json.loads(self.profile.read_bytes()), local)
        self.assertEqual(self.config.read_bytes(), b"[terminal]\nfont-size = 15\n")
        self.assertEqual([p.read_bytes() for p in self.home.rglob("*.bak.*")], [original])

    def test_conflict_and_invalid_json_leave_profile_intact(self):
        self.profile.parent.mkdir(parents=True)
        for raw in (b'{"wmux-shortcuts":{"copy":{"key":"Enter","ctrl":true,"shift":true}}}',
                    b'{invalid'):
            self.profile.write_bytes(raw)
            with self.assertRaises(ValueError):
                install(self.home, self.appdata)
            self.assertEqual(self.profile.read_bytes(), raw)

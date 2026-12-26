"""Testy lokalne bez SSH, serwerów i dostępu do sieci."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/lib"))
import atm10a as client
import atm10a_pair as pair


def manifest(data):
    return {k: ["sha256", hashlib.sha256(v).hexdigest()] for k, v in data.items()}


def snapshot(path):
    return {str(p.relative_to(path)): p.read_bytes() for p in path.rglob("*") if p.is_file()}


class Package(unittest.TestCase):
    def test_initial_server_selection(self):
        files, _ = client.manifest(client.tracked_files(client.INITIAL).__getitem__)
        self.assertEqual(len([k for k in files if k.startswith("mods/")]), 431)
        self.assertEqual(len([k for k in files if k.startswith(pair.SCRIPTS)]), 4)
        self.assertIn("mods/colony-report-0.2.1.jar", files)
        self.assertFalse(any(k.startswith(("mods/sodium", "mods/freecam", "mods/SimpleBackups",
                                           "config/", "resourcepacks/")) for k in files))

    def test_corrupt_index_or_metadata(self):
        source = client.tracked_files(client.INITIAL)
        for key in ["index.toml", "mods/minecolonies.pw.toml"]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                client.manifest(dict(source, **{key: source[key] + b" "}).__getitem__)

    def test_no_individual_target(self):
        for target in ["roshar", "questionmark", "test"]:
            proc = subprocess.run([ROOT / "scripts/update-atm10a.sh", "--apply", target],
                                  capture_output=True)
            self.assertEqual(proc.returncode, 2)

    def test_invalid_targets(self):
        for bad in ["mods/../other.jar", "world/level.dat", "ops.json", "server.properties",
                    "mods/sub/a.jar", "mods/bad.jar\n", "kubejs/startup_scripts/a.js"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                pair.validate(manifest({"mods/good.jar": b"", bad: b""}))


class Deployment(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name).resolve()
        self.state = base / ".atm10a-pair"
        self.roots = {name: base / name for name in pair.SERVERS}
        self.old = {"mods/a-1.jar": b"a1", "mods/b.jar": b"b", "mods/remove.jar": b"old",
                    pair.SCRIPTS + "edit.js": b"1", pair.SCRIPTS + "remove.js": b"2"}
        self.new = {"mods/a-2.jar": b"a2", "mods/b.jar": b"b2", "mods/add.jar": b"c",
                    pair.SCRIPTS + "edit.js": b"3", pair.SCRIPTS + "add.js": b"4"}
        self.other = {}
        for name, root in self.roots.items():
            local = {key: name.encode() for key in [
                "server.properties", "world/level.dat", "world/session.lock", "world/playerdata/x.dat",
                "ops.json", "whitelist.json", "config/local.toml", pair.SCRIPTS + "atm_star.js"]}
            self.other[name] = local
            for key, data in {**local, **self.old}.items():
                (root / key).parent.mkdir(exist_ok=True, parents=True)
                (root / key).write_bytes(data)
        stop = patch.object(pair, "require_stopped")
        self.stopped = stop.start()
        self.addCleanup(stop.stop)
        self.received = []

    def fetch(self, key, path):
        self.received.append(key)
        path.write_bytes(self.new[key])

    def deploy(self, apply=True, fetch=None):
        pair.deploy(self.roots, self.state, manifest(self.old), manifest(self.new),
                    apply, fetch or self.fetch)

    def assert_both(self, files):
        for name, root in self.roots.items():
            self.assertEqual(snapshot(root), {**self.other[name], **files})

    def test_update_both_and_repeat(self):
        self.deploy()
        self.assert_both(self.new)
        self.assertCountEqual(self.received, self.new)
        current = json.loads((self.state / "current.json").read_text())
        self.assertEqual(current, manifest(self.new))
        for name in self.roots:
            self.assertEqual(snapshot(next(self.state.glob(f"*/old/{name}"))), self.old)
        self.received.clear()
        pair.deploy(self.roots, self.state, current, manifest(self.new), True, self.fetch)
        self.assertEqual(self.received, [])
        self.assert_both(self.new)

    def test_check_does_not_write(self):
        with patch.object(pair, "request") as ask:
            self.deploy(False)
            self.assertEqual(ask.call_count, len(self.new))
        self.assert_both(self.old)
        self.stopped.assert_not_called()
        self.assertFalse(self.state.exists())

    def test_one_running_prevents_both(self):
        self.stopped.side_effect = ValueError("aktywny")
        with self.assertRaisesRegex(ValueError, "aktywny"):
            self.deploy()
        self.assert_both(self.old)
        self.assertFalse(self.state.exists())

    def test_drift_blocks_both(self):
        (self.roots["QuestionMark"] / "mods/extra.jar").write_bytes(b"manual")
        with self.assertRaisesRegex(ValueError, "extra.jar"):
            self.deploy()
        self.assertFalse(self.state.exists())
        self.assertEqual(snapshot(self.roots["Roshar"]), {**self.old, **self.other["Roshar"]})

    def test_official_script_collision(self):
        self.new[pair.SCRIPTS + "atm_star.js"] = b"override"
        with self.assertRaisesRegex(ValueError, "Kolizja"):
            self.deploy()
        self.assert_both(self.old)

    def test_corrupt_transfer(self):
        with self.assertRaisesRegex(ValueError, "Niezgodna suma"):
            self.deploy(fetch=lambda key, path: path.write_bytes(b"bad"))
        self.assert_both(self.old)
        self.assertFalse((self.state / "current.json").exists())

    def test_failure_on_second_server_restores_both(self):
        replace = os.replace

        def fail_second(src, dst):
            if dst == self.roots["QuestionMark"] / "mods/b.jar" and "new" in src.parts:
                raise OSError("symulacja awarii na QuestionMark")
            replace(src, dst)

        with patch.object(os, "replace", side_effect=fail_second), self.assertRaisesRegex(OSError, "symulacja"):
            self.deploy()
        self.assert_both(self.old)
        self.assertFalse((self.state / "pending").exists())
        self.assertFalse((self.state / "current.json").exists())


if __name__ == "__main__":
    unittest.main()

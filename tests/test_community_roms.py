"""Verify the third-party PicoWare ROM bundle's exact redistributable bytes."""

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "roms" / "community"


class CommunityRomTests(unittest.TestCase):
    def test_manifest_matches_roms(self):
        entries = json.loads((ROOT / "ROM-MANIFEST.json").read_text())
        directory = ROOT / "picoware" / "olbers"
        self.assertEqual(len(entries), 6)
        self.assertEqual({p.name for p in directory.glob("*.ch8")},
                         {entry["file"] for entry in entries})
        for entry in entries:
            with self.subTest(rom=entry["file"]):
                self.assertEqual(entry["license"], "CC0-1.0")
                data = (directory / entry["file"]).read_bytes()
                self.assertTrue(2 <= len(data) <= 3584 and len(data) % 2 == 0)
                self.assertEqual(len(data), entry["bytes"])
                self.assertEqual(hashlib.sha256(data).hexdigest(), entry["sha256"])
                original = data[:entry["original_bytes"]]
                self.assertEqual(hashlib.sha256(original).hexdigest(),
                                 entry["original_sha256"])
                self.assertIn(entry["padding_bytes"], (0, 1))
                self.assertEqual(data[len(original):], b"\0" * entry["padding_bytes"])

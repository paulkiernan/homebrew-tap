import hashlib
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import update


class UpdateTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.cask = Path(temp.name) / "test.rb"
        self.original = ('  version "2.1.1"\n  sha256 "old"\n' + update.UNSIGNED
                         + '\n    xattr ...\n    Select "The Gibson"\n')
        self.cask.write_text(self.original)

    def run_update(self, tag="2.1.2", notarized=False, corrupt=False):
        release = {"tag_name": tag, "draft": False, "prerelease": False}
        digest = hashlib.sha256(b"archive").hexdigest()
        responses = [json.dumps(release), b"corrupt" if corrupt else b"archive",
                     f"{digest}  Gibson.saver.zip\n".encode()]
        with patch.object(update, "CASK", self.cask), \
                patch.object(update, "download", side_effect=responses), \
                patch.object(update, "verify_bundle", return_value=notarized), \
                patch.dict(os.environ, GITHUB_STEP_SUMMARY=""):
            update.main()

    def test_repeat_and_transition(self):
        self.run_update()
        result = self.cask.read_text()
        self.assertIn('version "2.1.2"', result)
        self.assertIn("xattr", result)
        self.run_update()
        self.assertEqual(result, self.cask.read_text())
        self.run_update("2.1.3", notarized=True)
        signed = self.cask.read_text()
        self.assertNotIn("xattr", signed)
        self.assertNotIn(update.UNSIGNED, signed)
        with self.assertRaises(ValueError):
            self.run_update("2.1.4")
        self.assertEqual(signed, self.cask.read_text())

    def test_refuse_bad_input(self):
        for tag in ("2.1.0", "2.1.1", "2.1.3-rc.1", "2.1.3/other"):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                self.run_update(tag)
        with self.assertRaises(ValueError):
            self.run_update(corrupt=True)
        self.assertEqual(self.original, self.cask.read_text())


if __name__ == "__main__":
    unittest.main()

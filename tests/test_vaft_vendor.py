import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VAFT = ROOT / "third_party" / "TwitchAdSolutions" / "vaft.user.js"
PINNED_UPSTREAM = "https://raw.githubusercontent.com/Helli24/TwitchAdSolutions/f14051c5c9a65e972f7ee978b926f3452cfc9a58/vaft/vaft.user.js"


class VendoredVAFTTests(unittest.TestCase):
    def test_exact_release_and_immutable_update_metadata(self):
        source = VAFT.read_text(encoding="utf-8")
        self.assertIn("// @version      68.24.0", source)
        self.assertIn(f"// @updateURL   {PINNED_UPSTREAM}", source)
        self.assertIn(f"// @downloadURL {PINNED_UPSTREAM}", source)
        self.assertIn("// @match        *://*.twitch.tv/*", source)
        metadata = "\n".join(line for line in source.splitlines() if line.startswith("// @"))
        self.assertNotIn("master/", metadata)

    def test_license_and_provenance_are_present(self):
        self.assertTrue((VAFT.parent / "LICENSE").is_file())
        readme = (VAFT.parent / "README.md").read_text(encoding="utf-8")
        self.assertIn("f14051c5c9a65e972f7ee978b926f3452cfc9a58", readme)
        self.assertIn("68.24.0", readme)


if __name__ == "__main__":
    unittest.main()

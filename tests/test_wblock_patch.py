import tempfile
import unittest
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "patch-wblock.py"
spec = importlib.util.spec_from_file_location("patch_wblock", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class WBlockPatchTests(unittest.TestCase):
    def test_pins_maintained_vaft_and_leaves_adguard_extra_disabled(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "wBlockCoreService" / "BuiltInUserScripts.swift"
            source.parent.mkdir(parents=True)
            source.write_text(module.VAFT_OLD + "\n" + module.ADGUARD_EXTRA, encoding="utf-8")
            module.patch(root)
            result = source.read_text(encoding="utf-8")
            self.assertIn(module.VAFT_NEW, result)
            self.assertIn("iUnrealCoding/TwitchShield/44619f8571a9cddddd3c8c2be079c51587b9737f/third_party/TwitchAdSolutions/vaft.user.js", result)
            self.assertIn(module.ADGUARD_EXTRA, result)
            self.assertNotIn(module.VAFT_OLD, result)
            self.assertIn("isEnabledByDefault: true", result)
            self.assertIn("44619f8571a9cddddd3c8c2be079c51587b9737f", module.VAFT_NEW)

    def test_patch_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "wBlockCoreService" / "BuiltInUserScripts.swift"
            source.parent.mkdir(parents=True)
            source.write_text(module.VAFT_NEW + "\n" + module.ADGUARD_EXTRA, encoding="utf-8")
            before = source.read_text(encoding="utf-8")
            module.patch(root)
            self.assertEqual(source.read_text(encoding="utf-8"), before)

    def test_refuses_unexpected_upstream_layout(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "wBlockCoreService" / "BuiltInUserScripts.swift"
            source.parent.mkdir(parents=True)
            source.write_text("changed upstream source", encoding="utf-8")
            with self.assertRaises(SystemExit):
                module.patch(root)


if __name__ == "__main__":
    unittest.main()

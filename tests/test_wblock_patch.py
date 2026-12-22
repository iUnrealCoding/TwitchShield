import tempfile
import unittest
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "patch-wblock.py"
spec = importlib.util.spec_from_file_location("patch_wblock", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class WBlockPatchTests(unittest.TestCase):
    def test_only_vaft_default_is_enabled(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "wBlockCoreService" / "BuiltInUserScripts.swift"
            source.parent.mkdir(parents=True)
            source.write_text(module.VAFT_OLD + "\n" + module.ADGUARD_EXTRA, encoding="utf-8")
            module.patch(root)
            result = source.read_text(encoding="utf-8")
            self.assertIn(module.VAFT_NEW, result)
            self.assertIn(module.ADGUARD_EXTRA, result)
            self.assertNotIn(module.VAFT_OLD, result)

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

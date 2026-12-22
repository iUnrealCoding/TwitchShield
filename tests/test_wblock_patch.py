import tempfile
import unittest
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "patch-wblock.py"
spec = importlib.util.spec_from_file_location("patch_wblock", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class WBlockPatchTests(unittest.TestCase):
    def make_checkout(self, root: Path):
        builtins = root / module.BUILT_INS_FILE
        manager = root / module.MANAGER_FILE
        settings = root / module.SETTINGS_FILE
        builtins.parent.mkdir(parents=True, exist_ok=True)
        manager.parent.mkdir(parents=True, exist_ok=True)
        settings.parent.mkdir(parents=True, exist_ok=True)
        builtins.write_text(module.VAFT_OLD + "\n" + module.ADGUARD_EXTRA, encoding="utf-8")
        manager.write_text(
            module.MANAGER_INSERT_ANCHOR + "\n" + module.MANAGER_CALLS_OLD,
            encoding="utf-8"
        )
        settings.write_text(module.SETTINGS_OLD, encoding="utf-8")
        return builtins, manager, settings

    def test_pins_vaft_and_adds_safe_legacy_migration(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            builtins, manager, settings = self.make_checkout(root)
            module.patch(root)
            catalog = builtins.read_text(encoding="utf-8")
            manager_source = manager.read_text(encoding="utf-8")
            settings_source = settings.read_text(encoding="utf-8")
            self.assertIn(module.VAFT_NEW, catalog)
            self.assertIn(module.ADGUARD_EXTRA, catalog)
            self.assertNotIn(module.VAFT_OLD, catalog)
            self.assertIn(module.MIGRATION_METHOD, manager_source)
            self.assertIn(module.MANAGER_CALLS_NEW, manager_source)
            self.assertIn("migrated.isEnabled = true", manager_source)
            self.assertIn(module.LEGACY_VAFT_URL, manager_source)
            self.assertIn(module.VAFT_SOURCE_URL, manager_source)
            self.assertEqual(settings_source, module.SETTINGS_NEW)

    def test_patch_is_idempotent(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            builtins, manager, settings = self.make_checkout(root)
            module.patch(root)
            before_catalog = builtins.read_text(encoding="utf-8")
            before_manager = manager.read_text(encoding="utf-8")
            before_settings = settings.read_text(encoding="utf-8")
            module.patch(root)
            self.assertEqual(builtins.read_text(encoding="utf-8"), before_catalog)
            self.assertEqual(manager.read_text(encoding="utf-8"), before_manager)
            self.assertEqual(settings.read_text(encoding="utf-8"), before_settings)

    def test_refuses_unexpected_upstream_layout(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            builtins, manager, settings = self.make_checkout(root)
            manager.write_text("changed upstream manager", encoding="utf-8")
            with self.assertRaises(SystemExit):
                module.patch(root)


if __name__ == "__main__":
    unittest.main()

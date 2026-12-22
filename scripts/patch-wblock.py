#!/usr/bin/env python3
"""Pin TwitchShield to maintained VAFT and migrate legacy wBlock VAFT records."""
from pathlib import Path
import sys

BUILT_INS_FILE = Path("wBlockCoreService/BuiltInUserScripts.swift")
MANAGER_FILE = Path("wBlockCoreService/UserScriptManager.swift")
SETTINGS_FILE = Path("wBlock/SettingsView.swift")
LEGACY_VAFT_URL = "https://raw.githubusercontent.com/ryanbr/TwitchAdSolutions/master/vaft/vaft.user.js"
VAFT_SOURCE_URL = "https://raw.githubusercontent.com/iUnrealCoding/TwitchShield/44619f8571a9cddddd3c8c2be079c51587b9737f/third_party/TwitchAdSolutions/vaft.user.js"
VAFT_OLD = '''name: "TwitchAdSolutions (vaft)",
            url: "https://raw.githubusercontent.com/ryanbr/TwitchAdSolutions/master/vaft/vaft.user.js",
            isEnabledByDefault: false,
            description: "Blocks Twitch ads with the vaft script from TwitchAdSolutions.",
            author: "ryanbr (Fanboy)",
            homepage: "https://github.com/ryanbr/TwitchAdSolutions",'''
VAFT_NEW = f'''name: "TwitchAdSolutions (vaft)",
            url: "{VAFT_SOURCE_URL}",
            isEnabledByDefault: true,
            description: "Blocks Twitch ads using maintained VAFT v68.24.0 (Helli24 fork).",
            author: "Helli24 and TwitchAdSolutions contributors",
            homepage: "https://github.com/Helli24/TwitchAdSolutions",'''
SETTINGS_OLD = '''    static let reportIssueURL = URL(string: "https://github.com/0xCUB3/wBlock/issues/new?template=bug-report.yml")!
    static let featureRequestURL = URL(string: "https://github.com/0xCUB3/wBlock/issues/new?template=feature-request.yml")!
    static let sourceCodeURL = URL(string: "https://github.com/0xCUB3/wBlock")!
    private static let privacyPolicyURL = URL(string: "https://github.com/0xCUB3/wBlock/blob/main/PRIVACY_POLICY.md")!
    static let faqURL = URL(string: "https://github.com/0xCUB3/wBlock#faq")!
    static let contactURL = URL(string: "https://discord.gg/5kmuEbwsut")!'''
SETTINGS_NEW = '''    static let reportIssueURL = URL(string: "https://github.com/iUnrealCoding/TwitchShield/issues/new")!
    static let featureRequestURL = URL(string: "https://github.com/iUnrealCoding/TwitchShield/issues/new")!
    static let sourceCodeURL = URL(string: "https://github.com/iUnrealCoding/TwitchShield")!
    private static let privacyPolicyURL = URL(string: "https://github.com/iUnrealCoding/TwitchShield/blob/main/PRIVACY.md")!
    static let faqURL = URL(string: "https://github.com/iUnrealCoding/TwitchShield/blob/main/FAQ.md")!
    static let contactURL = URL(string: "https://github.com/iUnrealCoding/TwitchShield/issues")!'''

ADGUARD_EXTRA = '''name: "AdGuard Extra",
            url: adGuardExtraURL,
            isEnabledByDefault: false,'''

MANAGER_INSERT_ANCHOR = "    private func removeRetiredYouTubeAdBlockIfNeeded() async {"
MANAGER_CALLS_OLD = '''        await removeRetiredYouTubeAdBlockIfNeeded()
        await checkAndAddMissingDefaultScripts()'''
MANAGER_CALLS_NEW = '''        await removeRetiredYouTubeAdBlockIfNeeded()
        await migrateLegacyTwitchAdSolutionsIfNeeded()
        await checkAndAddMissingDefaultScripts()'''

MIGRATION_METHOD = f'''    /// Replaces the old built-in VAFT entry in place so its Safari site permissions
    /// and stable script ID survive the source change. The old script must not race
    /// the maintained VAFT player hooks after upgrade.
    private func migrateLegacyTwitchAdSolutionsIfNeeded() async {{
        let legacyURL = "{LEGACY_VAFT_URL}"
        let currentURL = "{VAFT_SOURCE_URL}"
        guard let currentScriptURL = URL(string: currentURL) else {{ return }}
        let legacyScripts = userScripts.filter {{ $0.url?.absoluteString == legacyURL }}
        guard !legacyScripts.isEmpty else {{ return }}

        if let currentIndex = userScripts.firstIndex(where: {{ $0.url?.absoluteString == currentURL }}) {{
            var current = userScripts[currentIndex]
            current.isEnabled = true
            userScripts[currentIndex] = current
            let retiredIDs = Set(legacyScripts.map(\\.id))
            for script in legacyScripts {{ removeUserScriptFile(script) }}
            userScripts.removeAll {{ retiredIDs.contains($0.id) }}
            await persistUserScriptsNow(authoritative: true)
            await UserScriptStorageManager.shared.removeValues(forScriptIDs: retiredIDs)
            logger.info("Removed duplicate legacy TwitchAdSolutions VAFT record(s)")
            return
        }}

        guard let legacyIndex = userScripts.firstIndex(where: {{ $0.url?.absoluteString == legacyURL }}) else {{ return }}
        var migrated = userScripts[legacyIndex]
        removeUserScriptFile(migrated)
        migrated.url = currentScriptURL
        migrated.name = "TwitchAdSolutions (vaft)"
        migrated.isEnabled = true
        migrated.description = "Blocks Twitch ads using maintained VAFT v68.24.0 (Helli24 fork)."
        migrated.author = "Helli24 and TwitchAdSolutions contributors"
        migrated.homepage = "https://github.com/Helli24/TwitchAdSolutions"
        migrated.metadataAuthorOverride = nil
        migrated.metadataHomepageOverride = nil
        migrated.version = ""
        migrated.matches = []
        migrated.excludeMatches = []
        migrated.includes = []
        migrated.excludes = []
        migrated.runAt = "document-end"
        migrated.injectInto = "auto"
        migrated.grant = []
        migrated.require = []
        migrated.resource = []
        migrated.resourceContents = [:]
        migrated.noframes = false
        migrated.isUserStyle = false
        migrated.updateURL = nil
        migrated.downloadURL = nil
        migrated.content = ""
        migrated.compiledStyleBody = nil
        migrated.lastUpdated = nil
        userScripts[legacyIndex] = migrated

        let duplicateScripts = userScripts.filter {{ $0.url?.absoluteString == legacyURL }}
        let duplicateIDs = Set(duplicateScripts.map(\\.id))
        for script in duplicateScripts {{ removeUserScriptFile(script) }}
        userScripts.removeAll {{ duplicateIDs.contains($0.id) }}
        await persistUserScriptsNow(authoritative: true)
        if !duplicateIDs.isEmpty {{
            await UserScriptStorageManager.shared.removeValues(forScriptIDs: duplicateIDs)
        }}
        logger.info("Migrated legacy TwitchAdSolutions VAFT to the pinned TwitchShield source")
    }}

'''

def patch(root: Path) -> None:
    builtins = root / BUILT_INS_FILE
    manager = root / MANAGER_FILE
    settings = root / SETTINGS_FILE
    if not builtins.is_file() or not manager.is_file() or not settings.is_file():
        raise SystemExit("Not a wBlock checkout: required userscript or settings source files are missing")

    catalog = builtins.read_text(encoding="utf-8")
    manager_source = manager.read_text(encoding="utf-8")
    settings_source = settings.read_text(encoding="utf-8")

    catalog_done = catalog.count(VAFT_NEW) == 1 and catalog.count(ADGUARD_EXTRA) == 1
    migration_done = (
        manager_source.count(MIGRATION_METHOD) == 1
        and manager_source.count(MANAGER_CALLS_NEW) == 1
    )
    settings_done = settings_source.count(SETTINGS_NEW) == 1
    if catalog_done and migration_done and settings_done:
        print("Pinned VAFT, legacy-script migration, and TwitchShield support links are already applied.")
        return

    if catalog.count(VAFT_OLD) != 1 or catalog.count(ADGUARD_EXTRA) != 1:
        raise SystemExit("Expected exactly one upstream VAFT entry and disabled AdGuard Extra; refusing an unsafe patch")
    if catalog.count(VAFT_NEW) != 0:
        raise SystemExit("Unexpected partial VAFT catalog patch; refusing to build")
    if settings_source.count(SETTINGS_OLD) != 1 or settings_source.count(SETTINGS_NEW) != 0:
        raise SystemExit("Expected exact upstream settings links; refusing an unsafe patch")
    if manager_source.count(MANAGER_INSERT_ANCHOR) != 1 or manager_source.count(MANAGER_CALLS_OLD) != 1:
        raise SystemExit("Expected exact upstream userscript-manager migration anchors; refusing an unsafe patch")
    if MIGRATION_METHOD in manager_source or MANAGER_CALLS_NEW in manager_source:
        raise SystemExit("Unexpected partial legacy VAFT migration; refusing to build")

    patched_catalog = catalog.replace(VAFT_OLD, VAFT_NEW, 1)
    patched_settings = settings_source.replace(SETTINGS_OLD, SETTINGS_NEW, 1)
    patched_manager = manager_source.replace(
        MANAGER_INSERT_ANCHOR, MIGRATION_METHOD + MANAGER_INSERT_ANCHOR, 1
    ).replace(MANAGER_CALLS_OLD, MANAGER_CALLS_NEW, 1)

    if patched_catalog.count(VAFT_NEW) != 1 or patched_catalog.count(ADGUARD_EXTRA) != 1:
        raise SystemExit("Post-patch VAFT catalog validation failed")
    if patched_manager.count(MIGRATION_METHOD) != 1 or patched_manager.count(MANAGER_CALLS_NEW) != 1:
        raise SystemExit("Post-patch legacy VAFT migration validation failed")
    if patched_settings.count(SETTINGS_NEW) != 1:
        raise SystemExit("Post-patch TwitchShield support-link validation failed")

    builtins.write_text(patched_catalog, encoding="utf-8")
    manager.write_text(patched_manager, encoding="utf-8")
    settings.write_text(patched_settings, encoding="utf-8")
    print("Pinned VAFT, migrated legacy records, and redirected support links to TwitchShield.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch-wblock.py <path-to-wBlock-checkout>")
    patch(Path(sys.argv[1]).resolve())

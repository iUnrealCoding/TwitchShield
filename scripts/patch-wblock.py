#!/usr/bin/env python3
"""Pin TwitchShield to the maintained Helli24 VAFT userscript in wBlock."""
from pathlib import Path
import sys

UPSTREAM_FILE = Path("wBlockCoreService/BuiltInUserScripts.swift")
VAFT_OLD = '''name: "TwitchAdSolutions (vaft)",
            url: "https://raw.githubusercontent.com/ryanbr/TwitchAdSolutions/master/vaft/vaft.user.js",
            isEnabledByDefault: false,
            description: "Blocks Twitch ads with the vaft script from TwitchAdSolutions.",
            author: "ryanbr (Fanboy)",
            homepage: "https://github.com/ryanbr/TwitchAdSolutions",'''
VAFT_NEW = '''name: "TwitchAdSolutions (vaft)",
            url: "https://raw.githubusercontent.com/iUnrealCoding/TwitchShield/44619f8571a9cddddd3c8c2be079c51587b9737f/third_party/TwitchAdSolutions/vaft.user.js",
            isEnabledByDefault: true,
            description: "Blocks Twitch ads using maintained VAFT v68.24.0 (Helli24 fork).",
            author: "Helli24 and TwitchAdSolutions contributors",
            homepage: "https://github.com/Helli24/TwitchAdSolutions",'''
ADGUARD_EXTRA = '''name: "AdGuard Extra",
            url: adGuardExtraURL,
            isEnabledByDefault: false,'''


def patch(root: Path) -> None:
    source = root / UPSTREAM_FILE
    if not source.is_file():
        raise SystemExit(f"Not a wBlock checkout: missing {source}")
    contents = source.read_text(encoding="utf-8")
    if contents.count(VAFT_NEW) == 1:
        if contents.count(ADGUARD_EXTRA) != 1:
            raise SystemExit("Unexpected AdGuard Extra catalog entry; refusing to build")
        print("Pinned VAFT v68.24.0 is enabled; AdGuard Extra remains disabled.")
        return
    if contents.count(VAFT_OLD) != 1:
        raise SystemExit("Expected exactly one upstream VAFT entry; refusing an unsafe patch")
    if contents.count(ADGUARD_EXTRA) != 1:
        raise SystemExit("Expected AdGuard Extra to remain disabled; refusing an unsafe patch")
    contents = contents.replace(VAFT_OLD, VAFT_NEW, 1)
    if contents.count(VAFT_NEW) != 1 or contents.count(ADGUARD_EXTRA) != 1:
        raise SystemExit("Post-patch validation failed")
    source.write_text(contents, encoding="utf-8")
    print("Pinned maintained TwitchAdSolutions VAFT v68.24.0 and enabled it by default.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch-wblock.py <path-to-wBlock-checkout>")
    patch(Path(sys.argv[1]).resolve())

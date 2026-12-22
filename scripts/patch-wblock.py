#!/usr/bin/env python3
"""Apply TwitchShield's narrowly scoped defaults patch to a wBlock checkout."""
from pathlib import Path
import sys

UPSTREAM_FILE = Path("wBlockCoreService/BuiltInUserScripts.swift")
VAFT_OLD = '''name: "TwitchAdSolutions (vaft)",
            url: "https://raw.githubusercontent.com/ryanbr/TwitchAdSolutions/master/vaft/vaft.user.js",
            isEnabledByDefault: false,'''
VAFT_NEW = VAFT_OLD.replace("isEnabledByDefault: false,", "isEnabledByDefault: true,")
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
        print("VAFT default is already enabled; AdGuard Extra remains disabled.")
        return
    if contents.count(VAFT_OLD) != 1:
        raise SystemExit("Expected exactly one upstream VAFT entry; refusing an unsafe patch")
    if contents.count(ADGUARD_EXTRA) != 1:
        raise SystemExit("Expected AdGuard Extra to remain disabled; refusing an unsafe patch")
    contents = contents.replace(VAFT_OLD, VAFT_NEW, 1)
    if contents.count(VAFT_NEW) != 1 or contents.count(ADGUARD_EXTRA) != 1:
        raise SystemExit("Post-patch validation failed")
    source.write_text(contents, encoding="utf-8")
    print("Enabled TwitchAdSolutions (vaft) by default for new installs.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: patch-wblock.py <path-to-wBlock-checkout>")
    patch(Path(sys.argv[1]).resolve())

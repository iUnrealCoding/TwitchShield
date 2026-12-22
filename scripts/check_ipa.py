#!/usr/bin/env python3
import json
import plistlib
import sys
import zipfile

path = sys.argv[1]
with zipfile.ZipFile(path) as ipa:
    names = set(ipa.namelist())
    apps = [
        n for n in names
        if n.startswith("Payload/") and n.endswith(".app/Info.plist") and ".appex/" not in n
    ]
    if len(apps) != 1:
        raise SystemExit(f"Expected one top-level app Info.plist, found {len(apps)}")
    app_info_path = apps[0]
    app_root = app_info_path[: -len("Info.plist")]
    app_plist = plistlib.loads(ipa.read(app_info_path))
    app_executable = app_plist.get("CFBundleExecutable")
    if not app_executable or app_root + app_executable not in names:
        raise SystemExit("Main app executable is missing from IPA")
    if not app_plist.get("CFBundleIdentifier"):
        raise SystemExit("App Info.plist has no bundle identifier")

    extensions = [n for n in names if n.startswith(app_root) and ".appex/Info.plist" in n]
    if len(extensions) < 1:
        raise SystemExit(f"Expected embedded extensions, found {len(extensions)}")

    points = set()
    for extension_info_path in extensions:
        extension_root = extension_info_path[: -len("Info.plist")]
        extension_plist = plistlib.loads(ipa.read(extension_info_path))
        extension_executable = extension_plist.get("CFBundleExecutable")
        if not extension_executable or extension_root + extension_executable not in names:
            raise SystemExit("Extension executable is missing from IPA")
        point = extension_plist.get("NSExtension", {}).get("NSExtensionPointIdentifier")
        points.add(point)
        if not extension_plist.get("CFBundleIdentifier"):
            raise SystemExit("Extension Info.plist has no bundle identifier")

    if "com.apple.Safari.web-extension" not in points:
        raise SystemExit("Missing Safari Web Extension point")
    if "com.apple.Safari.content-blocker" not in points:
        raise SystemExit("Missing Safari Content Blocker point")

    # Web extension resources live inside the web-extension appex
    web_roots = []
    for extension_info_path in extensions:
        extension_root = extension_info_path[: -len("Info.plist")]
        extension_plist = plistlib.loads(ipa.read(extension_info_path))
        if extension_plist.get("NSExtension", {}).get("NSExtensionPointIdentifier") == "com.apple.Safari.web-extension":
            web_roots.append(extension_root)

    if not web_roots:
        raise SystemExit("Could not locate web extension root")

    web_root = web_roots[0]
    required = [
        "manifest.json",
        "content-twitch.js",
        "content-general.js",
        "background.js",
        "popup.html",
        "popup.js",
        "ui.css",
    ]
    missing = [r for r in required if web_root + r not in names]
    if missing:
        raise SystemExit("Safari extension resources missing: " + ", ".join(missing))

    manifest = json.loads(ipa.read(web_root + "manifest.json"))
    if manifest.get("manifest_version") != 3:
        raise SystemExit("Embedded Safari extension manifest is not version 3")

print("IPA checks passed: app, web extension, content blocker, and required resources present.")

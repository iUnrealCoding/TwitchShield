# wBlock engine integration

## What this build actually is

The production candidate is built from the upstream [wBlock](https://github.com/0xCUB3/wBlock) Safari blocker, not from the original tiny hand-written TwitchShield ruleset. It includes the upstream Rust `wblock-engine`, uBlock Origin filter syntax, AdGuard/ABP compatibility, Safari content blockers, DNR, scriptlets, cosmetic filtering, and the userscript runtime.

The VAFT userscript is vendored at `third_party/TwitchAdSolutions/vaft.user.js`, based on Helli24 commit `f14051c5c9a65e972f7ee978b926f3452cfc9a58`. Its `@updateURL` and `@downloadURL` metadata both point to that immutable upstream commit, preventing the userscript manager from silently following Helli24's mutable `master` branch. The vendored file is included with its MIT license and checksummed in CI. The build is pinned to wBlock source commit `14d740b362013fa68ad263e0e295ab9a7e9d3862`. CI applies three guarded changes. It updates `wBlockCoreService/BuiltInUserScripts.swift` to replace the old VAFT source with **Helli24 TwitchAdSolutions VAFT v68.24.0**, pinned to commit `f14051c5c9a65e972f7ee978b926f3452cfc9a58`, and enables it by default. It also redirects the app's issue, feature, source, FAQ, and privacy links from upstream wBlock to the TwitchShield repository. It updates `wBlockCoreService/UserScriptManager.swift` with a one-time migration for existing installs: the legacy ryanbr VAFT record is changed in place to the pinned TwitchShield source, preserving its script ID and Safari site permissions while refreshing its downloaded content. This prevents two Twitch interception scripts from racing after an upgrade. Finally, it redirects the app's issue, feature, source, FAQ, and privacy links from upstream wBlock to the TwitchShield repository. AdGuard Extra remains disabled. **Do not enable multiple Twitch-specific interception engines together.**

The app display name is TwitchShield. This is not yet a complete visual re-skin: most in-app screens and extension labels retain upstream wBlock branding. The upstream wBlock bundle identifiers and extension identifiers are intentionally preserved so app groups, Safari extension registration, and shared storage continue to match upstream expectations. Consequently, this build replaces an installed wBlock app and cannot be installed alongside it under a separate identity.

See [Twitch ad-blocking ecosystem research](TWITCH_ADBLOCK_RESEARCH.md) for the project comparison, integration rationale, and known limits.

## Build

Run **Actions → TwitchShield wBlock unsigned IPA → Run workflow**. The workflow:

1. Checks out this repository and the pinned upstream source.
2. Builds the Rust engine as an iOS XCFramework.
3. Runs Python migration/vendor tests and JavaScript extension-resource tests.
4. Applies the patch and resolves Swift packages.
5. Archives the iOS app and embedded Safari extensions without signing.
6. Validates the IPA ZIP and embedded extensions.
7. Uploads a build artifact for pull requests; publishes an unsigned prerelease with corresponding source and checksums only after a successful build on `main`.

The release asset is `TwitchShield-wBlock-unsigned.ipa`. It must be signed with AltStore, SideStore, or another compatible signer before installation. CI verifies the vendored VAFT version and immutable upstream metadata, downloads the exact commit-pinned TwitchShield raw-file URL and byte-compares it with the vendored file, and includes the script, README, and MIT license in the corresponding-source archive. GitHub Actions are pinned to immutable commit SHAs. Pull-request builds upload artifacts only; prereleases are published only from `main`.

## First-run setup

1. Install the signed IPA and launch TwitchShield once.
2. Open iOS **Settings → Apps → Safari → Extensions**.
3. Enable **wBlock Scripts** and the content-blocker extensions you want active. For Twitch, enable **wBlock Ads** and grant the Scripts extension access to Twitch. Enable the other content blockers only if you want their additional protections.
4. Open Twitch in Safari and reload the page.
5. Confirm exactly one **TwitchAdSolutions (vaft)** entry is enabled in the Userscripts area. The build enables it for new installs and migrates the old built-in VAFT entry on upgrade, preserving its Safari website permission.

## What this does not promise

- Twitch sometimes changes ad delivery and VAFT can temporarily break until its maintainers update it.
- When Twitch serves ads across every available backup stream, VAFT may have no clean stream to switch to. It can hide/remove ad segments, but playback may pause until a clean source returns.
- Safari's static content blocker cannot remove every server-side or stream-integrated ad by itself.
- GitHub CI can compile and structurally validate the IPA, but cannot prove real ad removal on a physical iPhone. Complete [the device validation checklist](DEVICE_VALIDATION.md) before describing any release as production-validated.
- This workflow distributes a GPL-3.0 derivative. Keep upstream license notices intact and use the corresponding source bundle published with each release.

## Upstream

- [wBlock source](https://github.com/0xCUB3/wBlock)
- [Pinned wBlock revision](https://github.com/0xCUB3/wBlock/tree/14d740b362013fa68ad263e0e295ab9a7e9d3862)
- [Helli24 TwitchAdSolutions VAFT v68.24.0](https://github.com/Helli24/TwitchAdSolutions/tree/f14051c5c9a65e972f7ee978b926f3452cfc9a58)
- [GPL-3.0 license](https://github.com/0xCUB3/wBlock/blob/14d740b362013fa68ad263e0e295ab9a7e9d3862/LICENSE)

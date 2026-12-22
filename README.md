# TwitchShield

A Twitch-focused iPhone Safari blocker built around a real Safari filtering stack rather than a pile of hand-written domain rules.

## Production build: wBlock engine

The **TwitchShield wBlock unsigned IPA** workflow builds the open-source [wBlock](https://github.com/0xCUB3/wBlock) Safari blocker from a pinned source revision and applies three guarded TwitchShield integration changes:

- Uses the upstream Rust `wblock-engine`, based on uBlock Origin filter syntax and compatible with AdGuard and ABP lists.
- Uses Safari's native content blockers and Declarative Net Request rules, plus wBlock's cosmetic filters, scriptlets, and userscript runtime.
- Enables TwitchAdSolutions VAFT by default and migrates existing wBlock VAFT records without leaving two competing player scripts.
- Leaves AdGuard Extra disabled. Do not run both Twitch interception scripts at once.
- Renames the main app display label to TwitchShield while retaining upstream bundle identifiers and extension identifiers.

See [the integration notes](docs/WBLOCK_INTEGRATION.md) for the exact upstream commit, patch, GPL source provenance, and build process. Follow the [sideloading guide](docs/SIDELLOADING.md) to install the unsigned IPA and the [physical-device validation checklist](docs/DEVICE_VALIDATION.md) to test it. Read the [FAQ](FAQ.md), [privacy policy](PRIVACY.md), and [SECURITY.md](SECURITY.md) for setup, privacy, and supply-chain details.

### Build and publish

1. Open the repository's **Actions** tab.
2. Select **TwitchShield wBlock unsigned IPA**.
3. Choose **Run workflow**.
4. When it succeeds, download the IPA from the workflow artifact or its GitHub prerelease.
5. Sign it with AltStore, SideStore, or another compatible signer before installing.

The IPA is unsigned by design. CI can compile and structurally validate it, but cannot prove real Twitch ad removal on a physical iPhone.

## Original prototype

This is a focused TwitchShield build of the upstream wBlock app, not a complete visual re-skin: the main app display label is TwitchShield, while most in-app screens and extension labels retain upstream wBlock branding. The upstream bundle identifiers are intentionally preserved, so this build replaces an installed wBlock app rather than coexisting beside it. The original hand-written Safari Web Extension and SwiftUI shell remain in the repository as a lightweight prototype. Its workflow is now explicitly marked as a prototype release and is **not** the production ad-blocking build. It does not contain the full uBlock-compatible Rust engine or Twitch stream-interception userscript stack.

## Twitch setup

After installing the wBlock-based build:

1. Launch TwitchShield once.
2. In iOS **Settings → Apps → Safari → Extensions**, enable **wBlock Scripts** and the content-blocker extensions you want active. For Twitch, enable **wBlock Ads** and grant the Scripts extension access to Twitch.
3. Grant Twitch website access. Grant all-websites access only if you also want general Safari filtering.
4. Open Twitch in Safari and reload it.
5. Check that exactly one **TwitchAdSolutions (vaft)** entry is enabled in Userscripts. Existing built-in VAFT records are migrated to the maintained source during startup.

Twitch changes its ad delivery frequently. VAFT can temporarily stop working after a Twitch-side change until its maintainers update it. Safari's native rules alone cannot remove every server-side or stream-integrated ad. Playback compatibility is important too, so no honest build can promise zero ads under every Twitch experiment.

## Licensing

Original TwitchShield prototype files retain their existing MIT notices. The wBlock-based production IPA is a GPL-3.0 derivative of the pinned upstream wBlock source. The upstream source, license, this repository's patch, and the build workflow are documented in [docs/WBLOCK_INTEGRATION.md](docs/WBLOCK_INTEGRATION.md). Preserve upstream notices when redistributing it.

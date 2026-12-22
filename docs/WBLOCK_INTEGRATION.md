# wBlock engine integration

## What this build actually is

The production candidate is built from the upstream [wBlock](https://github.com/0xCUB3/wBlock) Safari blocker, not from the original tiny hand-written TwitchShield ruleset. It includes the upstream Rust `wblock-engine`, uBlock Origin filter syntax, AdGuard/ABP compatibility, Safari content blockers, DNR, scriptlets, cosmetic filtering, and the userscript runtime.

The build is pinned to pinned wBlock source commit `14d740b362013fa68ad263e0e295ab9a7e9d3862`. CI applies one narrow patch to `wBlockCoreService/BuiltInUserScripts.swift`: TwitchAdSolutions VAFT is enabled by default for new installs. AdGuard Extra remains disabled. **Do not enable VAFT and AdGuard Extra together**; they are competing Twitch interception strategies.

The archive's main app display name is changed to TwitchShield. This is not yet a complete visual re-skin: most in-app screens and extension labels retain upstream wBlock branding. The upstream wBlock bundle identifiers and extension identifiers are intentionally preserved so app groups, Safari extension registration, and shared storage continue to match upstream expectations. Consequently, this build replaces an installed wBlock app and cannot be installed alongside it under a separate identity.

## Build

Run **Actions → TwitchShield wBlock unsigned IPA → Run workflow**. The workflow:

1. Checks out this repository and the pinned upstream source.
2. Builds the Rust engine as an iOS XCFramework.
3. Runs tests for the narrowly scoped VAFT-default patch.
4. Applies the patch and resolves Swift packages.
5. Archives the iOS app and embedded Safari extensions without signing.
6. Validates the IPA ZIP and embedded extensions.
7. Publishes an unsigned prerelease.

The release asset is `TwitchShield-wBlock-unsigned.ipa`. It must be signed with AltStore, SideStore, or another compatible signer before installation.

## First-run setup

1. Install the signed IPA and launch TwitchShield once.
2. Open iOS **Settings → Apps → Safari → Extensions**.
3. Enable the main wBlock extension, the wBlock Scripts extension, and the content-blocker extensions. Grant access to Twitch, or all websites if you want general ad blocking.
4. Open Twitch in Safari and reload the page.
5. Confirm **TwitchAdSolutions (vaft)** is enabled in the Userscripts area. The build enables it for new installs; an existing wBlock data store can retain its previous script state.

## What this does not promise

- Twitch sometimes changes ad delivery and VAFT can temporarily break until its maintainers update it.
- Safari's static content blocker cannot remove every server-side or stream-integrated ad by itself.
- GitHub CI can compile and structurally validate the IPA, but cannot prove real ad removal on a physical iPhone.
- This workflow distributes a GPL-3.0 derivative. The pinned upstream source, upstream license, this repository's patch, and build workflow together are the corresponding source/build materials. Keep the upstream notices intact.

## Upstream

- [wBlock source](https://github.com/0xCUB3/wBlock)
- [Pinned source revision](https://github.com/0xCUB3/wBlock/tree/14d740b362013fa68ad263e0e295ab9a7e9d3862)
- [GPL-3.0 license](https://github.com/0xCUB3/wBlock/blob/14d740b362013fa68ad263e0e295ab9a7e9d3862/LICENSE)
- [TwitchAdSolutions](https://github.com/ryanbr/TwitchAdSolutions)

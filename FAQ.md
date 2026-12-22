# TwitchShield FAQ

## What is TwitchShield?

TwitchShield is an iPhone Safari blocker built from the open-source wBlock Rust filtering engine. It uses uBlock Origin-compatible filter syntax, Safari content blockers, Declarative Net Request, cosmetic filtering, scriptlets, and a userscript runtime.

## How do I install it?

The GitHub release contains an unsigned IPA. Import it into AltStore, SideStore, or another compatible signing tool, install it, and launch the app once. See [the sideloading guide](docs/SIDELLOADING.md).

## Which Safari extensions should I enable?

Enable **wBlock Scripts** and the content-blocker extensions you want active. For Twitch, enable **wBlock Ads** and grant the Scripts extension access to Twitch. The Privacy, Security, Annoyances, Custom, and Foreign/Experimental blockers are optional.

## Is TwitchAdSolutions enabled?

Yes. Helli24 VAFT v68.24.0 is enabled by default. Existing installations with the older built-in ryanbr VAFT entry are migrated to the pinned source while retaining the script's Safari site permission. Only one Twitch player-interception script should be active. Keep AdGuard Extra disabled while VAFT is enabled.

## Does it remove every Twitch ad?

No client-side Safari blocker can promise that. VAFT can switch to backup streams and recover playback, but Twitch may synchronize ads across every available backup or stitch ads into the media stream. In those cases ads may still appear or playback may pause. We prioritize avoiding broken playback over claiming impossible guarantees.

## Why does the app still show some wBlock branding?

TwitchShield preserves upstream bundle identifiers, app groups, and extension identifiers so the mature wBlock engine and Safari extension suite keep working. The home-screen app name is TwitchShield; some in-app screens and extension labels retain upstream branding.

## Why does installing TwitchShield replace wBlock?

The current build intentionally preserves wBlock's bundle identifiers and shared container identifiers. It cannot coexist with an installed wBlock app under a separate app identity.

## How do updates work?

GitHub Actions builds a new unsigned IPA from pinned upstream commits. The VAFT script is also pinned to an immutable upstream commit, so fixes from Helli24 require a reviewed TwitchShield build update rather than silently changing the code inside an installed release.

## Why must I sign the IPA?

iOS does not install unsigned apps. AltStore and SideStore sign the IPA for your device. Free Apple ID signing commonly needs refreshing after seven days.

## Where do I report a problem?

Open an [issue in the TwitchShield repository](https://github.com/iUnrealCoding/TwitchShield/issues). For Twitch playback problems, include your iOS version, Safari version, release tag, whether you were signed in to Twitch, and sanitized VAFT debug output. Do not include account identifiers, cookies, tokens, or private URLs.

# Sideloading TwitchShield (unsigned IPA)

The production IPA is intentionally **unsigned**. It must be signed for your device before iOS will install it.

## Install with AltStore or SideStore

1. Install AltStore or SideStore using its official installation guide.
2. Download **TwitchShield-wBlock-unsigned.ipa** from the [latest wBlock-based prerelease](https://github.com/iUnrealCoding/TwitchShield/releases).
3. Import the IPA into AltStore or SideStore and install it.
4. Trust the signing profile if iOS asks: Settings → General → VPN & Device Management.
5. Launch TwitchShield once so its shared data store and Safari extensions are registered.
6. Open Settings → Apps → Safari → Extensions.
7. Enable **wBlock Scripts** and the content-blocker extensions you want active. For Twitch, enable the Ads content blocker and grant the Scripts extension access to Twitch. Enabling the Privacy, Security, Annoyances, Custom, and Foreign/Experimental blockers is optional and depends on which protections you want.
8. Open the wBlock Scripts extension's Userscripts area and verify **TwitchAdSolutions (vaft)** is enabled. AdGuard Extra must remain disabled while VAFT is active.
9. Force-quit Safari, reopen it, visit Twitch, and reload the page.

The main app's home-screen display name is **TwitchShield**. Some extension labels and in-app screens retain upstream wBlock names because this build preserves upstream extension identifiers and app-group compatibility.

## Refreshing the signature

Free Apple ID signing through AltStore/SideStore commonly expires after 7 days. Refresh the app with the same signing tool before expiry. A paid Apple Developer membership provides longer provisioning periods but is not required for the unsigned build itself.

## What CI validates

- Rust engine compilation and Xcode archive
- App executable and embedded extension executables
- One Safari Web Extension and the expected Safari Content Blocker extensions
- Unsigned IPA ZIP integrity
- Pinned VAFT source version, immutable metadata, and exact remote-source match
- Corresponding source archive and SHA-256 checksums

CI does **not** validate Safari runtime behavior or Twitch playback on a physical iPhone. Use [DEVICE_VALIDATION.md](DEVICE_VALIDATION.md) for the test plan.

# Sideloading TwitchShield (unsigned IPA)

The CI artifact is intentionally **unsigned**.

## AltStore / SideStore

1. Install AltStore or SideStore on your iPhone using their official instructions.
2. Download `TwitchShield-unsigned.ipa` from the GitHub Release.
3. Open the IPA in AltStore/SideStore and install (requires a free or paid Apple ID for signing).
4. Trust the developer profile if prompted (Settings → General → VPN & Device Management).
5. Open **Settings → Apps → Safari → Extensions**:
   - Enable **TwitchShield**
   - Enable **TwitchShield Blocker**
6. Set website access appropriately.
7. Open the TwitchShield app for setup notes, then visit twitch.tv in Safari.

## Refreshing the signature

Free Apple ID signing expires after 7 days. Re-sign with AltStore/SideStore as needed, or use a paid developer account for longer-lived provisioning.

## What CI validates

- Archive produced with signing disabled
- IPA contains main app executable
- Embedded Safari Web Extension + Content Blocker appexes
- Extension point identifiers
- Required web resources (manifest, content scripts, DNR rule files where packaged)

CI does **not** validate playback quality on a physical device.

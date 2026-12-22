# Physical-device release validation

GitHub Actions can compile and inspect the IPA. It cannot certify Safari's runtime behavior or Twitch's current ad delivery. A release must not be described as production-validated until this checklist has been completed on a real iPhone.

## Test environment

Record:
- iPhone model
- iOS version/build
- Safari version
- Twitch account state (signed out / signed in; never record account identifiers)
- TwitchShield release tag and IPA SHA-256
- Date, region, network type, and whether a VPN or DNS filter is active

## Install and extension setup

- [ ] Verify the downloaded IPA checksum against `SHA256SUMS`.
- [ ] Sign and install with a trusted sideloading tool.
- [ ] Launch the app once before opening Safari settings.
- [ ] Enable the wBlock content-blocker extensions and wBlock Scripts extension.
- [ ] Grant Twitch website access to the relevant extensions.
- [ ] Confirm exactly one TwitchAdSolutions (vaft) entry is present and enabled in the Userscripts settings.
- [ ] If upgrading an existing wBlock install, confirm the old ryanbr VAFT entry was migrated rather than left as a second active script.
- [ ] Confirm AdGuard Extra and other Twitch-specific interception scripts are disabled.
- [ ] Force-quit Safari, relaunch it, and open Twitch.

## Playback and ad scenarios

For each scenario, record whether playback continues, stalls, recovers, or errors. Do not record private account details.

- [ ] Signed-out live channel, initial playback
- [ ] Signed-in live channel, initial playback
- [ ] Pre-roll ad opportunity
- [ ] Mid-roll ad break
- [ ] Multiple consecutive ad breaks
- [ ] Channel change during or immediately after an ad
- [ ] Background Safari tab during an ad break, then foreground
- [ ] Screen lock/unlock and return to Safari
- [ ] VOD playback and seek
- [ ] Low-bandwidth or network handoff (Wi-Fi to cellular)
- [ ] Portrait/landscape rotation and picture-in-picture, if supported by the tested setup
- [ ] At least 30 minutes continuous playback

## Regression and recovery

- [ ] No persistent black screen, infinite spinner, Error #1000–#4000, or repeated player reload loop.
- [ ] Audio/video remain synchronized after ad breaks.
- [ ] Volume and mute state survive player recovery.
- [ ] Disabling TwitchAdSolutions restores ordinary Twitch playback.
- [ ] Removing Twitch website permission stops extension access.
- [ ] General Safari sites still work with content blockers enabled.
- [ ] Capture sanitized VAFT `[AD DEBUG]` output for failures.

## Release gate

A failed scenario blocks a "production validated" claim. A passing run applies only to the recorded iOS/Safari/Twitch environment and date; Twitch can change server-side behavior without an app update. Keep this checklist and sanitized results with the release issue or PR.

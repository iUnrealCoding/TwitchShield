# Known limitations

## Safari platform

- No full `webRequest` blocking/modification API on iOS Safari.
- Content blockers are opaque: the app cannot read which URLs were blocked.
- Rule capacity is finite; this first release ships a focused rule set, not 750k rules.
- Declarative Net Request action types and counts are limited compared with desktop Chromium.

## Twitch

- Ads may be stitched into media playlists or served in ways that static rules cannot remove.
- Full VAFT-style HLS rewrite is not claimed as reliable on Safari Web Extensions in this build.
- Cosmetic selectors can break if Twitch changes class names or data attributes.
- Prioritize playback stability over maximal aggression.

## This repository vs wBlock

[wBlock](https://github.com/0xCUB3/wBlock) already provides a mature Rust filter engine, multi-slot content blockers, userscripts (including TwitchAdSolutions/vaft), and App Store distribution. TwitchShield is a focused open project with an unsigned IPA pipeline; it is not a drop-in replacement for wBlock’s full feature set.

# Twitch ad-blocking integration research

## Decision

Use exactly one Twitch-specific stream interception engine: **TwitchAdSolutions VAFT v68.24.0 from Helli24**, pinned to commit `f14051c5c9a65e972f7ee978b926f3452cfc9a58`. The app's general-purpose wBlock Rust filter engine remains responsible for ordinary network, cosmetic, and tracker filtering. VAFT is the only Twitch stream/player interception strategy enabled by default.

The previous build enabled the older ryanbr VAFT URL. This integration replaces it with the currently maintained Helli24 fork and pins the script to an immutable commit URL, so an upstream change cannot silently alter a released IPA.

## Project assessment

| Project | Useful capability | iOS/Safari fit | Decision |
|---|---|---|---|
| [Helli24/TwitchAdSolutions](https://github.com/Helli24/TwitchAdSolutions) | Maintained VAFT with signed-out backup tokens, signed-in fallback, player recovery, VOD handling, diagnostics, optional live-recording fallback | Explicitly supports Safari Userscripts; wBlock already ships a userscript runtime | **Integrate as the sole Twitch interception script** |
| [ryanbr/TwitchAdSolutions](https://github.com/ryanbr/TwitchAdSolutions) | VAFT lineage and related variants | Script-compatible, but Helli24 is the more recently maintained fork | Do not run alongside Helli24 |
| [pixeltris/TwitchAdSolutions](https://github.com/pixeltris/TwitchAdSolutions) | Original project and historical strategies | Archived on 2026-03-05 | Reference only |
| [Purple Adblock](https://github.com/arthurbolsoni/Purple-adblock) | HLS playlist rewriting, stream replacement, proxy fallback, live-recording fallback | Browser extension architecture is not a drop-in Safari iOS extension; useful algorithm research | Reuse ideas only where not already upstreamed into VAFT |
| [TTV-AB](https://github.com/GosuDRM/TTV-AB) | Alternative Twitch player/ad interception and recovery techniques | Not a drop-in Safari extension; overlaps VAFT's control of the same player | Do not run concurrently; study individual fixes upstream |
| [TTV LOL PRO](https://github.com/younesaassila/ttv-lol-pro) | Proxy-based livestream ad avoidance, user-configurable proxy support | Browser extension/proxy architecture; needs a trusted, reachable proxy service and compatible request interception | Do not silently route user traffic through third-party proxies; evaluate only as an explicit opt-in backend |
| [luminous-ttv](https://github.com/AlyoshaVasilieva/luminous-ttv) | Self-hosted proxy and extension split | Requires operating and securing a proxy service; not a self-contained Safari content blocker | Architecture reference, not default integration |
| [wBlock](https://github.com/0xCUB3/wBlock) | Rust filter engine, Safari content blockers, DNR, scriptlets, userscript runtime | Native Safari/iOS support | Keep as the general-purpose filtering foundation |

## Why not enable every blocker?

Twitch-specific blockers hook the same player, workers, fetch/XHR paths, and HLS playlist lifecycle. Running VAFT, Purple Adblock, TTV-AB, AdGuard Extra, or a proxy rewrite simultaneously can create race conditions, duplicate player reloads, stale playlists, black screens, and playback errors. Helli24 explicitly warns not to combine Twitch-specific ad blockers. More interceptors do not equal more coverage.

## What VAFT v68.24.0 adds

The pinned release includes signed-out backup stream tokens with signed-in fallback, backup stream selection, player recovery, diagnostics, VOD handling, and an optional live-recording fallback for channels whose public VOD recording is available during an ad break. The live-recording fallback is **off by default** upstream because it is delayed, not universally available, and was not declared fully field-validated by the upstream release. Do not silently enable it as a guaranteed solution.

Enable that experimental fallback manually in the Twitch page's JavaScript console with:

```js
localStorage.setItem('twitchAdSolutions_liveRecordingBackup', 'true');
```

Disable it with:

```js
localStorage.removeItem('twitchAdSolutions_liveRecordingBackup');
```

## Remaining technical limits

- Twitch can synchronize ads across every available backup stream. In that case VAFT can hide/remove ad segments, but it cannot conjure an ad-free source that Twitch did not provide.
- Safari content-blocker rules cannot reliably distinguish all ads stitched into the same media delivery path as legitimate video.
- Proxy-based methods may improve coverage but introduce availability, latency, trust, privacy, and operational costs. They require explicit user consent and a maintained service.
- This integration is a best-effort client-side stack, not a promise of zero ads under every Twitch experiment or account rollout.

## Source and release pins

- wBlock: `14d740b362013fa68ad263e0e295ab9a7e9d3862`
- Helli24 TwitchAdSolutions: `f14051c5c9a65e972f7ee978b926f3452cfc9a58` (VAFT v68.24.0, published 2026-12-21)
- VAFT release artifact SHA-256: `feee6494c4fdcce4bda9229eae41dca26dafe19917636414b99535c62f0e6c1d`
- The source patch pins the raw userscript URL to the Helli24 commit rather than a mutable branch.

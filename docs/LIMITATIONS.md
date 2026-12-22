# Known limitations

## Safari platform

- iOS Safari does not expose the same unrestricted request interception APIs as desktop Chromium or Firefox. Desktop uBlock Origin's full dynamic filtering and arbitrary request/response modification cannot be transplanted unchanged.
- Safari content blockers are declarative and compiled by the OS. They cannot report every blocked URL or expose full per-request logs to the containing app.
- Declarative Net Request and content-blocker rule capacity and action support differ from desktop browsers. Some filter syntax and scriptlet behaviors need engine-specific translation.
- Users must explicitly enable the Safari Web Extension and the relevant content-blocker extensions and grant website access.

## Twitch

- The production candidate uses wBlock's Rust filter engine and userscript runtime, with Helli24 VAFT as the single Twitch player-interception strategy.
- VAFT can swap to backup streams and recover the player, but Twitch can synchronize ads across all available backups. If no clean stream is offered, the player may pause or remain in an ad state.
- Safari's static content-blocker rules cannot reliably distinguish all ads stitched into the same media delivery path as legitimate video.
- Twitch can change its player, tokens, ad delivery, or anti-adblock behavior at any time. The pinned VAFT script is reproducible, but future fixes require a new reviewed build.
- Do not enable VAFT together with AdGuard Extra, Purple Adblock, TTV-AB, or another Twitch player interceptor. They compete for the same player and request hooks and can break playback.

## Distribution and validation

- The IPA is unsigned and must be signed with AltStore, SideStore, or another compatible signing workflow before installation.
- Free Apple ID sideloading signatures commonly need refreshing after 7 days.
- GitHub Actions validates compilation, packaging, source provenance, and checksums. Only physical-device tests can validate Safari extension activation, playback stability, and current Twitch ad behavior.
- This is a focused TwitchShield build of wBlock, not a complete visual re-skin or a byte-for-byte desktop uBlock Origin port. The upstream wBlock app interface and some extension labels remain visible.

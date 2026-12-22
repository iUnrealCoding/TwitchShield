# TwitchShield

Safari ad and tracker blocker for iPhone, focused on Twitch while remaining useful as a general content blocker.

**Unsigned IPA only.** Sign with AltStore / SideStore before installing. This project does not embed certificates or claim App Store distribution.

## What is implemented

- Native SwiftUI host app (setup, status, Twitch controls, limitations)
- Safari Web Extension (Manifest V3)
- Declarative Net Request rules for common ad/tracker hosts
- Safari Content Blocker extension with compiled JSON rules
- Twitch-oriented content script (cosmetic cleanup + SPA-aware hooks)
- Bundled filter fragments (EasyList-style network rules + Twitch domains)
- GitHub Actions macOS pipeline that archives an **unsigned** IPA and publishes it as a Release artifact
- IPA structural validation (app + extension + resources)

## What is NOT claimed

- Not a full desktop uBlock Origin clone (Safari APIs are more limited)
- Not a full Rust `wblock-engine` port in this first build
- Does not guarantee 100% Twitch ad removal (Twitch changes delivery; some ads are stream-integrated)
- No physical iPhone device test has been performed by CI
- Blocked-request counters from Safari content blockers are not available to the app (Apple privacy model)

For the strongest existing open-source Safari blocker with a Rust engine and built-in VAFT userscript support, see [wBlock](https://github.com/0xCUB3/wBlock) (GPL-3.0, App Store available).

## Requirements

- iOS 17.0+
- Safari on iPhone
- AltStore or SideStore (or similar) to sign the unsigned IPA

## Install (unsigned IPA)

1. Download `TwitchShield-unsigned.ipa` from [Releases](https://github.com/iUnrealCoding/TwitchShield/releases/latest).
2. Sign and install with AltStore / SideStore.
3. Open **Settings → Apps → Safari → Extensions**.
4. Enable **TwitchShield** and the **TwitchShield Blocker** content blocker.
5. Grant website access (All Websites recommended for general blocking; at least twitch.tv for Twitch focus).
6. Open the TwitchShield app once for setup notes.

## Twitch notes

Twitch in-stream ads are hard on Safari. This build combines:

1. Network rules against known ad/tracker endpoints where Safari allows blocking
2. Cosmetic hiding of common ad containers
3. Content-script hooks for SPA navigation on twitch.tv

Playback (live, VOD, clips, chat, PiP, quality) is prioritized over aggressive rules that break the player. If Twitch changes its player or serves ads inside the media stream, residual ads can still appear.

## Build locally (macOS + Xcode)

```bash
npm install
npm test
npm run build
cd ios && xcodegen generate
xcodebuild -project ios/TwitchShield.xcodeproj -scheme TwitchShield \
  -configuration Release -destination 'generic/platform=iOS' \
  -archivePath build/TwitchShield.xcarchive archive \
  CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO CODE_SIGN_IDENTITY=""
# Then package Payload → zip as IPA (see CI workflow)
```

## CI

Push to `main` or run the **TwitchShield unsigned IPA** workflow. Artifacts and a GitHub Release with the unsigned IPA are produced when the job succeeds.

## License

MIT for original TwitchShield code in this repository.
Third-party filter fragments retain their upstream licenses (EasyList / related — see `licenses/`).

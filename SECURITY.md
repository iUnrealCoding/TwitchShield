# Security policy

## Supported release

Security fixes are applied to the current default-branch build and the next published prerelease. This repository is a source-built GPL-3.0 derivative of wBlock; upstream security issues may also affect this project.

## Reporting a vulnerability

Do not publish exploitable details in a public issue. Use GitHub's private vulnerability reporting for this repository when available. Include the affected release/tag, iOS version, Safari version, reproduction steps, and relevant logs. Remove cookies, authorization headers, account identifiers, and other private data before sharing diagnostics.

## Supply-chain and privacy notes

- The app is unsigned; users must sign it with their own trusted sideloading tool.
- Source revisions, GitHub Actions, and the Twitch userscript are pinned where practical.
- The VAFT userscript is downloaded from an immutable upstream commit and its SHA-256 is checked during CI.
- No third-party Twitch proxy is enabled. Twitch playback requests remain between the device and Twitch unless the user independently configures another service.
- Filter lists and userscripts can change website behavior. Review upstream sources and release checksums before installing.

# TwitchShield Privacy Policy

Last updated: December 22, 2026

TwitchShield is an open-source Safari content blocker built from the wBlock project. Filtering and userscript execution happen on your device. TwitchShield does not operate an advertising network, analytics service, account system, telemetry endpoint, or proxy server.

## Information TwitchShield does not collect

The app does not send your browsing history, page contents, Twitch account identifiers, search history, or device identifiers to the TwitchShield maintainers. It does not include its own analytics or crash-reporting service.

## Local processing and storage

Filter selections, custom rules, userscript settings, per-site permissions, and diagnostic logs are stored in the app's local shared container. Safari's native content-blocker rules are evaluated by Safari. The web extension runs only on sites for which you grant it access.

If you enable iCloud Sync in the app, configuration data is stored in your private iCloud account using Apple's CloudKit. The TwitchShield maintainers do not have access to that private database. You can leave iCloud Sync disabled.

## Network requests

TwitchShield downloads filter lists and userscripts directly from their configured public source URLs. Those source servers can see the IP address making a request and the file being requested, as with ordinary HTTPS downloads.

The built-in TwitchAdSolutions VAFT userscript runs on Twitch pages and interacts with Twitch's player and streaming endpoints to handle ad breaks and backup streams. It does not route traffic through a third-party ad-blocking proxy. Twitch receives the requests required to load Twitch pages and streams under Twitch's own service and privacy terms.

Other built-in or user-added scripts may contact third-party services according to their code and declared permissions. Userscripts can read or modify pages matching their configured site patterns. Only enable scripts from sources you trust.

## Logs and support

Diagnostic logs remain on your device unless you choose to export and share them. Before posting logs or screenshots to an issue, remove account names, cookies, authorization tokens, private URLs, and other personal information.

## Third-party software

TwitchShield incorporates the GPL-3.0 wBlock project and the MIT-licensed TwitchAdSolutions VAFT userscript. Filter lists, userscripts, Apple services, Twitch, GitHub, and other third-party services have their own privacy policies and terms.

## Contact

For privacy questions or reports, open an issue in the [TwitchShield GitHub repository](https://github.com/iUnrealCoding/TwitchShield/issues).

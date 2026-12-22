# Vendored TwitchAdSolutions VAFT

This file is based on the MIT-licensed VAFT userscript from:

- Upstream: https://github.com/Helli24/TwitchAdSolutions
- Source commit: `f14051c5c9a65e972f7ee978b926f3452cfc9a58`
- Upstream version: `68.24.0`
- Upstream file: `vaft/vaft.user.js`

The only local modifications are the `@updateURL` and `@downloadURL` metadata values. Both point to the immutable upstream raw-file URL at the source commit above instead of Helli24's mutable `master` branch. This prevents a downloaded userscript from silently changing after a TwitchShield build.

The userscript's runtime logic is otherwise retained unchanged. The upstream MIT license is included in this directory. See `docs/TWITCH_ADBLOCK_RESEARCH.md` for the integration rationale and limitations.

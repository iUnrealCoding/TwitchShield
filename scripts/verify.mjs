import { readFileSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const required = [
  "extension/manifest.json",
  "extension/background.js",
  "extension/content-twitch.js",
  "extension/content-general.js",
  "extension/rules/dnr-ads.json",
  "extension/rules/dnr-twitch.json",
  "contentblocker/blockerList.json",
  "ios/project.yml",
  "ios/TwitchShield/App/TwitchShieldApp.swift",
  "ios/TwitchShield/Extension/SafariWebExtensionHandler.swift",
  "ios/TwitchShield/ContentBlocker/ContentBlockerRequestHandler.swift"
];

for (const rel of required) {
  const p = join(root, rel);
  if (!existsSync(p)) throw new Error(`Missing required file: ${rel}`);
}

const manifest = JSON.parse(readFileSync(join(root, "extension/manifest.json"), "utf8"));
if (manifest.manifest_version !== 3) throw new Error("Bad manifest version");
if (!manifest.declarative_net_request?.rule_resources?.length) {
  throw new Error("DNR rule resources missing");
}

const blocker = JSON.parse(readFileSync(join(root, "contentblocker/blockerList.json"), "utf8"));
if (!Array.isArray(blocker) || blocker.length < 1) throw new Error("Empty content blocker list");

console.log("verify: source layout, manifest, DNR, and content blocker OK");

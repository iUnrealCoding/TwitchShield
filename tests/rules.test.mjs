import { readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import assert from "node:assert/strict";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");

test("DNR ads rules are valid JSON array with block actions", () => {
  const rules = JSON.parse(readFileSync(join(root, "extension/rules/dnr-ads.json"), "utf8"));
  assert.ok(Array.isArray(rules));
  assert.ok(rules.length >= 5);
  for (const r of rules) {
    assert.equal(typeof r.id, "number");
    assert.ok(r.action?.type === "block" || r.action?.type === "allow");
    assert.ok(r.condition?.urlFilter || r.condition?.regexFilter);
  }
});

test("DNR twitch rules include allow for essential playback endpoints", () => {
  const rules = JSON.parse(readFileSync(join(root, "extension/rules/dnr-twitch.json"), "utf8"));
  const allows = rules.filter((r) => r.action?.type === "allow");
  assert.ok(allows.length >= 2);
  const filters = allows.map((r) => r.condition.urlFilter).join(" ");
  assert.ok(filters.includes("usher") || filters.includes("ttvnw") || filters.includes("gql"));
});

test("content blocker list has block and css-display-none actions", () => {
  const list = JSON.parse(readFileSync(join(root, "contentblocker/blockerList.json"), "utf8"));
  assert.ok(list.length >= 3);
  const types = new Set(list.map((r) => r.action?.type));
  assert.ok(types.has("block"));
  assert.ok(types.has("css-display-none"));
});

test("manifest declares DNR and twitch content script", () => {
  const m = JSON.parse(readFileSync(join(root, "extension/manifest.json"), "utf8"));
  assert.equal(m.manifest_version, 3);
  assert.ok(m.declarative_net_request?.rule_resources?.length >= 1);
  const scripts = m.content_scripts || [];
  assert.ok(scripts.some((s) => (s.js || []).includes("content-twitch.js")));
});

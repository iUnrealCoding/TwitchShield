import { readFileSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import assert from "node:assert/strict";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const extension = join(root, "extension");

test("Safari manifest references only files that are shipped", () => {
  const manifest = JSON.parse(readFileSync(join(extension, "manifest.json"), "utf8"));
  assert.equal(manifest.manifest_version, 3);
  assert.ok(manifest.background?.scripts?.length || manifest.background?.service_worker);
  for (const script of manifest.background?.scripts || []) {
    assert.ok(existsSync(join(extension, script)), `missing background script: ${script}`);
  }
  if (manifest.action?.default_popup) {
    assert.ok(existsSync(join(extension, manifest.action.default_popup)));
  }
  for (const ruleset of manifest.declarative_net_request?.rule_resources || []) {
    const path = join(extension, ruleset.path);
    assert.ok(existsSync(path), `missing DNR ruleset: ${ruleset.path}`);
    assert.ok(Array.isArray(JSON.parse(readFileSync(path, "utf8"))));
  }
  for (const contentScript of manifest.content_scripts || []) {
    for (const file of [...(contentScript.js || []), ...(contentScript.css || [])]) {
      assert.ok(existsSync(join(extension, file)), `missing content resource: ${file}`);
    }
  }
});

test("DNR ruleset IDs match the runtime toggle implementation", () => {
  const manifest = JSON.parse(readFileSync(join(extension, "manifest.json"), "utf8"));
  const ids = new Set(manifest.declarative_net_request.rule_resources.map((r) => r.id));
  const background = readFileSync(join(extension, "background.js"), "utf8");
  for (const id of ["ads_network", "twitch_network"]) {
    assert.ok(ids.has(id), `manifest is missing ruleset ${id}`);
    assert.ok(background.includes(`"${id}"`), `background does not reference ${id}`);
  }
});

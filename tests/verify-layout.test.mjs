import { existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import test from "node:test";
import assert from "node:assert/strict";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");

test("iOS targets exist", () => {
  assert.ok(existsSync(join(root, "ios/TwitchShield/App/TwitchShieldApp.swift")));
  assert.ok(existsSync(join(root, "ios/TwitchShield/Extension/SafariWebExtensionHandler.swift")));
  assert.ok(existsSync(join(root, "ios/TwitchShield/ContentBlocker/ContentBlockerRequestHandler.swift")));
  assert.ok(existsSync(join(root, "ios/project.yml")));
});

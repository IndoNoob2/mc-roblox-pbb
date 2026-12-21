import { describe, it } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ADDON_ROOT = join(__dirname, "..");

const UUID_REGEX = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

interface Manifest {
  format_version: number;
  header: { uuid: string; min_engine_version: number[]; version: number[] };
  modules: Array<{ type: string; uuid: string; entry?: string }>;
  dependencies: Array<{ uuid?: string; module_name?: string; version: string | number[] }>;
}

describe("Bedrock manifests and build entry point", () => {
  const bp = JSON.parse(
    readFileSync(join(ADDON_ROOT, "behavior_pack", "manifest.json"), "utf-8")
  ) as Manifest;
  const rp = JSON.parse(
    readFileSync(join(ADDON_ROOT, "resource_pack", "manifest.json"), "utf-8")
  ) as Manifest;

  it("validates format_version, min_engine_version, and unique UUIDs", () => {
    assert.equal(bp.format_version, 2);
    assert.equal(rp.format_version, 2);
    assert.deepEqual(bp.header.min_engine_version, [1, 26, 60]);
    assert.deepEqual(rp.header.min_engine_version, [1, 26, 60]);

    const uuids = [
      bp.header.uuid,
      rp.header.uuid,
      ...bp.modules.map((m) => m.uuid),
      ...rp.modules.map((m) => m.uuid),
    ];
    for (const u of uuids) {
      assert.match(u, UUID_REGEX);
    }
    assert.equal(new Set(uuids).size, uuids.length, "All manifest UUIDs must be unique");
  });

  it("declares stable Minecraft Script APIs with zero beta APIs and mutual pack dependencies", () => {
    const serverDep = bp.dependencies.find((d) => d.module_name === "@minecraft/server");
    const uiDep = bp.dependencies.find((d) => d.module_name === "@minecraft/server-ui");

    assert.equal(serverDep?.version, "2.11.0");
    assert.equal(uiDep?.version, "2.3.0");
    assert.ok(
      bp.dependencies.every((d) => typeof d.version !== "string" || !d.version.includes("beta")),
      "Beta APIs are prohibited"
    );

    assert.ok(bp.dependencies.some((d) => d.uuid === rp.header.uuid));
    assert.ok(rp.dependencies.some((d) => d.uuid === bp.header.uuid));
  });

  it("has compiled entry point at behavior_pack/scripts/main.js preserving selftest", () => {
    const scriptMod = bp.modules.find((m) => m.type === "script");
    assert.equal(scriptMod?.entry, "scripts/main.js");

    const entryPath = join(ADDON_ROOT, "behavior_pack", scriptMod!.entry!);
    assert.ok(existsSync(entryPath), "behavior_pack/scripts/main.js must exist");

    const bundle = readFileSync(entryPath, "utf-8");
    assert.ok(bundle.includes('from "@minecraft/server"'), "Must import @minecraft/server");
    assert.ok(bundle.includes("roria_rpg"), "Must include roria_rpg namespace");
    assert.ok(bundle.includes("selftest"), "Must preserve selftest event");
    assert.ok(bundle.includes("[MWTEST] PASS milestone0_bootstrap"), "Must preserve MWTEST marker");
  });
});

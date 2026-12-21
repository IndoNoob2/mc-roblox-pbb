import { describe, it } from "node:test";
import assert from "node:assert/strict";
import { ADDON_NAMESPACE, DEFAULT_CONFIG, createConfig } from "../src/config.ts";

describe("GameConfig defaults and testMode scaling", () => {
  it("uses roria_rpg namespace and expected production defaults", () => {
    assert.equal(DEFAULT_CONFIG.namespace, ADDON_NAMESPACE);
    assert.equal(DEFAULT_CONFIG.namespace, "roria_rpg");
    assert.equal(DEFAULT_CONFIG.testMode, false);
    assert.equal(DEFAULT_CONFIG.currencies.specialName, "Crystals");
    assert.equal(DEFAULT_CONFIG.levelCap, 80);
    assert.equal(DEFAULT_CONFIG.maxPartySize, 6);
    assert.ok(DEFAULT_CONFIG.maxDynamicPropertyBytes <= 32767);
  });

  it("scales timers down when testMode is enabled while respecting floors", () => {
    const prod = createConfig(false);
    const testCfg = createConfig(true);

    assert.equal(testCfg.testMode, true);
    assert.ok(testCfg.timers.dayLengthSeconds < prod.timers.dayLengthSeconds);
    assert.equal(testCfg.timers.dayLengthSeconds, Math.max(20, Math.round((48 * 60) / 60)));
    assert.equal(testCfg.timers.autosaveIntervalSeconds, 5);
    assert.equal(testCfg.timers.roPowerDurationSeconds, 60);
    assert.equal(testCfg.timers.roPowerSoftResetPenaltySeconds, 1);
    assert.equal(testCfg.timers.pvpTurnTimerSeconds, 15);
    assert.equal(testCfg.timers.eggCycleMinSecondsFoot, 1);
    assert.equal(testCfg.timers.eggCycleMinSecondsHover, 1);
  });
});

// src/main.ts
import { system } from "@minecraft/server";

// src/config.ts
var ADDON_NAMESPACE = "roria_rpg";
function createConfig(testMode = false) {
  const tScale = testMode ? 1 / 60 : 1;
  return {
    namespace: ADDON_NAMESPACE,
    testMode,
    currencies: {
      moneyName: "Pok\xE9dollars",
      maxMoney: 9999999,
      bpName: "BP",
      maxBp: 9999,
      specialName: "Crystals",
      maxSpecial: 999999
    },
    levelCap: 80,
    maxPartySize: 6,
    maxEvPerStat: 252,
    maxTotalEv: 510,
    maxIv: 31,
    maxHappiness: 255,
    bagStackCap: 99,
    pcBaseBoxes: 8,
    pcExpandedBoxes: 50,
    pcSlotsPerBox: 30,
    maxDynamicPropertyBytes: 3e4,
    // safety headroom under Bedrock's 32,767 byte limit
    shiny: {
      wildBase: 4096,
      bredOrSpecialBase: 2e4,
      specialEventBase: 1e4,
      fishingMinFactor: 0.025,
      fishingStreakCap: 100,
      charmDivisor: 2,
      roPowerDivisor: 16
    },
    encounters: {
      stepDistanceBlocks: 2,
      postEncounterGraceSteps: 8,
      defaultGrassRate: 0.12,
      eggCycleSteps: 512,
      fishingBiteChance: 0.8,
      suctionCupsBiteChance: 1,
      synchronizeNatureChance: 0.5
    },
    timers: {
      dayLengthSeconds: Math.max(20, Math.round(48 * 60 * tScale)),
      autosaveIntervalSeconds: Math.max(5, Math.round(120 * tScale)),
      roPowerDurationSeconds: Math.max(30, Math.round(3600 * tScale)),
      roPowerSoftResetPenaltySeconds: testMode ? 1 : 20,
      pvpTurnTimerSeconds: testMode ? 15 : 90,
      pvpPairwiseCooldownSeconds: Math.max(10, Math.round(3600 * tScale)),
      unstuckCooldownSeconds: Math.max(5, Math.round(180 * tScale)),
      honeyAttractSeconds: Math.max(10, Math.round(3600 * tScale)),
      honeyExpireSeconds: Math.max(60, Math.round(86400 * tScale)),
      eggCycleMinSecondsFoot: testMode ? 1 : 30,
      eggCycleMinSecondsHover: testMode ? 1 : 15
    },
    elo: {
      initialRating: 800,
      ratingFloor: 100,
      spread: 400,
      kLow: 32,
      kMid: 24,
      kHigh: 16,
      thresholdMid: 2100,
      thresholdHigh: 2400,
      displayMultiplier: 4
    },
    mining: {
      gridWidth: 14,
      gridHeight: 10,
      wallMaxHits: 50,
      drillHits: 1,
      dynamiteHits: 2,
      maxMinesPerSession: 17,
      weightExponent: 1.2
    },
    crystalPrices: {
      expShare: 250,
      moreBoxes: 300,
      shinyCharm: 500,
      abilityCharm: 350,
      ovalCharm: 300,
      statViewer: 200,
      roamingCharm: 400,
      threeStamps: 200,
      hoverboardBasic: 150,
      hoverboardDeluxe: 400,
      roPowerLv1: 40,
      roPowerLv2: 80,
      umvBatteryPack: 30,
      pbStampSpin: 25,
      masterBall: 250,
      extraStarter: 300
    }
  };
}
var DEFAULT_CONFIG = createConfig(false);

// src/main.ts
function runSelfTest() {
  console.warn("[MWTEST] PASS milestone0_bootstrap");
  console.warn(`[MWTEST] PASS milestone1_config namespace=${DEFAULT_CONFIG.namespace}`);
}
system.afterEvents.scriptEventReceive.subscribe((ev) => {
  if (ev.id === `${DEFAULT_CONFIG.namespace}:selftest`) {
    runSelfTest();
  }
});
export {
  runSelfTest
};

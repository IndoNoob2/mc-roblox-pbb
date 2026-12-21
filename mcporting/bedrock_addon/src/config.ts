/**
 * Central configuration for Roria RPG (Minecraft Bedrock Edition).
 * All durations, rates, caps, and testMode overrides live here — zero magic numbers in core logic.
 * Derived from verified constants in REVERSE_ENGINEERING/06_DATABASE/FORMULA_REFERENCE.md.
 */

export const ADDON_NAMESPACE = "roria_rpg" as const;

export interface GameConfig {
  readonly namespace: string;
  readonly testMode: boolean;

  // Currencies (3-currency economy: Pokedollars, BP, and in-game Crystals replacing Robux)
  readonly currencies: {
    readonly moneyName: string;
    readonly maxMoney: number;
    readonly bpName: string;
    readonly maxBp: number;
    readonly specialName: string;
    readonly maxSpecial: number;
  };

  // Progression & Creature caps
  readonly levelCap: number;
  readonly maxPartySize: number;
  readonly maxEvPerStat: number;
  readonly maxTotalEv: number;
  readonly maxIv: number;
  readonly maxHappiness: number;

  // Bag & PC Storage
  readonly bagStackCap: number;
  readonly pcBaseBoxes: number;
  readonly pcExpandedBoxes: number;
  readonly pcSlotsPerBox: number;
  readonly maxDynamicPropertyBytes: number;

  // Shiny odds (denominators)
  readonly shiny: {
    readonly wildBase: number;
    readonly bredOrSpecialBase: number;
    readonly specialEventBase: number;
    readonly fishingMinFactor: number;
    readonly fishingStreakCap: number;
    readonly charmDivisor: number;
    readonly roPowerDivisor: number;
  };

  // Encounters & Steps
  readonly encounters: {
    readonly stepDistanceBlocks: number;
    readonly postEncounterGraceSteps: number;
    readonly defaultGrassRate: number;
    readonly eggCycleSteps: number;
    readonly fishingBiteChance: number;
    readonly suctionCupsBiteChance: number;
    readonly synchronizeNatureChance: number;
  };

  // Timers (seconds — scaled down automatically when testMode = true)
  readonly timers: {
    readonly dayLengthSeconds: number;
    readonly autosaveIntervalSeconds: number;
    readonly roPowerDurationSeconds: number;
    readonly roPowerSoftResetPenaltySeconds: number;
    readonly pvpTurnTimerSeconds: number;
    readonly pvpPairwiseCooldownSeconds: number;
    readonly unstuckCooldownSeconds: number;
    readonly honeyAttractSeconds: number;
    readonly honeyExpireSeconds: number;
    readonly eggCycleMinSecondsFoot: number;
    readonly eggCycleMinSecondsHover: number;
  };

  // ELO (StandardPVPd)
  readonly elo: {
    readonly initialRating: number;
    readonly ratingFloor: number;
    readonly spread: number;
    readonly kLow: number;
    readonly kMid: number;
    readonly kHigh: number;
    readonly thresholdMid: number;
    readonly thresholdHigh: number;
    readonly displayMultiplier: number;
  };

  // Underwater Mining
  readonly mining: {
    readonly gridWidth: number;
    readonly gridHeight: number;
    readonly wallMaxHits: number;
    readonly drillHits: number;
    readonly dynamiteHits: number;
    readonly maxMinesPerSession: number;
    readonly weightExponent: number;
  };

  // Crystal Shop prices (replacing Roblox GamePasses & DevProducts)
  readonly crystalPrices: {
    readonly expShare: number;
    readonly moreBoxes: number;
    readonly shinyCharm: number;
    readonly abilityCharm: number;
    readonly ovalCharm: number;
    readonly statViewer: number;
    readonly roamingCharm: number;
    readonly threeStamps: number;
    readonly hoverboardBasic: number;
    readonly hoverboardDeluxe: number;
    readonly roPowerLv1: number;
    readonly roPowerLv2: number;
    readonly umvBatteryPack: number;
    readonly pbStampSpin: number;
    readonly masterBall: number;
    readonly extraStarter: number;
  };
}

export function createConfig(testMode = false): GameConfig {
  const tScale = testMode ? 1 / 60 : 1; // testMode turns minutes into seconds
  return {
    namespace: ADDON_NAMESPACE,
    testMode,
    currencies: {
      moneyName: "Pokédollars",
      maxMoney: 9_999_999,
      bpName: "BP",
      maxBp: 9_999,
      specialName: "Crystals",
      maxSpecial: 999_999,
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
    maxDynamicPropertyBytes: 30_000, // safety headroom under Bedrock's 32,767 byte limit
    shiny: {
      wildBase: 4096,
      bredOrSpecialBase: 20_000,
      specialEventBase: 10_000,
      fishingMinFactor: 0.025,
      fishingStreakCap: 100,
      charmDivisor: 2,
      roPowerDivisor: 16,
    },
    encounters: {
      stepDistanceBlocks: 2,
      postEncounterGraceSteps: 8,
      defaultGrassRate: 0.12,
      eggCycleSteps: 512,
      fishingBiteChance: 0.8,
      suctionCupsBiteChance: 1.0,
      synchronizeNatureChance: 0.5,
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
      honeyExpireSeconds: Math.max(60, Math.round(86_400 * tScale)),
      eggCycleMinSecondsFoot: testMode ? 1 : 30,
      eggCycleMinSecondsHover: testMode ? 1 : 15,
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
      displayMultiplier: 4,
    },
    mining: {
      gridWidth: 14,
      gridHeight: 10,
      wallMaxHits: 50,
      drillHits: 1,
      dynamiteHits: 2,
      maxMinesPerSession: 17,
      weightExponent: 1.2,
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
      extraStarter: 300,
    },
  };
}

export const DEFAULT_CONFIG: GameConfig = createConfig(false);

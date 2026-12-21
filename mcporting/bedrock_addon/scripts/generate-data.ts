import { readFileSync, writeFileSync, mkdirSync, existsSync } from "fs";
import { join, dirname } from "path";
import { fileURLToPath, pathToFileURL } from "url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ADDON_ROOT = join(__dirname, "..");
const DEFAULT_POKEAPI_DB_DIR = "D:\\POKEMON_BEDROCK_PROJECT\\BLOCK_01_POKEMON\\DATABASE";

export const TARGET_DEX_MIN = 1;
export const TARGET_DEX_MAX = 251;
export const TARGET_SPECIES_COUNT = 251;

export const STANDARD_BALL_IDS = [
  "pokeball",
  "greatball",
  "ultraball",
  "masterball",
  "safariball",
  "netball",
  "diveball",
  "nestball",
  "repeatball",
  "timerball",
  "luxuryball",
  "premierball",
  "duskball",
  "healball",
  "quickball",
  "cherishball",
] as const;

export const TYPE_BALL_IDS = [
  "toxicball",
  "insectball",
  "icicleball",
  "skyball",
  "zapball",
  "fistball",
  "flameball",
  "dracoball",
  "spookyball",
  "pixieball",
  "earthball",
  "stoneball",
  "dreadball",
  "colorlessball",
  "splashball",
  "mindball",
  "meadowball",
  "steelball",
] as const;

export interface RawSpecies {
  national_dex_id: number;
  name: string;
  display_name: string;
  genus?: string;
  generation: string;
  generation_id: number;
  evolution_chain_id: number | null;
  evolves_from_species_id: number | null;
  gender_rate: number;
  has_gender_differences: boolean;
  is_baby: boolean;
  is_legendary: boolean;
  is_mythical: boolean;
  color?: string;
  shape?: string;
  habitat?: string | null;
}

export interface RawPokemon {
  pokemon_id: number;
  national_dex_id: number;
  name: string;
  is_default: boolean;
  height_dm: number;
  weight_hg: number;
  base_experience: number | null;
  types: string[];
  base_stats: Record<string, number>;
  abilities: Array<{ name: string; is_hidden: boolean; slot: number }>;
}

export interface RawEvolutionChain {
  evolution_chain_id: number;
  edges: Array<{
    from_species_id: number;
    from_species_name: string;
    to_species_id: number;
    to_species_name: string;
    requirements: Array<Record<string, unknown>>;
  }>;
}

export interface RuntimeSpecies {
  id: string;
  dex: number;
  name: string;
  generation: number;
  types: string[];
  baseStats: {
    hp: number;
    atk: number;
    def: number;
    spa: number;
    spd: number;
    spe: number;
  };
  abilities: Array<{ id: string; isHidden: boolean; slot: number }>;
  heightDm: number;
  weightHg: number;
  baseExp: number;
  genderRate: number;
  isBaby: boolean;
  isLegendary: boolean;
  isMythical: boolean;
  evolvesFromDex: number | null;
}

export interface RuntimeEvolution {
  chainId: number;
  fromDex: number;
  fromId: string;
  toDex: number;
  toId: string;
  requirements: Array<Record<string, unknown>>;
}

export interface RuntimeAbility {
  id: string;
  speciesCount: number;
}

export interface RuntimeBall {
  id: string;
  category: "standard" | "type";
  textureKey: string;
}

export interface DataValidationReport {
  valid: boolean;
  speciesCount: number;
  expectedSpeciesCount: number;
  missingDexIds: number[];
  duplicateDexIds: number[];
  duplicateIds: string[];
  invalidReferences: string[];
  missingRequiredFields: string[];
  excludedCrossGenEvolutions: Array<{
    fromDex: number;
    fromId: string;
    toDex: number;
    toId: string;
  }>;
  sourceConflicts: string[];
  sourceGaps: string[];
  ballCount: number;
  missingBallTextures: string[];
  generatedPaths: string[];
}

export interface PipelineInput {
  species: RawSpecies[];
  pokemon: RawPokemon[];
  evolutions: RawEvolutionChain[];
  itemTextureKeys: string[];
}

export interface PipelineOutput {
  species: RuntimeSpecies[];
  evolutions: RuntimeEvolution[];
  abilities: RuntimeAbility[];
  balls: RuntimeBall[];
  report: DataValidationReport;
}

export function normalizeAndValidateData(input: PipelineInput): PipelineOutput {
  const missingDexIds: number[] = [];
  const duplicateDexIds: number[] = [];
  const duplicateIds: string[] = [];
  const invalidReferences: string[] = [];
  const missingRequiredFields: string[] = [];
  const excludedCrossGenEvolutions: DataValidationReport["excludedCrossGenEvolutions"] = [];
  const sourceConflicts: string[] = [
    "DEC-015 precedence applied: 34 Capture Balls (16 Standard + 18 Type) from generate_tier1_assets.py / item_texture.json supersede older 31-ball docs.",
  ];
  const sourceGaps: string[] = [
    "moves, encounters, trainers, and non-ball items lack raw JSON/Lua source tables in workspace; not fabricated.",
    "abilities.json contains Gen 1-2 ability IDs referenced by PokeAPI species; battle effect handlers remain unimplemented until gameplay milestone.",
  ];

  const gen12SpeciesRaw = input.species.filter(
    (s) => s.national_dex_id >= TARGET_DEX_MIN && s.national_dex_id <= TARGET_DEX_MAX
  );

  const seenDex = new Set<number>();
  const seenIds = new Set<string>();
  const speciesByDex = new Map<number, RawSpecies>();

  for (const s of gen12SpeciesRaw) {
    if (seenDex.has(s.national_dex_id)) {
      duplicateDexIds.push(s.national_dex_id);
      continue;
    }
    seenDex.add(s.national_dex_id);
    if (seenIds.has(s.name)) {
      duplicateIds.push(s.name);
      continue;
    }
    seenIds.add(s.name);
    speciesByDex.set(s.national_dex_id, s);
  }

  for (let dex = TARGET_DEX_MIN; dex <= TARGET_DEX_MAX; dex++) {
    if (!speciesByDex.has(dex)) {
      missingDexIds.push(dex);
    }
  }

  const defaultPokemonByDex = new Map<number, RawPokemon>();
  for (const p of input.pokemon) {
    if (
      p.national_dex_id >= TARGET_DEX_MIN &&
      p.national_dex_id <= TARGET_DEX_MAX &&
      p.is_default &&
      !defaultPokemonByDex.has(p.national_dex_id)
    ) {
      defaultPokemonByDex.set(p.national_dex_id, p);
    }
  }

  const runtimeSpecies: RuntimeSpecies[] = [];
  const abilityCounts = new Map<string, number>();

  const sortedDexes = [...speciesByDex.keys()].sort((a, b) => a - b);
  for (const dex of sortedDexes) {
    const s = speciesByDex.get(dex)!;
    const p = defaultPokemonByDex.get(dex);
    if (!p) {
      invalidReferences.push(`Missing default pokemon entry for dex #${dex} (${s.name})`);
      continue;
    }

    if (!s.name || !s.display_name || !Array.isArray(p.types) || p.types.length === 0 || !p.base_stats) {
      missingRequiredFields.push(`Species #${dex} (${s.name}) missing required fields`);
      continue;
    }

    const stats = p.base_stats;
    const requiredStatKeys = ["hp", "attack", "defense", "special-attack", "special-defense", "speed"];
    if (requiredStatKeys.some((k) => typeof stats[k] !== "number")) {
      missingRequiredFields.push(`Species #${dex} (${s.name}) missing base_stats keys`);
      continue;
    }

    const abilities = (p.abilities ?? []).map((a) => {
      abilityCounts.set(a.name, (abilityCounts.get(a.name) ?? 0) + 1);
      return { id: a.name, isHidden: Boolean(a.is_hidden), slot: a.slot };
    });

    runtimeSpecies.push({
      id: s.name,
      dex: s.national_dex_id,
      name: s.display_name,
      generation: s.generation_id,
      types: p.types,
      baseStats: {
        hp: stats["hp"],
        atk: stats["attack"],
        def: stats["defense"],
        spa: stats["special-attack"],
        spd: stats["special-defense"],
        spe: stats["speed"],
      },
      abilities,
      heightDm: p.height_dm,
      weightHg: p.weight_hg,
      baseExp: p.base_experience ?? 0,
      genderRate: s.gender_rate,
      isBaby: Boolean(s.is_baby),
      isLegendary: Boolean(s.is_legendary),
      isMythical: Boolean(s.is_mythical),
      evolvesFromDex:
        s.evolves_from_species_id !== null &&
        s.evolves_from_species_id >= TARGET_DEX_MIN &&
        s.evolves_from_species_id <= TARGET_DEX_MAX
          ? s.evolves_from_species_id
          : null,
    });
  }

  const runtimeEvolutions: RuntimeEvolution[] = [];
  for (const chain of input.evolutions) {
    for (const edge of chain.edges) {
      const fromIn = edge.from_species_id >= TARGET_DEX_MIN && edge.from_species_id <= TARGET_DEX_MAX;
      const toIn = edge.to_species_id >= TARGET_DEX_MIN && edge.to_species_id <= TARGET_DEX_MAX;
      if (fromIn && toIn) {
        if (!speciesByDex.has(edge.from_species_id) || !speciesByDex.has(edge.to_species_id)) {
          invalidReferences.push(
            `Evolution edge ${edge.from_species_id}->${edge.to_species_id} references missing species`
          );
          continue;
        }
        runtimeEvolutions.push({
          chainId: chain.evolution_chain_id,
          fromDex: edge.from_species_id,
          fromId: edge.from_species_name,
          toDex: edge.to_species_id,
          toId: edge.to_species_name,
          requirements: edge.requirements,
        });
      } else if (fromIn || toIn) {
        excludedCrossGenEvolutions.push({
          fromDex: edge.from_species_id,
          fromId: edge.from_species_name,
          toDex: edge.to_species_id,
          toId: edge.to_species_name,
        });
      }
    }
  }

  const runtimeAbilities: RuntimeAbility[] = [...abilityCounts.entries()]
    .sort((a, b) => a[0].localeCompare(b[0]))
    .map(([id, speciesCount]) => ({ id, speciesCount }));

  const textureSet = new Set(input.itemTextureKeys);
  const missingBallTextures: string[] = [];
  const runtimeBalls: RuntimeBall[] = [];

  for (const id of STANDARD_BALL_IDS) {
    const textureKey = `roria_rpg:${id}`;
    if (!textureSet.has(textureKey)) missingBallTextures.push(textureKey);
    runtimeBalls.push({ id, category: "standard", textureKey });
  }
  for (const id of TYPE_BALL_IDS) {
    const textureKey = `roria_rpg:${id}`;
    if (!textureSet.has(textureKey)) missingBallTextures.push(textureKey);
    runtimeBalls.push({ id, category: "type", textureKey });
  }

  const valid =
    runtimeSpecies.length === TARGET_SPECIES_COUNT &&
    missingDexIds.length === 0 &&
    duplicateDexIds.length === 0 &&
    duplicateIds.length === 0 &&
    invalidReferences.length === 0 &&
    missingRequiredFields.length === 0 &&
    missingBallTextures.length === 0 &&
    runtimeBalls.length === 34;

  return {
    species: runtimeSpecies,
    evolutions: runtimeEvolutions,
    abilities: runtimeAbilities,
    balls: runtimeBalls,
    report: {
      valid,
      speciesCount: runtimeSpecies.length,
      expectedSpeciesCount: TARGET_SPECIES_COUNT,
      missingDexIds,
      duplicateDexIds,
      duplicateIds,
      invalidReferences,
      missingRequiredFields,
      excludedCrossGenEvolutions,
      sourceConflicts,
      sourceGaps,
      ballCount: runtimeBalls.length,
      missingBallTextures,
      generatedPaths: [],
    },
  };
}

export function runDataPipeline(pokeapiDir = DEFAULT_POKEAPI_DB_DIR): DataValidationReport {
  const speciesPath = join(pokeapiDir, "species.json");
  const pokemonPath = join(pokeapiDir, "pokemon.json");
  const evolutionPath = join(pokeapiDir, "evolution.json");
  const itemTexturePath = join(ADDON_ROOT, "resource_pack", "textures", "item_texture.json");

  for (const p of [speciesPath, pokemonPath, evolutionPath, itemTexturePath]) {
    if (!existsSync(p)) {
      throw new Error(`Required raw source file missing: ${p}`);
    }
  }

  const rawSpecies = JSON.parse(readFileSync(speciesPath, "utf-8")) as RawSpecies[];
  const rawPokemon = JSON.parse(readFileSync(pokemonPath, "utf-8")) as RawPokemon[];
  const rawEvolutions = JSON.parse(readFileSync(evolutionPath, "utf-8")) as RawEvolutionChain[];
  const itemTextureJson = JSON.parse(readFileSync(itemTexturePath, "utf-8")) as {
    texture_data: Record<string, unknown>;
  };

  const result = normalizeAndValidateData({
    species: rawSpecies,
    pokemon: rawPokemon,
    evolutions: rawEvolutions,
    itemTextureKeys: Object.keys(itemTextureJson.texture_data ?? {}),
  });

  if (!result.report.valid) {
    throw new Error(`Data validation failed: ${JSON.stringify(result.report, null, 2)}`);
  }

  const normalizedDir = join(ADDON_ROOT, "dist", "normalized");
  const runtimeDataDir = join(ADDON_ROOT, "src", "data");
  const reportPath = join(ADDON_ROOT, "docs", "MILESTONE_1_DATA_VALIDATION_REPORT.json");

  mkdirSync(normalizedDir, { recursive: true });
  mkdirSync(runtimeDataDir, { recursive: true });

  const normalizedPath = join(normalizedDir, "gen1_2_normalized.json");
  writeFileSync(
    normalizedPath,
    JSON.stringify(
      {
        scope: "gen1_2",
        species: result.species,
        evolutions: result.evolutions,
        abilities: result.abilities,
        balls: result.balls,
      },
      null,
      2
    )
  );

  const outputs: Array<[string, unknown]> = [
    [join(runtimeDataDir, "species.json"), result.species],
    [join(runtimeDataDir, "evolutions.json"), result.evolutions],
    [join(runtimeDataDir, "abilities.json"), result.abilities],
    [join(runtimeDataDir, "balls.json"), result.balls],
  ];

  const generatedPaths = [normalizedPath];
  for (const [filePath, data] of outputs) {
    writeFileSync(filePath, JSON.stringify(data, null, 2));
    generatedPaths.push(filePath);
  }

  result.report.generatedPaths = generatedPaths;
  writeFileSync(reportPath, JSON.stringify(result.report, null, 2));

  return result.report;
}

const isDirectRun =
  process.argv[1] !== undefined && import.meta.url === pathToFileURL(process.argv[1]).href;

if (isDirectRun) {
  const report = runDataPipeline();
  console.log(
    `Generated Gen 1-2 data: ${report.speciesCount} species, ${report.ballCount} balls, valid=${report.valid}`
  );
}

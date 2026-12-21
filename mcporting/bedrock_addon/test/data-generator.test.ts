import { describe, it } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import {
  normalizeAndValidateData,
  STANDARD_BALL_IDS,
  TYPE_BALL_IDS,
  TARGET_SPECIES_COUNT,
  type RawSpecies,
  type RawPokemon,
  type RuntimeSpecies,
  type RuntimeBall,
} from "../scripts/generate-data.ts";

const __dirname = dirname(fileURLToPath(import.meta.url));
const ADDON_ROOT = join(__dirname, "..");

function makeSyntheticInput(count = TARGET_SPECIES_COUNT): {
  species: RawSpecies[];
  pokemon: RawPokemon[];
  itemTextureKeys: string[];
} {
  const species: RawSpecies[] = [];
  const pokemon: RawPokemon[] = [];
  for (let dex = 1; dex <= count; dex++) {
    const name = `mon_${dex}`;
    species.push({
      national_dex_id: dex,
      name,
      display_name: `Mon ${dex}`,
      generation: dex <= 151 ? "generation-i" : "generation-ii",
      generation_id: dex <= 151 ? 1 : 2,
      evolution_chain_id: dex,
      evolves_from_species_id: null,
      gender_rate: 4,
      has_gender_differences: false,
      is_baby: false,
      is_legendary: false,
      is_mythical: false,
    });
    pokemon.push({
      pokemon_id: dex,
      national_dex_id: dex,
      name,
      is_default: true,
      height_dm: 10,
      weight_hg: 100,
      base_experience: 64,
      types: ["normal"],
      base_stats: {
        hp: 50,
        attack: 50,
        defense: 50,
        "special-attack": 50,
        "special-defense": 50,
        speed: 50,
      },
      abilities: [{ name: "run-away", is_hidden: false, slot: 1 }],
    });
  }
  const itemTextureKeys = [...STANDARD_BALL_IDS, ...TYPE_BALL_IDS].map((id) => `roria_rpg:${id}`);
  return { species, pokemon, itemTextureKeys };
}

describe("Generated Gen 1-2 runtime data", () => {
  it("contains exactly 251 contiguous species (1..251) with no duplicates", () => {
    const species = JSON.parse(
      readFileSync(join(ADDON_ROOT, "src", "data", "species.json"), "utf-8")
    ) as RuntimeSpecies[];

    assert.equal(species.length, 251);
    const dexSet = new Set(species.map((s) => s.dex));
    const idSet = new Set(species.map((s) => s.id));
    assert.equal(dexSet.size, 251);
    assert.equal(idSet.size, 251);
    for (let dex = 1; dex <= 251; dex++) {
      assert.ok(dexSet.has(dex), `Missing National Dex #${dex}`);
    }
  });

  it("contains 34 Capture Balls (16 standard + 18 type)", () => {
    const balls = JSON.parse(
      readFileSync(join(ADDON_ROOT, "src", "data", "balls.json"), "utf-8")
    ) as RuntimeBall[];

    assert.equal(balls.length, 34);
    assert.equal(balls.filter((b) => b.category === "standard").length, 16);
    assert.equal(balls.filter((b) => b.category === "type").length, 18);
  });
});

describe("Data generator validation logic", () => {
  it("detects duplicate National Dex IDs", () => {
    const base = makeSyntheticInput();
    base.species.push({ ...base.species[24], name: "pikachu_dup" });

    const out = normalizeAndValidateData({
      species: base.species,
      pokemon: base.pokemon,
      evolutions: [],
      itemTextureKeys: base.itemTextureKeys,
    });

    assert.equal(out.report.valid, false);
    assert.deepEqual(out.report.duplicateDexIds, [25]);
  });

  it("detects missing species in 1..251", () => {
    const base = makeSyntheticInput();
    base.species = base.species.filter((s) => s.national_dex_id !== 151);

    const out = normalizeAndValidateData({
      species: base.species,
      pokemon: base.pokemon,
      evolutions: [],
      itemTextureKeys: base.itemTextureKeys,
    });

    assert.equal(out.report.valid, false);
    assert.deepEqual(out.report.missingDexIds, [151]);
  });

  it("excludes cross-generation evolutions and records them explicitly", () => {
    const base = makeSyntheticInput();
    const out = normalizeAndValidateData({
      species: base.species,
      pokemon: base.pokemon,
      evolutions: [
        {
          evolution_chain_id: 1,
          edges: [
            {
              from_species_id: 1,
              from_species_name: "mon_1",
              to_species_id: 2,
              to_species_name: "mon_2",
              requirements: [{ trigger: "level-up", min_level: 16 }],
            },
            {
              from_species_id: 52,
              from_species_name: "mon_52",
              to_species_id: 863,
              to_species_name: "perrserker",
              requirements: [{ trigger: "level-up" }],
            },
          ],
        },
      ],
      itemTextureKeys: base.itemTextureKeys,
    });

    assert.equal(out.report.valid, true);
    assert.equal(out.evolutions.length, 1);
    assert.equal(out.report.excludedCrossGenEvolutions.length, 1);
    assert.equal(out.report.excludedCrossGenEvolutions[0].toDex, 863);
  });
});

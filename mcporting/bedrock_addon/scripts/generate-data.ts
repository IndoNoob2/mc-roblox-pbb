// Script to generate src/data/*.json from PokéAPI + RE data for Gen 1–2
// This is a stub - will be implemented after data source verification
import { writeFileSync } from "fs";
import { join } from "path";

const DATA_DIR = join(__dirname, "..", "src", "data");

const stubData = {
  moves: [],
  abilities: [],
  items: [],
  species: [],
  evolutions: [],
  encounters: [],
  trainers: []
};

Object.entries(stubData).forEach(([key, value]) => {
  const filePath = join(DATA_DIR, `${key}.json`);
  writeFileSync(filePath, JSON.stringify(value, null, 2));
  console.log(`Generated ${filePath}`);
});

console.log("Data generation stub complete. Replace with actual PokéAPI + RE synthesis.");
import { readdirSync, copyFileSync, mkdirSync, existsSync } from "fs";
import { join, dirname } from "path";
import { fileURLToPath } from "url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const srcDir = join(__dirname, "..", "dist");
const destDir = join(__dirname, "..", "behavior_pack", "scripts");

// Ensure destination exists
if (!existsSync(destDir)) {
  mkdirSync(destDir, { recursive: true });
}

// Copy all .js files from dist to behavior_pack/scripts
const files = readdirSync(srcDir).filter(f => f.endsWith(".js"));
files.forEach(file => {
  const src = join(srcDir, file);
  const dest = join(destDir, file);
  copyFileSync(src, dest);
  console.log(`Copied ${file} -> ${dest}`);
});

console.log(`Copied ${files.length} files to behavior_pack/scripts`);
import { readdirSync, copyFileSync, mkdirSync, existsSync } from "fs";
import { join, dirname, relative } from "path";
import { fileURLToPath } from "url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const srcDir = join(__dirname, "..", "dist");
const destDir = join(__dirname, "..", "behavior_pack", "scripts");

if (!existsSync(srcDir)) {
  console.error(`Build output directory not found: ${srcDir}`);
  process.exit(1);
}

function collectJsFiles(dir) {
  const results = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const fullPath = join(dir, entry.name);
    if (entry.isDirectory()) {
      results.push(...collectJsFiles(fullPath));
    } else if (
      entry.isFile() &&
      entry.name.endsWith(".js") &&
      !entry.name.endsWith(".test.js") &&
      !entry.name.endsWith(".spec.js")
    ) {
      results.push(fullPath);
    }
  }
  return results;
}

const files = collectJsFiles(srcDir);
if (files.length === 0) {
  console.error(`No compiled .js files found in ${srcDir}`);
  process.exit(1);
}

for (const src of files) {
  const rel = relative(srcDir, src);
  const dest = join(destDir, rel);
  mkdirSync(dirname(dest), { recursive: true });
  copyFileSync(src, dest);
  console.log(`Copied ${rel} -> ${dest}`);
}

console.log(`Copied ${files.length} file(s) to behavior_pack/scripts`);

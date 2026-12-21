#!/usr/bin/env python3
"""Creates clean V001 vs V002 side-by-side visual comparison sheets for the Stage B Revision Cycle."""

from __future__ import annotations

import sys
from pathlib import Path
from PIL import Image, ImageDraw

PROTO_DIR = Path(r"D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\PROTOTYPES")
OUT_DIR = Path(r"C:\Users\acer nitro 5\.gemini\antigravity\brain\fe7fc4f9-48fd-4d3d-affd-34d5ba579826\v003_previews")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    pairs = [
        ("POKEMON_01", "charizard", "Charizard"),
        ("POKEMON_02", "eevee", "Eevee"),
        ("POKEMON_03", "meowth-galar", "Galarian Meowth"),
    ]
    sheet = Image.new("RGBA", (1024, 980), (20, 24, 34, 255))
    draw = ImageDraw.Draw(sheet)
    draw.text((20, 14), "V002 (Before Fix)  vs  V003 (Anchored Attachments + Smooth Skin Weights - Zero Floating Parts)", fill=(242, 246, 255, 255))

    y = 48
    for slot, cid, label in pairs:
        p1 = PROTO_DIR / slot / "V002" / "PREVIEWS" / f"{cid}_V002_showcase.png"
        p2 = PROTO_DIR / slot / "V003" / "PREVIEWS" / f"{cid}_V003_showcase.png"
        if not (p1.exists() and p2.exists()):
            continue
        im1 = Image.open(p1).convert("RGBA").crop((16, 54, 336, 374)).resize((290, 290))
        im2 = Image.open(p2).convert("RGBA").crop((16, 54, 336, 374)).resize((290, 290))
        im2p = Image.open(p2).convert("RGBA").crop((688, 54, 1008, 374)).resize((290, 290))

        sheet.paste(im1, (24, y))
        sheet.paste(im2, (366, y))
        sheet.paste(im2p, (708, y))

        for txt, tx in ((f"{label} - V002", 30), (f"{label} - V003 FIXED", 372), (f"{label} - V003 POSE", 714)):
            draw.rectangle([tx - 4, y + 6, tx + 205, y + 26], fill=(14, 18, 26, 220))
            draw.text((tx, y + 10), txt, fill=(248, 250, 255, 255))
        y += 308

    out_p = OUT_DIR / "v002_vs_v003_fix_comparison.png"
    sheet.save(out_p, format="PNG", optimize=True)
    print(f"[SAVED] {out_p}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

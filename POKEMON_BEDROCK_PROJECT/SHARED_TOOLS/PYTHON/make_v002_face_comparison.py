#!/usr/bin/env python3
"""Builds a clean side-by-side V001 (Before) vs V002 (After) face & eye comparison sheet."""
from pathlib import Path
from PIL import Image, ImageDraw

PROTO = Path(r"D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\PROTOTYPES")
OUT_DIR = Path(r"C:\Users\acer nitro 5\.gemini\antigravity\brain\fe7fc4f9-48fd-4d3d-affd-34d5ba579826\b2_v002_previews")
OUT_DIR.mkdir(parents=True, exist_ok=True)

ITEMS = [
    ("POKEMON_01", "charmander", "Charmander"),
    ("POKEMON_02", "glaceon", "Glaceon"),
    ("POKEMON_02", "vaporeon", "Vaporeon"),
    ("POKEMON_02", "sylveon", "Sylveon"),
    ("POKEMON_03", "persian-alola", "Alolan Persian"),
]

W_CELL, H_CELL = 240, 240
canvas = Image.new("RGBA", (W_CELL * len(ITEMS), H_CELL * 2 + 76), (20, 24, 34, 255))
draw = ImageDraw.Draw(canvas)
draw.text((16, 14), "B2 Face & Eye Overhaul: V001 (Before - Low-Res Seamed UV) vs V002 (After - 4x Seamless Face UV + Anti-Aliased SDF Eyes)", fill=(242, 246, 255, 255))

for col, (slot, cid, label) in enumerate(ITEMS):
    p_v1 = PROTO / slot / "B2_EVOLUTIONS" / "V001" / "PREVIEWS" / f"{cid}_V001_showcase.png"
    p_v2 = PROTO / slot / "B2_EVOLUTIONS" / "V002" / "PREVIEWS" / f"{cid}_V002_showcase.png"
    x = col * W_CELL
    for row, (pth, tag, col_bg) in enumerate(((p_v1, f"{label} V001 (BEFORE)", (130, 38, 38, 225)), (p_v2, f"{label} V002 (AFTER)", (28, 118, 66, 225)))):
        y = 48 + row * (H_CELL + 14)
        with Image.open(pth) as im:
            # Standard hero panel is at (16, 54, 336, 374); zoom slightly toward head/upper body for clear face view!
            crop = im.crop((32, 62, 304, 334)).resize((W_CELL - 6, H_CELL - 6), Image.Resampling.LANCZOS)
            canvas.paste(crop, (x + 3, y + 3))
        draw.rectangle([x + 8, y + 8, x + W_CELL - 12, y + 28], fill=col_bg)
        draw.text((x + 14, y + 12), tag, fill=(250, 250, 255, 255))

out_path = OUT_DIR / "b2_v001_vs_v002_face_comparison.png"
canvas.save(out_path, format="PNG", optimize=True)
print(f"[SAVED] {out_path}")

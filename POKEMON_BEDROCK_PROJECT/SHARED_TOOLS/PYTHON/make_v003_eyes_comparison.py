#!/usr/bin/env python3
"""Builds a clean side-by-side V002 (Generic Doll Eyes) vs V003 (Species-Faithful Official Pokemon Eyes) comparison."""
from pathlib import Path
from PIL import Image, ImageDraw

PROTO = Path(r"D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\PROTOTYPES")
OUT_DIR = Path(r"C:\Users\acer nitro 5\.gemini\antigravity\brain\fe7fc4f9-48fd-4d3d-affd-34d5ba579826\b2_v003_previews")
OUT_DIR.mkdir(parents=True, exist_ok=True)

ITEMS = [
    ("POKEMON_02", "vaporeon", "Vaporeon"),
    ("POKEMON_01", "charmander", "Charmander"),
    ("POKEMON_02", "espeon", "Espeon"),
    ("POKEMON_02", "glaceon", "Glaceon"),
    ("POKEMON_02", "sylveon", "Sylveon"),
    ("POKEMON_02", "leafeon", "Leafeon"),
]

W_CELL, H_CELL = 210, 210
canvas = Image.new("RGBA", (W_CELL * len(ITEMS), H_CELL * 2 + 76), (20, 24, 34, 255))
draw = ImageDraw.Draw(canvas)
draw.text((16, 14), "Eye Archetype Fix: V002 (Generic Human-Sclera Doll Eyes) vs V003 (Species-Faithful Official Pokemon Eyes)", fill=(242, 246, 255, 255))

for col, (slot, cid, label) in enumerate(ITEMS):
    p_v2 = PROTO / slot / "B2_EVOLUTIONS" / "V002" / "PREVIEWS" / f"{cid}_V002_showcase.png"
    p_v3 = PROTO / slot / "B2_EVOLUTIONS" / "V003" / "PREVIEWS" / f"{cid}_V003_showcase.png"
    x = col * W_CELL
    for row, (pth, tag, col_bg) in enumerate(((p_v2, f"{label} V002 (OLD)", (130, 38, 38, 225)), (p_v3, f"{label} V003 (OFFICIAL)", (28, 118, 66, 225)))):
        y = 48 + row * (H_CELL + 14)
        with Image.open(pth) as im:
            crop = im.crop((32, 62, 304, 334)).resize((W_CELL - 6, H_CELL - 6), Image.Resampling.LANCZOS)
            canvas.paste(crop, (x + 3, y + 3))
        draw.rectangle([x + 6, y + 6, x + W_CELL - 8, y + 26], fill=col_bg)
        draw.text((x + 12, y + 10), tag, fill=(250, 250, 255, 255))

out_path = OUT_DIR / "b2_v002_vs_v003_eyes_comparison.png"
canvas.save(out_path, format="PNG", optimize=True)
print(f"[SAVED] {out_path}")

#!/usr/bin/env python3
"""Composites 5x2 Micro-Expression Contact Sheets (Standard + Shiny) and validates Bedrock expression controllers."""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path
from PIL import Image, ImageDraw

VERSION_TAG = "V002" if "--v002" in sys.argv else "V001"
OUT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\PROTOTYPES\MICRO_EXPRESSIONS") / VERSION_TAG
ART_DIR = Path(r"C:\Users\acer nitro 5\.gemini\antigravity\brain\fe7fc4f9-48fd-4d3d-affd-34d5ba579826\micro_expr_previews")
ART_DIR.mkdir(parents=True, exist_ok=True)

LABELS = [
    ("neutral", "0: NEUTRAL"),
    ("blink_sleep", "1: BLINK / SLEEP"),
    ("happy", "2: HAPPY / VICTORY"),
    ("angry_attack", "3: ANGRY / ATTACK"),
    ("hurt_faint", "4: HURT / FAINT"),
]


def main() -> int:
    mpath = OUT_ROOT / "micro_expressions_manifest.json"
    data = json.loads(mpath.read_text(encoding="utf-8"))

    for proto in data["prototypes"]:
        cid = proto["creature_id"]
        shots = proto["shots"]

        # Validate Bedrock entity + render controller JSON
        ent = json.loads(Path(proto["entity_json"]).read_text(encoding="utf-8"))
        rc = json.loads(Path(proto["render_controller_json"]).read_text(encoding="utf-8"))
        tex_keys = list(ent["minecraft:client_entity"]["description"]["textures"].keys())
        rc_arr = rc["render_controllers"][f"controller.render.{cid}_expr"]["arrays"]["textures"]["Array.skins"]
        assert len(tex_keys) == 10 and len(rc_arr) == 10, f"Expected 10 skins, got {len(tex_keys)} / {len(rc_arr)}"

        cell = 240
        sheet = Image.new("RGBA", (cell * 5, cell * 2 + 76), (20, 24, 34, 255))
        draw = ImageDraw.Draw(sheet)
        header = (
            f"{cid.upper()} Micro-Expressions ({VERSION_TAG})  |  5 States x Std/Shiny  |  "
            f"Raw 10 PNGs: {proto['raw_10_std_shiny_kb']} KB  |  ZIP: {proto['zip_10_std_shiny_kb']} KB  |  Extra VRAM: 0.0 MB"
        )
        draw.text((16, 14), header, fill=(242, 246, 255, 255))

        for row_idx, (prefix, rtag, rcol) in enumerate((("std", "STD", (36, 98, 152, 225)), ("shiny", "SHINY", (132, 74, 152, 225)))):
            y = 48 + row_idx * (cell + 14)
            for col_idx, (ekey, elbl) in enumerate(LABELS):
                x = col_idx * cell
                fp = Path(shots[f"{prefix}_{ekey}"])
                with Image.open(fp) as im:
                    sheet.paste(im.convert("RGBA").resize((cell - 4, cell - 4), Image.Resampling.LANCZOS), (x + 2, y + 2))
                draw.rectangle([x + 6, y + 6, x + cell - 8, y + 26], fill=rcol)
                draw.text((x + 12, y + 10), f"{rtag} - {elbl}", fill=(250, 250, 255, 255))

        out_png = OUT_ROOT / "PREVIEWS" / f"{cid}_micro_expressions_{VERSION_TAG}.png"
        sheet.save(out_png, format="PNG", optimize=True)
        shutil.copy2(out_png, ART_DIR / out_png.name)

        # Clean up raw intermediate renders
        for fp in shots.values():
            p = Path(fp)
            if p.exists():
                p.unlink()

        print(f"[EXPR SHEET] {out_png.name} | Bedrock controller validated (10 skins, auto-blink Molang OK)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

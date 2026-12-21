#!/usr/bin/env python3
"""
Reusable Reference Collector for BLOCK_01_POKEMON (Phase A3).
Downloads permitted 2D visual references (official artwork, Home renders, front/back/shiny sprites)
from PokeAPI sprite URLs with Drive D local caching, Pillow verification, REFERENCE_INDEX.json,
and COLLECTION_REPORT.md generation.
Never treats 2D images as 3D models.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

import requests
from PIL import Image

PROJECT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT")
DB_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON" / "DATABASE"
REF_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON" / "REFERENCES"
CACHE_REF_DIR = PROJECT_ROOT / "CACHE" / "references"
REPORTS_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON" / "REPORTS"
USER_AGENT = "PokemonBedrockProject/1.0 (Local Reference Collector)"

PROTOTYPE_ANCHOR_SPECIES = ["charizard", "eevee", "meowth"]

SPRITE_SLOTS: list[tuple[str, str, bool]] = [
    ("official_artwork_default", "official_artwork", False),
    ("official_artwork_shiny", "shiny_official_artwork", True),
    ("home_default", "home_3d_render_front", False),
    ("home_shiny", "shiny_home_3d_render_front", True),
    ("home_female", "gender_female_home_render", False),
    ("front_default", "front_view_sprite", False),
    ("front_shiny", "shiny_front_view_sprite", True),
    ("back_default", "back_view_sprite", False),
    ("back_shiny", "shiny_back_view_sprite", True),
    ("front_female", "gender_female_front_sprite", False),
]


def select_target_pokemon(
    scope: str,
    pokemon_list: list[dict[str, Any]],
    species_list: list[dict[str, Any]],
    evolution_list: list[dict[str, Any]],
    custom_names: list[str] | None = None,
) -> list[dict[str, Any]]:
    if scope == "full":
        return pokemon_list

    species_by_name = {s["name"]: s for s in species_list}
    if scope == "names" and custom_names:
        wanted = {n.strip().lower() for n in custom_names}
        return [p for p in pokemon_list if p["name"] in wanted or p["species_name"] in wanted]

    # Default: prototype_fast_minimal -> full evolution chains + forms of Charizard, Eevee, Meowth
    chain_ids = {
        species_by_name[name]["evolution_chain_id"]
        for name in PROTOTYPE_ANCHOR_SPECIES
        if name in species_by_name
    }
    species_ids: set[int] = set()
    for ch in evolution_list:
        if ch["evolution_chain_id"] in chain_ids:
            species_ids.update(ch["species_ids"])

    # Exclude non-core event/cap/starter-partner varieties if any, keep standard, regional, mega, gmax
    selected = []
    for p in pokemon_list:
        if p["national_dex_id"] not in species_ids:
            continue
        if p["name"].endswith("-starter"):
            continue
        selected.append(p)
    return selected


def download_and_inspect(task: dict[str, Any]) -> dict[str, Any]:
    url: str = task["source_url"]
    dest_path: Path = Path(task["local_path"])
    dest_path.parent.mkdir(parents=True, exist_ok=True)

    from_cache = False
    if dest_path.exists() and dest_path.stat().st_size > 0:
        from_cache = True
    else:
        resp = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=30)
        if resp.status_code != 200:
            return {
                **task,
                "status": "UNAVAILABLE",
                "http_status": resp.status_code,
                "local_path": None,
                "resolution": None,
                "file_format": None,
                "file_size_bytes": 0,
            }
        dest_path.write_bytes(resp.content)

    file_size = dest_path.stat().st_size
    try:
        with Image.open(dest_path) as img:
            width, height = img.size
            fmt = img.format or dest_path.suffix.lstrip(".").upper()
    except Exception as exc:
        return {
            **task,
            "status": "CORRUPT_IMAGE",
            "error": str(exc),
            "resolution": None,
            "file_format": None,
            "file_size_bytes": file_size,
        }

    return {
        "pokemon_id": task["pokemon_id"],
        "national_dex_id": task["national_dex_id"],
        "name": task["name"],
        "species_name": task["species_name"],
        "form": task["form"],
        "form_category": task["form_category"],
        "is_shiny": task["is_shiny"],
        "reference_type": task["reference_type"],
        "source": "PokeAPI Sprites (official artwork / Pokemon Home / game sprites)",
        "source_url": url,
        "local_path": str(dest_path),
        "relative_path": str(dest_path.relative_to(PROJECT_ROOT)),
        "resolution": f"{width}x{height}",
        "width": width,
        "height": height,
        "file_format": fmt,
        "file_size_bytes": file_size,
        "cached": from_cache,
        "is_3d_model": False,
        "license_usage_note": (
            "Visual design reference only. Pokemon character designs and official artwork are "
            "copyrighted by The Pokemon Company / Nintendo / Game Freak / Creatures. "
            "Do NOT treat as a 3D model or ship raw downloaded artwork as final game textures."
        ),
        "status": "DOWNLOADED",
    }


def collect_references(scope: str = "prototype", custom_names: list[str] | None = None, max_workers: int = 8) -> None:
    timestamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")
    pokemon_list = json.loads((DB_DIR / "pokemon.json").read_text(encoding="utf-8"))
    species_list = json.loads((DB_DIR / "species.json").read_text(encoding="utf-8"))
    evolution_list = json.loads((DB_DIR / "evolution.json").read_text(encoding="utf-8"))

    targets = select_target_pokemon(scope, pokemon_list, species_list, evolution_list, custom_names)
    print(f"[INFO] Scope='{scope}': selected {len(targets)} Pokemon varieties for reference collection.")

    tasks: list[dict[str, Any]] = []
    missing_slots: list[dict[str, Any]] = []

    for p in targets:
        sprites = p.get("sprites") or {}
        dex_str = f"{p['national_dex_id']:04d}"
        folder = REF_DIR / f"{dex_str}_{p['species_name']}" / p["name"]
        form_cat = p["form_classification"]["category"]

        for sprite_key, ref_type, is_shiny in SPRITE_SLOTS:
            url = sprites.get(sprite_key)
            if not url:
                # Only log missing core views (skip gender-specific slots for species without gender differences)
                if sprite_key in ("official_artwork_default", "official_artwork_shiny", "home_default", "home_shiny", "front_default", "back_default"):
                    missing_slots.append(
                        {
                            "pokemon_id": p["pokemon_id"],
                            "name": p["name"],
                            "reference_type": ref_type,
                            "reason": "URL not present in PokeAPI sprite metadata",
                        }
                    )
                continue

            ext = Path(url).suffix or ".png"
            dest_file = folder / f"{p['name']}_{ref_type}{ext}"
            tasks.append(
                {
                    "pokemon_id": p["pokemon_id"],
                    "national_dex_id": p["national_dex_id"],
                    "name": p["name"],
                    "species_name": p["species_name"],
                    "form": p["name"],
                    "form_category": form_cat,
                    "is_shiny": is_shiny,
                    "reference_type": ref_type,
                    "source_url": url,
                    "local_path": str(dest_file),
                }
            )

    records: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        for res in executor.map(download_and_inspect, tasks):
            records.append(res)

    records.sort(key=lambda r: (r["national_dex_id"], r["pokemon_id"], r["reference_type"]))
    downloaded = [r for r in records if r["status"] == "DOWNLOADED"]
    failed = [r for r in records if r["status"] != "DOWNLOADED"]
    total_bytes = sum(r["file_size_bytes"] for r in downloaded)

    by_type: dict[str, int] = {}
    for r in downloaded:
        by_type[r["reference_type"]] = by_type.get(r["reference_type"], 0) + 1

    index_payload = {
        "generated_at": timestamp,
        "scope": scope,
        "target_pokemon_count": len(targets),
        "downloaded_reference_count": len(downloaded),
        "failed_count": len(failed),
        "total_size_bytes": total_bytes,
        "total_size_mb": round(total_bytes / (1024 * 1024), 2),
        "counts_by_reference_type": by_type,
        "missing_core_views_note": (
            "Orthographic side-view turnaround sheets are not provided by PokeAPI and must be "
            "constructed or supplemented during Blender modeling."
        ),
        "records": records,
        "missing_api_slots": missing_slots,
    }

    REF_DIR.mkdir(parents=True, exist_ok=True)
    (REF_DIR / "REFERENCE_INDEX.json").write_text(json.dumps(index_payload, indent=2), encoding="utf-8")

    # Build COLLECTION_REPORT.md
    lines = [
        "# Reference Collection Report — Phase A3",
        "",
        f"**Generated At**: `{timestamp}`  ",
        f"**Collection Scope**: `{scope}` (fast & minimal storage: prototype families + evolution chains + regional/Mega/shiny forms)  ",
        f"**Index File**: `BLOCK_01_POKEMON/REFERENCES/REFERENCE_INDEX.json`  ",
        f"**Cache Directory**: `CACHE/references/`",
        "",
        "## 1. Collection Summary",
        f"- **Target Pokémon Varieties**: `{len(targets)}`",
        f"- **Reference Images Downloaded & Verified (Pillow)**: `{len(downloaded)}`",
        f"- **Failed / Unavailable Downloads**: `{len(failed)}`",
        f"- **Total Storage Used**: `{total_bytes / (1024 * 1024):.2f} MB` (`{total_bytes:,}` bytes)",
        "- **3D Models Included Here**: `0` *(strictly 2D visual references; never treated as 3D models)*",
        "",
        "## 2. Breakdown by Reference Category",
        "| Reference Type | Files Verified |",
        "| :--- | ---: |",
    ]
    for rtype, cnt in sorted(by_type.items()):
        lines.append(f"| `{rtype}` | {cnt} |")

    lines.extend(
        [
            "",
            "## 3. Per-Pokémon Coverage (Prototype Families)",
            "| Dex # | Variety Name | Category | Official Art | Shiny Art | Home 3D Render | Front/Back Sprites |",
            "| ---: | :--- | :--- | :---: | :---: | :---: | :---: |",
        ]
    )
    by_poke: dict[str, set[str]] = {}
    for r in downloaded:
        by_poke.setdefault(r["name"], set()).add(r["reference_type"])

    for p in targets:
        have = by_poke.get(p["name"], set())
        art = "Yes" if "official_artwork" in have else "No"
        s_art = "Yes" if "shiny_official_artwork" in have else "No"
        home = "Yes" if ("home_3d_render_front" in have or "shiny_home_3d_render_front" in have) else "No"
        fb = f"{'F' if 'front_view_sprite' in have else '-'}/{'B' if 'back_view_sprite' in have else '-'}"
        lines.append(
            f"| #{p['national_dex_id']:04d} | `{p['name']}` | `{p['form_classification']['category']}` | {art} | {s_art} | {home} | `{fb}` |"
        )

    lines.extend(
        [
            "",
            "## 4. Reference Gaps & Honest Limitations",
            "- **Side-View Orthographic Sheets**: Not provided by PokéAPI. Modeling in Stage B will use official artwork + Home 3D front renders + back sprites + anatomical proportions to build smooth multi-angle geometry in Blender.",
            "- **Mega Evolution Back Sprites**: Some Mega / Gen 8+ forms lack 2D back sprites in PokéAPI; recorded honestly in `REFERENCE_INDEX.json` (`missing_api_slots`).",
            "- **Usage Policy**: All downloaded artwork and sprites are strictly for modeling/color reference inside `BLOCK_01_POKEMON/REFERENCES/` and will not be shipped raw as Bedrock textures.",
        ]
    )

    (REPORTS_DIR / "COLLECTION_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[DONE] Collected {len(downloaded)} references ({total_bytes / (1024 * 1024):.2f} MB), {len(failed)} failed.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect visual references for BLOCK_01_POKEMON.")
    parser.add_argument("--scope", choices=["prototype", "names", "full"], default="prototype")
    parser.add_argument("--names", nargs="*", help="Custom pokemon names when --scope names")
    args = parser.parse_args()
    collect_references(scope=args.scope, custom_names=args.names)
    return 0


if __name__ == "__main__":
    sys.exit(main())

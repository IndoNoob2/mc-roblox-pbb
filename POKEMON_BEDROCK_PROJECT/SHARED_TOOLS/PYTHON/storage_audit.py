#!/usr/bin/env python3
"""
Phase A — Read-Only Storage & Duplication Audit for D:\POKEMON_BEDROCK_PROJECT.
Measures actual bytes across all required categories, detects SHA-256 duplicates,
analyzes PokeAPI database counts for reuse modeling, and outputs JSON + Markdown reports.
Does NOT delete, move, or modify any existing project assets.
"""

from __future__ import annotations

import datetime
import hashlib
import json
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT")
BLOCK_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON"
DB_DIR = BLOCK_DIR / "DATABASE"
OPT_DIR = BLOCK_DIR / "OPTIMIZATION_REPORTS"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def categorize_path(rel_parts: tuple[str, ...]) -> str:
    top = rel_parts[0] if rel_parts else ""
    sub = rel_parts[1] if len(rel_parts) > 1 else ""
    if top == "CACHE":
        return "Cache"
    if top == "TEMP":
        return "Temporary files"
    if top == "BACKUPS":
        return "Backups"
    if top == "BLOCK_01_POKEMON":
        if sub == "DATABASE":
            return "Database"
        if sub in ("MODELS", "MASTER_ASSETS"):
            return "Master models"
        if sub in ("CONVERTED_ASSETS", "GAME_READY_ASSETS"):
            return "Game-ready models"
        if sub == "TEXTURES":
            return "Textures"
        if sub == "ANIMATIONS":
            return "Animations"
        if sub == "RIGS":
            return "Rigs"
        if sub == "REFERENCES":
            return "References (2D visual)"
        if sub in ("REPORTS", "QUALITY_ASSURANCE", "OPTIMIZATION_REPORTS"):
            return "Reports & QA"
        if sub == "PROTOTYPES":
            return "Prototypes"
        if sub == "MASS_PRODUCTION":
            return "Runtime package"
    if top in ("PROJECT_CONFIG", "SHARED_TOOLS", "LOGS"):
        return "Config, Scripts & Logs"
    return "Root Docs & Other"


def run_storage_audit() -> dict[str, Any]:
    timestamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")

    required_categories = [
        "Master models",
        "Game-ready models",
        "Textures",
        "Animations",
        "Rigs",
        "Database",
        "Cache",
        "Temporary files",
        "Backups",
        "Runtime package",
    ]
    extra_categories = [
        "References (2D visual)",
        "Reports & QA",
        "Config, Scripts & Logs",
        "Prototypes",
        "Root Docs & Other",
    ]

    cat_stats: dict[str, dict[str, int]] = {
        c: {"files": 0, "bytes": 0} for c in required_categories + extra_categories
    }

    hash_map: dict[str, list[dict[str, Any]]] = {}
    total_files = 0
    total_bytes = 0
    largest_files: list[dict[str, Any]] = []

    for p in PROJECT_ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(PROJECT_ROOT)
        size = p.stat().st_size
        cat = categorize_path(rel.parts)
        cat_stats.setdefault(cat, {"files": 0, "bytes": 0})
        cat_stats[cat]["files"] += 1
        cat_stats[cat]["bytes"] += size
        total_files += 1
        total_bytes += size

        digest = sha256_file(p)
        entry = {"relative_path": str(rel), "bytes": size, "category": cat}
        hash_map.setdefault(digest, []).append(entry)
        largest_files.append(entry)

    largest_files.sort(key=lambda x: x["bytes"], reverse=True)

    dup_groups = []
    wasted_dup_bytes = 0
    for digest, entries in hash_map.items():
        if len(entries) > 1:
            size_each = entries[0]["bytes"]
            waste = size_each * (len(entries) - 1)
            wasted_dup_bytes += waste
            dup_groups.append(
                {
                    "sha256": digest[:16],
                    "count": len(entries),
                    "bytes_each": size_each,
                    "wasted_bytes": waste,
                    "paths": [e["relative_path"] for e in entries],
                }
            )
    dup_groups.sort(key=lambda x: x["wasted_bytes"], reverse=True)

    # Database reuse analysis (actual counts from PokeAPI DB)
    db_index = json.loads((DB_DIR / "database_index.json").read_text(encoding="utf-8"))
    pokemon_list = json.loads((DB_DIR / "pokemon.json").read_text(encoding="utf-8"))

    counts = db_index["counts"]
    n_species = counts["species"]  # 1025
    n_varieties = counts["pokemon_entries"]  # 1351
    n_chains = counts["evolution_chains"]  # 540
    n_shiny = counts["pokemon_with_shiny_reference"]  # 1347
    n_mega = counts["mega_pokemon_entries"]  # 97
    n_regional = counts["regional_pokemon_entries"]  # 60
    n_gmax = counts["gigantamax_pokemon_entries"]  # 34

    # Count distinct non-standard forms that genuinely need unique vs shared geometry
    alt_non_default = n_varieties - n_species  # 326 alternate varieties
    # Estimate ~25% of non-mega/non-gmax alternate forms are color/minor-part variants sharing base geometry
    other_alt = max(0, alt_non_default - n_mega - n_regional - n_gmax)

    report_data = {
        "audited_at": timestamp,
        "project_root": str(PROJECT_ROOT),
        "actual_disk_usage": {
            "total_files": total_files,
            "total_bytes": total_bytes,
            "total_mb": round(total_bytes / (1024 * 1024), 2),
            "by_category": {
                k: {
                    "files": v["files"],
                    "bytes": v["bytes"],
                    "mb": round(v["bytes"] / (1024 * 1024), 2),
                }
                for k, v in cat_stats.items()
            },
        },
        "duplication_audit": {
            "duplicate_groups_count": len(dup_groups),
            "wasted_bytes": wasted_dup_bytes,
            "wasted_mb": round(wasted_dup_bytes / (1024 * 1024), 2),
            "top_duplicate_groups": dup_groups[:15],
        },
        "largest_files_top10": largest_files[:10],
        "database_reuse_profile": {
            "species": n_species,
            "varieties": n_varieties,
            "evolution_chains": n_chains,
            "shiny_variants": n_shiny,
            "total_playable_appearances_including_shiny": n_varieties + n_shiny,
            "mega_varieties": n_mega,
            "regional_varieties": n_regional,
            "gigantamax_varieties": n_gmax,
            "other_alternate_varieties": other_alt,
        },
    }

    OPT_DIR.mkdir(parents=True, exist_ok=True)
    (OPT_DIR / "phase_a_storage_audit.json").write_text(json.dumps(report_data, indent=2), encoding="utf-8")

    print(f"TOTAL_FILES={total_files} TOTAL_MB={report_data['actual_disk_usage']['total_mb']}")
    print(f"DUP_GROUPS={len(dup_groups)} WASTED_MB={report_data['duplication_audit']['wasted_mb']}")
    for c in required_categories + extra_categories:
        st = cat_stats[c]
        if st["files"] > 0 or c in required_categories:
            print(f"CAT | {c:24s} | files={st['files']:4d} | MB={st['bytes']/(1024*1024):7.2f}")
    print("TOP_FILES:")
    for lf in largest_files[:6]:
        print(f"  {lf['bytes']/(1024*1024):6.2f} MB | {lf['relative_path']}")
    return report_data


if __name__ == "__main__":
    run_storage_audit()
    sys.exit(0)

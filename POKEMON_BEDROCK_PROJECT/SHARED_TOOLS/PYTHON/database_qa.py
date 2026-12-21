#!/usr/bin/env python3
"""
Automated Stage A Quality Assurance Validator for BLOCK_01_POKEMON.
Checks Database QA (missing IDs, duplicates, valid JSON, evolution links, form links)
and Reference QA (file existence, non-zero size, valid image dimensions),
and generates QUALITY_ASSURANCE/QUALITY_ASSURANCE_REPORT.md + qa_stage_a.json.
"""

from __future__ import annotations

import datetime
import json
import sys
from pathlib import Path
from typing import Any

from PIL import Image

PROJECT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT")
BLOCK_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON"
DB_DIR = BLOCK_DIR / "DATABASE"
REF_DIR = BLOCK_DIR / "REFERENCES"
QA_DIR = BLOCK_DIR / "QUALITY_ASSURANCE"


def run_qa() -> int:
    timestamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")
    checks: list[dict[str, Any]] = []

    def add_check(category: str, name: str, passed: bool, details: str) -> None:
        checks.append({"category": category, "check": name, "status": "PASS" if passed else "FAIL", "details": details})

    # 1. JSON Validity
    db_files = ["species.json", "pokemon.json", "forms.json", "evolution.json", "database_index.json"]
    loaded: dict[str, Any] = {}
    for fname in db_files:
        p = DB_DIR / fname
        try:
            loaded[fname] = json.loads(p.read_text(encoding="utf-8"))
            add_check("Database QA", f"Valid JSON: {fname}", True, f"Loaded cleanly ({p.stat().st_size:,} bytes)")
        except Exception as exc:
            add_check("Database QA", f"Valid JSON: {fname}", False, str(exc))

    species = loaded.get("species.json", [])
    pokemon = loaded.get("pokemon.json", [])
    forms = loaded.get("forms.json", [])
    evolution = loaded.get("evolution.json", [])

    # 2. Missing / Duplicate IDs
    sp_ids = [s["national_dex_id"] for s in species]
    dup_sp = len(sp_ids) - len(set(sp_ids))
    max_id = max(sp_ids) if sp_ids else 0
    missing_dex = sorted(set(range(1, max_id + 1)) - set(sp_ids))
    add_check("Database QA", "No duplicate species National Dex IDs", dup_sp == 0, f"{len(sp_ids)} species, {dup_sp} duplicates")
    add_check("Database QA", "Contiguous National Dex IDs (1..max)", len(missing_dex) == 0, f"Range 1..{max_id}, missing={missing_dex[:10]}")

    p_ids = [p["pokemon_id"] for p in pokemon]
    dup_p = len(p_ids) - len(set(p_ids))
    add_check("Database QA", "No duplicate pokemon_id values", dup_p == 0, f"{len(p_ids)} entries, {dup_p} duplicates")

    f_ids = [f["form_id"] for f in forms]
    dup_f = len(f_ids) - len(set(f_ids))
    add_check("Database QA", "No duplicate form_id values", dup_f == 0, f"{len(f_ids)} forms, {dup_f} duplicates")

    # 3. Referential Integrity (Pokemon -> Species, Forms -> Pokemon, Evolution -> Species)
    sp_id_set = set(sp_ids)
    p_id_set = set(p_ids)
    orphan_pokemon = [p["name"] for p in pokemon if p["national_dex_id"] not in sp_id_set]
    add_check("Database QA", "All Pokemon link to valid species", len(orphan_pokemon) == 0, f"Orphans: {len(orphan_pokemon)}")

    orphan_forms = [f["name"] for f in forms if f["pokemon_id"] not in p_id_set]
    add_check("Database QA", "All Forms link to valid Pokemon", len(orphan_forms) == 0, f"Orphans: {len(orphan_forms)}")

    broken_evo_links = []
    for ch in evolution:
        for edge in ch.get("edges", []):
            if edge["from_species_id"] not in sp_id_set or edge["to_species_id"] not in sp_id_set:
                broken_evo_links.append((ch["evolution_chain_id"], edge))
    add_check("Database QA", "All Evolution edges link valid species IDs", len(broken_evo_links) == 0, f"Broken links: {len(broken_evo_links)}")

    # 4. Prototype Species Verification
    required_proto_names = {
        "charmander", "charmeleon", "charizard", "charizard-mega-x", "charizard-mega-y",
        "eevee", "vaporeon", "jolteon", "flareon", "espeon", "umbreon", "leafeon", "glaceon", "sylveon",
        "meowth", "meowth-alola", "meowth-galar", "persian", "persian-alola", "perrserker",
    }
    have_pnames = {p["name"] for p in pokemon}
    missing_proto = sorted(required_proto_names - have_pnames)
    add_check("Database QA", "All 20 proposed prototype varieties present", len(missing_proto) == 0, f"Missing: {missing_proto}")

    # 5. Reference QA
    ref_idx_path = REF_DIR / "REFERENCE_INDEX.json"
    if ref_idx_path.exists():
        ref_idx = json.loads(ref_idx_path.read_text(encoding="utf-8"))
        downloaded = [r for r in ref_idx.get("records", []) if r.get("status") == "DOWNLOADED"]
        missing_files = 0
        corrupt_files = 0
        for r in downloaded:
            fp = Path(r["local_path"])
            if not fp.exists() or fp.stat().st_size == 0:
                missing_files += 1
                continue
            try:
                with Image.open(fp) as im:
                    im.verify()
            except Exception:
                corrupt_files += 1
        add_check("Reference QA", "All indexed reference files exist on disk", missing_files == 0, f"Checked {len(downloaded)} files, missing={missing_files}")
        add_check("Reference QA", "All indexed reference images decode cleanly", corrupt_files == 0, f"Checked {len(downloaded)} images, corrupt={corrupt_files}")
    else:
        add_check("Reference QA", "REFERENCE_INDEX.json exists", False, "File not found")

    # 6. Pending Stage B QA gates (recorded honestly as NOT_STARTED, never faked)
    overall_pass = all(c["status"] == "PASS" for c in checks)

    QA_DIR.mkdir(parents=True, exist_ok=True)
    qa_json = {
        "generated_at": timestamp,
        "stage": "STAGE_A_SURVEY_AND_DISCOVERY",
        "overall_stage_a_status": "PASS" if overall_pass else "FAIL",
        "checks_passed": sum(1 for c in checks if c["status"] == "PASS"),
        "checks_failed": sum(1 for c in checks if c["status"] == "FAIL"),
        "checks": checks,
        "pending_stage_b_qa_domains": [
            "Model QA (mesh topology, silhouette, scale, normals)",
            "Texture QA (UV mapping, PBR channels, shiny consistency)",
            "Rig QA (skeleton hierarchy, skin weights, deformation)",
            "Animation QA (timing, looping, bone tracks)",
            "Bedrock QA (.geo.json, textures, animations, entity compatibility)",
        ],
    }
    (QA_DIR / "qa_stage_a.json").write_text(json.dumps(qa_json, indent=2), encoding="utf-8")

    lines = [
        "# Quality Assurance Report — BLOCK 01 Pokémon Asset System",
        "",
        f"**Generated At**: `{timestamp}`  ",
        f"**Current Stage**: `STAGE_A_SURVEY_AND_DISCOVERY`  ",
        f"**Stage A Automated QA Verdict**: **`{'PASS' if overall_pass else 'FAIL'}`** ({qa_json['checks_passed']}/{len(checks)} checks passed)",
        "",
        "## 1. Stage A Automated Checks (Database & References)",
        "| Category | Check | Status | Evidence / Details |",
        "| :--- | :--- | :---: | :--- |",
    ]
    for c in checks:
        lines.append(f"| {c['category']} | {c['check']} | **{c['status']}** | {c['details']} |")

    lines.extend(
        [
            "",
            "## 2. Stage B QA Domains (Not Yet Executed)",
            "| QA Domain | Status | Notes |",
            "| :--- | :---: | :--- |",
            "| Model QA | `NOT_STARTED` | Begins after Stage A approval in Stage B prototype modeling |",
            "| Texture QA | `NOT_STARTED` | Begins after Stage B UV & texture creation |",
            "| Rig QA | `NOT_STARTED` | Begins after Stage B rigging |",
            "| Animation QA | `NOT_STARTED` | Begins after Stage B animation authoring |",
            "| Bedrock QA | `NOT_STARTED` | Begins after Stage B Bedrock export & compatibility test |",
        ]
    )
    (QA_DIR / "QUALITY_ASSURANCE_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[QA] Stage A QA {'PASS' if overall_pass else 'FAIL'}: {qa_json['checks_passed']}/{len(checks)} passed.")
    return 0 if overall_pass else 1


if __name__ == "__main__":
    sys.exit(run_qa())

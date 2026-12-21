#!/usr/bin/env python3
"""
Reusable Minecraft Bedrock Resource Pack Packager & Validator.
Generates manifest.json (format_version 2, fresh UUIDs, PBR capability) + pack_icon.png
inside RUNTIME_PACKAGE/resource_pack/, validates every JSON & texture reference, verifies
zero master .blend leakage, and builds CONVERTED_ASSETS/pokemon_block01_prototypes_rp.mcpack.
"""

from __future__ import annotations

import datetime
import json
import sys
import uuid
import zipfile
from pathlib import Path

from PIL import Image, ImageDraw

PROJECT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT")
BLOCK_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON"
RUNTIME_RP = BLOCK_DIR / "RUNTIME_PACKAGE" / "resource_pack"
CONVERTED_DIR = BLOCK_DIR / "CONVERTED_ASSETS"
PROTO_DIR = BLOCK_DIR / "PROTOTYPES"


def ensure_manifest() -> dict:
    mpath = RUNTIME_RP / "manifest.json"
    if mpath.exists():
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        # Preserve existing UUIDs so re-packaging stays idempotent!
        header_uuid = manifest["header"]["uuid"]
        mod_uuid = manifest["modules"][0]["uuid"]
    else:
        header_uuid = str(uuid.uuid4())
        mod_uuid = str(uuid.uuid4())

    manifest = {
        "format_version": 2,
        "header": {
            "name": "Block 01 Pokemon Prototypes (Stylized Smooth 3D)",
            "description": "Stage B Prototype Resource Pack: 20 smooth poly_mesh Pokemon varieties + 20 Shiny variants (Charizard, Eevee, Meowth families).",
            "uuid": header_uuid,
            "version": [1, 0, 0],
            "min_engine_version": [1, 21, 0],
        },
        "modules": [
            {
                "description": "Smooth poly_mesh Pokemon entity models, 512x512 painted textures, selective MER PBR sets, rigs & animations.",
                "type": "resources",
                "uuid": mod_uuid,
                "version": [1, 0, 0],
            }
        ],
        "capabilities": ["pbr"],
    }
    mpath.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest


def ensure_pack_icon() -> Path:
    icon_path = RUNTIME_RP / "pack_icon.png"
    # Build a crisp 256x256 2x2 mosaic icon from Charizard, Eevee, Meowth & Umbreon showcases!
    icon = Image.new("RGBA", (256, 256), (26, 36, 52, 255))
    sources = [
        PROTO_DIR / "POKEMON_01" / "V003" / "PREVIEWS" / "charizard_V003_showcase.png",
        PROTO_DIR / "POKEMON_02" / "V003" / "PREVIEWS" / "eevee_V003_showcase.png",
        PROTO_DIR / "POKEMON_03" / "V003" / "PREVIEWS" / "meowth_V003_showcase.png",
        PROTO_DIR / "POKEMON_02" / "B2_EVOLUTIONS" / "V001" / "PREVIEWS" / "umbreon_V001_showcase.png",
    ]
    slots = [(0, 0), (128, 0), (0, 128), (128, 128)]
    for src, (px, py) in zip(sources, slots):
        if src.exists():
            with Image.open(src) as im:
                # Crop standard hero panel (16, 54, 336, 374)
                crop = im.crop((16, 54, 336, 374)).resize((128, 128), Image.Resampling.LANCZOS)
                icon.paste(crop, (px, py))
    draw = ImageDraw.Draw(icon)
    draw.line([(128, 0), (128, 256)], fill=(18, 24, 34, 255), width=2)
    draw.line([(0, 128), (256, 128)], fill=(18, 24, 34, 255), width=2)
    draw.rectangle([0, 0, 255, 255], outline=(245, 210, 88, 255), width=3)
    icon.save(icon_path, format="PNG", optimize=True)
    return icon_path


def validate_and_package() -> dict:
    RUNTIME_RP.mkdir(parents=True, exist_ok=True)
    CONVERTED_DIR.mkdir(parents=True, exist_ok=True)

    manifest = ensure_manifest()
    ensure_pack_icon()

    all_files = sorted(p for p in RUNTIME_RP.rglob("*") if p.is_file())
    json_count = 0
    png_count = 0
    errors: list[str] = []

    for fp in all_files:
        rel = fp.relative_to(RUNTIME_RP).as_posix()
        if fp.suffix.lower() == ".blend":
            errors.append(f"Master .blend leaked into runtime pack: {rel}")
        elif fp.suffix.lower() == ".json":
            try:
                data = json.loads(fp.read_text(encoding="utf-8"))
                json_count += 1
                # Validate entity texture references exist
                if rel.startswith("entity/") and rel.endswith(".entity.json"):
                    desc = data["minecraft:client_entity"]["description"]
                    for tkey, tpath in desc.get("textures", {}).items():
                        png_f = RUNTIME_RP / f"{tpath}.png"
                        ts_f = RUNTIME_RP / f"{tpath}.texture_set.json"
                        if not (png_f.exists() or ts_f.exists()):
                            errors.append(f"{rel}: missing texture '{tpath}'")
            except Exception as exc:
                errors.append(f"Invalid JSON {rel}: {exc}")
        elif fp.suffix.lower() == ".png":
            png_count += 1

    mcpack_path = CONVERTED_DIR / "pokemon_block01_prototypes_rp.mcpack"
    raw_bytes = 0
    with zipfile.ZipFile(mcpack_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for fp in all_files:
            rel = fp.relative_to(RUNTIME_RP).as_posix()
            raw_bytes += fp.stat().st_size
            zf.write(fp, arcname=rel)

    zip_bytes = mcpack_path.stat().st_size
    report = {
        "generated_at": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds"),
        "mcpack_path": str(mcpack_path),
        "header_uuid": manifest["header"]["uuid"],
        "module_uuid": manifest["modules"][0]["uuid"],
        "min_engine_version": manifest["header"]["min_engine_version"],
        "total_files": len(all_files),
        "json_files_validated": json_count,
        "png_files_packaged": png_count,
        "uncompressed_kb": round(raw_bytes / 1024.0, 1),
        "compressed_mcpack_kb": round(zip_bytes / 1024.0, 1),
        "compression_ratio_pct": round((1.0 - zip_bytes / max(1, raw_bytes)) * 100.0, 1),
        "validation_errors": errors,
        "status": "PASS" if not errors else "FAIL",
    }
    (CONVERTED_DIR / "mcpack_validation_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(
        f"[MCPACK] {report['status']}: {mcpack_path.name} | files={len(all_files)} "
        f"(json={json_count}, png={png_count}) | raw={report['uncompressed_kb']} KB -> "
        f"mcpack={report['compressed_mcpack_kb']} KB (-{report['compression_ratio_pct']}%)"
    )
    if errors:
        for e in errors:
            print(f"  [ERR] {e}")
    return report


if __name__ == "__main__":
    rep = validate_and_package()
    sys.exit(0 if rep["status"] == "PASS" else 1)

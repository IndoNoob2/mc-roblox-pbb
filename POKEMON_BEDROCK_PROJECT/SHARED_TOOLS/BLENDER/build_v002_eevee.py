#!/usr/bin/env python3
"""
Stage B — POKEMON 02 V002 Builder: Eevee (#0133) + Shiny.
Official 3DS/Switch/Game-Authentic Style:
  - Continuous OpenVDB voxel-welded quadruped body (head + ears + tufts + torso + 4 legs + bushy tail)
  - Continuous OpenVDB voxel-welded sculpted cream neck ruff (NO marshmallow spheres!)
  - Flush hand-painted anime eyes with crisp outline, tiny nose, cute W-smile, espresso inner ears,
    and wavy zigzag cream tail-tip border painted directly onto the 512x512 UV map!
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

import numpy as np
from mathutils import Vector

SCRIPT_DIR = Path(r"D:\POKEMON_BEDROCK_PROJECT\SHARED_TOOLS\BLENDER")
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from build_prototype_02_eevee import make_eevee_animations, make_eevee_bones
from pokemon_pipeline_core import (
    GAMEREADY_DIR,
    MASTER_DIR,
    PROTOTYPES_DIR,
    apply_animations_and_export_bedrock,
    clear_scene,
    export_bedrock_package,
    save_master_and_copy_to_runtime,
)
from pokemon_v2_engine import (
    SculptBlockout,
    _blend_rgb,
    _sdf_alpha,
    assemble_v2_creature,
    head_spherical_coords,
    paint_anime_eye_sdf,
    render_v2_daylight_previews,
)


def assign_eevee_bone(co: Vector, group: str) -> str:
    x, y, z = co.x, co.y, co.z
    if group == "ruff":
        return "ruff"
    if group == "ears_in":
        return "ear_l" if x >= 0 else "ear_r"
    if z > 0.64 and abs(x) > 0.085 and y < 0.05:
        return "ear_l" if x >= 0 else "ear_r"
    if z > 0.44 and y < 0.02:
        return "head"
    if y > 0.22 and z > 0.22:
        return "tail_2" if y > 0.43 or z > 0.46 else "tail_1"
    if z < 0.24:
        side = "l" if x >= 0 else "r"
        if y < 0.0:
            return f"front_paw_{side}" if z < 0.08 else f"front_leg_{side}"
        return f"back_paw_{side}" if z < 0.08 else f"back_leg_{side}"
    return "chest" if y < 0.0 else "pelvis"


def make_eevee_painter(group_names: list[str]):
    gid_body = group_names.index("body")
    gid_ruff = group_names.index("ruff")
    gid_ears_in = group_names.index("ears_in") if "ears_in" in group_names else -99

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 238  # Soft matte fur finish

        c_fur = np.array((232, 224, 210) if shiny else (196, 134, 78), dtype=np.float32)
        c_cream = np.array((250, 249, 246) if shiny else (248, 236, 202), dtype=np.float32)
        c_ear_in = np.array((56, 48, 42) if shiny else (66, 36, 18), dtype=np.float32)
        c_iris = (116, 66, 30) if shiny else (126, 68, 24)
        c_iris_dk = (48, 28, 16) if shiny else (56, 30, 12)

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]

        is_body = GID == gid_body
        is_ruff = GID == gid_ruff
        is_ein = GID == gid_ears_in
        rgb[is_body] = (c_fur * ao)[is_body]
        ruff_ao = np.clip(0.88 + 0.15 * NZ + 0.05 * (-NY), 0.80, 1.07)[..., None]
        rgb[is_ruff] = (c_cream * ruff_ao)[is_ruff]

        # 1. Razor-clean sculpted espresso inner ear leaf (zero sawtooth or edge bleed!)
        rgb[is_ein] = (c_ear_in * ao)[is_ein]

        # 2. Smooth anti-aliased wavy zigzag cream tail tip!
        tail_zone = is_body & (Y > 0.24) & (Z > 0.26)
        ang = np.arctan2(Z - 0.48, X)
        zig_wave = 0.036 * np.sin(ang * 5.0)
        tail_prog = (Y - 0.44) * 0.75 + (Z - 0.50) * 0.85 + zig_wave
        _blend_rgb(rgb, c_cream * ao, _sdf_alpha(0.015 - tail_prog, 0.012), tail_zone)

        # 3. Anti-aliased spherical SDF anime eyes + tiny nose + cheerful curved smile!
        az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.19, 0.56))
        face = is_body & (dy > 0.02) & (NY < -0.15) & (Z > 0.44) & (Z < 0.70)
        paint_anime_eye_sdf(
            rgb, mer, az, dz, face,
            az_center=np.radians(27.0), dz_center=0.012, az_rx=np.radians(13.5), dz_ry=0.032,
            iris_color=c_iris, iris_dark=c_iris_dk,
            outline_color=(32, 20, 14), tilt_rad=np.radians(4.0), style="solid_black_crescent",
        )

        d_nose = np.sqrt((az / np.radians(5.2)) ** 2 + ((dz + 0.024) / 0.010) ** 2) - 1.0
        _blend_rgb(rgb, (26, 18, 16), _sdf_alpha(d_nose, 0.14), face)
        mw = np.radians(15.0)
        in_m = face & (np.abs(az) < mw)
        mz = -0.050 + 0.011 * (az / mw) ** 2
        _blend_rgb(rgb, (44, 24, 18), _sdf_alpha(np.abs(dz - mz) - 0.0028, 0.0018), in_m)

        return rgb, mer

    return paint


def build_eevee_v002(version: str = "V003") -> dict[str, Any]:
    clear_scene()
    variant = "eevee"
    sc = SculptBlockout(variant)

    # --- GROUP "body" (VOXEL-WELDED CONTINUOUS QUADRUPED FOX MESH!) ---
    # 1. Compact organic torso + neck
    sc.add_loft(
        "body", "torso",
        [
            ((0.0, 0.22, 0.28), 0.115, 0.110, 0.0),
            ((0.0, 0.08, 0.29), 0.142, 0.132, 0.0),
            ((0.0, -0.08, 0.31), 0.136, 0.130, 0.0),
            ((0.0, -0.19, 0.34), 0.112, 0.112, 0.0),
            ((0.0, -0.18, 0.46), 0.088, 0.088, 0.0),
        ],
        segments=16,
    )
    # 2. Cute smoothly contoured fox head + soft cheeks + gentle muzzle + crown tufts (all welded!)
    sc.add_blob("body", "head", (0.0, -0.19, 0.56), (0.165, 0.155, 0.146), taper_z=-0.08, flatten_front=0.22)
    sc.add_blob("body", "muzzle", (0.0, -0.30, 0.52), (0.068, 0.052, 0.044))
    for idx, (tx, tz, tip_x, tip_z) in enumerate((
        (0.0, 0.68, 0.0, 0.765),
        (0.042, 0.675, 0.068, 0.745),
        (-0.042, 0.675, -0.068, 0.745),
    )):
        sc.add_spike("body", f"tuft_{idx}", (tx, -0.18, tz), (tip_x, -0.16, tip_z), 0.028, 0.024)

    # Tall Diamond Fox Ears welded right into skull + sculpted espresso inner ear leaf!
    sc.add_loft(
        "body", "ear_l",
        [
            ((0.095, -0.16, 0.65), 0.048, 0.026, -14.0),
            ((0.165, -0.14, 0.76), 0.076, 0.032, -14.0),
            ((0.245, -0.12, 0.88), 0.058, 0.024, -14.0),
            ((0.315, -0.10, 0.99), 0.012, 0.010, -14.0),
        ],
        segments=12, mirror_x=True,
    )
    sc.add_loft(
        "ears_in", "inner_ear_l",
        [
            ((0.118, -0.184, 0.692), 0.015, 0.011, -14.0),
            ((0.172, -0.172, 0.768), 0.039, 0.015, -14.0),
            ((0.236, -0.152, 0.865), 0.029, 0.012, -14.0),
            ((0.288, -0.132, 0.942), 0.006, 0.005, -14.0),
        ],
        segments=10, mirror_x=True,
    )

    # 3. Four smooth dainty quadruped legs + paws welded into body!
    sc.add_loft(
        "body", "front_leg_l",
        [((0.092, -0.14, 0.28), 0.052, 0.055, 0.0), ((0.092, -0.15, 0.14), 0.040, 0.042, 0.0), ((0.092, -0.16, 0.04), 0.038, 0.042, 0.0)],
        segments=12, mirror_x=True,
    )
    sc.add_blob("body", "front_paw_l", (0.092, -0.19, 0.034), (0.044, 0.056, 0.034), mirror_x=True)

    sc.add_loft(
        "body", "back_leg_l",
        [((0.102, 0.12, 0.28), 0.068, 0.076, 0.0), ((0.102, 0.18, 0.16), 0.046, 0.050, 0.0), ((0.102, 0.14, 0.04), 0.038, 0.042, 0.0)],
        segments=12, mirror_x=True,
    )
    sc.add_blob("body", "back_paw_l", (0.102, 0.11, 0.034), (0.044, 0.056, 0.034), mirror_x=True)

    # 4. Big bushy fox tail welded smoothly into pelvis!
    sc.add_loft(
        "body", "tail",
        [
            ((0.0, 0.19, 0.29), 0.058, 0.058, 0.0),
            ((0.0, 0.34, 0.38), 0.132, 0.130, 0.0),
            ((0.0, 0.47, 0.50), 0.146, 0.142, 0.0),
            ((0.0, 0.55, 0.62), 0.088, 0.085, 0.0),
            ((0.0, 0.59, 0.74), 0.014, 0.014, 0.0),
        ],
        segments=16,
    )

    # --- GROUP "ruff" (VOXEL-WELDED CONTINUOUS SCULPTED PLUSH COLLAR!) ---
    # Seamless organic teardrop mane collar instead of separate marshmallow spheres!
    sc.add_blob("ruff", "ruff_core", (0.0, -0.17, 0.39), (0.205, 0.175, 0.105), taper_z=0.18)
    sc.add_blob("ruff", "ruff_front_bib", (0.0, -0.27, 0.35), (0.135, 0.105, 0.135), rot_deg=(18, 0, 0), taper_z=0.35)
    sc.add_spike("ruff", "ruff_point_center", (0.0, -0.31, 0.30), (0.0, -0.34, 0.17), 0.085, 0.052)
    for idx, ang_deg in enumerate((38, 78, 122)):
        rad = math.radians(ang_deg)
        lx = math.sin(rad) * 0.175
        ly = -0.16 - math.cos(rad) * 0.155
        sc.add_blob("ruff", f"ruff_sw_{idx}_l", (lx, ly, 0.39), (0.095, 0.090, 0.092), mirror_x=True)
        sc.add_spike("ruff", f"ruff_fl_{idx}_l", (lx * 1.05, ly, 0.36), (lx * 1.28, ly - 0.01, 0.27), 0.054, 0.044, mirror_x=True)

    bones_spec = make_eevee_bones()
    is_v5 = version >= "V005"
    if is_v5:
        from pokemon_v2_engine import reparent_for_articulated_rig
        bones_spec = reparent_for_articulated_rig(bones_spec)
    if is_v5:
        group_objs = []
        group_objs.extend(sc.finalize_group_articulated("body", bones_spec, assign_eevee_bone, voxel_size=0.012, smooth_iters=3, target_tris=2800, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("ruff", bones_spec, assign_eevee_bone, voxel_size=0.012, smooth_iters=3, target_tris=900, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("ears_in", bones_spec, assign_eevee_bone, voxel_size=None, smooth_iters=0, smooth_shade=True))
    else:
        body_obj = sc.finalize_group("body", voxel_size=0.012, smooth_iters=8, target_tris=2400, smooth_shade=True)
        ruff_obj = sc.finalize_group("ruff", voxel_size=0.012, smooth_iters=8, target_tris=1000, smooth_shade=True)
        ein_obj = sc.finalize_group("ears_in", voxel_size=None, smooth_iters=0, smooth_shade=True)
        group_objs = [("body", body_obj), ("ruff", ruff_obj), ("ears_in", ein_obj)]
    group_names = ["body", "ruff", "ears_in"]

    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"

    tex_res = 512 if is_v5 else (1024 if version >= "V004" else 512)
    arm_obj, mesh_obj, mesh_stats, tex_stats = assemble_v2_creature(
        variant, group_objs, bones_spec, assign_eevee_bone,
        make_eevee_painter(group_names), tex_res, tex_base, tex_shiny, tex_mer,
        face_box={"center": (0.0, -0.19, 0.56), "radius": (0.16, 0.18, 0.14)},
        articulated_rigid=is_v5,
    )

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anims_def = make_eevee_animations()
    if is_v5:
        from pokemon_v2_engine import sanitize_rigid_animations
        anims_def = sanitize_rigid_animations(anims_def)
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, anims_def, anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, tex_res, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out,
    )

    proto_v2 = PROTOTYPES_DIR / "POKEMON_02" / version
    preview_dir = proto_v2 / "PREVIEWS"
    pose_act = "victory"
    raw_views = render_v2_daylight_previews(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_{version}.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, None,
        geo_out, anim_out, ent_out, rc_out, None, None,
    )

    manifest = {
        "prototype_slot": "POKEMON_02",
        "version": version,
        "creature_id": variant,
        "display_title": "Eevee (#0133)",
        "preview_dir": str(preview_dir),
        "raw_views": raw_views,
        "pose_action": pose_act,
        "master_blend_path": str(master_blend),
        "base_tex_path": str(tex_base),
        "shiny_tex_path": str(tex_shiny),
        "mer_tex_path": None,
        "geo_path": str(geo_out),
        "anim_path": str(anim_out),
        "texture_resolution": tex_stats["resolution"],
        **mesh_stats,
        **tex_stats,
        **anim_stats,
        **br_stats,
        **save_stats,
    }
    manifest_path = proto_v2 / f"{variant}_{version}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[BUILT {version}] {variant}: tris={mesh_stats['triangles']}, bones={mesh_stats['bones']}, blend={save_stats['blend_bytes']/1024:.1f}KB, geo={br_stats['geo_bytes']/1024:.1f}KB")
    return manifest


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ver = "V005" if "--v005" in argv else ("V004" if "--v004" in argv else "V003")
    build_eevee_v002(version=ver)
    sys.exit(0)

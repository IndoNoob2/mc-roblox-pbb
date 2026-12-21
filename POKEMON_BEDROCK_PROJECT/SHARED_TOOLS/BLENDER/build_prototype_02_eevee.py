#!/usr/bin/env python3
"""
Stage B — POKEMON 02 V001 Builder: Eevee (#0133) + Shiny (100% shared geometry, UV, rig, animations).
Stylized Smooth 3D quadruped: 2,000-6,000 tris, 512x512 stylized atlas (Base Color only -> ~1.33 MB VRAM!),
18-bone quadruped rig, 13 tailored animations, Bedrock poly_mesh export, and EEVEE studio previews.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(r"D:\POKEMON_BEDROCK_PROJECT\SHARED_TOOLS\BLENDER")
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from pokemon_pipeline_core import (
    CreatureBuilder,
    GAMEREADY_DIR,
    MASTER_DIR,
    PROTOTYPES_DIR,
    StylizedAtlas,
    apply_animations_and_export_bedrock,
    clear_scene,
    export_bedrock_package,
    render_raw_preview_views,
    save_master_and_copy_to_runtime,
)


def make_eevee_bones() -> list[dict[str, Any]]:
    return [
        {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.12)},
        {"name": "pelvis", "parent": "root", "head": (0.0, 0.12, 0.28), "tail": (0.0, -0.02, 0.30)},
        {"name": "chest", "parent": "pelvis", "head": (0.0, -0.02, 0.30), "tail": (0.0, -0.18, 0.34)},
        {"name": "ruff", "parent": "chest", "head": (0.0, -0.15, 0.34), "tail": (0.0, -0.22, 0.40)},
        {"name": "neck", "parent": "chest", "head": (0.0, -0.16, 0.38), "tail": (0.0, -0.18, 0.48)},
        {"name": "head", "parent": "neck", "head": (0.0, -0.18, 0.48), "tail": (0.0, -0.24, 0.68)},
        {"name": "ear_l", "parent": "head", "head": (0.10, -0.16, 0.66), "tail": (0.28, -0.12, 0.94)},
        {"name": "ear_r", "parent": "head", "head": (-0.10, -0.16, 0.66), "tail": (-0.28, -0.12, 0.94)},
        # Front Legs
        {"name": "front_leg_l", "parent": "chest", "head": (0.095, -0.14, 0.26), "tail": (0.095, -0.15, 0.12)},
        {"name": "front_paw_l", "parent": "front_leg_l", "head": (0.095, -0.15, 0.12), "tail": (0.095, -0.19, 0.02)},
        {"name": "front_leg_r", "parent": "chest", "head": (-0.095, -0.14, 0.26), "tail": (-0.095, -0.15, 0.12)},
        {"name": "front_paw_r", "parent": "front_leg_r", "head": (-0.095, -0.15, 0.12), "tail": (-0.095, -0.19, 0.02)},
        # Back Legs
        {"name": "back_leg_l", "parent": "pelvis", "head": (0.105, 0.14, 0.26), "tail": (0.105, 0.18, 0.12)},
        {"name": "back_paw_l", "parent": "back_leg_l", "head": (0.105, 0.18, 0.12), "tail": (0.105, 0.14, 0.02)},
        {"name": "back_leg_r", "parent": "pelvis", "head": (-0.105, 0.14, 0.26), "tail": (-0.105, 0.18, 0.12)},
        {"name": "back_paw_r", "parent": "back_leg_r", "head": (-0.105, 0.18, 0.12), "tail": (-0.105, 0.14, 0.02)},
        # Fluffy Fox Tail
        {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.22, 0.30), "tail": (0.0, 0.42, 0.44)},
        {"name": "tail_2", "parent": "tail_1", "head": (0.0, 0.42, 0.44), "tail": (0.0, 0.56, 0.62)},
    ]


def make_eevee_animations() -> dict[str, dict[str, Any]]:
    return {
        "idle": {
            "loop": True,
            "duration": 2.0,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 1.0: [3.0, 0, 0], 2.0: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, -3], 1.0: [4, 0, 4], 2.0: [0, 0, -3]}},
                "ear_l": {"rotation": {0.0: [0, 0, 0], 0.8: [0, 0, -9], 1.2: [0, 0, 4], 2.0: [0, 0, 0]}},
                "ear_r": {"rotation": {0.0: [0, 0, 0], 1.0: [0, 0, 8], 2.0: [0, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, -14], 1.0: [4, 0, 14], 2.0: [0, 0, -14]}},
                "tail_2": {"rotation": {0.0: [0, 0, -12], 1.0: [0, 0, 12], 2.0: [0, 0, -12]}},
            },
        },
        "walk": {
            "loop": True,
            "duration": 0.9,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.225: [0, 0.5, 0], 0.45: [0, 0, 0], 0.675: [0, 0.5, 0], 0.9: [0, 0, 0]}},
                "front_leg_l": {"rotation": {0.0: [-24, 0, 0], 0.45: [24, 0, 0], 0.9: [-24, 0, 0]}},
                "back_leg_r": {"rotation": {0.0: [-24, 0, 0], 0.45: [24, 0, 0], 0.9: [-24, 0, 0]}},
                "front_leg_r": {"rotation": {0.0: [24, 0, 0], 0.45: [-24, 0, 0], 0.9: [24, 0, 0]}},
                "back_leg_l": {"rotation": {0.0: [24, 0, 0], 0.45: [-24, 0, 0], 0.9: [24, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, 12], 0.45: [0, 0, -12], 0.9: [0, 0, 12]}},
            },
        },
        "run": {
            "loop": True,
            "duration": 0.55,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.275: [0, 2.2, 0], 0.55: [0, 0, 0]}, "rotation": {0.0: [-10, 0, 0], 0.275: [12, 0, 0], 0.55: [-10, 0, 0]}},
                "front_leg_l": {"rotation": {0.0: [-42, 0, 0], 0.275: [36, 0, 0], 0.55: [-42, 0, 0]}},
                "front_leg_r": {"rotation": {0.0: [-36, 0, 0], 0.275: [40, 0, 0], 0.55: [-36, 0, 0]}},
                "back_leg_l": {"rotation": {0.0: [38, 0, 0], 0.275: [-42, 0, 0], 0.55: [38, 0, 0]}},
                "back_leg_r": {"rotation": {0.0: [34, 0, 0], 0.275: [-38, 0, 0], 0.55: [34, 0, 0]}},
                "ear_l": {"rotation": {0.0: [16, 0, 0], 0.275: [24, 0, 0], 0.55: [16, 0, 0]}},
                "ear_r": {"rotation": {0.0: [16, 0, 0], 0.275: [24, 0, 0], 0.55: [16, 0, 0]}},
                "tail_1": {"rotation": {0.0: [-14, 0, 0], 0.275: [8, 0, 0], 0.55: [-14, 0, 0]}},
            },
        },
        "jump": {
            "loop": False,
            "duration": 0.75,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.18: [0, -1.5, 0], 0.42: [0, 6.0, 0], 0.75: [0, 0, 0]}, "rotation": {0.0: [0, 0, 0], 0.35: [-16, 0, 0], 0.6: [10, 0, 0], 0.75: [0, 0, 0]}},
                "ear_l": {"rotation": {0.0: [0, 0, 0], 0.42: [18, 0, -10], 0.75: [0, 0, 0]}},
                "ear_r": {"rotation": {0.0: [0, 0, 0], 0.42: [18, 0, 10], 0.75: [0, 0, 0]}},
            },
        },
        "attack": {
            "loop": False,
            "duration": 0.75,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.2: [0, -1.0, 2.0], 0.42: [0, 1.8, -4.5], 0.75: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.2: [12, 0, 0], 0.42: [-14, 0, 0], 0.75: [0, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, 0], 0.42: [24, 0, 0], 0.75: [0, 0, 0]}},
            },
        },
        "special_attack": {
            "loop": False,
            "duration": 1.0,
            "bones": {
                "pelvis": {"rotation": {0.0: [0, 0, 0], 0.35: [-18, 0, 0], 0.7: [10, 0, 0], 1.0: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.35: [-20, 0, 0], 0.7: [8, 0, 0], 1.0: [0, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, 0], 0.35: [22, 0, 20], 0.7: [22, 0, -20], 1.0: [0, 0, 0]}},
            },
        },
        "damage": {
            "loop": False,
            "duration": 0.55,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.18: [0, 0.5, 2.5], 0.55: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.18: [-22, 12, 0], 0.55: [0, 0, 0]}},
                "ear_l": {"rotation": {0.0: [0, 0, 0], 0.18: [28, 0, -24], 0.55: [0, 0, 0]}},
                "ear_r": {"rotation": {0.0: [0, 0, 0], 0.18: [28, 0, 24], 0.55: [0, 0, 0]}},
            },
        },
        "faint": {
            "loop": False,
            "duration": 1.0,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 1.0: [0, -3.2, 0]}, "rotation": {0.0: [0, 0, 0], 1.0: [0, 0, 82]}},
                "ear_l": {"rotation": {0.0: [0, 0, 0], 1.0: [24, 0, -28]}},
                "ear_r": {"rotation": {0.0: [0, 0, 0], 1.0: [24, 0, 28]}},
            },
        },
        "victory": {
            "loop": False,
            "duration": 1.2,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.3: [0, 4.2, 0], 0.6: [0, 0, 0], 0.9: [0, 4.2, 0], 1.2: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.3: [-12, 0, -10], 0.9: [-12, 0, 10], 1.2: [0, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, -24], 0.4: [0, 0, 24], 0.8: [0, 0, -24], 1.2: [0, 0, 0]}},
            },
        },
        "summon": {
            "loop": False,
            "duration": 0.65,
            "bones": {"root": {"scale": {0.0: [0.1, 0.1, 0.1], 0.42: [1.10, 1.10, 1.10], 0.65: [1.0, 1.0, 1.0]}}},
        },
        "return": {
            "loop": False,
            "duration": 0.45,
            "bones": {"root": {"scale": {0.0: [1.0, 1.0, 1.0], 0.45: [0.05, 0.05, 0.05]}}},
        },
        "evolution": {
            "loop": False,
            "duration": 1.4,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.5: [0, -1.2, 0], 1.0: [0, 3.5, 0], 1.4: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.5: [18, 0, 0], 1.0: [-22, 0, 0], 1.4: [0, 0, 0]}},
                "ear_l": {"rotation": {0.0: [0, 0, 0], 1.0: [-10, 0, -14], 1.4: [0, 0, 0]}},
                "ear_r": {"rotation": {0.0: [0, 0, 0], 1.0: [-10, 0, 14], 1.4: [0, 0, 0]}},
            },
        },
        "sleep": {
            "loop": True,
            "duration": 3.0,
            "bones": {
                "pelvis": {"position": {0.0: [0, -2.8, 0], 1.5: [0, -2.5, 0], 3.0: [0, -2.8, 0]}},
                "head": {"rotation": {0.0: [24, 0, 18], 1.5: [27, 0, 18], 3.0: [24, 0, 18]}},
                "tail_1": {"rotation": {0.0: [-20, 0, 48], 3.0: [-20, 0, 48]}},
            },
        },
    }


def build_eevee() -> dict[str, Any]:
    clear_scene()
    variant = "eevee"

    # 512x512 Base Color only (zero unnecessary MER -> ~1.33 MB VRAM!)
    atlas = StylizedAtlas(size=512, grid=4)
    atlas.add_region("fur", (184, 130, 81), shiny_color=(230, 223, 211), roughness=0.78)
    atlas.add_region("cream", (242, 228, 196), shiny_color=(247, 246, 242), roughness=0.80)
    atlas.add_region("ear_in", (61, 36, 20), shiny_color=(62, 54, 46), roughness=0.82)
    atlas.add_region("nose", (34, 24, 20), shiny_color=(42, 36, 34), roughness=0.25)
    atlas.add_region("paw_pad", (152, 100, 64), shiny_color=(200, 192, 182), roughness=0.72)
    atlas.add_region(
        "eye", (24, 18, 16), roughness=0.10,
        custom_painter="eevee_eye",
        painter_params={"iris_color": (118, 66, 26)},
    )

    b = CreatureBuilder(variant, atlas)

    # 1. Compact Smooth Quadruped Torso
    b.add_loft(
        "torso", "pelvis", "fur",
        [
            ((0.0, 0.22, 0.28), 0.115, 0.11, 0.0),
            ((0.0, 0.08, 0.29), 0.145, 0.135, 0.0),
            ((0.0, -0.08, 0.31), 0.140, 0.135, 0.0),
            ((0.0, -0.20, 0.33), 0.115, 0.115, 0.0),
        ],
        segments=14,
    )
    b.add_loft(
        "neck_core", "neck", "fur",
        [((0.0, -0.17, 0.36), 0.088, 0.088, 0.0), ((0.0, -0.18, 0.48), 0.082, 0.082, 0.0)],
        segments=12,
    )

    # 2. Signature Lush Cream Neck Ruff (Sculpted Multi-Lobe Fluffy Collar!)
    # Center heart-shaped chest bib lobe
    b.add_ellipsoid("ruff_center", "ruff", "cream", (0.0, -0.27, 0.34), (0.145, 0.115, 0.140), rot_deg=(18, 0, 0), segments=14, ring_count=10, taper_z=0.35)
    b.add_cone_spike("ruff_center_tip", "ruff", "cream", (0.0, -0.32, 0.28), (0.0, -0.35, 0.18), 0.068, 0.045, segments=8)
    # Flanking plush lobes wrapping around neck & shoulders
    for idx, (ang_deg, rad_xy, z_pos, sc) in enumerate((
        (36, 0.19, 0.38, (0.115, 0.105, 0.115)),
        (78, 0.20, 0.40, (0.110, 0.105, 0.110)),
        (124, 0.17, 0.41, (0.105, 0.100, 0.100)),
    )):
        rad = math.radians(ang_deg)
        lx = math.sin(rad) * rad_xy
        ly = -0.17 - math.cos(rad) * (rad_xy * 0.85)
        b.add_ellipsoid(f"ruff_lobe_{idx}_l", "ruff", "cream", (lx, ly, z_pos), sc, segments=12, ring_count=8, mirror_x=True)
        b.add_cone_spike(f"ruff_tuft_{idx}_l", "ruff", "cream", (lx * 1.15, ly, z_pos - 0.04), (lx * 1.38, ly - 0.02, z_pos - 0.12), 0.046, 0.036, segments=6, mirror_x=True)
    # Back collar lobe
    b.add_ellipsoid("ruff_back", "ruff", "cream", (0.0, -0.02, 0.42), (0.145, 0.095, 0.095), segments=12, ring_count=8)

    # 3. Expressive Fox Head, Muzzle, Forehead Tufts, Glossy Eyes & Tall Diamond Ears
    b.add_ellipsoid("head_main", "head", "fur", (0.0, -0.19, 0.56), (0.165, 0.155, 0.148), segments=18, ring_count=12, taper_z=-0.10)
    # Soft adorable cheeks & slight muzzle
    b.add_ellipsoid("muzzle", "head", "fur", (0.0, -0.32, 0.52), (0.075, 0.055, 0.048), segments=12, ring_count=8)
    b.add_ellipsoid("nose", "head", "nose", (0.0, -0.372, 0.532), (0.018, 0.014, 0.012), segments=8, ring_count=6)
    # Subtle smile line
    b.add_loft(
        "smile", "head", "nose",
        [((-0.036, -0.358, 0.506), 0.005, 0.005, 0.0), ((0.0, -0.366, 0.498), 0.005, 0.005, 0.0), ((0.036, -0.358, 0.506), 0.005, 0.005, 0.0)],
        segments=6,
    )
    # Big glossy expressive Eevee eyes!
    b.add_ellipsoid(
        "eye_l", "head", "eye",
        (0.088, -0.312, 0.574), (0.042, 0.026, 0.058),
        rot_deg=(0.0, 0.0, 26.0), segments=12, ring_count=10, uv_mode="front_plane", mirror_x=True,
    )
    # Cute crown fur tufts between ears
    for idx, (tx, tz, tip_x, tip_z) in enumerate((
        (0.0, 0.695, 0.0, 0.765),
        (0.045, 0.688, 0.070, 0.748),
        (-0.045, 0.688, -0.070, 0.748),
    )):
        b.add_cone_spike(f"head_tuft_{idx}", "head", "fur", (tx, -0.18, tz), (tip_x, -0.16, tip_z), 0.028, 0.022, segments=6)

    # Tall Diamond Fox Ears (sculpted outer + recessed espresso inner ear!)
    b.add_sculpted_ear(
        "ear_l", "ear_l", "fur", "ear_in",
        base=(0.10, -0.16, 0.66), tip=(0.31, -0.10, 0.98),
        width=0.078, depth=0.034, tilt_deg=-15.0, mirror_x=True,
    )

    # 4. Four Dainty Quadruped Legs & 3-Toed Paws
    # Front Legs
    b.add_loft(
        "front_leg_l", "front_leg_l", "fur",
        [((0.095, -0.14, 0.27), 0.052, 0.055, 0.0), ((0.095, -0.15, 0.14), 0.042, 0.044, 0.0), ((0.095, -0.15, 0.05), 0.036, 0.038, 0.0)],
        segments=10, mirror_x=True,
    )
    b.add_ellipsoid("front_paw_l", "front_paw_l", "fur", (0.095, -0.18, 0.036), (0.046, 0.058, 0.036), segments=10, ring_count=8, mirror_x=True)
    for k, ox in enumerate((-0.022, 0.0, 0.022)):
        b.add_ellipsoid(f"front_toe_{k}_l", "front_paw_l", "fur", (0.095 + ox, -0.225, 0.026), (0.015, 0.020, 0.018), segments=6, ring_count=6, mirror_x=True)

    # Back Legs (slightly fuller haunch + digitigrade hock)
    b.add_loft(
        "back_leg_l", "back_leg_l", "fur",
        [((0.105, 0.12, 0.28), 0.068, 0.078, 0.0), ((0.105, 0.18, 0.16), 0.048, 0.052, 0.0), ((0.105, 0.15, 0.05), 0.036, 0.038, 0.0)],
        segments=10, mirror_x=True,
    )
    b.add_ellipsoid("back_paw_l", "back_paw_l", "fur", (0.105, 0.12, 0.036), (0.046, 0.058, 0.036), segments=10, ring_count=8, mirror_x=True)
    for k, ox in enumerate((-0.022, 0.0, 0.022)):
        b.add_ellipsoid(f"back_toe_{k}_l", "back_paw_l", "fur", (0.105 + ox, 0.075, 0.026), (0.015, 0.020, 0.018), segments=6, ring_count=6, mirror_x=True)

    # 5. Voluminous Bushy Fox Tail + Cream Zigzag Tip
    b.add_loft(
        "tail_base", "tail_1", "fur",
        [
            ((0.0, 0.21, 0.30), 0.055, 0.055, 0.0),
            ((0.0, 0.34, 0.38), 0.135, 0.135, 0.0),
            ((0.0, 0.46, 0.48), 0.148, 0.145, 0.0),
        ],
        segments=14,
    )
    b.add_loft(
        "tail_tip_cream", "tail_2", "cream",
        [
            ((0.0, 0.45, 0.47), 0.140, 0.138, 0.0),
            ((0.0, 0.54, 0.58), 0.095, 0.092, 0.0),
            ((0.0, 0.59, 0.72), 0.020, 0.020, 0.0),
        ],
        segments=14,
    )
    # Zigzag cream fur spikes around the transition seam of the tail
    for idx, ang_deg in enumerate((0, 72, 144, 216, 288)):
        rad = math.radians(ang_deg)
        ox = math.cos(rad) * 0.11
        oz = math.sin(rad) * 0.11
        b.add_cone_spike(
            f"tail_zig_{idx}", "tail_2", "cream",
            (ox * 0.9, 0.47, 0.49 + oz * 0.9),
            (ox * 1.15, 0.41, 0.44 + oz * 1.15),
            0.036, 0.028, segments=6,
        )

    # --- Render Textures, Assemble Rig, Animate, Export Bedrock, Render Previews ---
    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"
    tex_stats = atlas.render_textures(tex_base, tex_shiny, tex_mer)

    bones_spec = make_eevee_bones()
    arm_obj, mesh_obj, mesh_stats = b.build_unified_mesh_and_rig(bones_spec, tex_base, tex_mer if tex_stats["mer_saved"] else None)

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, make_eevee_animations(), anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, atlas.size, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out,
    )

    proto_v1 = PROTOTYPES_DIR / "POKEMON_02" / "V001"
    preview_dir = proto_v1 / "PREVIEWS"
    pose_act = "victory"
    raw_views = render_raw_preview_views(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_V001.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, None,
        geo_out, anim_out, ent_out, rc_out, None, None,
    )

    manifest = {
        "prototype_slot": "POKEMON_02",
        "version": "V001",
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
    manifest_path = proto_v1 / f"{variant}_V001_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[BUILT] {variant}: tris={mesh_stats['triangles']}, bones={mesh_stats['bones']}, blend={save_stats['blend_bytes']/1024:.1f}KB, geo={br_stats['geo_bytes']/1024:.1f}KB")
    return manifest


if __name__ == "__main__":
    build_eevee()
    sys.exit(0)

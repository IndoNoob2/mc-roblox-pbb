#!/usr/bin/env python3
"""
Stage B — POKEMON 03 V001 Builder: Meowth (Kanto), Alolan Meowth, Galarian Meowth (+ Shinies).
Stylized Smooth 3D regional variants: 2,000-6,000 tris, 512x512 stylized atlas + selective MER
(metallic gold/iron koban coin & claws), shared feline biped rig & animations, Bedrock poly_mesh export.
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


def make_meowth_bones() -> list[dict[str, Any]]:
    return [
        {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.10)},
        {"name": "pelvis", "parent": "root", "head": (0.0, 0.0, 0.24), "tail": (0.0, 0.0, 0.36)},
        {"name": "chest", "parent": "pelvis", "head": (0.0, 0.0, 0.36), "tail": (0.0, 0.0, 0.48)},
        {"name": "head", "parent": "chest", "head": (0.0, 0.0, 0.48), "tail": (0.0, 0.0, 0.74)},
        {"name": "ear_l", "parent": "head", "head": (0.14, 0.0, 0.68), "tail": (0.24, 0.0, 0.88)},
        {"name": "ear_r", "parent": "head", "head": (-0.14, 0.0, 0.68), "tail": (-0.24, 0.0, 0.88)},
        # Arms
        {"name": "arm_l", "parent": "chest", "head": (0.10, 0.0, 0.45), "tail": (0.24, -0.04, 0.42)},
        {"name": "hand_l", "parent": "arm_l", "head": (0.24, -0.04, 0.42), "tail": (0.32, -0.06, 0.40)},
        {"name": "arm_r", "parent": "chest", "head": (-0.10, 0.0, 0.45), "tail": (-0.24, -0.04, 0.42)},
        {"name": "hand_r", "parent": "arm_r", "head": (-0.24, -0.04, 0.42), "tail": (-0.32, -0.06, 0.40)},
        # Legs
        {"name": "leg_l", "parent": "pelvis", "head": (0.08, 0.0, 0.24), "tail": (0.09, 0.0, 0.10)},
        {"name": "foot_l", "parent": "leg_l", "head": (0.09, 0.0, 0.10), "tail": (0.10, -0.09, 0.02)},
        {"name": "leg_r", "parent": "pelvis", "head": (-0.08, 0.0, 0.24), "tail": (-0.09, 0.0, 0.10)},
        {"name": "foot_r", "parent": "leg_r", "head": (-0.09, 0.0, 0.10), "tail": (-0.10, -0.09, 0.02)},
        # Curled Feline Tail
        {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.08, 0.24), "tail": (0.08, 0.26, 0.26)},
        {"name": "tail_2", "parent": "tail_1", "head": (0.08, 0.26, 0.26), "tail": (0.20, 0.36, 0.38)},
    ]


def make_meowth_animations() -> dict[str, dict[str, Any]]:
    return {
        "idle": {
            "loop": True,
            "duration": 2.0,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 1.0: [3.5, 0, 0], 2.0: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, -4], 1.0: [2, 0, 5], 2.0: [0, 0, -4]}},
                "arm_l": {"rotation": {0.0: [0, 0, -8], 1.0: [0, 0, 6], 2.0: [0, 0, -8]}},
                "arm_r": {"rotation": {0.0: [0, 0, 8], 1.0: [0, 0, -6], 2.0: [0, 0, 8]}},
                "tail_1": {"rotation": {0.0: [0, 0, -10], 1.0: [0, 0, 12], 2.0: [0, 0, -10]}},
                "tail_2": {"rotation": {0.0: [0, 0, -8], 1.0: [0, 0, 10], 2.0: [0, 0, -8]}},
            },
        },
        "walk": {
            "loop": True,
            "duration": 0.9,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.225: [0, 0.7, 0], 0.45: [0, 0, 0], 0.675: [0, 0.7, 0], 0.9: [0, 0, 0]}},
                "leg_l": {"rotation": {0.0: [-26, 0, 0], 0.45: [26, 0, 0], 0.9: [-26, 0, 0]}},
                "leg_r": {"rotation": {0.0: [26, 0, 0], 0.45: [-26, 0, 0], 0.9: [26, 0, 0]}},
                "arm_l": {"rotation": {0.0: [22, 0, 0], 0.45: [-22, 0, 0], 0.9: [22, 0, 0]}},
                "arm_r": {"rotation": {0.0: [-22, 0, 0], 0.45: [22, 0, 0], 0.9: [-22, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, 14], 0.45: [0, 0, -14], 0.9: [0, 0, 14]}},
            },
        },
        "run": {
            "loop": True,
            "duration": 0.55,
            "bones": {
                "pelvis": {"rotation": {0.0: [16, 0, 0], 0.275: [20, 0, 0], 0.55: [16, 0, 0]}, "position": {0.0: [0, 0, 0], 0.275: [0, 1.8, 0], 0.55: [0, 0, 0]}},
                "leg_l": {"rotation": {0.0: [-42, 0, 0], 0.275: [42, 0, 0], 0.55: [-42, 0, 0]}},
                "leg_r": {"rotation": {0.0: [42, 0, 0], 0.275: [-42, 0, 0], 0.55: [42, 0, 0]}},
                "arm_l": {"rotation": {0.0: [38, 0, -14], 0.275: [-36, 0, -14], 0.55: [38, 0, -14]}},
                "arm_r": {"rotation": {0.0: [-36, 0, 14], 0.275: [38, 0, 14], 0.55: [-36, 0, 14]}},
            },
        },
        "jump": {
            "loop": False,
            "duration": 0.75,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.18: [0, -1.6, 0], 0.44: [0, 7.2, 0], 0.75: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.44: [0, 0, 42], 0.75: [0, 0, 0]}},
                "arm_r": {"rotation": {0.0: [0, 0, 0], 0.44: [0, 0, -42], 0.75: [0, 0, 0]}},
            },
        },
        "attack": {
            "loop": False,
            "duration": 0.75,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.2: [-10, -24, 0], 0.45: [14, 28, 0], 0.75: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.2: [-55, -25, 30], 0.45: [42, 30, -20], 0.75: [0, 0, 0]}},
                "arm_r": {"rotation": {0.0: [0, 0, 0], 0.35: [-45, 25, -24], 0.6: [35, -25, 18], 0.75: [0, 0, 0]}},
            },
        },
        "special_attack": {
            "loop": False,
            "duration": 1.0,
            "bones": {
                "head": {"rotation": {0.0: [0, 0, 0], 0.35: [-18, 0, 0], 0.65: [22, 0, 0], 1.0: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.35: [0, 0, 48], 0.65: [-24, 0, -10], 1.0: [0, 0, 0]}},
                "arm_r": {"rotation": {0.0: [0, 0, 0], 0.35: [0, 0, -48], 0.65: [-24, 0, 10], 1.0: [0, 0, 0]}},
            },
        },
        "damage": {
            "loop": False,
            "duration": 0.55,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.18: [0, 0.5, 2.2], 0.55: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.18: [-22, 16, 0], 0.55: [0, 0, 0]}},
            },
        },
        "faint": {
            "loop": False,
            "duration": 1.0,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 1.0: [0, -3.6, 2.2]}, "rotation": {0.0: [0, 0, 0], 1.0: [-84, 0, 0]}},
            },
        },
        "victory": {
            "loop": False,
            "duration": 1.2,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.35: [0, 3.8, 0], 0.7: [0, 0, 0], 1.2: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.35: [0, 0, 56], 0.9: [0, 0, 48], 1.2: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.35: [-10, 0, -12], 1.2: [0, 0, 0]}},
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
                "pelvis": {"position": {0.0: [0, 0, 0], 0.5: [0, -1.4, 0], 1.0: [0, 3.8, 0], 1.4: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.95: [0, 0, 50], 1.4: [0, 0, 0]}},
                "arm_r": {"rotation": {0.0: [0, 0, 0], 0.95: [0, 0, -50], 1.4: [0, 0, 0]}},
            },
        },
        "sleep": {
            "loop": True,
            "duration": 3.0,
            "bones": {
                "pelvis": {"position": {0.0: [0, -3.0, 0], 1.5: [0, -2.7, 0], 3.0: [0, -3.0, 0]}},
                "head": {"rotation": {0.0: [24, 0, 14], 1.5: [27, 0, 14], 3.0: [24, 0, 14]}},
            },
        },
    }


def add_curled_meowth_tail(b: CreatureBuilder, body_reg: str, tip_reg: str, base_y: float = 0.09, base_z: float = 0.24) -> None:
    """Smooth 3D sweeping tail ending in Meowth's signature tight curled spiral."""
    # Base stalk -> tail_1
    b.add_loft(
        "tail_stalk", "tail_1", body_reg,
        [
            ((0.0, base_y, base_z), 0.026, 0.026, 0.0),
            ((0.04, base_y + 0.10, base_z - 0.02), 0.024, 0.024, 0.0),
            ((0.10, base_y + 0.19, base_z + 0.02), 0.025, 0.025, 0.0),
        ],
        segments=10,
    )
    # Tight 3D spiral curl -> tail_2
    spiral_rings = []
    cx, cy, cz = 0.17, base_y + 0.24, base_z + 0.10
    for i in range(11):
        t = i / 10.0
        ang = -math.pi * 0.65 + t * (math.pi * 2.15)
        rad = 0.095 * (1.0 - 0.55 * t)
        px = cx + math.cos(ang) * rad * 0.85
        py = cy + 0.02 * math.sin(t * math.pi)
        pz = cz + math.sin(ang) * rad
        r_tube = 0.026 + 0.014 * math.sin(t * math.pi * 0.75)
        spiral_rings.append(((px, py, pz), r_tube, r_tube, 0.0))
    b.add_loft("tail_curl", "tail_2", tip_reg, spiral_rings, segments=10)


def build_meowth_variant(variant: str) -> dict[str, Any]:
    """
    variant in ('meowth', 'meowth-alola', 'meowth-galar')
    """
    clear_scene()
    is_alola = variant == "meowth-alola"
    is_galar = variant == "meowth-galar"
    display_map = {
        "meowth": "Meowth — Kanto (#0052)",
        "meowth-alola": "Alolan Meowth (#0052)",
        "meowth-galar": "Galarian Meowth (#0052)",
    }

    atlas = StylizedAtlas(size=512, grid=4)
    if is_alola:
        atlas.add_region("body", (174, 179, 200), shiny_color=(93, 115, 190), roughness=0.72)
        atlas.add_region("paw_tip", (232, 236, 244), shiny_color=(107, 70, 166), roughness=0.74)
        atlas.add_region("ear_out", (55, 62, 75), shiny_color=(58, 64, 78), roughness=0.72)
        atlas.add_region("ear_in", (210, 214, 224), shiny_color=(107, 70, 166), roughness=0.76)
        atlas.add_region("coin", (246, 210, 66), shiny_color=(248, 216, 72), roughness=0.22, metallic=0.88, custom_painter="koban_coin")
        atlas.add_region("mouth", (64, 58, 72), shiny_color=(48, 48, 72), roughness=0.65)
        atlas.add_region("fang", (250, 250, 252), shiny_color=(250, 250, 252), roughness=0.25)
        atlas.add_region(
            "eye", (248, 248, 246), roughness=0.14,
            custom_painter="slit_eye",
            painter_params={
                "sclera": (248, 248, 246),
                "eyelid_frac": 0.36,
                "eyelid": (174, 179, 200),
                "shiny_eyelid": (93, 115, 190),
            },
        )
    elif is_galar:
        atlas.add_region("body", (152, 139, 126), shiny_color=(235, 224, 152), roughness=0.82)
        atlas.add_region("beard", (158, 145, 132), shiny_color=(242, 232, 162), roughness=0.84)
        atlas.add_region("paw_tip", (52, 56, 58), shiny_color=(52, 56, 58), roughness=0.68)
        atlas.add_region("ear_out", (58, 62, 64), shiny_color=(58, 62, 64), roughness=0.72)
        atlas.add_region("ear_in", (214, 208, 202), shiny_color=(232, 226, 218), roughness=0.76)
        atlas.add_region("coin", (68, 72, 78), shiny_color=(68, 72, 78), roughness=0.28, metallic=0.86, custom_painter="koban_coin")
        atlas.add_region("claw", (44, 48, 52), shiny_color=(44, 48, 52), roughness=0.24, metallic=0.78)
        atlas.add_region("mouth", (248, 248, 248), shiny_color=(248, 248, 248), roughness=0.35, custom_painter="fanged_mouth")
        atlas.add_region(
            "eye", (236, 198, 60), roughness=0.14,
            custom_painter="slit_eye",
            painter_params={
                "sclera": (236, 198, 60),
                "shiny_sclera": (248, 248, 246),
            },
        )
    else:
        atlas.add_region("body", (239, 230, 196), shiny_color=(242, 228, 174), roughness=0.74)
        atlas.add_region("paw_tip", (168, 123, 76), shiny_color=(206, 101, 112), roughness=0.76)
        atlas.add_region("ear_out", (42, 38, 38), shiny_color=(42, 38, 38), roughness=0.72)
        atlas.add_region("ear_in", (139, 103, 70), shiny_color=(196, 102, 112), roughness=0.76)
        atlas.add_region("coin", (242, 201, 76), shiny_color=(250, 217, 68), roughness=0.22, metallic=0.88, custom_painter="koban_coin")
        atlas.add_region("mouth", (196, 116, 138), shiny_color=(196, 116, 138), roughness=0.65)
        atlas.add_region("fang", (250, 250, 252), shiny_color=(250, 250, 252), roughness=0.25)
        atlas.add_region(
            "eye", (248, 248, 245), roughness=0.14,
            custom_painter="slit_eye",
            painter_params={"sclera": (248, 248, 245)},
        )

    b = CreatureBuilder(variant, atlas)

    if is_galar:
        # GALARIAN MEOWTH: Stocky Viking feline wrapped in a huge wild shaggy beard/mane!
        b.add_loft(
            "torso", "pelvis", "body",
            [((0.0, 0.0, 0.20), 0.105, 0.095, 0.0), ((0.0, 0.0, 0.34), 0.135, 0.125, 0.0), ((0.0, 0.0, 0.48), 0.125, 0.115, 0.0)],
            segments=14,
        )
        # Massive round fluffy head/beard mass
        b.add_ellipsoid("head_core", "head", "beard", (0.0, 0.0, 0.56), (0.205, 0.175, 0.185), segments=18, ring_count=12)
        # Layered sculpted shaggy Viking beard spikes around cheeks & lower belly
        for idx, (ang_deg, z_off, tip_len) in enumerate((
            (0, -0.14, 0.13), (32, -0.12, 0.14), (-32, -0.12, 0.14),
            (62, -0.06, 0.15), (-62, -0.06, 0.15),
            (84, 0.02, 0.15), (-84, 0.02, 0.15),
            (108, 0.09, 0.12), (-108, 0.09, 0.12),
        )):
            rad = math.radians(ang_deg)
            bx = math.sin(rad) * 0.17
            by = -0.06 - math.cos(rad) * 0.08
            bz = 0.54 + z_off
            tx = bx + math.sin(rad) * tip_len
            ty = by - 0.03
            tz = bz - 0.07 + (0.05 if abs(ang_deg) > 80 else 0.0)
            b.add_cone_spike(f"beard_spike_{idx}", "head", "beard", (bx, by, bz), (tx, ty, tz), 0.058, 0.044, segments=8)
        # Signature dark curved Viking brow-horns flanking the iron coin!
        b.add_cone_spike("viking_horn_l", "head", "ear_out", (0.075, -0.08, 0.70), (0.125, -0.10, 0.85), 0.044, 0.034, segments=8, bend=(-0.03, 0.0, 0.02), mirror_x=True)
        # Dark iron metallic koban coin
        b.add_ellipsoid("koban_coin", "head", "coin", (0.0, -0.175, 0.72), (0.052, 0.032, 0.078), segments=14, ring_count=10, uv_mode="front_plane")
        # Ears behind Viking horns
        b.add_sculpted_ear("ear_l", "ear_l", "ear_out", "ear_in", base=(0.14, 0.02, 0.67), tip=(0.24, 0.04, 0.86), width=0.076, depth=0.032, mirror_x=True)
        # Wide yellow vertical-slit eyes
        b.add_ellipsoid("eye_l", "head", "eye", (0.078, -0.172, 0.60), (0.044, 0.022, 0.058), rot_deg=(0, 0, 14), segments=12, ring_count=8, uv_mode="front_plane", mirror_x=True)
        # Wide jagged fanged grin!
        b.add_ellipsoid("grin", "head", "mouth", (0.0, -0.175, 0.495), (0.125, 0.026, 0.048), segments=12, ring_count=8, uv_mode="front_plane")
        # Stocky arms + 3 sharp black steel claws per hand!
        b.add_loft("arm_l", "arm_l", "body", [((0.15, 0.0, 0.46), 0.042, 0.042, 0.0), ((0.27, -0.04, 0.44), 0.044, 0.042, 0.0)], segments=10, mirror_x=True)
        b.add_ellipsoid("hand_l", "hand_l", "body", (0.31, -0.05, 0.43), (0.054, 0.046, 0.048), segments=10, ring_count=8, mirror_x=True)
        for k, (dy, dz) in enumerate(((-0.02, 0.03), (-0.03, 0.0), (-0.02, -0.03))):
            b.add_cone_spike(f"steel_claw_{k}_l", "hand_l", "claw", (0.34, -0.05 + dy, 0.43 + dz), (0.44, -0.09 + dy, 0.45 + dz * 1.4), 0.015, 0.012, segments=6, mirror_x=True)
        # Stocky legs & dark feet
        b.add_loft("leg_l", "leg_l", "body", [((0.085, 0.0, 0.24), 0.046, 0.046, 0.0), ((0.095, 0.0, 0.11), 0.040, 0.040, 0.0)], segments=10, mirror_x=True)
        b.add_ellipsoid("foot_l", "foot_l", "paw_tip", (0.095, -0.045, 0.055), (0.050, 0.074, 0.048), segments=12, ring_count=8, mirror_x=True)
        add_curled_meowth_tail(b, "body", "paw_tip", base_y=0.11, base_z=0.22)

    else:
        # KANTO & ALOLAN MEOWTH: Agile stylized biped feline!
        slim = 0.90 if is_alola else 1.0
        b.add_loft(
            "torso", "pelvis", "body",
            [
                ((0.0, 0.0, 0.21), 0.088 * slim, 0.082 * slim, 0.0),
                ((0.0, 0.0, 0.32), 0.105 * slim, 0.096 * slim, 0.0),
                ((0.0, 0.0, 0.46), 0.082 * slim, 0.078 * slim, 0.0),
            ],
            segments=14,
        )
        # Iconic big round stylized cat head (wider oval)
        b.add_ellipsoid("head_main", "head", "body", (0.0, 0.0, 0.60), (0.195, 0.160, 0.155), segments=18, ring_count=12)
        # Metallic gold ribbed koban coin on forehead!
        b.add_ellipsoid("koban_coin", "head", "coin", (0.0, -0.155, 0.695), (0.048, 0.026, 0.072), segments=14, ring_count=10, uv_mode="front_plane")
        # Tall pointed ears with dark outer rim + colored inner ear
        b.add_sculpted_ear("ear_l", "ear_l", "ear_out", "ear_in", base=(0.125, 0.01, 0.69), tip=(0.235, 0.02, 0.89), width=0.078, depth=0.032, tilt_deg=-10.0, mirror_x=True)

        # 6 Crisp Whiskers (2 forehead upright + 2 cheek pairs; gently curved upward on Alolan!)
        bend_w = (0.0, 0.0, 0.035) if is_alola else (0.0, 0.0, 0.0)
        b.add_cone_spike("whisker_top_l", "head", "body", (0.055, -0.12, 0.72), (0.105, -0.14, 0.90), 0.011, 0.009, segments=6, bend=(-0.015, 0.0, 0.0) if is_alola else (0, 0, 0), mirror_x=True)
        b.add_cone_spike("whisker_cheek1_l", "head", "body", (0.17, -0.07, 0.60), (0.31, -0.09, 0.66 if is_alola else 0.65), 0.011, 0.009, segments=6, bend=bend_w, mirror_x=True)
        b.add_cone_spike("whisker_cheek2_l", "head", "body", (0.17, -0.07, 0.56), (0.31, -0.09, 0.60 if is_alola else 0.54), 0.011, 0.009, segments=6, bend=bend_w, mirror_x=True)

        # Big expressive cat eyes (Alolan has smug half-lidded eyes!)
        eye_h = 0.048 if is_alola else 0.062
        eye_w = 0.050 if is_alola else 0.046
        b.add_ellipsoid(
            "eye_l", "head", "eye",
            (0.084, -0.148, 0.595), (eye_w, 0.022, eye_h),
            rot_deg=(0.0, 0.0, 20.0), segments=12, ring_count=10, uv_mode="front_plane", mirror_x=True,
        )
        # Mouth + fangs
        if is_alola:
            # Smug closed smirk with two crisp little white fangs
            b.add_loft(
                "smirk", "head", "mouth",
                [((-0.055, -0.155, 0.525), 0.006, 0.006, 0.0), ((0.0, -0.162, 0.514), 0.006, 0.006, 0.0), ((0.055, -0.155, 0.525), 0.006, 0.006, 0.0)],
                segments=6,
            )
            b.add_cone_spike("fang_l", "head", "fang", (0.044, -0.156, 0.520), (0.046, -0.158, 0.495), 0.009, 0.008, segments=6, mirror_x=True)
        else:
            # Cheerful open Kanto Meowth grin + fangs
            b.add_ellipsoid("mouth_open", "head", "mouth", (0.0, -0.150, 0.512), (0.070, 0.022, 0.036), segments=10, ring_count=8)
            b.add_cone_spike("fang_l", "head", "fang", (0.054, -0.154, 0.534), (0.056, -0.156, 0.510), 0.009, 0.008, segments=6, mirror_x=True)

        # Slender Agile Arms & 3-Lobed Rounded Paws
        b.add_loft(
            "arm_l", "arm_l", "body",
            [((0.088, 0.0, 0.44), 0.032, 0.032, 0.0), ((0.18, -0.02, 0.41), 0.028, 0.028, 0.0), ((0.25, -0.04, 0.39), 0.028, 0.028, 0.0)],
            segments=10, mirror_x=True,
        )
        b.add_ellipsoid("hand_l", "hand_l", "body", (0.28, -0.05, 0.385), (0.045, 0.038, 0.038), segments=10, ring_count=8, mirror_x=True)
        # Legs + Contrasting Colored Paws
        b.add_loft(
            "leg_l", "leg_l", "body",
            [((0.068, 0.0, 0.24), 0.036, 0.036, 0.0), ((0.078, 0.0, 0.14), 0.030, 0.030, 0.0)],
            segments=10, mirror_x=True,
        )
        b.add_loft(
            "shin_tip_l", "foot_l", "paw_tip",
            [((0.078, 0.0, 0.145), 0.032, 0.032, 0.0), ((0.084, -0.02, 0.055), 0.035, 0.036, 0.0)],
            segments=10, mirror_x=True,
        )
        b.add_ellipsoid("foot_pad_l", "foot_l", "paw_tip", (0.085, -0.065, 0.036), (0.042, 0.068, 0.034), segments=12, ring_count=8, mirror_x=True)
        add_curled_meowth_tail(b, "body", "paw_tip", base_y=0.08, base_z=0.23)

    # --- Render Textures, Assemble Rig, Animate, Export Bedrock, Render Previews ---
    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"
    tex_stats = atlas.render_textures(tex_base, tex_shiny, tex_mer)

    bones_spec = make_meowth_bones()
    arm_obj, mesh_obj, mesh_stats = b.build_unified_mesh_and_rig(bones_spec, tex_base, tex_mer if tex_stats["mer_saved"] else None)

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, make_meowth_animations(), anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    ts_std = GAMEREADY_DIR / "TEXTURES" / f"{variant}.texture_set.json"
    ts_shy = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.texture_set.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, atlas.size, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out, ts_std, ts_shy,
    )

    proto_v1 = PROTOTYPES_DIR / "POKEMON_03" / "V001"
    preview_dir = proto_v1 / "PREVIEWS"
    pose_act = "victory" if not is_galar else "attack"
    raw_views = render_raw_preview_views(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_V001.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out, ts_std if tex_stats["mer_saved"] else None, ts_shy if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_03",
        "version": "V001",
        "creature_id": variant,
        "display_title": display_map[variant],
        "preview_dir": str(preview_dir),
        "raw_views": raw_views,
        "pose_action": pose_act,
        "master_blend_path": str(master_blend),
        "base_tex_path": str(tex_base),
        "shiny_tex_path": str(tex_shiny),
        "mer_tex_path": str(tex_mer) if tex_stats["mer_saved"] else None,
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


def main() -> int:
    for v in ("meowth", "meowth-alola", "meowth-galar"):
        build_meowth_variant(v)
    return 0


if __name__ == "__main__":
    sys.exit(main())

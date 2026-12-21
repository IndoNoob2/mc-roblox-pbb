#!/usr/bin/env python3
"""
Stage B — POKEMON 01 V001 Builder: Charizard, Mega Charizard X, Mega Charizard Y (+ Shinies).
Stylized Smooth 3D target: 2,000-8,000 tris, 512x512 atlas + selective MER, shared winged-dragon rig,
14 tailored animations, Bedrock poly_mesh export, and multi-angle EEVEE studio previews.
"""

from __future__ import annotations

import json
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


def make_charizard_bones() -> list[dict[str, Any]]:
    return [
        {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.18)},
        {"name": "pelvis", "parent": "root", "head": (0.0, 0.02, 0.54), "tail": (0.0, 0.0, 0.78)},
        {"name": "chest", "parent": "pelvis", "head": (0.0, 0.0, 0.78), "tail": (0.0, -0.02, 1.12)},
        {"name": "neck", "parent": "chest", "head": (0.0, -0.02, 1.08), "tail": (0.0, -0.10, 1.46)},
        {"name": "head", "parent": "neck", "head": (0.0, -0.10, 1.46), "tail": (0.0, -0.34, 1.56)},
        {"name": "jaw", "parent": "head", "head": (0.0, -0.14, 1.45), "tail": (0.0, -0.34, 1.43)},
        # Left & Right Wings
        {"name": "wing_l", "parent": "chest", "head": (0.14, 0.12, 1.04), "tail": (0.58, 0.24, 1.42)},
        {"name": "wing_outer_l", "parent": "wing_l", "head": (0.58, 0.24, 1.42), "tail": (1.12, 0.26, 1.12)},
        {"name": "wing_r", "parent": "chest", "head": (-0.14, 0.12, 1.04), "tail": (-0.58, 0.24, 1.42)},
        {"name": "wing_outer_r", "parent": "wing_r", "head": (-0.58, 0.24, 1.42), "tail": (-1.12, 0.26, 1.12)},
        # Left & Right Arms
        {"name": "arm_l", "parent": "chest", "head": (0.20, -0.05, 1.02), "tail": (0.40, -0.18, 0.92)},
        {"name": "forearm_l", "parent": "arm_l", "head": (0.40, -0.18, 0.92), "tail": (0.50, -0.30, 0.84)},
        {"name": "arm_r", "parent": "chest", "head": (-0.20, -0.05, 1.02), "tail": (-0.40, -0.18, 0.92)},
        {"name": "forearm_r", "parent": "arm_r", "head": (-0.40, -0.18, 0.92), "tail": (-0.50, -0.30, 0.84)},
        # Left & Right Legs
        {"name": "leg_l", "parent": "pelvis", "head": (0.23, 0.02, 0.56), "tail": (0.28, -0.02, 0.28)},
        {"name": "foot_l", "parent": "leg_l", "head": (0.28, -0.02, 0.28), "tail": (0.30, -0.16, 0.06)},
        {"name": "leg_r", "parent": "pelvis", "head": (-0.23, 0.02, 0.56), "tail": (-0.28, -0.02, 0.28)},
        {"name": "foot_r", "parent": "leg_r", "head": (-0.28, -0.02, 0.28), "tail": (-0.30, -0.16, 0.06)},
        # Multi-segment Tail + Flame
        {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.22, 0.44), "tail": (0.04, 0.62, 0.34)},
        {"name": "tail_2", "parent": "tail_1", "head": (0.04, 0.62, 0.34), "tail": (0.18, 1.02, 0.38)},
        {"name": "tail_3", "parent": "tail_2", "head": (0.18, 1.02, 0.38), "tail": (0.34, 1.32, 0.62)},
        {"name": "tail_flame", "parent": "tail_3", "head": (0.34, 1.32, 0.62), "tail": (0.34, 1.34, 0.94)},
    ]


def make_charizard_animations() -> dict[str, dict[str, Any]]:
    return {
        "idle": {
            "loop": True,
            "duration": 2.0,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 1.0: [3.5, 0, 0], 2.0: [0, 0, 0]}},
                "neck": {"rotation": {0.0: [0, 0, 0], 1.0: [-4.0, 0, 0], 2.0: [0, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 0, 0], 1.0: [0, -8, -5], 2.0: [0, 0, 0]}},
                "wing_r": {"rotation": {0.0: [0, 0, 0], 1.0: [0, 8, 5], 2.0: [0, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, -5], 1.0: [0, 0, 7], 2.0: [0, 0, -5]}},
                "tail_2": {"rotation": {0.0: [0, 0, -8], 1.0: [0, 0, 10], 2.0: [0, 0, -8]}},
                "tail_flame": {"scale": {0.0: [1.0, 1.0, 1.0], 0.5: [1.08, 1.08, 1.14], 1.0: [0.95, 0.95, 0.92], 1.5: [1.06, 1.06, 1.12], 2.0: [1.0, 1.0, 1.0]}},
            },
        },
        "walk": {
            "loop": True,
            "duration": 1.2,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.3: [0, 0.8, 0], 0.6: [0, 0, 0], 0.9: [0, 0.8, 0], 1.2: [0, 0, 0]}, "rotation": {0.0: [4, -4, 0], 0.6: [4, 4, 0], 1.2: [4, -4, 0]}},
                "leg_l": {"rotation": {0.0: [-22, 0, 0], 0.6: [22, 0, 0], 1.2: [-22, 0, 0]}},
                "leg_r": {"rotation": {0.0: [22, 0, 0], 0.6: [-22, 0, 0], 1.2: [22, 0, 0]}},
                "arm_l": {"rotation": {0.0: [14, 0, 0], 0.6: [-12, 0, 0], 1.2: [14, 0, 0]}},
                "arm_r": {"rotation": {0.0: [-12, 0, 0], 0.6: [14, 0, 0], 1.2: [-12, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, 10], 0.6: [0, 0, -10], 1.2: [0, 0, 10]}},
            },
        },
        "run": {
            "loop": True,
            "duration": 0.75,
            "bones": {
                "pelvis": {"rotation": {0.0: [14, 0, 0], 0.375: [18, 0, 0], 0.75: [14, 0, 0]}, "position": {0.0: [0, 0, 0], 0.19: [0, 1.6, 0], 0.375: [0, 0, 0], 0.56: [0, 1.6, 0], 0.75: [0, 0, 0]}},
                "leg_l": {"rotation": {0.0: [-34, 0, 0], 0.375: [34, 0, 0], 0.75: [-34, 0, 0]}},
                "leg_r": {"rotation": {0.0: [34, 0, 0], 0.375: [-34, 0, 0], 0.75: [34, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, -18, -10], 0.375: [0, -5, -4], 0.75: [0, -18, -10]}},
                "wing_r": {"rotation": {0.0: [0, 18, 10], 0.375: [0, 5, 4], 0.75: [0, 18, 10]}},
            },
        },
        "fly": {
            "loop": True,
            "duration": 1.0,
            "bones": {
                "pelvis": {"position": {0.0: [0, 6.0, 0], 0.5: [0, 9.5, 0], 1.0: [0, 6.0, 0]}, "rotation": {0.0: [24, 0, 0], 0.5: [20, 0, 0], 1.0: [24, 0, 0]}},
                "neck": {"rotation": {0.0: [-18, 0, 0], 0.5: [-14, 0, 0], 1.0: [-18, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, -28, -28], 0.45: [0, 22, 34], 1.0: [0, -28, -28]}},
                "wing_outer_l": {"rotation": {0.0: [0, -15, -18], 0.45: [0, 26, 22], 1.0: [0, -15, -18]}},
                "wing_r": {"rotation": {0.0: [0, 28, 28], 0.45: [0, -22, -34], 1.0: [0, 28, 28]}},
                "wing_outer_r": {"rotation": {0.0: [0, 15, 18], 0.45: [0, -26, -22], 1.0: [0, 15, 18]}},
                "leg_l": {"rotation": {0.0: [28, 0, 0], 0.5: [20, 0, 0], 1.0: [28, 0, 0]}},
                "leg_r": {"rotation": {0.0: [28, 0, 0], 0.5: [20, 0, 0], 1.0: [28, 0, 0]}},
                "tail_1": {"rotation": {0.0: [-14, 0, 0], 0.5: [-6, 0, 0], 1.0: [-14, 0, 0]}},
            },
        },
        "jump": {
            "loop": False,
            "duration": 0.9,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.2: [0, -2.5, 0], 0.5: [0, 9.0, 0], 0.9: [0, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 0, 0], 0.35: [0, 20, 25], 0.9: [0, 0, 0]}},
                "wing_r": {"rotation": {0.0: [0, 0, 0], 0.35: [0, -20, -25], 0.9: [0, 0, 0]}},
            },
        },
        "attack": {
            "loop": False,
            "duration": 0.9,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.25: [-12, -18, 0], 0.5: [16, 22, 0], 0.9: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.25: [-45, -20, -25], 0.5: [38, 28, 12], 0.9: [0, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 0, 0], 0.45: [0, -22, -18], 0.9: [0, 0, 0]}},
                "wing_r": {"rotation": {0.0: [0, 0, 0], 0.45: [0, 22, 18], 0.9: [0, 0, 0]}},
                "jaw": {"rotation": {0.0: [0, 0, 0], 0.45: [26, 0, 0], 0.9: [0, 0, 0]}},
            },
        },
        "special_attack": {
            "loop": False,
            "duration": 1.3,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.35: [-16, 0, 0], 0.7: [14, 0, 0], 1.3: [0, 0, 0]}},
                "neck": {"rotation": {0.0: [0, 0, 0], 0.35: [-22, 0, 0], 0.7: [18, 0, 0], 1.3: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.35: [-16, 0, 0], 0.7: [8, 0, 0], 1.3: [0, 0, 0]}},
                "jaw": {"rotation": {0.0: [0, 0, 0], 0.5: [38, 0, 0], 0.95: [34, 0, 0], 1.3: [0, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 0, 0], 0.5: [0, -26, -20], 1.3: [0, 0, 0]}},
                "wing_r": {"rotation": {0.0: [0, 0, 0], 0.5: [0, 26, 20], 1.3: [0, 0, 0]}},
                "tail_flame": {"scale": {0.0: [1, 1, 1], 0.6: [1.45, 1.45, 1.6], 1.3: [1, 1, 1]}},
            },
        },
        "damage": {
            "loop": False,
            "duration": 0.6,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.18: [-22, 10, 0], 0.6: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.18: [-18, -14, 0], 0.6: [0, 0, 0]}},
            },
        },
        "faint": {
            "loop": False,
            "duration": 1.2,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.6: [0, -5.0, 2.0], 1.2: [0, -7.2, 4.0]}, "rotation": {0.0: [0, 0, 0], 1.2: [78, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 0, 0], 1.2: [0, 32, 30]}},
                "wing_r": {"rotation": {0.0: [0, 0, 0], 1.2: [0, -32, -30]}},
                "tail_flame": {"scale": {0.0: [1, 1, 1], 1.2: [0.45, 0.45, 0.45]}},
            },
        },
        "victory": {
            "loop": False,
            "duration": 1.4,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.5: [-18, 0, 0], 1.0: [-14, 0, 0], 1.4: [0, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 0, 0], 0.5: [0, -32, -26], 1.4: [0, 0, 0]}},
                "wing_r": {"rotation": {0.0: [0, 0, 0], 0.5: [0, 32, 26], 1.4: [0, 0, 0]}},
                "jaw": {"rotation": {0.0: [0, 0, 0], 0.5: [34, 0, 0], 1.1: [28, 0, 0], 1.4: [0, 0, 0]}},
            },
        },
        "summon": {
            "loop": False,
            "duration": 0.7,
            "bones": {
                "root": {"scale": {0.0: [0.1, 0.1, 0.1], 0.45: [1.08, 1.08, 1.08], 0.7: [1.0, 1.0, 1.0]}},
                "wing_l": {"rotation": {0.0: [0, 30, 30], 0.55: [0, -14, -12], 0.7: [0, 0, 0]}},
                "wing_r": {"rotation": {0.0: [0, -30, -30], 0.55: [0, 14, 12], 0.7: [0, 0, 0]}},
            },
        },
        "return": {
            "loop": False,
            "duration": 0.5,
            "bones": {
                "root": {"scale": {0.0: [1.0, 1.0, 1.0], 0.5: [0.05, 0.05, 0.05]}},
            },
        },
        "mega_evolution": {
            "loop": False,
            "duration": 1.5,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.5: [0, -1.8, 0], 1.0: [0, 3.2, 0], 1.5: [0, 0, 0]}},
                "chest": {"rotation": {0.0: [0, 0, 0], 0.45: [16, 0, 0], 0.95: [-24, 0, 0], 1.5: [0, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 0, 0], 0.45: [0, 34, 24], 0.95: [0, -34, -26], 1.5: [0, 0, 0]}},
                "wing_r": {"rotation": {0.0: [0, 0, 0], 0.45: [0, -34, -24], 0.95: [0, 34, 26], 1.5: [0, 0, 0]}},
                "jaw": {"rotation": {0.0: [0, 0, 0], 0.95: [38, 0, 0], 1.5: [0, 0, 0]}},
            },
        },
        "sleep": {
            "loop": True,
            "duration": 3.0,
            "bones": {
                "pelvis": {"position": {0.0: [0, -4.8, 0], 1.5: [0, -4.4, 0], 3.0: [0, -4.8, 0]}, "rotation": {0.0: [18, 0, 0], 3.0: [18, 0, 0]}},
                "neck": {"rotation": {0.0: [28, 0, 0], 1.5: [32, 0, 0], 3.0: [28, 0, 0]}},
                "wing_l": {"rotation": {0.0: [0, 28, 22], 3.0: [0, 28, 22]}},
                "wing_r": {"rotation": {0.0: [0, -28, -22], 3.0: [0, -28, -22]}},
            },
        },
    }


def build_charizard_variant(variant: str) -> dict[str, Any]:
    """
    variant in ('charizard', 'charizard-mega-x', 'charizard-mega-y')
    """
    clear_scene()
    is_mx = variant == "charizard-mega-x"
    is_my = variant == "charizard-mega-y"
    display_map = {
        "charizard": "Charizard (#0006)",
        "charizard-mega-x": "Mega Charizard X (#0006)",
        "charizard-mega-y": "Mega Charizard Y (#0006)",
    }

    # 512x512 stylized atlas (clean Loomian-style color blocks + selective MER for flames/eyes)
    atlas = StylizedAtlas(size=512, grid=4)
    if is_mx:
        atlas.add_region("body", (58, 59, 66), shiny_color=(16, 138, 108), roughness=0.66)
        atlas.add_region("belly", (134, 202, 236), shiny_color=(200, 234, 228), roughness=0.72)
        atlas.add_region("wing_inner", (38, 88, 146), shiny_color=(142, 46, 58), roughness=0.76)
        atlas.add_region("accent", (56, 198, 255), shiny_color=(240, 88, 72), roughness=0.38, emissive=0.22)
        atlas.add_region("claws", (242, 244, 248), shiny_color=(242, 244, 248), roughness=0.35)
        atlas.add_region("mouth_in", (175, 86, 108), shiny_color=(175, 86, 108), roughness=0.65)
        atlas.add_region(
            "eye", (246, 246, 242), roughness=0.14,
            custom_painter="dragon_eye",
            painter_params={"iris": (210, 44, 48), "shiny_iris": (196, 62, 72)},
        )
        atlas.add_region(
            "flame_outer", (58, 202, 255), shiny_color=(58, 202, 255), roughness=0.25, emissive=0.95,
            custom_painter="flame_grad",
            painter_params={"outer": (36, 168, 255), "inner": (195, 246, 255), "shiny_outer": (36, 168, 255), "shiny_inner": (195, 246, 255)},
        )
        atlas.add_region("flame_core", (220, 252, 255), shiny_color=(220, 252, 255), roughness=0.18, emissive=1.0)
    elif is_my:
        atlas.add_region("body", (232, 130, 74), shiny_color=(88, 78, 96), roughness=0.68)
        atlas.add_region("belly", (240, 227, 173), shiny_color=(215, 211, 184), roughness=0.74)
        atlas.add_region("wing_inner", (34, 96, 114), shiny_color=(178, 48, 63), roughness=0.76)
        atlas.add_region("accent", (232, 130, 74), shiny_color=(88, 78, 96), roughness=0.65)
        atlas.add_region("claws", (244, 244, 246), shiny_color=(240, 240, 244), roughness=0.35)
        atlas.add_region("mouth_in", (178, 76, 86), shiny_color=(178, 76, 86), roughness=0.65)
        atlas.add_region(
            "eye", (246, 246, 242), roughness=0.14,
            custom_painter="dragon_eye",
            painter_params={"iris": (42, 136, 160), "shiny_iris": (205, 42, 48)},
        )
        atlas.add_region(
            "flame_outer", (245, 92, 34), shiny_color=(245, 92, 34), roughness=0.25, emissive=0.95,
            custom_painter="flame_grad",
            painter_params={"outer": (238, 68, 22), "inner": (255, 242, 132)},
        )
        atlas.add_region("flame_core", (255, 248, 178), shiny_color=(255, 248, 178), roughness=0.18, emissive=1.0)
    else:
        atlas.add_region("body", (234, 124, 62), shiny_color=(52, 52, 58), roughness=0.68)
        atlas.add_region("belly", (244, 225, 161), shiny_color=(240, 223, 173), roughness=0.74)
        atlas.add_region("wing_inner", (28, 110, 125), shiny_color=(168, 40, 52), roughness=0.76)
        atlas.add_region("accent", (234, 124, 62), shiny_color=(52, 52, 58), roughness=0.68)
        atlas.add_region("claws", (244, 244, 246), shiny_color=(244, 244, 246), roughness=0.35)
        atlas.add_region("mouth_in", (176, 74, 86), shiny_color=(176, 74, 86), roughness=0.65)
        atlas.add_region(
            "eye", (246, 246, 242), roughness=0.14,
            custom_painter="dragon_eye",
            painter_params={"iris": (34, 126, 144), "shiny_iris": (48, 154, 178)},
        )
        atlas.add_region(
            "flame_outer", (245, 92, 34), shiny_color=(245, 92, 34), roughness=0.25, emissive=0.95,
            custom_painter="flame_grad",
            painter_params={"outer": (238, 68, 22), "inner": (255, 242, 132)},
        )
        atlas.add_region("flame_core", (255, 248, 178), shiny_color=(255, 248, 178), roughness=0.18, emissive=1.0)

    b = CreatureBuilder(variant, atlas)

    # 1. Pear-shaped Dragon Torso (Pelvis + Chest)
    torso_w = 0.92 if is_my else 1.0
    b.add_loft(
        "pelvis_torso", "pelvis", "body",
        [
            ((0.0, 0.04, 0.36), 0.23 * torso_w, 0.22, 0.0),
            ((0.0, 0.02, 0.52), 0.33 * torso_w, 0.30, 0.0),
            ((0.0, 0.00, 0.72), 0.30 * torso_w, 0.27, 0.0),
            ((0.0, -0.01, 0.84), 0.24 * torso_w, 0.22, 0.0),
        ],
        segments=14,
    )
    b.add_loft(
        "upper_chest", "chest", "body",
        [
            ((0.0, -0.01, 0.78), 0.25 * torso_w, 0.22, 0.0),
            ((0.0, -0.02, 0.96), 0.22 * torso_w, 0.19, 0.0),
            ((0.0, -0.03, 1.12), 0.16 * torso_w, 0.15, 0.0),
        ],
        segments=14,
    )
    # Contoured Cream / Sky-Blue Belly Plate (lower & upper)
    b.add_ellipsoid("belly_lower", "pelvis", "belly", (0.0, -0.15, 0.60), (0.24 * torso_w, 0.16, 0.25), segments=14, ring_count=10, taper_z=-0.22)
    b.add_ellipsoid("belly_upper", "chest", "belly", (0.0, -0.11, 0.90), (0.17 * torso_w, 0.12, 0.19), segments=12, ring_count=8, taper_z=-0.28)

    # 2. Smooth S-Curved Dragon Neck
    neck_h = 1.50 if is_my else 1.46
    b.add_loft(
        "neck_main", "neck", "body",
        [
            ((0.0, -0.02, 1.06), 0.135 * torso_w, 0.135, 0.0),
            ((0.0, -0.05, 1.24), 0.112 * torso_w, 0.115, 0.0),
            ((0.0, -0.09, neck_h), 0.102 * torso_w, 0.105, 0.0),
        ],
        segments=12,
    )
    # Front neck cream/blue stripe (prominent on Mega X & Y)
    if is_mx or is_my:
        b.add_loft(
            "neck_front_plate", "neck", "belly",
            [
                ((0.0, -0.11, 1.04), 0.10 * torso_w, 0.055, 0.0),
                ((0.0, -0.13, 1.24), 0.08 * torso_w, 0.045, 0.0),
                ((0.0, -0.15, neck_h - 0.02), 0.075 * torso_w, 0.042, 0.0),
            ],
            segments=10,
        )

    # Mega X dorsal neck spikes
    if is_mx:
        for idx, (ny, nz, sp_len) in enumerate(((0.08, 1.15, 0.11), (0.06, 1.27, 0.10), (0.04, 1.38, 0.08))):
            b.add_cone_spike(f"neck_spike_{idx}", "neck", "body", (0.0, ny, nz), (0.0, ny + sp_len, nz + 0.05), 0.032, 0.022, segments=6)

    # 3. Expressive Dragon Head, Snout, Brow Ridges, Jaw, Eyes, Fangs & Horns
    hz = neck_h + 0.05
    b.add_ellipsoid("cranium", "head", "body", (0.0, -0.13, hz + 0.03), (0.145, 0.155, 0.125), segments=14, ring_count=10)
    # Upper snout loft tapering smoothly forward (-Y)
    b.add_loft(
        "snout_upper", "head", "body",
        [
            ((0.0, -0.18, hz + 0.02), 0.125, 0.085, 0.0),
            ((0.0, -0.30, hz + 0.00), 0.098, 0.062, 0.0),
            ((0.0, -0.40, hz - 0.01), 0.072, 0.046, 0.0),
        ],
        segments=12,
    )
    # Nostril bumps
    b.add_ellipsoid("nostril_l", "head", "body", (0.036, -0.39, hz + 0.026), (0.024, 0.026, 0.018), segments=8, ring_count=6, mirror_x=True)
    # Fierce angled brow ridges
    b.add_loft(
        "brow_l", "head", "body",
        [
            ((0.06, -0.24, hz + 0.09), 0.026, 0.020, 0.0),
            ((0.12, -0.18, hz + 0.105), 0.030, 0.022, 0.0),
            ((0.12, -0.10, hz + 0.10), 0.026, 0.020, 0.0),
        ],
        segments=8, mirror_x=True,
    )
    # Expressive dragon eyes (side-angled smooth oval plates)
    b.add_ellipsoid(
        "eye_l", "head", "eye",
        (0.115, -0.215, hz + 0.052), (0.028, 0.054, 0.038),
        rot_deg=(0.0, 0.0, -24.0), segments=10, ring_count=8, uv_mode="side_plane", mirror_x=True,
    )
    # Articulated lower jaw + mouth interior + crisp white fangs
    jaw_reg = "belly" if (is_mx or is_my) else "body"
    b.add_loft(
        "lower_jaw", "jaw", jaw_reg,
        [
            ((0.0, -0.15, hz - 0.05), 0.115, 0.048, 0.0),
            ((0.0, -0.28, hz - 0.06), 0.088, 0.038, 0.0),
            ((0.0, -0.37, hz - 0.055), 0.062, 0.030, 0.0),
        ],
        segments=10,
    )
    b.add_ellipsoid("mouth_inner", "jaw", "mouth_in", (0.0, -0.25, hz - 0.035), (0.072, 0.10, 0.024), segments=8, ring_count=6)
    b.add_cone_spike("fang_upper_l", "head", "claws", (0.058, -0.33, hz - 0.032), (0.062, -0.33, hz - 0.072), 0.014, 0.012, segments=6, mirror_x=True)

    # Head Horns (Distinct per form!)
    if is_mx:
        # Sweeping long black horns with glowing cyan tips + cheek spikes + twin blue mouth flames!
        b.add_cone_spike("horn_base_l", "head", "body", (0.09, -0.07, hz + 0.11), (0.17, 0.12, hz + 0.30), 0.042, 0.034, segments=8, mirror_x=True)
        b.add_cone_spike("horn_tip_l", "head", "accent", (0.145, 0.06, hz + 0.24), (0.19, 0.17, hz + 0.36), 0.024, 0.020, segments=8, mirror_x=True)
        b.add_cone_spike("cheek_horn_l", "head", "body", (0.11, -0.05, hz + 0.02), (0.18, 0.08, hz + 0.08), 0.024, 0.020, segments=6, mirror_x=True)
        # Signature Mega Charizard X twin blue mouth flames!
        b.add_flame("mouth_flame_l", "head", "flame_outer", "flame_core", (0.08, -0.31, hz - 0.02), height=0.34, radius=0.052, direction=(0.62, 0.65, 0.38))
        b.add_flame("mouth_flame_r", "head", "flame_outer", "flame_core", (-0.08, -0.31, hz - 0.02), height=0.34, radius=0.052, direction=(-0.62, 0.65, 0.38))
    elif is_my:
        # Triple sweeping crest horns (long center crown horn + two angled side horns)
        b.add_cone_spike("horn_center", "head", "body", (0.0, -0.06, hz + 0.11), (0.0, 0.26, hz + 0.34), 0.046, 0.036, segments=8)
        b.add_cone_spike("horn_side_l", "head", "body", (0.09, -0.06, hz + 0.08), (0.18, 0.14, hz + 0.21), 0.032, 0.026, segments=8, mirror_x=True)
    else:
        # Classic Charizard twin backward-sweeping smooth horns
        b.add_cone_spike("horn_l", "head", "body", (0.082, -0.06, hz + 0.10), (0.14, 0.17, hz + 0.21), 0.038, 0.030, segments=8, mirror_x=True)

    # 4. Articulated Bat/Dragon Wings (Distinct silhouettes for Standard, Mega X, Mega Y!)
    if is_mx:
        # Mega X: Shoulder spikes + rugged elbow + hooked wing claw + 4-spike jagged cobalt blue wing feathers
        b.add_cone_spike("shoulder_spike_front_l", "chest", "accent", (0.21, -0.10, 1.02), (0.31, -0.18, 1.14), 0.045, 0.036, segments=8, mirror_x=True)
        b.add_cone_spike("shoulder_spike_back_l", "chest", "accent", (0.20, 0.04, 1.08), (0.28, 0.12, 1.24), 0.042, 0.035, segments=8, mirror_x=True)
        b.add_loft(
            "wing_arm_inner_l", "wing_l", "body",
            [((0.14, 0.12, 1.02), 0.052, 0.048, 0.0), ((0.44, 0.22, 1.26), 0.048, 0.044, 0.0), ((0.64, 0.26, 1.50), 0.052, 0.046, 0.0)],
            segments=8, mirror_x=True,
        )
        b.add_cone_spike("wing_hook_l", "wing_l", "body", (0.62, 0.25, 1.48), (0.52, 0.14, 1.62), 0.038, 0.030, segments=8, bend=(0.08, 0.0, 0.06), mirror_x=True)
        b.add_loft(
            "wing_arm_outer_l", "wing_outer_l", "body",
            [((0.64, 0.26, 1.50), 0.045, 0.040, 0.0), ((1.02, 0.30, 1.52), 0.034, 0.030, 0.0), ((1.32, 0.34, 1.42), 0.016, 0.015, 0.0)],
            segments=8, mirror_x=True,
        )
        # Jagged spiky feather-like wing panels
        top_inner = [(0.16, 0.14, 1.00), (0.40, 0.22, 1.24), (0.64, 0.26, 1.48)]
        bot_inner = [(0.16, 0.14, 0.72), (0.48, 0.24, 0.56), (0.68, 0.26, 0.80)]
        b.add_wing_membrane("wing_mem_in_l", "wing_l", "wing_inner", top_inner, bot_inner, thickness=0.022, mirror_x=True)
        top_outer = [(0.64, 0.26, 1.48), (0.98, 0.30, 1.50), (1.30, 0.34, 1.42)]
        bot_outer = [(0.68, 0.26, 0.80), (1.16, 0.32, 0.84), (1.38, 0.36, 1.18)]
        b.add_wing_membrane("wing_mem_out_l", "wing_outer_l", "wing_inner", top_outer, bot_outer, thickness=0.020, mirror_x=True)
        # Distinct Mega X protruding wing spikes along trailing edge
        for k, (bx, bz, tx, tz) in enumerate(((0.55, 0.86, 0.92, 0.56), (0.76, 1.02, 1.24, 0.78), (0.94, 1.20, 1.42, 1.06))):
            b.add_cone_spike(f"wing_blade_{k}_l", "wing_outer_l", "wing_inner", (bx, 0.28, bz), (tx, 0.34, tz), 0.075, 0.016, segments=6, mirror_x=True)
    elif is_my:
        # Mega Y: Huge sweeping aerodynamic wings with dramatic tall upper spurs & tattered trailing scallops
        b.add_loft(
            "wing_arm_inner_l", "wing_l", "body",
            [((0.14, 0.12, 1.04), 0.054, 0.048, 0.0), ((0.46, 0.22, 1.32), 0.050, 0.045, 0.0), ((0.68, 0.24, 1.54), 0.056, 0.048, 0.0)],
            segments=8, mirror_x=True,
        )
        # Tall curved upper Mega Y wing spur!
        b.add_cone_spike("wing_spur_l", "wing_l", "body", (0.66, 0.24, 1.52), (0.62, 0.22, 1.98), 0.052, 0.036, segments=8, bend=(0.08, 0.0, 0.04), mirror_x=True)
        b.add_loft(
            "wing_arm_outer_l", "wing_outer_l", "body",
            [((0.68, 0.24, 1.54), 0.050, 0.044, 0.0), ((1.06, 0.26, 1.38), 0.038, 0.034, 0.0), ((1.34, 0.28, 0.82), 0.018, 0.016, 0.0)],
            segments=8, mirror_x=True,
        )
        b.add_wing_membrane(
            "wing_mem_in_l", "wing_l", "wing_inner",
            [(0.16, 0.14, 1.02), (0.44, 0.22, 1.30), (0.68, 0.24, 1.52)],
            [(0.18, 0.14, 0.78), (0.46, 0.22, 0.84), (0.70, 0.26, 0.68)],
            thickness=0.020, mirror_x=True,
        )
        b.add_wing_membrane(
            "wing_mem_out_l", "wing_outer_l", "wing_inner",
            [(0.68, 0.24, 1.52), (1.04, 0.26, 1.36), (1.32, 0.28, 0.84)],
            [(0.70, 0.26, 0.68), (1.04, 0.28, 0.88), (1.32, 0.28, 0.74)],
            thickness=0.018, mirror_x=True,
        )
    else:
        # Classic Charizard bat-dragon wings with curved wing-arm, top spur, and arched teal membrane
        b.add_loft(
            "wing_arm_inner_l", "wing_l", "body",
            [((0.14, 0.12, 1.02), 0.050, 0.045, 0.0), ((0.40, 0.20, 1.24), 0.046, 0.042, 0.0), ((0.60, 0.24, 1.48), 0.048, 0.044, 0.0)],
            segments=8, mirror_x=True,
        )
        b.add_cone_spike("wing_spur_l", "wing_l", "body", (0.58, 0.24, 1.46), (0.56, 0.22, 1.66), 0.034, 0.028, segments=8, mirror_x=True)
        b.add_loft(
            "wing_arm_outer_l", "wing_outer_l", "body",
            [((0.60, 0.24, 1.48), 0.044, 0.040, 0.0), ((0.96, 0.26, 1.32), 0.036, 0.032, 0.0), ((1.20, 0.28, 0.82), 0.016, 0.016, 0.0)],
            segments=8, mirror_x=True,
        )
        b.add_wing_membrane(
            "wing_mem_in_l", "wing_l", "wing_inner",
            [(0.16, 0.14, 1.00), (0.40, 0.20, 1.24), (0.60, 0.24, 1.46)],
            [(0.16, 0.14, 0.76), (0.42, 0.22, 0.88), (0.64, 0.26, 0.68)],
            thickness=0.020, mirror_x=True,
        )
        b.add_wing_membrane(
            "wing_mem_out_l", "wing_outer_l", "wing_inner",
            [(0.60, 0.24, 1.46), (0.96, 0.26, 1.30), (1.18, 0.28, 0.84)],
            [(0.64, 0.26, 0.68), (0.94, 0.28, 0.96), (1.18, 0.28, 0.76)],
            thickness=0.018, mirror_x=True,
        )

    # 5. Arms, Hands & 3 Crisp Claws (+ Mega Y forearm fins!)
    b.add_loft(
        "arm_upper_l", "arm_l", "body",
        [((0.19, -0.04, 1.02), 0.062, 0.058, 0.0), ((0.31, -0.12, 0.96), 0.052, 0.050, 0.0), ((0.41, -0.19, 0.91), 0.046, 0.044, 0.0)],
        segments=10, mirror_x=True,
    )
    b.add_loft(
        "arm_lower_l", "forearm_l", "body",
        [((0.40, -0.18, 0.91), 0.046, 0.044, 0.0), ((0.48, -0.28, 0.85), 0.048, 0.042, 0.0)],
        segments=10, mirror_x=True,
    )
    b.add_ellipsoid("hand_l", "forearm_l", "body", (0.50, -0.30, 0.84), (0.058, 0.054, 0.044), segments=10, ring_count=8, mirror_x=True)
    for idx, (dx, dy, dz) in enumerate(((0.035, -0.05, -0.02), (0.00, -0.06, -0.03), (-0.032, -0.05, -0.02))):
        b.add_cone_spike(f"hand_claw_{idx}_l", "forearm_l", "claws", (0.50 + dx * 0.7, -0.32 + dy * 0.5, 0.83), (0.50 + dx * 1.45, -0.34 + dy * 1.2, 0.80 + dz), 0.014, 0.012, segments=6, mirror_x=True)

    # Mega Y signature forearm wing-fins!
    if is_my:
        b.add_cone_spike("forearm_fin_l", "forearm_l", "body", (0.43, -0.20, 0.90), (0.48, -0.02, 1.18), 0.052, 0.018, segments=6, bend=(0.04, -0.05, 0.0), mirror_x=True)

    # 6. Muscular Legs, Feet & 3 Sharp White Toe Claws
    b.add_loft(
        "thigh_l", "leg_l", "body",
        [((0.21, 0.02, 0.58), 0.145, 0.140, 0.0), ((0.26, -0.01, 0.42), 0.125, 0.120, 0.0), ((0.28, -0.02, 0.27), 0.088, 0.086, 0.0)],
        segments=12, mirror_x=True,
    )
    b.add_loft(
        "shin_l", "foot_l", "body",
        [((0.28, -0.02, 0.28), 0.086, 0.084, 0.0), ((0.29, -0.04, 0.12), 0.074, 0.076, 0.0)],
        segments=10, mirror_x=True,
    )
    b.add_ellipsoid("foot_pad_l", "foot_l", "body", (0.29, -0.10, 0.065), (0.095, 0.135, 0.062), segments=12, ring_count=8, mirror_x=True)
    for idx, ox in enumerate((-0.055, 0.0, 0.055)):
        b.add_cone_spike(f"toe_claw_{idx}_l", "foot_l", "claws", (0.29 + ox, -0.20, 0.05), (0.29 + ox * 1.15, -0.31, 0.02), 0.024, 0.020, segments=6, mirror_x=True)

    # 7. Thick S-Curved Dragon Tail + Underside Plate + Layered Emissive Flame
    b.add_loft(
        "tail_seg1", "tail_1", "body",
        [((0.0, 0.18, 0.46), 0.17, 0.16, 0.0), ((0.02, 0.40, 0.37), 0.14, 0.13, 0.0), ((0.05, 0.64, 0.34), 0.11, 0.105, 0.0)],
        segments=12,
    )
    b.add_loft(
        "tail_seg2", "tail_2", "body",
        [((0.04, 0.62, 0.34), 0.11, 0.105, 0.0), ((0.11, 0.84, 0.34), 0.086, 0.082, 0.0), ((0.18, 1.04, 0.40), 0.064, 0.062, 0.0)],
        segments=10,
    )
    b.add_loft(
        "tail_seg3", "tail_3", "body",
        [((0.18, 1.02, 0.39), 0.064, 0.062, 0.0), ((0.27, 1.18, 0.49), 0.044, 0.042, 0.0), ((0.34, 1.32, 0.62), 0.024, 0.024, 0.0)],
        segments=10,
    )
    # Tail cream/blue underside stripe
    b.add_loft(
        "tail_under1", "tail_1", "belly",
        [((0.0, 0.22, 0.34), 0.11, 0.05, 0.0), ((0.05, 0.62, 0.26), 0.075, 0.04, 0.0)],
        segments=8,
    )
    b.add_loft(
        "tail_under2", "tail_2", "belly",
        [((0.05, 0.62, 0.26), 0.075, 0.04, 0.0), ((0.18, 1.02, 0.33), 0.045, 0.03, 0.0)],
        segments=8,
    )
    # Mega Y dorsal tail spikes!
    if is_my:
        for k, (tx, ty, tz) in enumerate(((0.03, 0.46, 0.48), (0.09, 0.74, 0.43), (0.16, 0.96, 0.45))):
            b.add_cone_spike(f"tail_spike_{k}", "tail_2" if k > 0 else "tail_1", "body", (tx, ty, tz), (tx + 0.02, ty + 0.08, tz + 0.10), 0.028, 0.016, segments=6)

    # Tail Flame (Emissive!)
    flame_h = 0.38 if (is_mx or is_my) else 0.32
    b.add_flame("tail_flame", "tail_flame", "flame_outer", "flame_core", (0.34, 1.32, 0.62), height=flame_h, radius=0.085, direction=(0.10, 0.18, 1.0))

    # --- Render Textures, Assemble Rig/Mesh, Keyframe Animations, Export Bedrock, Render Previews ---
    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"
    tex_stats = atlas.render_textures(tex_base, tex_shiny, tex_mer)

    bones_spec = make_charizard_bones()
    arm_obj, mesh_obj, mesh_stats = b.build_unified_mesh_and_rig(bones_spec, tex_base, tex_mer if tex_stats["mer_saved"] else None)

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, make_charizard_animations(), anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    ts_std = GAMEREADY_DIR / "TEXTURES" / f"{variant}.texture_set.json"
    ts_shy = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.texture_set.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, atlas.size, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out, ts_std, ts_shy,
    )

    proto_v1 = PROTOTYPES_DIR / "POKEMON_01" / "V001"
    preview_dir = proto_v1 / "PREVIEWS"
    pose_act = "fly" if variant == "charizard" else ("special_attack" if is_mx else "mega_evolution")
    raw_views = render_raw_preview_views(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_V001.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out, ts_std if tex_stats["mer_saved"] else None, ts_shy if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_01",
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
    for v in ("charizard", "charizard-mega-x", "charizard-mega-y"):
        build_charizard_variant(v)
    return 0


if __name__ == "__main__":
    sys.exit(main())

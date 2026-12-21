#!/usr/bin/env python3
"""
Stage B Sub-Milestone B2 — POKEMON 01 Evolutions Builder:
  - Charmander (#0004) + Shiny
  - Charmeleon (#0005) + Shiny

Follows the approved V003 Stylized Smooth 3D standard:
  - Continuous OpenVDB voxel-welded organic body (zero cuboid blocks, zero balloon seams)
  - Embedded claws & glowing layered tail flames (0 floating islands)
  - Vectorized 3D-to-UV 512x512 flush anime textures + selective emissive MER map
  - Tailored biped dragon rigs & 13 animations (excluding fly since Charmander/Charmeleon are flightless)
  - Bedrock 1.12.0 poly_mesh (.geo.json), .animation.json, .entity.json, .render_controllers.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import numpy as np
from mathutils import Vector

SCRIPT_DIR = Path(r"D:\POKEMON_BEDROCK_PROJECT\SHARED_TOOLS\BLENDER")
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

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


def make_biped_lizard_bones(is_charmeleon: bool) -> list[dict[str, Any]]:
    if not is_charmeleon:
        # Charmander (~0.78m tall)
        return [
            {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.10)},
            {"name": "pelvis", "parent": "root", "head": (0.0, 0.02, 0.24), "tail": (0.0, 0.0, 0.36)},
            {"name": "chest", "parent": "pelvis", "head": (0.0, 0.0, 0.36), "tail": (0.0, -0.02, 0.50)},
            {"name": "neck", "parent": "chest", "head": (0.0, -0.02, 0.49), "tail": (0.0, -0.04, 0.56)},
            {"name": "head", "parent": "neck", "head": (0.0, -0.04, 0.56), "tail": (0.0, -0.14, 0.72)},
            {"name": "arm_l", "parent": "chest", "head": (0.12, -0.02, 0.44), "tail": (0.24, -0.05, 0.42)},
            {"name": "forearm_l", "parent": "arm_l", "head": (0.24, -0.05, 0.42), "tail": (0.31, -0.07, 0.41)},
            {"name": "arm_r", "parent": "chest", "head": (-0.12, -0.02, 0.44), "tail": (-0.24, -0.05, 0.42)},
            {"name": "forearm_r", "parent": "arm_r", "head": (-0.24, -0.05, 0.42), "tail": (-0.31, -0.07, 0.41)},
            {"name": "leg_l", "parent": "pelvis", "head": (0.11, 0.02, 0.24), "tail": (0.13, 0.0, 0.11)},
            {"name": "foot_l", "parent": "leg_l", "head": (0.13, 0.0, 0.11), "tail": (0.14, -0.09, 0.03)},
            {"name": "leg_r", "parent": "pelvis", "head": (-0.11, 0.02, 0.24), "tail": (-0.13, 0.0, 0.11)},
            {"name": "foot_r", "parent": "leg_r", "head": (-0.13, 0.0, 0.11), "tail": (-0.14, -0.09, 0.03)},
            {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.12, 0.20), "tail": (0.02, 0.30, 0.16)},
            {"name": "tail_2", "parent": "tail_1", "head": (0.02, 0.30, 0.16), "tail": (0.08, 0.46, 0.26)},
            {"name": "tail_3", "parent": "tail_2", "head": (0.08, 0.46, 0.26), "tail": (0.12, 0.54, 0.41)},
            {"name": "tail_flame", "parent": "tail_3", "head": (0.12, 0.54, 0.41), "tail": (0.12, 0.55, 0.62)},
        ]
    # Charmeleon (~1.12m tall)
    return [
        {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.14)},
        {"name": "pelvis", "parent": "root", "head": (0.0, 0.02, 0.36), "tail": (0.0, 0.0, 0.54)},
        {"name": "chest", "parent": "pelvis", "head": (0.0, 0.0, 0.54), "tail": (0.0, -0.02, 0.74)},
        {"name": "neck", "parent": "chest", "head": (0.0, -0.02, 0.72), "tail": (0.0, -0.06, 0.86)},
        {"name": "head", "parent": "neck", "head": (0.0, -0.06, 0.86), "tail": (0.0, -0.22, 1.00)},
        {"name": "arm_l", "parent": "chest", "head": (0.15, -0.02, 0.68), "tail": (0.30, -0.09, 0.60)},
        {"name": "forearm_l", "parent": "arm_l", "head": (0.30, -0.09, 0.60), "tail": (0.38, -0.17, 0.50)},
        {"name": "arm_r", "parent": "chest", "head": (-0.15, -0.02, 0.68), "tail": (-0.30, -0.09, 0.60)},
        {"name": "forearm_r", "parent": "arm_r", "head": (-0.30, -0.09, 0.60), "tail": (-0.38, -0.17, 0.50)},
        {"name": "leg_l", "parent": "pelvis", "head": (0.15, 0.02, 0.36), "tail": (0.18, 0.0, 0.17)},
        {"name": "foot_l", "parent": "leg_l", "head": (0.18, 0.0, 0.17), "tail": (0.20, -0.12, 0.04)},
        {"name": "leg_r", "parent": "pelvis", "head": (-0.15, 0.02, 0.36), "tail": (-0.18, 0.0, 0.17)},
        {"name": "foot_r", "parent": "leg_r", "head": (-0.18, 0.0, 0.17), "tail": (-0.20, -0.12, 0.04)},
        {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.15, 0.30), "tail": (0.03, 0.42, 0.24)},
        {"name": "tail_2", "parent": "tail_1", "head": (0.03, 0.42, 0.24), "tail": (0.11, 0.66, 0.32)},
        {"name": "tail_3", "parent": "tail_2", "head": (0.11, 0.66, 0.32), "tail": (0.17, 0.80, 0.54)},
        {"name": "tail_flame", "parent": "tail_3", "head": (0.17, 0.80, 0.54), "tail": (0.17, 0.82, 0.84)},
    ]


def make_biped_lizard_animations() -> dict[str, dict[str, Any]]:
    return {
        "idle": {
            "loop": True,
            "duration": 2.0,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 1.0: [3.5, 0, 0], 2.0: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, -2], 1.0: [-3, 0, 3], 2.0: [0, 0, -2]}},
                "arm_l": {"rotation": {0.0: [0, 0, -5], 1.0: [0, 0, 5], 2.0: [0, 0, -5]}},
                "arm_r": {"rotation": {0.0: [0, 0, 5], 1.0: [0, 0, -5], 2.0: [0, 0, 5]}},
                "tail_1": {"rotation": {0.0: [0, 0, -8], 1.0: [0, 0, 10], 2.0: [0, 0, -8]}},
                "tail_2": {"rotation": {0.0: [0, 0, -10], 1.0: [0, 0, 12], 2.0: [0, 0, -10]}},
                "tail_flame": {"scale": {0.0: [1.0, 1.0, 1.0], 0.5: [1.08, 1.08, 1.16], 1.0: [0.94, 0.94, 0.92], 1.5: [1.06, 1.06, 1.12], 2.0: [1.0, 1.0, 1.0]}},
            },
        },
        "walk": {
            "loop": True,
            "duration": 0.95,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.24: [0, 0.6, 0], 0.475: [0, 0, 0], 0.71: [0, 0.6, 0], 0.95: [0, 0, 0]}, "rotation": {0.0: [4, -4, 0], 0.475: [4, 4, 0], 0.95: [4, -4, 0]}},
                "leg_l": {"rotation": {0.0: [-26, 0, 0], 0.475: [26, 0, 0], 0.95: [-26, 0, 0]}},
                "leg_r": {"rotation": {0.0: [26, 0, 0], 0.475: [-26, 0, 0], 0.95: [26, 0, 0]}},
                "arm_l": {"rotation": {0.0: [18, 0, 0], 0.475: [-18, 0, 0], 0.95: [18, 0, 0]}},
                "arm_r": {"rotation": {0.0: [-18, 0, 0], 0.475: [18, 0, 0], 0.95: [-18, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, 0, 12], 0.475: [0, 0, -12], 0.95: [0, 0, 12]}},
            },
        },
        "run": {
            "loop": True,
            "duration": 0.6,
            "bones": {
                "pelvis": {"rotation": {0.0: [18, 0, 0], 0.3: [22, 0, 0], 0.6: [18, 0, 0]}, "position": {0.0: [0, 0, 0], 0.15: [0, 1.4, 0], 0.3: [0, 0, 0], 0.45: [0, 1.4, 0], 0.6: [0, 0, 0]}},
                "leg_l": {"rotation": {0.0: [-38, 0, 0], 0.3: [38, 0, 0], 0.6: [-38, 0, 0]}},
                "leg_r": {"rotation": {0.0: [38, 0, 0], 0.3: [-38, 0, 0], 0.6: [38, 0, 0]}},
                "arm_l": {"rotation": {0.0: [28, 0, -12], 0.3: [-26, 0, -12], 0.6: [28, 0, -12]}},
                "arm_r": {"rotation": {0.0: [-26, 0, 12], 0.3: [28, 0, 12], 0.6: [-26, 0, 12]}},
            },
        },
        "jump": {
            "loop": False,
            "duration": 0.75,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.18: [0, -1.6, 0], 0.44: [0, 6.8, 0], 0.75: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.44: [0, 0, 32], 0.75: [0, 0, 0]}},
                "arm_r": {"rotation": {0.0: [0, 0, 0], 0.44: [0, 0, -32], 0.75: [0, 0, 0]}},
            },
        },
        "attack": {
            "loop": False,
            "duration": 0.8,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.22: [-10, -22, 0], 0.46: [16, 26, 0], 0.8: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.22: [-48, -22, 24], 0.46: [38, 28, -16], 0.8: [0, 0, 0]}},
                "arm_r": {"rotation": {0.0: [0, 0, 0], 0.36: [-38, 20, -20], 0.62: [32, -20, 14], 0.8: [0, 0, 0]}},
            },
        },
        "special_attack": {
            "loop": False,
            "duration": 1.15,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.32: [-16, 0, 0], 0.65: [14, 0, 0], 1.15: [0, 0, 0]}},
                "neck": {"rotation": {0.0: [0, 0, 0], 0.32: [-18, 0, 0], 0.65: [16, 0, 0], 1.15: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.32: [-16, 0, 0], 0.65: [10, 0, 0], 1.15: [0, 0, 0]}},
                "tail_flame": {"scale": {0.0: [1, 1, 1], 0.55: [1.45, 1.45, 1.65], 1.15: [1, 1, 1]}},
            },
        },
        "damage": {
            "loop": False,
            "duration": 0.55,
            "bones": {
                "chest": {"rotation": {0.0: [0, 0, 0], 0.18: [-22, 12, 0], 0.55: [0, 0, 0]}},
                "head": {"rotation": {0.0: [0, 0, 0], 0.18: [-18, -12, 0], 0.55: [0, 0, 0]}},
            },
        },
        "faint": {
            "loop": False,
            "duration": 1.0,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 1.0: [0, -3.5, 2.2]}, "rotation": {0.0: [0, 0, 0], 1.0: [-84, 0, 0]}},
                "tail_flame": {"scale": {0.0: [1, 1, 1], 1.0: [0.45, 0.45, 0.45]}},
            },
        },
        "victory": {
            "loop": False,
            "duration": 1.2,
            "bones": {
                "pelvis": {"position": {0.0: [0, 0, 0], 0.35: [0, 3.8, 0], 0.7: [0, 0, 0], 1.2: [0, 0, 0]}},
                "arm_l": {"rotation": {0.0: [0, 0, 0], 0.4: [-30, 0, 44], 0.9: [-24, 0, 36], 1.2: [0, 0, 0]}},
                "arm_r": {"rotation": {0.0: [0, 0, 0], 0.4: [-30, 0, -44], 0.9: [-24, 0, -36], 1.2: [0, 0, 0]}},
                "tail_flame": {"scale": {0.0: [1, 1, 1], 0.5: [1.35, 1.35, 1.45], 1.2: [1, 1, 1]}},
            },
        },
        "summon": {
            "loop": False,
            "duration": 0.8,
            "bones": {
                "root": {"scale": {0.0: [0.15, 0.15, 0.15], 0.45: [1.08, 1.08, 1.08], 0.8: [1, 1, 1]}},
                "chest": {"rotation": {0.0: [18, 0, 0], 0.45: [-10, 0, 0], 0.8: [0, 0, 0]}},
            },
        },
        "return": {
            "loop": False,
            "duration": 0.65,
            "bones": {
                "root": {"scale": {0.0: [1, 1, 1], 0.65: [0.1, 0.1, 0.1]}},
            },
        },
        "evolution": {
            "loop": False,
            "duration": 1.5,
            "bones": {
                "root": {"scale": {0.0: [1, 1, 1], 0.5: [1.14, 1.14, 1.14], 0.9: [0.92, 0.92, 0.92], 1.5: [1.22, 1.22, 1.22]}},
                "chest": {"rotation": {0.0: [0, 0, 0], 0.75: [-16, 0, 0], 1.5: [0, 0, 0]}},
                "tail_flame": {"scale": {0.0: [1, 1, 1], 1.0: [1.6, 1.6, 1.75], 1.5: [1.2, 1.2, 1.2]}},
            },
        },
        "sleep": {
            "loop": True,
            "duration": 2.4,
            "bones": {
                "pelvis": {"position": {0.0: [0, -2.2, 0], 2.4: [0, -2.2, 0]}, "rotation": {0.0: [18, 0, 0], 1.2: [22, 0, 0], 2.4: [18, 0, 0]}},
                "head": {"rotation": {0.0: [24, 10, 0], 1.2: [28, 10, 0], 2.4: [24, 10, 0]}},
                "tail_flame": {"scale": {0.0: [0.75, 0.75, 0.75], 1.2: [0.85, 0.85, 0.88], 2.4: [0.75, 0.75, 0.75]}},
            },
        },
    }


def make_lizard_bone_assign(is_charmeleon: bool):
    if not is_charmeleon:
        def assign(co: Vector, group: str) -> str:
            x, y, z = co.x, co.y, co.z
            if group == "flame":
                return "tail_flame"
            if group == "claws":
                return "foot_l" if x >= 0 else "foot_r"
            if z > 0.52 and y < 0.16:
                return "head"
            if z > 0.47 and abs(x) < 0.10 and y < 0.10:
                return "neck"
            if z > 0.36 and abs(x) > 0.13 and y < 0.10:
                side = "l" if x >= 0 else "r"
                return f"forearm_{side}" if abs(x) > 0.24 else f"arm_{side}"
            if y > 0.13 and z < 0.46:
                if y > 0.44:
                    return "tail_3"
                if y > 0.27:
                    return "tail_2"
                return "tail_1"
            if z < 0.26 and abs(x) > 0.08 and y < 0.14:
                side = "l" if x >= 0 else "r"
                return f"foot_{side}" if z < 0.11 else f"leg_{side}"
            return "chest" if z > 0.35 else "pelvis"
        return assign

    def assign_cm(co: Vector, group: str) -> str:
        x, y, z = co.x, co.y, co.z
        if group == "flame":
            return "tail_flame"
        if group == "claws":
            if z > 0.34:
                return "forearm_l" if x >= 0 else "forearm_r"
            return "foot_l" if x >= 0 else "foot_r"
        if z > 0.82 and y < 0.24:
            return "head"
        if z > 0.70 and abs(x) < 0.12 and y < 0.14:
            return "neck"
        if z > 0.46 and abs(x) > 0.16 and y < 0.12:
            side = "l" if x >= 0 else "r"
            return f"forearm_{side}" if abs(x) > 0.30 else f"arm_{side}"
        if y > 0.18 and z < 0.62:
            if y > 0.62:
                return "tail_3"
            if y > 0.38:
                return "tail_2"
            return "tail_1"
        if z < 0.38 and abs(x) > 0.10 and y < 0.18:
            side = "l" if x >= 0 else "r"
            return f"foot_{side}" if z < 0.16 else f"leg_{side}"
        return "chest" if z > 0.52 else "pelvis"

    return assign_cm


def make_lizard_painter(variant: str, group_names: list[str]):
    is_cm = variant == "charmeleon"
    gid_body = group_names.index("body")
    gid_claws = group_names.index("claws")
    gid_flame = group_names.index("flame")

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 234  # Matte anime finish

        if is_cm:
            c_body = np.array((236, 204, 58) if shiny else (222, 78, 56), dtype=np.float32)
            c_belly = np.array((250, 240, 186) if shiny else (246, 230, 194), dtype=np.float32)
            c_iris = np.array((42, 128, 152), dtype=np.float32)
        else:
            c_body = np.array((246, 224, 96) if shiny else (242, 138, 64), dtype=np.float32)
            c_belly = np.array((252, 246, 194) if shiny else (250, 236, 186), dtype=np.float32)
            c_iris = np.array((32, 128, 152), dtype=np.float32)

        c_fl_out = np.array((248, 76, 22), dtype=np.float32)
        c_fl_in = np.array((255, 246, 148), dtype=np.float32)

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]
        is_body = GID == gid_body
        rgb[is_body] = (c_body * ao)[is_body]
        abs_x = np.abs(X)

        if not is_cm:
            # --- CHARMANDER V004 (Smooth anti-aliased SDF belly & under-tail + High-Res Anime Face!) ---
            belly_w = 0.115 * np.clip(1.0 - ((Z - 0.30) / 0.21) ** 2, 0.0, 1.0) ** 0.55
            belly_a = np.minimum.reduce([
                _sdf_alpha(Y + 0.015, 0.014),
                _sdf_alpha(NY + 0.20, 0.14),
                _sdf_alpha(0.12 - Z, 0.014),
                _sdf_alpha(Z - 0.49, 0.014),
                _sdf_alpha(abs_x - belly_w, 0.012),
            ])
            tail_a = np.minimum.reduce([
                _sdf_alpha(0.06 - Y, 0.014),
                _sdf_alpha(Z - 0.38, 0.014),
                _sdf_alpha(NZ + 0.20, 0.14),
                _sdf_alpha(abs_x - 0.075, 0.012),
            ])
            _blend_rgb(rgb, c_belly * ao, np.maximum(belly_a, tail_a), is_body)

            # Spherical head coordinates centered on smooth rounded Charmander head (0.0, -0.055, 0.650)
            az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.055, 0.650))
            face = is_body & (dy > 0.02) & (Z > 0.54) & (Z < 0.78) & (NY < -0.10)

            # 1. Authentic Sugimori/Switch Charmander eyes (solid dark upper-body + teal lower half + tall white inner highlight!)
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(33.0),
                dz_center=0.016,
                az_rx=np.radians(14.0),
                dz_ry=0.042,
                iris_color=(36, 138, 162),
                outline_color=(24, 18, 18),
                tilt_rad=np.radians(-4.0),
                style="charmander_classic",
            )

            # 2. Tiny subtle brow tick marks above inner eyes (just like official Charmander artwork!)
            brow_d = np.sqrt(((az - np.radians(22.0)) / np.radians(2.2)) ** 2 + ((dz - 0.058) / 0.011) ** 2) - 1.0
            _blend_rgb(rgb, (44, 28, 20), _sdf_alpha(brow_d, 0.22), face)

            # 3. Tiny subtle nostrils low on snout tip
            nos_d = np.sqrt(((az - np.radians(9.0)) / np.radians(2.8)) ** 2 + ((dz - (-0.024)) / 0.0045) ** 2) - 1.0
            _blend_rgb(rgb, (48, 28, 20), _sdf_alpha(nos_d, 0.22), face)

            # 4. Cute clean smiling Charmander mouth (soft curved open smile well below eyes + tiny fangs!)
            mx = az / np.radians(34.0)
            m_top = -0.044 + 0.016 * (mx ** 2)
            m_bot = -0.072 + 0.036 * (mx ** 2)
            m_sdf = np.maximum(np.maximum(dz - m_top, m_bot - dz), (mx - 1.0) * 0.030)
            _blend_rgb(rgb, (38, 22, 18), _sdf_alpha(m_sdf - 0.0042, 0.003), face)
            in_m_a = _sdf_alpha(m_sdf, 0.003)
            _blend_rgb(rgb, (168, 86, 98), in_m_a, face)
            tongue_a = np.minimum(in_m_a, _sdf_alpha(dz - (m_bot + 0.013), 0.003))
            _blend_rgb(rgb, (226, 134, 148), tongue_a, face)
            # Two tiny crisp white upper fangs at smile corners
            fu = (az - np.radians(23.0)) / np.radians(4.2)
            fv = (m_top - dz) / 0.010
            fang_a = np.minimum(in_m_a, _sdf_alpha(np.maximum(np.abs(fu) - (1.0 - fv), np.maximum(-fv, fv - 1.0)), 0.14))
            _blend_rgb(rgb, (252, 252, 252), fang_a, face)

        else:
            # --- CHARMELEON V004 (Fierce angular cobalt-blue dragon eyes + confident closed reptilian smirk!) ---
            belly_w = 0.140 * np.clip(1.0 - ((Z - 0.46) / 0.28) ** 2, 0.0, 1.0) ** 0.55
            belly_a = np.minimum.reduce([
                _sdf_alpha(Y + 0.015, 0.016),
                _sdf_alpha(NY + 0.16, 0.14),
                _sdf_alpha(0.22 - Z, 0.016),
                _sdf_alpha(Z - 0.72, 0.016),
                _sdf_alpha(abs_x - belly_w, 0.014),
            ])
            tail_a = np.minimum.reduce([
                _sdf_alpha(0.08 - Y, 0.016),
                _sdf_alpha(Z - 0.52, 0.016),
                _sdf_alpha(NZ + 0.20, 0.14),
                _sdf_alpha(abs_x - 0.095, 0.014),
            ])
            _blend_rgb(rgb, c_belly * ao, np.maximum(belly_a, tail_a), is_body)

            az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.08, 0.958))
            face = is_body & (dy > 0.01) & (Z > 0.855) & (Z < 1.07) & (NY < -0.02)

            # Sharp scowling angular wedge eyes placed cleanly on upper brow (above snout bridge -> zero distortion!)
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(36.0),
                dz_center=0.028,
                az_rx=np.radians(15.5),
                dz_ry=0.032,
                iris_color=(36, 92, 184),
                iris_dark=(16, 40, 96),
                sclera_color=(252, 252, 250),
                outline_color=(26, 16, 18),
                tilt_rad=np.radians(18.0),
                eyelid_cut=0.12,
                brow_slope=0.35,
                style="fierce_dragon",
            )

            # Crisp small dark slit nostrils near snout tip
            nos_d = np.sqrt(((az - np.radians(8.0)) / np.radians(2.0)) ** 2 + ((dz - (-0.010)) / 0.0040) ** 2) - 1.0
            _blend_rgb(rgb, (46, 16, 16), _sdf_alpha(nos_d, 0.20), face)

            # Confident closed reptilian smirk higher on snout, sweeping cleanly UP into cheek corners
            mx = az / np.radians(36.0)
            up_turn = np.maximum(mx - 0.30, 0.0)
            m_line_z = -0.036 + 0.024 * (up_turn ** 1.45)
            m_dist = np.maximum(np.abs(dz - m_line_z) - 0.0032, (mx - 1.0) * 0.025)
            _blend_rgb(rgb, (34, 16, 16), _sdf_alpha(m_dist, 0.0024), face)

        # Claws
        is_cl = GID == gid_claws
        rgb[is_cl] = (np.array((248, 248, 246), dtype=np.float32) * ao)[is_cl]

        # Glowing Gradient Tail Flame (emissive MER!)
        is_fl = GID == gid_flame
        if np.any(is_fl):
            fl_z0 = 0.52 if is_cm else 0.39
            fl_h = 0.32 if is_cm else 0.22
            ft = np.clip((Z - fl_z0) / fl_h, 0.0, 1.0)[..., None]
            rgb[is_fl] = (c_fl_in * (1.0 - ft * 0.72) + c_fl_out * (ft * 0.72 + 0.28 * np.abs(NX)[..., None]))[is_fl]
            mer[is_fl, 1] = 245
            mer[is_fl, 2] = 75

        return rgb, mer

    return paint


def build_variant(variant: str, version: str = "V003") -> dict[str, Any]:
    clear_scene()
    is_cm = variant == "charmeleon"
    sc = SculptBlockout(variant)

    if not is_cm:
        # ================= CHARMANDER (#0004) =================
        # Torso + neck
        sc.add_loft(
            "body", "torso",
            [
                ((0.0, 0.03, 0.16), 0.135, 0.125, 0.0),
                ((0.0, 0.01, 0.27), 0.155, 0.140, 0.0),
                ((0.0, -0.01, 0.40), 0.125, 0.115, 0.0),
                ((0.0, -0.03, 0.50), 0.088, 0.085, 0.0),
                ((0.0, -0.04, 0.56), 0.075, 0.075, 0.0),
            ],
            segments=16,
        )
        # Cute smooth rounded egg/pear Charmander head (NO lumpy snowman snout crease!)
        sc.add_blob("body", "head", (0.0, -0.055, 0.655), (0.118, 0.128, 0.132), taper_z=-0.16)
        sc.add_blob("body", "snout", (0.0, -0.115, 0.608), (0.098, 0.088, 0.072), flatten_front=0.14)

        # Outstretched stubby arms + tiny welded finger buds
        sc.add_loft(
            "body", "arm_l",
            [
                ((0.10, -0.01, 0.44), 0.050, 0.048, 0.0),
                ((0.20, -0.04, 0.42), 0.040, 0.038, 0.0),
                ((0.28, -0.06, 0.41), 0.034, 0.030, 0.0),
            ],
            segments=12, mirror_x=True,
        )
        for fi, (dx, dy, dz) in enumerate(((0.038, -0.01, 0.016), (0.044, -0.01, 0.0), (0.038, -0.01, -0.016))):
            sc.add_spike("body", f"finger_{fi}_l", (0.27, -0.06, 0.41), (0.28 + dx, -0.06 + dy, 0.41 + dz), 0.014, 0.012, mirror_x=True)

        # Sturdy thighs, ankles & feet
        sc.add_loft(
            "body", "leg_l",
            [
                ((0.105, 0.02, 0.24), 0.072, 0.078, 0.0),
                ((0.130, 0.01, 0.14), 0.055, 0.060, 0.0),
                ((0.135, -0.01, 0.05), 0.044, 0.048, 0.0),
            ],
            segments=12, mirror_x=True,
        )
        sc.add_blob("body", "foot_l", (0.140, -0.055, 0.042), (0.052, 0.078, 0.038), mirror_x=True)

        # Embedded white toe claws (deep base inside foot so 0 floating gap!)
        for ci, ox in enumerate((-0.026, 0.0, 0.026)):
            sc.add_spike("claws", f"fclaw_{ci}_l", (0.140 + ox, -0.085, 0.036), (0.140 + ox * 1.15, -0.155, 0.022), 0.014, 0.012, mirror_x=True)

        # Long curved tail welded into pelvis
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.10, 0.21), 0.082, 0.076, 0.0),
                ((0.02, 0.26, 0.17), 0.060, 0.056, 0.0),
                ((0.06, 0.40, 0.22), 0.042, 0.040, 0.0),
                ((0.10, 0.50, 0.32), 0.028, 0.028, 0.0),
                ((0.12, 0.54, 0.42), 0.018, 0.018, 0.0),
            ],
            segments=12,
        )
        # Layered glowing tail flame deeply anchored onto tail tip (0.12, 0.54, 0.42)
        sc.add_loft(
            "flame", "tail_flame_main",
            [
                ((0.12, 0.54, 0.395), 0.028, 0.028, 0.0),
                ((0.12, 0.54, 0.455), 0.062, 0.058, 0.0),
                ((0.13, 0.55, 0.535), 0.044, 0.040, 0.0),
                ((0.12, 0.55, 0.625), 0.008, 0.008, 0.0),
            ],
            segments=10,
        )
        sc.add_spike("flame", "tail_flame_lick_l", (0.11, 0.54, 0.43), (0.165, 0.56, 0.57), 0.030, 0.026)
        sc.add_spike("flame", "tail_flame_lick_r", (0.12, 0.54, 0.43), (0.075, 0.54, 0.555), 0.026, 0.024)

        display_title = "Charmander (#0004)"
        pose_act = "victory"
        body_vx, body_tris, flame_vx, flame_tris = 0.011, 2850, 0.010, 320
    else:
        # ================= CHARMELEON (#0005) =================
        # Leaner athletic biped torso + neck
        sc.add_loft(
            "body", "torso",
            [
                ((0.0, 0.03, 0.25), 0.165, 0.155, 0.0),
                ((0.0, 0.01, 0.42), 0.185, 0.172, 0.0),
                ((0.0, -0.01, 0.60), 0.148, 0.136, 0.0),
                ((0.0, -0.03, 0.74), 0.098, 0.096, 0.0),
                ((0.0, -0.06, 0.87), 0.086, 0.088, 0.0),
            ],
            segments=16,
        )
        # Angular fierce reptilian head + smooth brow bridge + sleeker tapered snout + backward occipital horn!
        sc.add_blob("body", "head_skull", (0.0, -0.075, 0.965), (0.120, 0.132, 0.112), taper_z=-0.10)
        sc.add_blob("body", "head_brow_bridge", (0.0, -0.145, 0.965), (0.095, 0.085, 0.072))
        sc.add_blob("body", "head_snout", (0.0, -0.215, 0.932), (0.074, 0.112, 0.058), taper_y=-0.28)
        sc.add_blob("body", "head_jaw", (0.0, -0.185, 0.890), (0.066, 0.082, 0.034))
        sc.add_loft(
            "body", "head_horn",
            [
                ((0.0, -0.02, 1.02), 0.062, 0.054, 0.0),
                ((0.0, 0.06, 1.08), 0.044, 0.040, 0.0),
                ((0.0, 0.145, 1.155), 0.022, 0.022, 0.0),
            ],
            segments=12,
        )

        # Longer arms + wrists + hands
        sc.add_loft(
            "body", "arm_l",
            [
                ((0.12, -0.02, 0.69), 0.056, 0.052, 0.0),
                ((0.25, -0.08, 0.63), 0.046, 0.044, 0.0),
                ((0.34, -0.15, 0.54), 0.042, 0.040, 0.0),
                ((0.38, -0.19, 0.47), 0.045, 0.038, 0.0),
            ],
            segments=12, mirror_x=True,
        )
        # Embedded hand claws (3 per hand, deep inside wrist/hand!)
        for ci, (dx, dy, dz) in enumerate(((-0.022, -0.01, -0.005), (0.0, -0.015, -0.008), (0.024, -0.005, -0.004))):
            sc.add_spike("claws", f"hclaw_{ci}_l", (0.375 + dx, -0.18 + dy, 0.48 + dz), (0.405 + dx * 1.4, -0.245 + dy, 0.415 + dz), 0.015, 0.013, mirror_x=True)

        # Muscular legs + feet
        sc.add_loft(
            "body", "leg_l",
            [
                ((0.14, 0.02, 0.36), 0.095, 0.105, 0.0),
                ((0.175, 0.01, 0.21), 0.072, 0.078, 0.0),
                ((0.185, -0.01, 0.08), 0.054, 0.058, 0.0),
            ],
            segments=12, mirror_x=True,
        )
        sc.add_blob("body", "foot_l", (0.192, -0.072, 0.052), (0.066, 0.098, 0.048), mirror_x=True)
        for ci, ox in enumerate((-0.034, 0.0, 0.034)):
            sc.add_spike("claws", f"fclaw_{ci}_l", (0.192 + ox, -0.110, 0.046), (0.192 + ox * 1.2, -0.205, 0.025), 0.018, 0.015, mirror_x=True)

        # Long expressive tail curving upward
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.13, 0.31), 0.105, 0.096, 0.0),
                ((0.03, 0.36, 0.25), 0.076, 0.070, 0.0),
                ((0.09, 0.58, 0.30), 0.054, 0.050, 0.0),
                ((0.14, 0.74, 0.43), 0.036, 0.034, 0.0),
                ((0.17, 0.80, 0.56), 0.022, 0.022, 0.0),
            ],
            segments=12,
        )
        # Tall jagged glowing tail flame deeply anchored onto tail tip
        sc.add_loft(
            "flame", "tail_flame_main",
            [
                ((0.17, 0.80, 0.525), 0.035, 0.035, 0.0),
                ((0.17, 0.81, 0.61), 0.084, 0.078, 0.0),
                ((0.18, 0.82, 0.72), 0.058, 0.054, 0.0),
                ((0.16, 0.82, 0.87), 0.010, 0.010, 0.0),
            ],
            segments=10,
        )
        sc.add_spike("flame", "tail_flame_lick_l", (0.16, 0.80, 0.58), (0.24, 0.84, 0.78), 0.038, 0.032)
        sc.add_spike("flame", "tail_flame_lick_r", (0.17, 0.80, 0.58), (0.10, 0.81, 0.76), 0.034, 0.030)

        display_title = "Charmeleon (#0005)"
        pose_act = "special_attack"
        body_vx, body_tris, flame_vx, flame_tris = 0.014, 3150, 0.012, 360

    bones_spec = make_biped_lizard_bones(is_cm)
    bone_assign = make_lizard_bone_assign(is_cm)
    is_v5 = version >= "V005"
    if is_v5:
        from pokemon_v2_engine import reparent_for_articulated_rig, sanitize_rigid_animations
        bones_spec = reparent_for_articulated_rig(bones_spec)
        group_objs = []
        group_objs.extend(sc.finalize_group_articulated("body", bones_spec, bone_assign, voxel_size=body_vx, smooth_iters=3, target_tris=body_tris, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("claws", bones_spec, bone_assign, voxel_size=None, smooth_iters=0, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("flame", bones_spec, bone_assign, voxel_size=flame_vx, smooth_iters=2, target_tris=flame_tris, smooth_shade=True))
    else:
        body_obj = sc.finalize_group("body", voxel_size=body_vx, smooth_iters=3, target_tris=body_tris, smooth_shade=True)
        claws_obj = sc.finalize_group("claws", voxel_size=None, smooth_iters=0, smooth_shade=True)
        flame_obj = sc.finalize_group("flame", voxel_size=flame_vx, smooth_iters=2, target_tris=flame_tris, smooth_shade=True)
        group_objs = [("body", body_obj), ("claws", claws_obj), ("flame", flame_obj)]
    group_names = list(dict.fromkeys(g for g, _ in group_objs))

    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"

    face_box = (
        {"center": (0.0, -0.06, 0.955), "radius": (0.15, 0.28, 0.13)}
        if is_cm
        else {"center": (0.0, -0.055, 0.650), "radius": (0.14, 0.18, 0.14)}
    )

    tex_res = 512 if is_v5 else (1024 if version >= "V004" else 512)
    arm_obj, mesh_obj, mesh_stats, tex_stats = assemble_v2_creature(
        variant, group_objs, bones_spec, bone_assign,
        make_lizard_painter(variant, group_names), tex_res, tex_base, tex_shiny, tex_mer,
        face_box=face_box,
        articulated_rigid=is_v5,
    )

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anims_def = make_biped_lizard_animations()
    if is_v5:
        anims_def = sanitize_rigid_animations(anims_def)
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, anims_def, anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, tex_res, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out,
    )

    proto_dir = PROTOTYPES_DIR / "POKEMON_01" / "B2_EVOLUTIONS" / version
    preview_dir = proto_dir / "PREVIEWS"
    raw_views = render_v2_daylight_previews(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_{version}.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out,
        GAMEREADY_DIR / "TEXTURES" / f"{variant}.texture_set.json" if tex_stats["mer_saved"] else None,
        GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.texture_set.json" if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_01",
        "milestone": "B2_EVOLUTIONS",
        "version": version,
        "creature_id": variant,
        "display_title": display_title,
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
    manifest_path = proto_dir / f"{variant}_{version}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[BUILT B2 {version}] {variant}: tris={mesh_stats['triangles']}, bones={mesh_stats['bones']}, blend={save_stats['blend_bytes']/1024:.1f}KB, geo={br_stats['geo_bytes']/1024:.1f}KB")
    return manifest


if __name__ == "__main__":
    if "--v005" in sys.argv:
        for v in ("charmander", "charmeleon"):
            build_variant(v, version="V005")
    elif "--v004" in sys.argv:
        for v in ("charmander", "charmeleon"):
            build_variant(v, version="V004")
    elif "--charmeleon-v004" in sys.argv:
        build_variant("charmeleon", version="V004")
    else:
        for v in ("charmander", "charmeleon"):
            build_variant(v, version="V003")
    sys.exit(0)

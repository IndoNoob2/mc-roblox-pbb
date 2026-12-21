#!/usr/bin/env python3
"""
Stage B Sub-Milestone B2 — POKEMON 02 Branching Eeveelutions Builder:
  - Vaporeon (#0134), Jolteon (#0135), Flareon (#0136)
  - Espeon (#0196), Umbreon (#0197)
  - Leafeon (#0470), Glaceon (#0471), Sylveon (#0700)
  (+ 100% mesh/rig/animation reused Shiny variants for all 8!)

Follows the approved V003 Stylized Smooth 3D standard:
  - Continuous OpenVDB voxel-welded organic quadruped body (zero cuboids, zero balloon seams)
  - Species-specific sculpted silhouettes (Vaporeon aquatic fins/tail, Jolteon spiky mane/rump,
    Flareon fluffy mane/flame-tail, Espeon forked tail & gem, Umbreon emissive rings,
    Leafeon leafy ears/tail/sprouts, Glaceon ice crown & hanging braids, Sylveon bows & ribbons)
  - Deeply embedded secondary attachments -> 0 floating islands
  - Vectorized 3D-to-UV 512x512 flush anime textures + selective MER (only Umbreon/Espeon)
  - Standardized quadruped Eeveelution rig with species extensions + tailored animations (incl. Vaporeon swim!)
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

from build_prototype_02_eevee import make_eevee_animations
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


SPECIES_TITLES = {
    "vaporeon": "Vaporeon (#0134)",
    "jolteon": "Jolteon (#0135)",
    "flareon": "Flareon (#0136)",
    "espeon": "Espeon (#0196)",
    "umbreon": "Umbreon (#0197)",
    "leafeon": "Leafeon (#0470)",
    "glaceon": "Glaceon (#0471)",
    "sylveon": "Sylveon (#0700)",
}


def make_eeveelution_bones(sp: str) -> list[dict[str, Any]]:
    # Slightly taller/sleeker than Eevee (leg length ~0.34m, shoulder ~0.40m, head ~0.64m)
    bones = [
        {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.14)},
        {"name": "pelvis", "parent": "root", "head": (0.0, 0.16, 0.36), "tail": (0.0, -0.02, 0.38)},
        {"name": "chest", "parent": "pelvis", "head": (0.0, -0.02, 0.38), "tail": (0.0, -0.22, 0.42)},
        {"name": "neck", "parent": "chest", "head": (0.0, -0.20, 0.44), "tail": (0.0, -0.24, 0.58)},
        {"name": "head", "parent": "neck", "head": (0.0, -0.24, 0.58), "tail": (0.0, -0.32, 0.76)},
        {"name": "ear_l", "parent": "head", "head": (0.10, -0.22, 0.72), "tail": (0.28, -0.18, 0.98)},
        {"name": "ear_r", "parent": "head", "head": (-0.10, -0.22, 0.72), "tail": (-0.28, -0.18, 0.98)},
        # Front Legs
        {"name": "front_leg_l", "parent": "chest", "head": (0.10, -0.18, 0.35), "tail": (0.10, -0.19, 0.16)},
        {"name": "front_paw_l", "parent": "front_leg_l", "head": (0.10, -0.19, 0.16), "tail": (0.10, -0.23, 0.03)},
        {"name": "front_leg_r", "parent": "chest", "head": (-0.10, -0.18, 0.35), "tail": (-0.10, -0.19, 0.16)},
        {"name": "front_paw_r", "parent": "front_leg_r", "head": (-0.10, -0.19, 0.16), "tail": (-0.10, -0.23, 0.03)},
        # Back Legs
        {"name": "back_leg_l", "parent": "pelvis", "head": (0.11, 0.17, 0.35), "tail": (0.11, 0.21, 0.16)},
        {"name": "back_paw_l", "parent": "back_leg_l", "head": (0.11, 0.21, 0.16), "tail": (0.11, 0.17, 0.03)},
        {"name": "back_leg_r", "parent": "pelvis", "head": (-0.11, 0.17, 0.35), "tail": (-0.11, 0.21, 0.16)},
        {"name": "back_paw_r", "parent": "back_leg_r", "head": (-0.11, 0.21, 0.16), "tail": (-0.11, 0.17, 0.03)},
        # Tail
        {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.28, 0.37), "tail": (0.0, 0.50, 0.48)},
        {"name": "tail_2", "parent": "tail_1", "head": (0.0, 0.50, 0.48), "tail": (0.0, 0.68, 0.66)},
    ]
    if sp in ("vaporeon", "jolteon", "flareon"):
        bones.append({"name": "ruff", "parent": "chest", "head": (0.0, -0.21, 0.45), "tail": (0.0, -0.26, 0.52)})
    if sp == "vaporeon":
        bones[-2]["tail"] = (0.0, 0.58, 0.34)
        bones[-1]["head"] = (0.0, 0.58, 0.34)
        bones[-1]["tail"] = (0.0, 0.88, 0.36)
        bones.append({"name": "tail_fin", "parent": "tail_2", "head": (0.0, 0.88, 0.36), "tail": (0.0, 1.12, 0.38)})
    elif sp == "sylveon":
        bones.append({"name": "ribbon_l", "parent": "head", "head": (0.12, -0.25, 0.72), "tail": (0.38, -0.18, 0.86)})
        bones.append({"name": "ribbon_r", "parent": "chest", "head": (-0.08, -0.28, 0.48), "tail": (-0.34, -0.18, 0.56)})
    return bones


def make_eeveelution_animations(sp: str) -> dict[str, dict[str, Any]]:
    # Reuse standardized quadruped Eevee animation library & extend for species anatomy!
    anims = json.loads(json.dumps(make_eevee_animations()))
    # Remove evolution clip (final evolutions don't evolve further)
    anims.pop("evolution", None)

    if sp == "vaporeon":
        anims["swim"] = {
            "loop": True,
            "duration": 1.1,
            "bones": {
                "pelvis": {"position": {0.0: [0, 3.0, 0], 0.55: [0, 4.5, 0], 1.1: [0, 3.0, 0]}, "rotation": {0.0: [12, 0, -6], 0.55: [12, 0, 6], 1.1: [12, 0, -6]}},
                "front_leg_l": {"rotation": {0.0: [42, 0, 0], 0.55: [22, 0, 0], 1.1: [42, 0, 0]}},
                "front_leg_r": {"rotation": {0.0: [22, 0, 0], 0.55: [42, 0, 0], 1.1: [22, 0, 0]}},
                "back_leg_l": {"rotation": {0.0: [48, 0, 0], 0.55: [34, 0, 0], 1.1: [48, 0, 0]}},
                "back_leg_r": {"rotation": {0.0: [34, 0, 0], 0.55: [48, 0, 0], 1.1: [34, 0, 0]}},
                "tail_1": {"rotation": {0.0: [0, -18, 0], 0.55: [0, 18, 0], 1.1: [0, -18, 0]}},
                "tail_2": {"rotation": {0.0: [0, -24, 0], 0.55: [0, 24, 0], 1.1: [0, -24, 0]}},
                "tail_fin": {"rotation": {0.0: [0, -28, 0], 0.55: [0, 28, 0], 1.1: [0, -28, 0]}},
            },
        }
    elif sp == "sylveon":
        anims["idle"]["bones"]["ribbon_l"] = {"rotation": {0.0: [0, -10, -8], 1.0: [6, 12, 10], 2.0: [0, -10, -8]}}
        anims["idle"]["bones"]["ribbon_r"] = {"rotation": {0.0: [0, 10, 8], 1.0: [-6, -12, -10], 2.0: [0, 10, 8]}}
        anims["victory"]["bones"]["ribbon_l"] = {"rotation": {0.0: [0, 0, 0], 0.45: [-18, 22, 24], 1.1: [0, 0, 0]}}
        anims["victory"]["bones"]["ribbon_r"] = {"rotation": {0.0: [0, 0, 0], 0.45: [-18, -22, -24], 1.1: [0, 0, 0]}}
    return anims


def make_eeveelution_bone_assign(sp: str):
    def assign(co: Vector, group: str) -> str:
        x, y, z = co.x, co.y, co.z
        if group == "ears_in":
            return "ear_l" if x >= 0 else "ear_r"
        if group == "ruff":
            return "ruff" if sp in ("vaporeon", "jolteon", "flareon") else "chest"
        if group == "gem":
            return "head"
        if group == "ribbons":
            if sp == "sylveon":
                if z > 0.60:
                    return "ribbon_l" if x > 0.16 else "head"
                return "ribbon_r" if abs(x) > 0.14 else "chest"
            return "head"
        if group == "fins":
            if y > 0.72:
                return "tail_fin"
            if y > 0.42:
                return "tail_2"
            if y > 0.22:
                return "tail_1"
            if z > 0.56:
                if abs(x) > 0.14:
                    return "ear_l" if x >= 0 else "ear_r"
                return "head"
            return "chest" if y < 0.0 else "pelvis"
        if group == "leaves":
            if z > 0.66:
                return "head"
            if z < 0.25:
                side = "l" if x >= 0 else "r"
                return f"front_leg_{side}" if y < 0.0 else f"back_leg_{side}"
            return "chest"

        # Main welded body
        if z > 0.70 and abs(x) > 0.085 and y < 0.06:
            return "ear_l" if x >= 0 else "ear_r"
        if z > 0.53 and y < -0.04:
            return "head"
        if z > 0.43 and y < -0.10:
            return "neck"
        if y > 0.27 and z > 0.24:
            if sp == "vaporeon" and y > 0.80:
                return "tail_fin"
            return "tail_2" if (y > 0.50 or z > 0.52) else "tail_1"
        if z < 0.33:
            side = "l" if x >= 0 else "r"
            if y < 0.0:
                return f"front_paw_{side}" if z < 0.11 else f"front_leg_{side}"
            return f"back_paw_{side}" if z < 0.11 else f"back_leg_{side}"
        return "chest" if y < 0.0 else "pelvis"

    return assign


def make_eeveelution_painter(sp: str, group_names: list[str]):
    gid_body = group_names.index("body")
    gid_ruff = group_names.index("ruff") if "ruff" in group_names else -99
    gid_fins = group_names.index("fins") if "fins" in group_names else -99
    gid_gem = group_names.index("gem") if "gem" in group_names else -99
    gid_ribbons = group_names.index("ribbons") if "ribbons" in group_names else -99
    gid_leaves = group_names.index("leaves") if "leaves" in group_names else -99
    gid_ears_in = group_names.index("ears_in") if "ears_in" in group_names else -99

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 236  # Clean matte anime-game finish

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]
        is_body = GID == gid_body
        abs_x = np.abs(X)

        # High-Res Spherical Head Coordinates for ALL 8 Eeveelutions (head centered at (0.0, -0.25, 0.65))
        az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.25, 0.65))
        face = is_body & (dy > 0.01) & (Z > 0.54) & (Z < 0.77) & (NY < -0.10)

        def paint_nose_and_smile(nose_col, smile_col, open_mouth=False):
            nos_d = np.sqrt((az / np.radians(5.0)) ** 2 + ((dz - (-0.022)) / 0.0065) ** 2) - 1.0
            _blend_rgb(rgb, nose_col, _sdf_alpha(nos_d, 0.20), face)
            if open_mouth:
                mx = az / np.radians(15.0)
                m_top = -0.036 - 0.006 * (mx ** 2)
                m_bot = -0.064 + 0.022 * (mx ** 2)
                m_sdf = np.maximum(np.maximum(dz - m_top, m_bot - dz), (mx - 1.0) * 0.020)
                _blend_rgb(rgb, smile_col, _sdf_alpha(m_sdf - 0.0035, 0.0025), face)
                in_m = _sdf_alpha(m_sdf, 0.0025)
                _blend_rgb(rgb, (176, 94, 124), in_m, face)
                _blend_rgb(rgb, (234, 152, 174), np.minimum(in_m, _sdf_alpha(dz - (m_bot + 0.012), 0.0025)), face)
            else:
                # Cheerful gentle U-shaped smile curving UP at outer corners (not a sad frown!)
                mx = az / np.radians(15.5)
                sm_z = -0.047 + 0.011 * (np.clip(mx, 0.0, 1.1) ** 2)
                sm_d = np.maximum(np.abs(dz - sm_z) - 0.0028, (mx - 1.0) * 0.018)
                _blend_rgb(rgb, smile_col, _sdf_alpha(sm_d, 0.0022), face)

        if sp == "vaporeon":
            c_body = np.array((198, 128, 218) if shiny else (112, 206, 232), dtype=np.float32)
            c_dark = np.array((122, 54, 152) if shiny else (38, 92, 138), dtype=np.float32)
            c_fin_mem = np.array((246, 240, 198), dtype=np.float32)
            c_ruff = np.array((242, 246, 252), dtype=np.float32)
            c_ruff_pleat = np.array((196, 208, 224), dtype=np.float32)

            rgb[is_body] = (c_body * ao)[is_body]
            # Smooth anti-aliased dark-blue/purple head cap & center crest fin
            cap_zone = is_body & (Y < -0.05) & (Y > -0.40) & (Z > 0.67)
            _blend_rgb(rgb, c_dark * ao, _sdf_alpha(0.715 - Z, 0.010), cap_zone)

            # Smooth anti-aliased welded side ear fins (cream membrane + smooth dark-blue/purple upper edge!)
            ear_zone = is_body & (Z > 0.55) & (Y < -0.02) & (abs_x > 0.10)
            ear_a = _sdf_alpha(0.132 - abs_x, 0.010)
            _blend_rgb(rgb, c_fin_mem * ao, ear_a, ear_zone)
            ear_trim_a = np.minimum(ear_a, _sdf_alpha((0.775 + 0.36 * (abs_x - 0.14)) - Z, 0.010))
            _blend_rgb(rgb, c_dark * ao, ear_trim_a, ear_zone)

            # Smooth anti-aliased welded continuous dorsal fin ridge along spine & tail
            dorsal_zone = is_body & (Y > -0.08) & (Y < 0.86) & (abs_x < 0.055)
            spine_base_z = np.interp(Y, [-0.08, 0.15, 0.35, 0.60, 0.86], [0.465, 0.468, 0.415, 0.365, 0.372])
            dorsal_a = np.minimum(_sdf_alpha(spine_base_z - Z, 0.010), _sdf_alpha(abs_x - 0.024, 0.008))
            _blend_rgb(rgb, c_dark * ao, dorsal_a, dorsal_zone)

            # Flat scalloped aquatic neck collar with subtle radial pleat shading
            is_ruff = GID == gid_ruff
            r_ang = np.arctan2(X, -(Y + 0.22))
            pleat = np.clip(0.5 - 0.5 * np.cos(r_ang * 12.0), 0.0, 1.0)
            r_rad = np.sqrt(X ** 2 + (Y + 0.22) ** 2)
            pleat_w = (pleat ** 3) * np.clip((r_rad - 0.10) / 0.12, 0.0, 1.0) * 0.45
            ruff_col = c_ruff * (1.0 - pleat_w[..., None]) + c_ruff_pleat * pleat_w[..., None]
            rgb[is_ruff] = (ruff_col * ao)[is_ruff]

            # Authentic Vaporeon eyes: wide slightly tilted solid-black almond-ovals with crisp white highlight
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(28.5), dz_center=0.005, az_rx=np.radians(15.5), dz_ry=0.025,
                iris_color=(20, 22, 34), outline_color=(16, 18, 26),
                tilt_rad=np.radians(6.0), style="solid_black_crescent",
            )
            paint_nose_and_smile((24, 24, 34), (30, 24, 36), open_mouth=True)

        elif sp == "jolteon":
            c_body = np.array((198, 238, 102) if shiny else (246, 212, 74), dtype=np.float32)
            c_ruff = np.array((246, 248, 252), dtype=np.float32)
            c_ear_in = np.array((44, 18, 58), dtype=np.float32)

            rgb[is_body] = (c_body * ao)[is_body]
            is_ruff = GID == gid_ruff
            rgb[is_ruff] = (c_ruff * ao)[is_ruff]

            is_ein = GID == gid_ears_in
            rgb[is_ein] = (c_ear_in * ao)[is_ein]

            # Official Jolteon eyes: sharp angular dark-charcoal/indigo almond with subtle deep-violet lower tint (ZERO white sclera!)
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(29.5), dz_center=0.010, az_rx=np.radians(14.5), dz_ry=0.022,
                iris_color=(42, 54, 86) if shiny else (54, 34, 78),
                iris_dark=(16, 14, 22),
                outline_color=(14, 12, 18),
                tilt_rad=np.radians(17.0), eyelid_cut=0.58, brow_slope=0.34,
                style="solid_black_crescent",
            )
            paint_nose_and_smile((28, 22, 26), (38, 30, 22), open_mouth=False)

        elif sp == "flareon":
            c_body = np.array((236, 172, 68) if shiny else (232, 110, 56), dtype=np.float32)
            c_fluff = np.array((246, 234, 178) if shiny else (246, 228, 152), dtype=np.float32)
            c_ear_in = np.array((32, 42, 54), dtype=np.float32)

            rgb[is_body] = (c_body * ao)[is_body]
            _blend_rgb(rgb, c_fluff * ao, np.minimum(_sdf_alpha(0.25 - Y, 0.014), _sdf_alpha(0.28 - Z, 0.014)), is_body)
            _blend_rgb(rgb, c_fluff * ao, np.minimum(_sdf_alpha(0.73 - Z, 0.010), _sdf_alpha(abs_x - 0.075, 0.010)), is_body & (Y < -0.14))

            is_ruff = GID == gid_ruff
            rgb[is_ruff] = (c_fluff * ao)[is_ruff]

            # Razor-clean sculpted dark slate-navy inner ear leaf (zero UV pixelation or jagged seam!)
            is_ein = GID == gid_ears_in
            rgb[is_ein] = (c_ear_in * ao)[is_ein]

            # Authentic Flareon eyes: solid pure pitch-black almond-oval with crisp white highlight
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(29.0), dz_center=0.008, az_rx=np.radians(14.5), dz_ry=0.027,
                iris_color=(18, 18, 24), outline_color=(14, 14, 18),
                tilt_rad=np.radians(6.0), style="solid_black_crescent",
            )
            paint_nose_and_smile((24, 18, 18), (38, 22, 18), open_mouth=False)

        elif sp == "espeon":
            c_body = np.array((98, 222, 86) if shiny else (210, 178, 212), dtype=np.float32)
            c_ear_in = np.array((66, 98, 138), dtype=np.float32)
            c_gem = np.array((224, 48, 66), dtype=np.float32)

            rgb[is_body] = (c_body * ao)[is_body]
            is_ein = GID == gid_ears_in
            rgb[is_ein] = (c_ear_in * ao)[is_ein]

            is_gem = GID == gid_gem
            rgb[is_gem] = c_gem
            mer[is_gem, 0] = 35
            mer[is_gem, 1] = 110
            mer[is_gem, 2] = 38

            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(30.5), dz_center=0.006, az_rx=np.radians(15.0), dz_ry=0.025,
                iris_color=(156, 128, 198), iris_dark=(104, 76, 146),
                outline_color=(42, 28, 54), tilt_rad=np.radians(12.0), style="mystic_pupilless",
            )
            paint_nose_and_smile((48, 34, 52), (54, 38, 58), open_mouth=False)

        elif sp == "umbreon":
            c_body = np.array((46, 50, 56), dtype=np.float32)
            c_ring = np.array((48, 224, 248) if shiny else (246, 212, 92), dtype=np.float32)
            c_eye = (244, 204, 52) if shiny else (236, 74, 48)

            rgb[is_body] = (c_body * ao)[is_body]

            # Anti-aliased SDF glowing rings (forehead, ears, tail, front/back legs — smooth full-wrap!)
            fh_r = np.sqrt((X / 0.036) ** 2 + ((Z - 0.718) / 0.032) ** 2)
            fh_fade = np.clip((-NY - 0.15) / 0.25, 0.0, 1.0)
            a_fh = np.where(is_body & (Y < -0.24), _sdf_alpha(np.abs(fh_r - 0.77) - 0.21, 0.06) * fh_fade, 0.0)
            # Ear bands: wrap 360 deg around both ears without inner-edge cutoff
            a_ear = np.where(is_body & (abs_x > 0.045) & (Z > 0.76) & (Y < 0.05), _sdf_alpha(np.abs(Z - 0.855) - 0.026, 0.006), 0.0)
            # Tail band: wrap 360 deg cleanly around mid-tail without Z clipping
            a_tail = np.where(is_body & (Y > 0.34) & (Z > 0.36) & (Z < 0.76), _sdf_alpha(np.abs(Y - 0.485) - 0.038, 0.007), 0.0)
            # Leg rings: smooth outer-facing fade (zero jagged NX binary cutoff) + compact centered oval
            nx_fade = np.clip((np.abs(NX) - 0.18) / 0.22, 0.0, 1.0)
            fl_r = np.sqrt(((Y + 0.185) / 0.030) ** 2 + ((Z - 0.255) / 0.042) ** 2)
            a_fl = np.where(is_body & (abs_x > 0.095) & (Y < 0.0), _sdf_alpha(np.abs(fl_r - 0.76) - 0.22, 0.07) * nx_fade, 0.0)
            bl_r = np.sqrt(((Y - 0.185) / 0.034) ** 2 + ((Z - 0.265) / 0.046) ** 2)
            a_bl = np.where(is_body & (abs_x > 0.100) & (Y > 0.0), _sdf_alpha(np.abs(bl_r - 0.76) - 0.22, 0.07) * nx_fade, 0.0)

            ring_a = np.maximum.reduce([a_fh, a_ear, a_tail, a_fl, a_bl])
            _blend_rgb(rgb, c_ring, ring_a, is_body)
            mer[ring_a > 0.35, 1] = 215
            mer[ring_a > 0.35, 2] = 95

            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(30.5), dz_center=0.006, az_rx=np.radians(15.0), dz_ry=0.025,
                iris_color=c_eye, sclera_color=c_eye,
                outline_color=(16, 16, 20), tilt_rad=np.radians(10.0), style="cat_slit",
            )
            paint_nose_and_smile((24, 24, 28), (28, 28, 34), open_mouth=False)

        elif sp == "leafeon":
            c_body = np.array((242, 212, 134) if shiny else (246, 232, 178), dtype=np.float32)
            c_paw = np.array((138, 108, 48) if shiny else (152, 104, 58), dtype=np.float32)
            c_leaf = np.array((116, 206, 132) if shiny else (112, 206, 152), dtype=np.float32)
            c_leaf_dark = np.array((74, 154, 92) if shiny else (70, 158, 110), dtype=np.float32)

            rgb[is_body] = (c_body * ao)[is_body]
            _blend_rgb(rgb, c_paw * ao, _sdf_alpha(Z - 0.135, 0.010), is_body)
            _blend_rgb(rgb, c_leaf * ao, _sdf_alpha(0.785 - Z, 0.012), is_body & (abs_x > 0.09) & (Y < 0.05))
            tail_a = np.minimum(_sdf_alpha(0.35 - Y, 0.014), _sdf_alpha(0.34 - Z, 0.014))
            _blend_rgb(rgb, c_leaf * ao, tail_a, is_body)
            _blend_rgb(rgb, c_leaf_dark * ao, np.minimum(tail_a, _sdf_alpha(abs_x - 0.012, 0.006)), is_body)

            is_ein = GID == gid_ears_in
            rgb[is_ein] = (c_paw * ao)[is_ein]

            is_lv = GID == gid_leaves
            rgb[is_lv] = (c_leaf * ao)[is_lv]

            # Official Leafeon eyes: clean graphic two-tone dark-brown upper + warm amber-brown lower crescent (NO human/anime pupil rings!)
            c_lf_cresc = (196, 162, 46) if shiny else (174, 108, 44)
            c_lf_top = (68, 52, 16) if shiny else (56, 30, 16)
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(29.5), dz_center=0.006, az_rx=np.radians(14.5), dz_ry=0.025,
                iris_color=c_lf_cresc, iris_dark=c_lf_top,
                outline_color=(32, 18, 10), tilt_rad=np.radians(11.0),
                eyelid_cut=0.68, brow_slope=0.22,
                style="solid_black_crescent",
            )
            paint_nose_and_smile((68, 48, 28), (74, 52, 30), open_mouth=False)

        elif sp == "glaceon":
            c_body = np.array((214, 242, 242) if shiny else (182, 232, 230), dtype=np.float32)
            c_crown = np.array((76, 198, 224) if shiny else (82, 178, 206), dtype=np.float32)
            c_deep = np.array((38, 72, 126) if shiny else (48, 126, 146), dtype=np.float32)

            rgb[is_body] = (c_body * ao)[is_body]
            _blend_rgb(rgb, c_deep * ao, _sdf_alpha(Z - 0.145, 0.010), is_body)
            d_back = (np.abs(X) / 0.085 + np.abs(Y - 0.05) / 0.12) - 1.0
            _blend_rgb(rgb, c_deep * ao, _sdf_alpha(d_back, 0.08), is_body & (NZ > 0.35) & (Z > 0.40))
            _blend_rgb(rgb, c_deep * ao, np.minimum(_sdf_alpha(0.52 - Y, 0.012), _sdf_alpha(0.46 - Z, 0.012)), is_body)

            is_ein = GID == gid_ears_in
            rgb[is_ein] = (c_crown * ao)[is_ein]

            is_rib = GID == gid_ribbons
            rgb[is_rib] = (c_crown * ao)[is_rib]
            _blend_rgb(rgb, c_deep * ao, _sdf_alpha(Z - 0.56, 0.012), is_rib)

            # Official Glaceon eyes: sleek slanted deep-navy upper + icy-cyan lower crescent (ZERO white sclera!)
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(29.5), dz_center=0.005, az_rx=np.radians(14.5), dz_ry=0.023,
                iris_color=(88, 164, 238) if shiny else (92, 204, 230),
                iris_dark=(22, 42, 86) if shiny else (22, 58, 92),
                outline_color=(14, 28, 44), tilt_rad=np.radians(15.0),
                eyelid_cut=0.62, brow_slope=0.28,
                style="solid_black_crescent",
            )
            paint_nose_and_smile((32, 48, 58), (36, 54, 66), open_mouth=False)

        elif sp == "sylveon":
            c_white = np.array((250, 248, 250), dtype=np.float32)
            c_pink = np.array((116, 198, 248) if shiny else (244, 152, 178), dtype=np.float32)
            c_blue = np.array((244, 152, 178) if shiny else (112, 196, 248), dtype=np.float32)
            c_navy = np.array((218, 92, 134) if shiny else (78, 108, 178), dtype=np.float32)

            rgb[is_body] = (c_white * ao)[is_body]
            # Smooth anti-aliased pink zones (forehead cap, ears, paw cuffs, tail — zero jagged edges!)
            _blend_rgb(rgb, c_pink * ao, _sdf_alpha(0.695 - Z, 0.010), is_body & (Y < -0.04))
            _blend_rgb(rgb, c_pink * ao, np.minimum(_sdf_alpha(0.715 - Z, 0.010), _sdf_alpha(0.080 - abs_x, 0.010)), is_body)
            _blend_rgb(rgb, c_pink * ao, _sdf_alpha(Z - 0.155, 0.010), is_body)
            _blend_rgb(rgb, c_pink * ao, np.minimum(_sdf_alpha(0.265 - Y, 0.012), _sdf_alpha(0.295 - Z, 0.012)), is_body)

            # Razor-clean sculpted dark-blue inner ear leaf (zero NY boolean sawtooth or edge bleed!)
            is_ein = GID == gid_ears_in
            rgb[is_ein] = (c_navy * ao)[is_ein]

            is_rib = GID == gid_ribbons
            rgb[is_rib] = (c_white * ao)[is_rib]
            # Pink bow centers & inner lobe markings (left ear bow + throat bow)
            bow_ear = is_rib & (Z > 0.68) & (Z < 0.80) & (np.abs(X - 0.085) < 0.075) & (Y < -0.21)
            bow_ear_c = bow_ear & (np.sqrt(((X - 0.085) / 0.036) ** 2 + ((Z - 0.735) / 0.032) ** 2) < 1.0)
            bow_neck_c = is_rib & (Z > 0.45) & (Z < 0.54) & (abs_x < 0.055) & (Y < -0.25)
            rgb[bow_ear_c | bow_neck_c] = (c_pink * ao)[bow_ear_c | bow_neck_c]

            # Ribbon color bands measured by distance from bow roots with smooth anti-aliased transitions!
            d_ear = np.sqrt((X - 0.085) ** 2 + (Y + 0.25) ** 2 + (Z - 0.735) ** 2)
            d_neck = np.sqrt(X ** 2 + (Y + 0.29) ** 2 + (Z - 0.49) ** 2)
            d_rib = np.where(Z > 0.60, d_ear, d_neck)
            _blend_rgb(rgb, c_pink * ao, _sdf_alpha(0.255 - d_rib, 0.010), is_rib)
            _blend_rgb(rgb, c_navy * ao, _sdf_alpha(0.325 - d_rib, 0.010), is_rib)
            _blend_rgb(rgb, c_blue * ao, _sdf_alpha(0.375 - d_rib, 0.010), is_rib)

            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(29.5), dz_center=0.008, az_rx=np.radians(14.5), dz_ry=0.034,
                iris_color=(246, 152, 188) if shiny else (116, 202, 250),
                iris_dark=(214, 102, 146) if shiny else (76, 148, 218),
                outline_color=(102, 46, 72) if shiny else (42, 58, 96),
                style="mystic_pupilless",
            )
            paint_nose_and_smile((52, 38, 46), (58, 42, 52), open_mouth=False)

        return rgb, mer

    return paint


def build_eeveelution(sp: str, version: str = "V003") -> dict[str, Any]:
    clear_scene()
    sc = SculptBlockout(sp)

    # --- SHARED SLEEK QUADRUPED EEVEELUTION CORE BODY (VOXEL-WELDED) ---
    # 1. Slender athletic torso & graceful upright neck
    sc.add_loft(
        "body", "torso",
        [
            ((0.0, 0.27, 0.36), 0.115, 0.110, 0.0),
            ((0.0, 0.10, 0.37), 0.132, 0.125, 0.0),
            ((0.0, -0.08, 0.38), 0.122, 0.118, 0.0),
            ((0.0, -0.22, 0.42), 0.108, 0.110, 0.0),
            ((0.0, -0.24, 0.56), 0.076, 0.078, 0.0),
        ],
        segments=16,
    )
    # 2. Sleek feline-fox head + soft muzzle
    sc.add_blob("body", "head", (0.0, -0.25, 0.65), (0.136, 0.132, 0.122), taper_z=-0.08, flatten_front=0.20)
    sc.add_blob("body", "muzzle", (0.0, -0.355, 0.618), (0.060, 0.052, 0.042))

    # 3. Four graceful quadruped legs + dainty paws
    sc.add_loft(
        "body", "front_leg_l",
        [
            ((0.095, -0.18, 0.36), 0.052, 0.056, 0.0),
            ((0.098, -0.19, 0.18), 0.038, 0.042, 0.0),
            ((0.098, -0.20, 0.04), 0.034, 0.038, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    sc.add_blob("body", "front_paw_l", (0.098, -0.228, 0.034), (0.040, 0.054, 0.032), mirror_x=True)

    sc.add_loft(
        "body", "back_leg_l",
        [
            ((0.105, 0.16, 0.36), 0.070, 0.082, 0.0),
            ((0.108, 0.22, 0.20), 0.044, 0.048, 0.0),
            ((0.108, 0.18, 0.04), 0.034, 0.038, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    sc.add_blob("body", "back_paw_l", (0.108, 0.150, 0.034), (0.040, 0.054, 0.032), mirror_x=True)

    # --- SPECIES-SPECIFIC ANATOMY (EARS, TAIL, FRILLS, GEMS, RIBBONS) ---
    extra_groups: list[tuple[str, float | None, int, int | None]] = []

    if sp == "vaporeon":
        # Long smooth mermaid-dolphin tail welded smoothly to pelvis
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.25, 0.36), 0.092, 0.088, 0.0),
                ((0.0, 0.45, 0.33), 0.072, 0.068, 0.0),
                ((0.0, 0.68, 0.33), 0.048, 0.045, 0.0),
                ((0.0, 0.89, 0.36), 0.026, 0.024, 0.0),
            ],
            segments=14,
        )
        # Flat, thin, wide scalloped aquatic neck collar radiating around neck (12 overlapping thin petals!)
        for idx in range(12):
            rad = math.radians(idx * 30.0)
            lx = math.sin(rad) * 0.165
            ly = -0.22 - math.cos(rad) * 0.155
            # Slight downward cup under chin in front, rising gently behind head
            lz = 0.495 - 0.022 * math.cos(rad)
            sc.add_blob("ruff", f"frill_{idx}", (lx, ly, lz), (0.068, 0.066, 0.017))
        sc.add_blob("ruff", "frill_core", (0.0, -0.22, 0.498), (0.165, 0.158, 0.018))
        extra_groups.append(("ruff", 0.008, 2, 720))

        # Organically WELDED aquatic head crest fin, curved side ear fins, continuous dorsal fin & tail fluke (0 seams!)
        sc.add_wing_sheet(
            "body", "head_fin_center",
            [
                (0.0, -0.28, 0.70), (0.0, -0.27, 0.78), (0.0, -0.245, 0.86),
                (0.0, -0.215, 0.94), (0.0, -0.18, 1.00),
            ],
            [
                (0.0, -0.17, 0.67), (0.0, -0.165, 0.74), (0.0, -0.165, 0.82),
                (0.0, -0.17, 0.91), (0.0, -0.18, 0.99),
            ],
            thickness=0.024,
        )
        sc.add_wing_sheet(
            "body", "ear_fin_l",
            [
                (0.08, -0.23, 0.71), (0.14, -0.22, 0.76), (0.21, -0.20, 0.81),
                (0.28, -0.18, 0.86), (0.34, -0.165, 0.90), (0.39, -0.155, 0.925),
            ],
            [
                (0.08, -0.23, 0.595), (0.135, -0.22, 0.605), (0.20, -0.205, 0.625),
                (0.265, -0.19, 0.655), (0.32, -0.175, 0.69), (0.365, -0.165, 0.73),
            ],
            thickness=0.024, mirror_x=True,
        )
        # ONE continuous serrated/scalloped dorsal fin blade welded directly along spine & tail!
        dorsal_top = [
            (0.0, -0.06, 0.525),
            (0.0, 0.00, 0.562),
            (0.0, 0.06, 0.528),
            (0.0, 0.13, 0.564),
            (0.0, 0.19, 0.522),
            (0.0, 0.26, 0.548),
            (0.0, 0.32, 0.492),
            (0.0, 0.39, 0.512),
            (0.0, 0.45, 0.460),
            (0.0, 0.52, 0.480),
            (0.0, 0.58, 0.436),
            (0.0, 0.65, 0.452),
            (0.0, 0.72, 0.415),
            (0.0, 0.79, 0.422),
            (0.0, 0.85, 0.388),
        ]
        dorsal_bot = [
            (0.0, -0.06, 0.425),
            (0.0, 0.00, 0.430),
            (0.0, 0.06, 0.432),
            (0.0, 0.13, 0.428),
            (0.0, 0.19, 0.415),
            (0.0, 0.26, 0.395),
            (0.0, 0.32, 0.370),
            (0.0, 0.39, 0.355),
            (0.0, 0.45, 0.342),
            (0.0, 0.52, 0.335),
            (0.0, 0.58, 0.330),
            (0.0, 0.65, 0.330),
            (0.0, 0.72, 0.332),
            (0.0, 0.79, 0.338),
            (0.0, 0.85, 0.346),
        ]
        sc.add_wing_sheet("body", "dorsal_ridge_continuous", dorsal_top, dorsal_bot, thickness=0.024)
        # Wide cetacean-style twin tail flukes welded seamlessly onto tail tip!
        sc.add_wing_sheet(
            "body", "tail_fluke_l",
            [(0.0, 0.84, 0.365), (0.09, 0.93, 0.378), (0.19, 1.04, 0.392), (0.28, 1.15, 0.405)],
            [(0.0, 0.85, 0.355), (0.04, 0.94, 0.348), (0.11, 1.03, 0.362), (0.26, 1.14, 0.395)],
            thickness=0.024, mirror_x=True,
        )

    elif sp == "jolteon":
        # Tall pointed ears welded to head + sculpted dark inner ear leaf
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.085, -0.22, 0.71), 0.044, 0.026, -12.0),
                ((0.16, -0.18, 0.84), 0.062, 0.028, -12.0),
                ((0.24, -0.14, 0.98), 0.044, 0.020, -12.0),
                ((0.30, -0.11, 1.09), 0.010, 0.008, -12.0),
            ],
            segments=12, mirror_x=True,
        )
        sc.add_loft(
            "ears_in", "inner_ear_l",
            [
                ((0.110, -0.234, 0.755), 0.014, 0.011, -12.0),
                ((0.164, -0.210, 0.848), 0.033, 0.014, -12.0),
                ((0.224, -0.178, 0.952), 0.023, 0.011, -12.0),
                ((0.272, -0.150, 1.030), 0.005, 0.005, -12.0),
            ],
            segments=10, mirror_x=True,
        )
        extra_groups.append(("ears_in", None, 0, None))
        # Crown tufts
        sc.add_spike("body", "crown_tuft", (0.0, -0.24, 0.74), (0.0, -0.21, 0.83), 0.026, 0.024)
        # Signature spiky lightning rump fan (no long tail — 7 welded lightning spikes!)
        for si, (ox, oy, oz, tx, ty, tz) in enumerate((
            (0.0, 0.25, 0.41, 0.0, 0.56, 0.56),
            (0.06, 0.24, 0.40, 0.16, 0.52, 0.52),
            (-0.06, 0.24, 0.40, -0.16, 0.52, 0.52),
            (0.08, 0.25, 0.35, 0.18, 0.50, 0.38),
            (-0.08, 0.25, 0.35, -0.18, 0.50, 0.38),
            (0.0, 0.26, 0.34, 0.0, 0.52, 0.34),
            (0.04, 0.18, 0.42, 0.09, 0.36, 0.58),
            (-0.04, 0.18, 0.42, -0.09, 0.36, 0.58),
        )):
            sc.add_spike("body", f"rump_spike_{si}", (ox, oy, oz), (tx, ty, tz), 0.056, 0.044)
        # Spiky white lightning neck mane (welded ruff group!)
        sc.add_blob("ruff", "mane_core", (0.0, -0.21, 0.47), (0.165, 0.155, 0.092))
        for idx, ang_deg in enumerate((0, 42, 84, 128, 170)):
            rad = math.radians(ang_deg)
            lx = math.sin(rad) * 0.13
            ly = -0.21 - math.cos(rad) * 0.13
            tx = math.sin(rad) * 0.30
            ty = -0.21 - math.cos(rad) * 0.26
            tz = 0.31 if ang_deg < 60 else (0.42 if ang_deg < 110 else 0.54)
            sc.add_spike("ruff", f"mane_sp_{idx}_l", (lx, ly, 0.48), (tx, ty, tz), 0.054, 0.044, mirror_x=(ang_deg > 0))
        extra_groups.append(("ruff", 0.012, 3, 850))

    elif sp == "flareon":
        # Tall fox ears + clean sculpted inner ear leaf embedded flush on front face (zero UV aliasing!)
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.085, -0.22, 0.71), 0.046, 0.026, -14.0),
                ((0.165, -0.18, 0.84), 0.068, 0.028, -14.0),
                ((0.245, -0.14, 0.97), 0.048, 0.020, -14.0),
                ((0.305, -0.11, 1.08), 0.012, 0.010, -14.0),
            ],
            segments=12, mirror_x=True,
        )
        sc.add_loft(
            "ears_in", "inner_ear_l",
            [
                ((0.112, -0.222, 0.755), 0.013, 0.010, -14.0),
                ((0.168, -0.200, 0.845), 0.034, 0.014, -14.0),
                ((0.228, -0.170, 0.945), 0.024, 0.011, -14.0),
                ((0.275, -0.142, 1.022), 0.005, 0.005, -14.0),
            ],
            segments=10, mirror_x=True,
        )
        extra_groups.append(("ears_in", None, 0, None))
        # Curled cream flame tuft on forehead (welded to body!)
        sc.add_loft(
            "body", "head_flame_tuft",
            [
                ((0.0, -0.26, 0.73), 0.056, 0.062, 0.0),
                ((0.0, -0.30, 0.80), 0.052, 0.056, 0.0),
                ((0.0, -0.25, 0.87), 0.030, 0.032, 0.0),
                ((0.0, -0.20, 0.91), 0.010, 0.010, 0.0),
            ],
            segments=12,
        )
        # Huge fluffy flame-shaped tail!
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.26, 0.38), 0.075, 0.075, 0.0),
                ((0.0, 0.44, 0.49), 0.165, 0.162, 0.0),
                ((0.0, 0.58, 0.62), 0.172, 0.168, 0.0),
                ((0.0, 0.68, 0.76), 0.105, 0.102, 0.0),
                ((0.0, 0.74, 0.92), 0.016, 0.016, 0.0),
            ],
            segments=16,
        )
        # Voluminous plush cream neck mane (welded ruff group!)
        sc.add_blob("ruff", "mane_core", (0.0, -0.22, 0.47), (0.225, 0.205, 0.135))
        sc.add_blob("ruff", "mane_chest", (0.0, -0.32, 0.42), (0.165, 0.135, 0.155))
        for idx, ang_deg in enumerate((38, 82, 128)):
            rad = math.radians(ang_deg)
            lx = math.sin(rad) * 0.185
            ly = -0.21 - math.cos(rad) * 0.165
            sc.add_blob("ruff", f"mane_puff_{idx}_l", (lx, ly, 0.48), (0.105, 0.100, 0.105), mirror_x=True)
        extra_groups.append(("ruff", 0.013, 3, 900))

    elif sp == "espeon":
        # Wide flaring sleek psychic ears + sculpted inner ear leaf + swept cheek fur tufts
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.085, -0.23, 0.70), 0.048, 0.026, -18.0),
                ((0.20, -0.20, 0.80), 0.076, 0.028, -18.0),
                ((0.32, -0.18, 0.90), 0.050, 0.020, -18.0),
                ((0.40, -0.17, 0.98), 0.010, 0.008, -18.0),
            ],
            segments=12, mirror_x=True,
        )
        sc.add_loft(
            "ears_in", "inner_ear_l",
            [
                ((0.120, -0.247, 0.735), 0.016, 0.011, -18.0),
                ((0.205, -0.230, 0.805), 0.039, 0.015, -18.0),
                ((0.300, -0.210, 0.885), 0.027, 0.012, -18.0),
                ((0.365, -0.198, 0.942), 0.005, 0.005, -18.0),
            ],
            segments=10, mirror_x=True,
        )
        extra_groups.append(("ears_in", None, 0, None))
        sc.add_spike("body", "cheek_tuft_l", (0.10, -0.26, 0.61), (0.24, -0.22, 0.56), 0.036, 0.024, mirror_x=True)
        # Long slender curving feline tail splitting into a FORKED twin tip!
        sc.add_loft(
            "body", "tail_stem",
            [
                ((0.0, 0.26, 0.37), 0.044, 0.044, 0.0),
                ((0.0, 0.44, 0.44), 0.034, 0.034, 0.0),
                ((0.0, 0.56, 0.58), 0.030, 0.030, 0.0),
                ((0.0, 0.60, 0.72), 0.028, 0.028, 0.0),
            ],
            segments=12,
        )
        sc.add_loft(
            "body", "tail_fork_top",
            [
                ((0.0, 0.59, 0.70), 0.026, 0.026, 0.0),
                ((0.02, 0.67, 0.82), 0.022, 0.022, 0.0),
                ((0.04, 0.78, 0.88), 0.014, 0.014, 0.0),
            ],
            segments=10,
        )
        sc.add_loft(
            "body", "tail_fork_bot",
            [
                ((0.0, 0.59, 0.70), 0.026, 0.026, 0.0),
                ((-0.02, 0.70, 0.74), 0.022, 0.022, 0.0),
                ((-0.04, 0.82, 0.72), 0.014, 0.014, 0.0),
            ],
            segments=10,
        )
        # Glossy red forehead gem deeply embedded into brow!
        sc.add_blob("gem", "forehead_gem", (0.0, -0.358, 0.705), (0.024, 0.026, 0.028))
        extra_groups.append(("gem", None, 0, None))

    elif sp == "umbreon":
        # Long smooth tapered rabbit-fox ears
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.082, -0.22, 0.71), 0.042, 0.038, -10.0),
                ((0.155, -0.18, 0.85), 0.052, 0.044, -10.0),
                ((0.235, -0.14, 0.99), 0.036, 0.032, -10.0),
                ((0.295, -0.11, 1.10), 0.010, 0.010, -10.0),
            ],
            segments=14, mirror_x=True,
        )
        # Smooth thick tapered nocturnal tail
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.26, 0.37), 0.054, 0.054, 0.0),
                ((0.0, 0.42, 0.46), 0.088, 0.086, 0.0),
                ((0.0, 0.56, 0.60), 0.092, 0.088, 0.0),
                ((0.0, 0.66, 0.74), 0.048, 0.046, 0.0),
                ((0.0, 0.72, 0.85), 0.012, 0.012, 0.0),
            ],
            segments=16,
        )

    elif sp == "leafeon":
        # Tall leafy ears + sculpted brown inner ear leaf
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.085, -0.22, 0.71), 0.046, 0.024, -14.0),
                ((0.17, -0.18, 0.85), 0.074, 0.026, -14.0),
                ((0.25, -0.14, 1.00), 0.056, 0.020, -14.0),
                ((0.31, -0.11, 1.12), 0.010, 0.008, -14.0),
            ],
            segments=12, mirror_x=True,
        )
        sc.add_loft(
            "ears_in", "inner_ear_l",
            [
                ((0.112, -0.232, 0.752), 0.014, 0.011, -14.0),
                ((0.172, -0.208, 0.852), 0.037, 0.014, -14.0),
                ((0.234, -0.176, 0.962), 0.026, 0.011, -14.0),
                ((0.280, -0.150, 1.045), 0.005, 0.005, -14.0),
            ],
            segments=10, mirror_x=True,
        )
        extra_groups.append(("ears_in", None, 0, None))
        # Large sculpted flat green leaf-blade tail welded smoothly to pelvis
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.26, 0.37), 0.034, 0.026, 0.0),
                ((0.0, 0.42, 0.48), 0.032, 0.096, 0.0),
                ((0.0, 0.56, 0.64), 0.030, 0.135, 0.0),
                ((0.0, 0.64, 0.80), 0.022, 0.092, 0.0),
                ((0.0, 0.70, 0.94), 0.010, 0.016, 0.0),
            ],
            segments=14,
        )
        # Curled forehead leaf sprout + chest sprout + leg leaf sprouts (all embedded cleanly!)
        sc.add_loft(
            "leaves", "head_sprout",
            [
                ((0.0, -0.27, 0.70), 0.032, 0.022, 0.0),
                ((0.0, -0.31, 0.77), 0.038, 0.023, 0.0),
                ((0.0, -0.32, 0.84), 0.042, 0.024, 0.0),
                ((0.0, -0.24, 0.92), 0.034, 0.020, 0.0),
                ((0.0, -0.17, 0.86), 0.010, 0.010, 0.0),
            ],
            segments=10,
        )
        sc.add_spike("leaves", "chest_sprout", (0.0, -0.22, 0.43), (0.0, -0.40, 0.36), 0.034, 0.018, bend=(0.0, -0.02, -0.04))
        sc.add_spike("leaves", "fleg_sprout_l", (0.088, -0.17, 0.17), (0.19, -0.23, 0.12), 0.022, 0.012, mirror_x=True)
        sc.add_spike("leaves", "bleg_sprout_l", (0.095, 0.18, 0.18), (0.19, 0.26, 0.13), 0.022, 0.012, mirror_x=True)
        extra_groups.append(("leaves", None, 0, None))

    elif sp == "glaceon":
        # Diamond-shaped frost ears + sculpted cyan inner ear diamond
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.085, -0.22, 0.71), 0.042, 0.024, -14.0),
                ((0.18, -0.18, 0.84), 0.072, 0.024, -14.0),
                ((0.26, -0.14, 0.96), 0.052, 0.018, -14.0),
                ((0.32, -0.11, 1.07), 0.010, 0.008, -14.0),
            ],
            segments=10, mirror_x=True,
        )
        sc.add_loft(
            "ears_in", "inner_ear_l",
            [
                ((0.115, -0.232, 0.752), 0.014, 0.011, -14.0),
                ((0.182, -0.206, 0.842), 0.037, 0.013, -14.0),
                ((0.244, -0.174, 0.935), 0.025, 0.011, -14.0),
                ((0.290, -0.148, 1.010), 0.005, 0.005, -14.0),
            ],
            segments=10, mirror_x=True,
        )
        extra_groups.append(("ears_in", None, 0, None))
        # Tapered ice-crystal diamond tail
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.26, 0.37), 0.034, 0.030, 0.0),
                ((0.0, 0.44, 0.44), 0.038, 0.056, 0.0),
                ((0.0, 0.60, 0.56), 0.032, 0.095, 0.0),
                ((0.0, 0.74, 0.72), 0.012, 0.018, 0.0),
            ],
            segments=10,
        )
        # Sculpted faceted frost crown cap + two long hanging diamond braids deeply anchored into skull!
        sc.add_blob("ribbons", "ice_crown", (0.0, -0.265, 0.735), (0.128, 0.122, 0.068), taper_z=-0.25)
        sc.add_loft(
            "ribbons", "braid_l",
            [
                ((0.085, -0.26, 0.72), 0.036, 0.022, 0.0),
                ((0.145, -0.29, 0.60), 0.028, 0.018, 0.0),
                ((0.195, -0.33, 0.48), 0.048, 0.018, 0.0),
                ((0.225, -0.35, 0.38), 0.012, 0.010, 0.0),
            ],
            segments=10, mirror_x=True,
        )
        extra_groups.append(("ribbons", 0.011, 2, 700))

    elif sp == "sylveon":
        # Tall notched fairy ears + razor-clean sculpted dark-blue inner ear leaf (zero jagged bleed!)
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.085, -0.22, 0.71), 0.048, 0.026, -14.0),
                ((0.165, -0.18, 0.85), 0.072, 0.028, -14.0),
                ((0.24, -0.14, 0.99), 0.054, 0.020, -14.0),
                ((0.29, -0.12, 1.10), 0.012, 0.010, -14.0),
            ],
            segments=12, mirror_x=True,
        )
        sc.add_loft(
            "ears_in", "inner_ear_l",
            [
                ((0.110, -0.224, 0.755), 0.014, 0.010, -14.0),
                ((0.168, -0.200, 0.855), 0.038, 0.014, -14.0),
                ((0.226, -0.168, 0.960), 0.028, 0.011, -14.0),
                ((0.268, -0.146, 1.038), 0.006, 0.005, -14.0),
            ],
            segments=10, mirror_x=True,
        )
        extra_groups.append(("ears_in", None, 0, None))
        # Curving pink fluffy fairy tail
        sc.add_loft(
            "body", "tail",
            [
                ((0.0, 0.26, 0.37), 0.046, 0.046, 0.0),
                ((0.0, 0.44, 0.48), 0.062, 0.062, 0.0),
                ((0.0, 0.54, 0.66), 0.052, 0.050, 0.0),
                ((0.0, 0.52, 0.82), 0.016, 0.016, 0.0),
            ],
            segments=14,
        )
        # Two sculpted puffy bows (Sylveon's LEFT ear base X=+0.085 + throat collar) + 4 SLEEK 16-SEG FLAT FLOWING TAPE RIBBONS!
        def _smooth_ribbon(pts: list[tuple[float, float, float]], n_out: int = 16) -> list[tuple[float, float, float]]:
            # Catmull-Rom interpolation for silky-smooth ribbon curves without faceted kinks
            ext = [pts[0]] + pts + [pts[-1]]
            out = []
            segs = len(pts) - 1
            for i in range(n_out):
                u = (i / (n_out - 1)) * segs
                s = min(int(u), segs - 1)
                t = u - s
                p0, p1, p2, p3 = ext[s], ext[s + 1], ext[s + 2], ext[s + 3]
                t2, t3 = t * t, t * t * t
                out.append(tuple(
                    0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3)
                    for k in range(3)
                ))
            return out

        # Left ear bow (angled ~40 deg at left ear base)
        sc.add_blob("ribbons", "ear_bow_c", (0.085, -0.255, 0.735), (0.032, 0.026, 0.030))
        sc.add_blob("ribbons", "ear_bow_l", (0.138, -0.262, 0.722), (0.052, 0.022, 0.036), rot_deg=(0, -18, 0))
        sc.add_blob("ribbons", "ear_bow_r", (0.042, -0.262, 0.778), (0.048, 0.022, 0.034), rot_deg=(0, 38, 0))
        # Ear ribbon 1: razor-thin flat graceful S-curve sweeping out & up to Sylveon's left (+X)
        sc.add_wing_sheet(
            "ribbons", "ear_ribbon_1",
            _smooth_ribbon([
                (0.085, -0.250, 0.752),
                (0.190, -0.235, 0.768),
                (0.295, -0.195, 0.805),
                (0.395, -0.155, 0.868),
                (0.485, -0.120, 0.930),
                (0.540, -0.100, 0.948),
            ]),
            _smooth_ribbon([
                (0.085, -0.250, 0.718),
                (0.195, -0.232, 0.714),
                (0.305, -0.190, 0.742),
                (0.410, -0.148, 0.806),
                (0.495, -0.115, 0.876),
                (0.545, -0.098, 0.906),
            ]),
            thickness=0.005,
        )
        # Ear ribbon 2: flat graceful ribbon sweeping behind/above crown to right (-X), clear of skull!
        sc.add_wing_sheet(
            "ribbons", "ear_ribbon_2",
            _smooth_ribbon([
                (0.085, -0.240, 0.755),
                (0.000, -0.145, 0.835),
                (-0.110, -0.125, 0.885),
                (-0.230, -0.135, 0.915),
                (-0.340, -0.150, 0.945),
                (-0.420, -0.160, 0.960),
            ]),
            _smooth_ribbon([
                (0.085, -0.240, 0.720),
                (0.000, -0.140, 0.782),
                (-0.110, -0.120, 0.828),
                (-0.235, -0.130, 0.856),
                (-0.345, -0.145, 0.890),
                (-0.422, -0.158, 0.920),
            ]),
            thickness=0.005,
        )
        # Neck bow (throat center X=0, Y=-0.29, Z=0.49) + two symmetrical flat flowing ribbons!
        sc.add_blob("ribbons", "neck_bow_c", (0.0, -0.292, 0.492), (0.032, 0.026, 0.030))
        sc.add_blob("ribbons", "neck_bow_l", (0.058, -0.298, 0.492), (0.050, 0.022, 0.038), mirror_x=True)
        sc.add_wing_sheet(
            "ribbons", "neck_ribbon_l",
            _smooth_ribbon([
                (0.030, -0.285, 0.508),
                (0.145, -0.260, 0.492),
                (0.255, -0.205, 0.495),
                (0.355, -0.140, 0.538),
                (0.435, -0.095, 0.592),
                (0.490, -0.075, 0.618),
            ]),
            _smooth_ribbon([
                (0.030, -0.285, 0.476),
                (0.145, -0.258, 0.440),
                (0.260, -0.200, 0.436),
                (0.365, -0.135, 0.480),
                (0.445, -0.090, 0.540),
                (0.495, -0.072, 0.578),
            ]),
            thickness=0.005, mirror_x=True,
        )
        extra_groups.append(("ribbons", None, 0, None))

    bones_spec = make_eeveelution_bones(sp)
    bone_assign = make_eeveelution_bone_assign(sp)
    is_v5 = version >= "V005"
    if is_v5:
        from pokemon_v2_engine import reparent_for_articulated_rig, sanitize_rigid_animations
        bones_spec = reparent_for_articulated_rig(bones_spec)
        group_objs = []
        body_tris = 3800 if sp == "umbreon" else 2900
        group_objs.extend(sc.finalize_group_articulated("body", bones_spec, bone_assign, voxel_size=0.012, smooth_iters=3, target_tris=body_tris, smooth_shade=True))
        for gname, vs, siters, ttris in extra_groups:
            group_objs.extend(sc.finalize_group_articulated(gname, bones_spec, bone_assign, voxel_size=vs, smooth_iters=siters, target_tris=ttris, smooth_shade=True))
    else:
        # Finalize welded main body + secondary groups
        body_obj = sc.finalize_group("body", voxel_size=0.012, smooth_iters=3, target_tris=2700, smooth_shade=True)
        group_objs = [("body", body_obj)]
        for gname, vs, siters, ttris in extra_groups:
            gobj = sc.finalize_group(gname, voxel_size=vs, smooth_iters=siters, target_tris=ttris, smooth_shade=True)
            if gobj is not None:
                group_objs.append((gname, gobj))
    group_names = list(dict.fromkeys(g for g, _ in group_objs))

    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{sp}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{sp}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{sp}_mer.png"

    face_box = {"center": (0.0, -0.25, 0.65), "radius": (0.15, 0.22, 0.14)}

    tex_res = (1024 if sp == "umbreon" else 512) if is_v5 else (1024 if version >= "V004" else 512)
    arm_obj, mesh_obj, mesh_stats, tex_stats = assemble_v2_creature(
        sp, group_objs, bones_spec, bone_assign,
        make_eeveelution_painter(sp, group_names), tex_res, tex_base, tex_shiny, tex_mer,
        face_box=face_box,
        articulated_rigid=is_v5,
    )

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{sp}.animation.json"
    anims_def = make_eeveelution_animations(sp)
    if is_v5:
        anims_def = sanitize_rigid_animations(anims_def)
    anim_stats = apply_animations_and_export_bedrock(sp, arm_obj, anims_def, anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{sp}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{sp}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{sp}.render_controllers.json"
    br_stats = export_bedrock_package(
        sp, arm_obj, mesh_obj, bones_spec, tex_res, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out,
    )

    proto_dir = PROTOTYPES_DIR / "POKEMON_02" / "B2_EVOLUTIONS" / version
    preview_dir = proto_dir / "PREVIEWS"
    pose_act = "swim" if sp == "vaporeon" else "victory"
    raw_views = render_v2_daylight_previews(sp, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{sp}_{version}.blend"
    save_stats = save_master_and_copy_to_runtime(
        sp, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out,
        GAMEREADY_DIR / "TEXTURES" / f"{sp}.texture_set.json" if tex_stats["mer_saved"] else None,
        GAMEREADY_DIR / "TEXTURES" / f"{sp}_shiny.texture_set.json" if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_02",
        "milestone": "B2_EVOLUTIONS",
        "version": version,
        "creature_id": sp,
        "display_title": SPECIES_TITLES[sp],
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
    manifest_path = proto_dir / f"{sp}_{version}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[BUILT B2 {version}] {sp}: tris={mesh_stats['triangles']}, bones={mesh_stats['bones']}, mer={tex_stats['mer_saved']}, blend={save_stats['blend_bytes']/1024:.1f}KB, geo={br_stats['geo_bytes']/1024:.1f}KB")
    return manifest


if __name__ == "__main__":
    raw_args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else list(SPECIES_TITLES.keys())
    ver = "V005" if "--v005" in raw_args else ("V004" if "--v004" in raw_args else "V003")
    targets = [a for a in raw_args if not a.startswith("--")] or list(SPECIES_TITLES.keys())
    for sp in targets:
        build_eeveelution(sp, version=ver)
    sys.exit(0)

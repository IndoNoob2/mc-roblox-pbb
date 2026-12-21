#!/usr/bin/env python3
"""
Stage B Sub-Milestone B2 — POKEMON 03 Evolutions Builder:
  - Persian (#0053, Kanto) + Shiny
  - Alolan Persian (#0053, Alola) + Shiny
  - Perrserker (#0863, Galar evolution of Galarian Meowth) + Shiny

Follows the approved V003 Stylized Smooth 3D standard:
  - Continuous OpenVDB voxel-welded organic meshes (zero cuboids, zero balloon seams)
  - Persian & Alolan Persian share the sleek quadruped cougar rig & animations (regional form reuse!)
  - Perrserker gets its own stocky Viking biped rig, jagged beard, horned iron fur-helm & steel dagger-claws
  - Deeply embedded attachments (gems, whiskers, Viking blades) -> 0 floating islands
  - Vectorized 3D-to-UV 512x512 flush anime textures + selective MER PBR (gems / iron helm & steel claws)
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
from build_prototype_03_meowth import make_meowth_animations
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


def make_persian_bones() -> list[dict[str, Any]]:
    return [
        {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.14)},
        {"name": "pelvis", "parent": "root", "head": (0.0, 0.22, 0.42), "tail": (0.0, 0.02, 0.44)},
        {"name": "chest", "parent": "pelvis", "head": (0.0, 0.02, 0.44), "tail": (0.0, -0.24, 0.48)},
        {"name": "neck", "parent": "chest", "head": (0.0, -0.22, 0.50), "tail": (0.0, -0.28, 0.66)},
        {"name": "head", "parent": "neck", "head": (0.0, -0.28, 0.66), "tail": (0.0, -0.38, 0.80)},
        {"name": "ear_l", "parent": "head", "head": (0.10, -0.28, 0.78), "tail": (0.19, -0.26, 0.92)},
        {"name": "ear_r", "parent": "head", "head": (-0.10, -0.28, 0.78), "tail": (-0.19, -0.26, 0.92)},
        # Long sleek feline legs
        {"name": "front_leg_l", "parent": "chest", "head": (0.10, -0.20, 0.42), "tail": (0.10, -0.21, 0.19)},
        {"name": "front_paw_l", "parent": "front_leg_l", "head": (0.10, -0.21, 0.19), "tail": (0.10, -0.25, 0.03)},
        {"name": "front_leg_r", "parent": "chest", "head": (-0.10, -0.20, 0.42), "tail": (-0.10, -0.21, 0.19)},
        {"name": "front_paw_r", "parent": "front_leg_r", "head": (-0.10, -0.21, 0.19), "tail": (-0.10, -0.25, 0.03)},
        {"name": "back_leg_l", "parent": "pelvis", "head": (0.11, 0.22, 0.42), "tail": (0.11, 0.27, 0.20)},
        {"name": "back_paw_l", "parent": "back_leg_l", "head": (0.11, 0.27, 0.20), "tail": (0.11, 0.22, 0.03)},
        {"name": "back_leg_r", "parent": "pelvis", "head": (-0.11, 0.22, 0.42), "tail": (-0.11, 0.27, 0.20)},
        {"name": "back_paw_r", "parent": "back_leg_r", "head": (-0.11, 0.27, 0.20), "tail": (-0.11, 0.22, 0.03)},
        # Long curved feline spiral tail
        {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.34, 0.44), "tail": (0.0, 0.56, 0.40)},
        {"name": "tail_2", "parent": "tail_1", "head": (0.0, 0.56, 0.40), "tail": (0.0, 0.72, 0.62)},
    ]


def make_perrserker_bones() -> list[dict[str, Any]]:
    return [
        {"name": "root", "parent": None, "head": (0.0, 0.0, 0.0), "tail": (0.0, 0.0, 0.12)},
        {"name": "pelvis", "parent": "root", "head": (0.0, 0.0, 0.28), "tail": (0.0, 0.0, 0.44)},
        {"name": "chest", "parent": "pelvis", "head": (0.0, 0.0, 0.44), "tail": (0.0, 0.0, 0.64)},
        {"name": "head", "parent": "chest", "head": (0.0, -0.02, 0.62), "tail": (0.0, -0.04, 0.88)},
        {"name": "ear_l", "parent": "head", "head": (0.18, 0.0, 0.80), "tail": (0.30, 0.0, 0.98)},
        {"name": "ear_r", "parent": "head", "head": (-0.18, 0.0, 0.80), "tail": (-0.30, 0.0, 0.98)},
        {"name": "arm_l", "parent": "chest", "head": (0.18, -0.02, 0.56), "tail": (0.34, -0.07, 0.52)},
        {"name": "hand_l", "parent": "arm_l", "head": (0.34, -0.07, 0.52), "tail": (0.48, -0.14, 0.50)},
        {"name": "claws_idle_l", "parent": "hand_l", "head": (0.39, -0.09, 0.50), "tail": (0.56, -0.15, 0.50)},
        {"name": "blade_attack_l", "parent": "hand_l", "head": (0.39, -0.09, 0.50), "tail": (0.72, -0.22, 0.65)},
        {"name": "arm_r", "parent": "chest", "head": (-0.18, -0.02, 0.56), "tail": (-0.34, -0.07, 0.52)},
        {"name": "hand_r", "parent": "arm_r", "head": (-0.34, -0.07, 0.52), "tail": (-0.48, -0.14, 0.50)},
        {"name": "claws_idle_r", "parent": "hand_r", "head": (-0.39, -0.09, 0.50), "tail": (-0.56, -0.15, 0.50)},
        {"name": "blade_attack_r", "parent": "hand_r", "head": (-0.39, -0.09, 0.50), "tail": (-0.72, -0.22, 0.65)},
        {"name": "leg_l", "parent": "pelvis", "head": (0.13, 0.0, 0.28), "tail": (0.15, 0.0, 0.12)},
        {"name": "foot_l", "parent": "leg_l", "head": (0.15, 0.0, 0.12), "tail": (0.17, -0.11, 0.03)},
        {"name": "leg_r", "parent": "pelvis", "head": (-0.13, 0.0, 0.28), "tail": (-0.15, 0.0, 0.12)},
        {"name": "foot_r", "parent": "leg_r", "head": (-0.15, 0.0, 0.12), "tail": (-0.17, -0.11, 0.03)},
        {"name": "tail_1", "parent": "pelvis", "head": (0.0, 0.14, 0.28), "tail": (0.0, 0.34, 0.34)},
        {"name": "tail_2", "parent": "tail_1", "head": (0.0, 0.34, 0.34), "tail": (0.0, 0.44, 0.52)},
    ]


def assign_persian_bone(co: Vector, group: str) -> str:
    x, y, z = co.x, co.y, co.z
    if group in ("gem", "whiskers"):
        return "head"
    if z > 0.78 and abs(x) > 0.095 and y < -0.10:
        return "ear_l" if x >= 0 else "ear_r"
    if z > 0.58 and y < -0.10:
        return "head"
    if z > 0.48 and y < -0.14:
        return "neck"
    if y > 0.32 and z > 0.28:
        return "tail_2" if (y > 0.54 or z > 0.50) else "tail_1"
    if z < 0.38:
        side = "l" if x >= 0 else "r"
        if y < 0.0:
            return f"front_paw_{side}" if z < 0.13 else f"front_leg_{side}"
        return f"back_paw_{side}" if z < 0.13 else f"back_leg_{side}"
    return "chest" if y < 0.0 else "pelvis"


def assign_perrserker_bone(co: Vector, group: str) -> str:
    x, y, z = co.x, co.y, co.z
    if group == "claws_idle":
        return "claws_idle_l" if x >= 0 else "claws_idle_r"
    if group == "blade_attack":
        return "blade_attack_l" if x >= 0 else "blade_attack_r"
    if group == "plate":
        return "head"
    if z > 0.78 and abs(x) > 0.17:
        return "ear_l" if x >= 0 else "ear_r"
    if z > 0.52 and abs(x) < 0.26 and y < 0.16:
        return "head"
    if z > 0.38 and abs(x) >= 0.20 and y < 0.14:
        side = "l" if x >= 0 else "r"
        return f"hand_{side}" if abs(x) > 0.34 else f"arm_{side}"
    if y > 0.14 and z < 0.56:
        return "tail_2" if (y > 0.32 or z > 0.40) else "tail_1"
    if z < 0.27:
        side = "l" if x >= 0 else "r"
        return f"foot_{side}" if z < 0.11 else f"leg_{side}"
    return "chest" if z > 0.38 else "pelvis"


def make_persian_painter(is_alola: bool, group_names: list[str]):
    gid_body = group_names.index("body")
    gid_gem = group_names.index("gem")
    gid_whisk = group_names.index("whiskers")

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 236

        if is_alola:
            c_body = np.array((108, 128, 214) if shiny else (182, 188, 214), dtype=np.float32)
            c_ear_out = np.array((44, 48, 62), dtype=np.float32)
            c_ear_in = np.array((124, 72, 184) if shiny else (218, 222, 232), dtype=np.float32)
            c_lid = np.array((98, 58, 152) if shiny else (152, 156, 182), dtype=np.float32)
            c_gem = np.array((62, 212, 250), dtype=np.float32)
            c_whisk = np.array((128, 146, 224) if shiny else (206, 212, 232), dtype=np.float32)
        else:
            c_body = np.array((244, 244, 198) if shiny else (244, 232, 198), dtype=np.float32)
            c_ear_out = np.array((44, 40, 42), dtype=np.float32)
            c_ear_in = np.array((222, 148, 174) if shiny else (178, 162, 134), dtype=np.float32)
            c_lid = c_body
            c_gem = np.array((236, 62, 74), dtype=np.float32)
            c_whisk = c_body

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]
        is_body = GID == gid_body
        rgb[is_body] = (c_body * ao)[is_body]
        abs_x = np.abs(X)

        # Black-rimmed ears + colored inner ear (clean anti-aliased SDF, no forehead temple bleed!)
        ear_z0 = 0.815 if is_alola else 0.795
        ear_x0 = 0.125 if is_alola else 0.105
        ear_a = _sdf_alpha(np.maximum(ear_z0 - Z, ear_x0 - abs_x), 0.006)
        ear_a = np.where(is_body & (Y < -0.12), ear_a, 0.0)
        _blend_rgb(rgb, c_ear_out * ao, ear_a, is_body)
        in_d = np.maximum.reduce([
            (ear_z0 + 0.012) - Z,
            Z - (ear_z0 + 0.088),
            (ear_x0 + 0.014) - abs_x,
            abs_x - (ear_x0 + 0.078),
            NY - (-0.25),
        ])
        ear_in_a = np.where(is_body & (Y < -0.12), _sdf_alpha(in_d, 0.006), 0.0)
        _blend_rgb(rgb, c_ear_in * ao, ear_in_a, is_body)

        # Glossy forehead gem
        is_gem = GID == gid_gem
        rgb[is_gem] = c_gem
        mer[is_gem, 0] = 35
        mer[is_gem, 1] = 100
        mer[is_gem, 2] = 32

        # Whiskers
        is_wh = GID == gid_whisk
        rgb[is_wh] = (c_whisk * ao)[is_wh]

        if is_alola:
            # Alolan Persian V004: Angry-smug V-slanted heavy half-lidded eyes + feline 'w' smirk (no sad droop!)
            az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.31, 0.70))
            face = is_body & (dy > 0.01) & (Z > 0.56) & (Z < 0.85) & (NY < -0.10)
            c_lid_v4 = (92, 54, 148) if shiny else (138, 142, 174)
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(24.5), dz_center=0.004, az_rx=np.radians(14.5), dz_ry=0.028,
                iris_color=(250, 250, 252), sclera_color=(250, 250, 252),
                outline_color=(20, 20, 28), tilt_rad=np.radians(22.0), style="cat_slit",
                eyelid_cut=-0.04, eyelid_color=c_lid_v4, brow_slope=0.32,
            )
            # Crisp inverted-triangle dark slate nose
            nu = az / np.radians(6.2)
            nv = (dz - (-0.029)) / 0.010
            nos_d = np.maximum(np.maximum(nv - 0.85, -nv - 0.95), np.abs(nu) - (0.55 + 0.48 * (nv + 0.95) / 1.80))
            _blend_rgb(rgb, (44, 50, 68), _sdf_alpha(nos_d, 0.18), face)
            # Short philtrum + smug feline 'w' smirk curving UP at outer corners
            phil_d = np.maximum(az / np.radians(1.6) - 1.0, np.maximum(dz - (-0.036), (-0.049) - dz) / 0.004)
            _blend_rgb(rgb, (28, 28, 38), _sdf_alpha(phil_d, 0.25), face)
            mx = az / np.radians(19.0)
            sm_z = -0.052 - 0.006 * np.sin(np.clip(mx, 0.0, 1.0) * np.pi) + 0.011 * (np.clip(mx, 0.0, 1.0) ** 2)
            sm_d = np.maximum(np.abs(dz - sm_z) - 0.0034, (mx - 1.0) * 0.020)
            _blend_rgb(rgb, (28, 28, 38), _sdf_alpha(sm_d, 0.0022), face)
            fu = (az - np.radians(14.0)) / np.radians(3.0)
            fv = (-0.049 - dz) / 0.014
            fang_a = _sdf_alpha(np.maximum(np.abs(fu) - (1.0 - fv), np.maximum(-fv, fv - 1.0)), 0.14)
            _blend_rgb(rgb, (252, 252, 255), fang_a, face)
        else:
            # Kanto Persian V004: Steep angry V-slanted predatory cougar eyes + crimson vertical slit pupils!
            az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.31, 0.71))
            face = is_body & (dy > 0.01) & (Z > 0.58) & (Z < 0.83) & (NY < -0.10)
            paint_anime_eye_sdf(
                rgb, mer, az, dz, face,
                az_center=np.radians(27.0), dz_center=0.006, az_rx=np.radians(15.5), dz_ry=0.022,
                iris_color=(208, 34, 42), sclera_color=(252, 252, 250),
                outline_color=(22, 18, 20), tilt_rad=np.radians(25.0), style="cat_slit",
                eyelid_cut=0.16, eyelid_color=None, brow_slope=0.40,
            )
            # Crisp inverted-triangle black feline nose + short philtrum
            nu = az / np.radians(5.8)
            nv = (dz - (-0.030)) / 0.009
            nos_d = np.maximum(np.maximum(nv - 0.85, -nv - 0.95), np.abs(nu) - (0.50 + 0.50 * (nv + 0.95) / 1.80))
            _blend_rgb(rgb, (24, 20, 24), _sdf_alpha(nos_d, 0.18), face)
            phil_d = np.maximum(az / np.radians(1.5) - 1.0, np.maximum(dz - (-0.037), (-0.049) - dz) / 0.004)
            _blend_rgb(rgb, (30, 24, 24), _sdf_alpha(phil_d, 0.25), face)
            # Poised, stern feline mouth curving subtly upward at outer corners + sharp white fangs
            mx = az / np.radians(18.0)
            sm_z = -0.052 - 0.004 * np.sin(np.clip(mx, 0.0, 1.0) * np.pi) + 0.010 * (np.clip(mx, 0.0, 1.0) ** 2)
            sm_d = np.maximum(np.abs(dz - sm_z) - 0.0034, (mx - 1.0) * 0.018)
            _blend_rgb(rgb, (30, 24, 24), _sdf_alpha(sm_d, 0.0022), face)
            fu = (az - np.radians(13.5)) / np.radians(2.8)
            fv = (-0.048 - dz) / 0.013
            fang_a = _sdf_alpha(np.maximum(np.abs(fu) - (1.0 - fv), np.maximum(-fv, fv - 1.0)), 0.14)
            _blend_rgb(rgb, (252, 252, 252), fang_a, face)

        return rgb, mer

    return paint


def make_perrserker_painter(group_names: list[str]):
    gid_body = group_names.index("body")
    gid_plate = group_names.index("plate")
    gid_claws = group_names.index("claws_idle")
    gid_blade = group_names.index("blade_attack")

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 232

        c_body = np.array((236, 214, 146) if shiny else (154, 138, 122), dtype=np.float32)
        c_beard = np.array((238, 198, 148) if shiny else (206, 208, 212), dtype=np.float32)
        c_helm = np.array((56, 62, 66), dtype=np.float32)
        c_horn_tip = np.array((238, 198, 148) if shiny else (216, 218, 220), dtype=np.float32)
        c_plate = np.array((238, 204, 152) if shiny else (204, 208, 214), dtype=np.float32)
        c_blade = np.array((64, 72, 74), dtype=np.float32)
        c_eye = np.array((248, 248, 250) if shiny else (238, 138, 42), dtype=np.float32)

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]
        is_body = GID == gid_body
        rgb[is_body] = (c_body * ao)[is_body]
        abs_x = np.abs(X)

        # 1. Smooth anti-aliased dark charcoal Viking fur-helm + pale curved horn tips
        helm_a = np.minimum(_sdf_alpha(0.72 - Z, 0.016), _sdf_alpha(Y - 0.18, 0.024))
        _blend_rgb(rgb, c_helm * ao, helm_a, is_body)
        mer[helm_a > 0.45, 0] = 65  # slight metallic iron sheen on hardened fur-helm
        mer[helm_a > 0.45, 2] = 160
        horn_a = np.minimum(_sdf_alpha(0.90 - Z, 0.014), _sdf_alpha(0.17 - abs_x, 0.014))
        _blend_rgb(rgb, c_horn_tip * ao, horn_a, is_body)

        # 2. Smooth anti-aliased shaggy Viking beard covering front chest & lower face (no harsh vertical seam!)
        beard_a = np.minimum.reduce([
            _sdf_alpha(Y - 0.06, 0.032),
            _sdf_alpha(0.34 - Z, 0.018),
            _sdf_alpha(Z - 0.725, 0.016),
            _sdf_alpha(abs_x - 0.29, 0.024),
        ])
        _blend_rgb(rgb, c_beard * ao, beard_a, is_body)

        # 3. Smooth anti-aliased dark fur cuffs on ankles and wrists
        ankle_a = np.minimum.reduce([
            _sdf_alpha(0.085 - Z, 0.012),
            _sdf_alpha(Z - 0.21, 0.012),
            _sdf_alpha(Y - 0.12, 0.018),
        ])
        wrist_a = np.minimum.reduce([
            _sdf_alpha(0.21 - abs_x, 0.014),
            _sdf_alpha(abs_x - 0.35, 0.014),
            _sdf_alpha(0.44 - Z, 0.014),
            _sdf_alpha(Z - 0.64, 0.014),
            _sdf_alpha(Y - 0.10, 0.018),
        ])
        _blend_rgb(rgb, c_helm * ao, np.maximum(ankle_a, wrist_a), is_body)

        # 4. Fierce half-lidded orange (or white shiny) eyes under Viking helm brow (Anti-aliased SDF!)
        az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.02, 0.72))
        face = is_body & (dy > 0.02) & (NY < -0.15) & (Z > 0.50) & (Z < 0.84)
        eye_col = (248, 248, 250) if shiny else (244, 146, 42)
        paint_anime_eye_sdf(
            rgb, mer, az, dz, face,
            az_center=np.radians(24.0), dz_center=0.032, az_rx=np.radians(13.5), dz_ry=0.028,
            iris_color=eye_col, sclera_color=eye_col, outline_color=(18, 18, 22),
            style="cat_slit", eyelid_cut=0.30,
        )

        # 5. Huge fierce open jagged-tooth Viking roar mouth in the beard (Anti-aliased SDF!)
        mx = az / np.radians(36.0)
        m_top = -0.012 - 0.012 * (mx ** 2)
        m_bot = -0.168 + 0.052 * (mx ** 2)
        m_sdf = np.maximum(np.maximum(dz - m_top, m_bot - dz), (mx - 1.0) * 0.030)
        _blend_rgb(rgb, (24, 20, 22), _sdf_alpha(m_sdf - 0.006, 0.003), face)
        in_m = _sdf_alpha(m_sdf, 0.003)
        _blend_rgb(rgb, (128, 62, 68), in_m, face)
        _blend_rgb(rgb, (196, 102, 112), np.minimum(in_m, _sdf_alpha(dz - (m_bot + 0.052), 0.004)), face)
        tooth_wave = np.abs(((mx * 2.5 + 2.5) % 1.0) * 2.0 - 1.0)
        up_t = np.minimum(in_m, _sdf_alpha((m_top - 0.036 * tooth_wave - 0.007) - dz, 0.003))
        lo_t = np.minimum(in_m, _sdf_alpha(dz - (m_bot + 0.034 * (1.0 - tooth_wave) + 0.005), 0.003))
        _blend_rgb(rgb, (250, 250, 252), np.maximum(up_t, lo_t), face)

        # 6. Metallic forehead ribbed plate (MER metallic!)
        is_pl = GID == gid_plate
        rgb[is_pl] = (c_plate * ao)[is_pl]
        # Horizontal embossed iron grooves across forehead plate
        groove = is_pl & (np.abs(((Z - 0.79) / 0.025) % 1.0 - 0.5) < 0.12)
        rgb[groove] = (54, 58, 64)
        mer[is_pl, 0] = 225
        mer[is_pl, 2] = 72

        # 7. Metallic dark-steel 3-claw idle state & 1-blade attack state (MER metallic!)
        is_bl = (GID == gid_claws) | (GID == gid_blade)
        rgb[is_bl] = (c_blade * ao)[is_bl]
        mer[is_bl, 0] = 235
        mer[is_bl, 2] = 68

        return rgb, mer

    return paint


def build_persian(is_alola: bool, version: str = "V003") -> dict[str, Any]:
    clear_scene()
    variant = "persian-alola" if is_alola else "persian"
    sc = SculptBlockout(variant)

    # 1. Sleek athletic quadruped cougar body + long curved neck
    sc.add_loft(
        "body", "torso",
        [
            ((0.0, 0.32, 0.43), 0.125, 0.118, 0.0),
            ((0.0, 0.12, 0.44), 0.138, 0.132, 0.0),
            ((0.0, -0.10, 0.45), 0.128, 0.124, 0.0),
            ((0.0, -0.24, 0.49), 0.112, 0.114, 0.0),
            ((0.0, -0.29, 0.64), 0.080, 0.082, 0.0),
        ],
        segments=16,
    )

    # 2. Head: Alolan Persian has the signature broad round puffy face; Kanto Persian has a sleek feline head!
    if is_alola:
        sc.add_blob("body", "head", (0.0, -0.31, 0.70), (0.215, 0.160, 0.145), flatten_front=0.22)
        sc.add_blob("body", "cheeks", (0.0, -0.38, 0.655), (0.145, 0.085, 0.066))
        # Rounded ears on top of wide puffy head (shorter, broader cup silhouette)
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.12, -0.29, 0.78), 0.058, 0.028, -14.0),
                ((0.165, -0.28, 0.855), 0.066, 0.026, -14.0),
                ((0.195, -0.27, 0.905), 0.032, 0.016, -14.0),
            ],
            segments=12, mirror_x=True,
        )
        # Embedded blue forehead gem (flush cabochon) + 3 curved whiskers deeply anchored inside cheeks
        sc.add_blob("gem", "forehead_gem", (0.0, -0.442, 0.752), (0.024, 0.015, 0.028))
        for wi, (dz, tz, tip_y) in enumerate(((0.024, 0.08, -0.35), (0.0, 0.02, -0.36), (-0.024, -0.02, -0.35))):
            sc.add_spike("whiskers", f"whisk_{wi}_l", (0.115, -0.34, 0.67 + dz), (0.32, tip_y, 0.67 + tz), 0.010, 0.008, bend=(0.02, -0.01, 0.015), mirror_x=True)
    else:
        sc.add_blob("body", "head", (0.0, -0.31, 0.71), (0.132, 0.136, 0.118), taper_z=-0.08, flatten_front=0.18)
        sc.add_blob("body", "muzzle", (0.0, -0.415, 0.675), (0.064, 0.056, 0.044))
        sc.add_loft(
            "body", "ear_l",
            [
                ((0.085, -0.29, 0.775), 0.052, 0.024, -14.0),
                ((0.140, -0.28, 0.855), 0.058, 0.022, -14.0),
                ((0.172, -0.27, 0.905), 0.028, 0.014, -14.0),
            ],
            segments=12, mirror_x=True,
        )
        # Embedded glossy red forehead gem (flush cabochon) + 3 straight sleek whiskers deeply anchored!
        sc.add_blob("gem", "forehead_gem", (0.0, -0.416, 0.754), (0.022, 0.015, 0.026))
        for wi, (dz, tz) in enumerate(((0.016, 0.018), (0.0, -0.012), (-0.016, -0.044))):
            sc.add_spike("whiskers", f"whisk_{wi}_l", (0.042, -0.31, 0.678 + dz), (0.26, -0.38, 0.672 + tz), 0.009, 0.008, mirror_x=True)

    # 3. Four long athletic cougar legs + sculpted feline paws
    sc.add_loft(
        "body", "front_leg_l",
        [
            ((0.098, -0.20, 0.43), 0.056, 0.062, 0.0),
            ((0.100, -0.21, 0.21), 0.042, 0.046, 0.0),
            ((0.100, -0.22, 0.045), 0.038, 0.042, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    sc.add_blob("body", "front_paw_l", (0.100, -0.255, 0.038), (0.048, 0.064, 0.036), mirror_x=True)

    sc.add_loft(
        "body", "back_leg_l",
        [
            ((0.112, 0.22, 0.43), 0.076, 0.090, 0.0),
            ((0.114, 0.28, 0.22), 0.048, 0.054, 0.0),
            ((0.114, 0.22, 0.045), 0.038, 0.042, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    sc.add_blob("body", "back_paw_l", (0.114, 0.185, 0.038), (0.048, 0.064, 0.036), mirror_x=True)

    # 4. Continuous single-loft curved feline tail with iconic tight spiral curl at tip!
    sc.add_loft(
        "body", "tail_spiral",
        [
            ((0.0, 0.30, 0.44), 0.044, 0.044, 0.0),
            ((0.0, 0.46, 0.40), 0.034, 0.034, 0.0),
            ((0.0, 0.62, 0.44), 0.032, 0.032, 0.0),
            ((0.0, 0.72, 0.56), 0.032, 0.032, 0.0),
            ((0.0, 0.68, 0.68), 0.034, 0.034, 0.0),
            ((0.0, 0.58, 0.67), 0.038, 0.038, 0.0),
            ((0.0, 0.58, 0.59), 0.032, 0.032, 0.0),
        ],
        segments=14,
    )

    bones_spec = make_persian_bones()
    is_v5 = version >= "V005"
    if is_v5:
        from pokemon_v2_engine import reparent_for_articulated_rig, sanitize_rigid_animations
        bones_spec = reparent_for_articulated_rig(bones_spec)
        group_objs = []
        group_objs.extend(sc.finalize_group_articulated("body", bones_spec, assign_persian_bone, voxel_size=0.013, smooth_iters=3, target_tris=3200, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("gem", bones_spec, assign_persian_bone, voxel_size=None, smooth_iters=0, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("whiskers", bones_spec, assign_persian_bone, voxel_size=None, smooth_iters=0, smooth_shade=True))
    else:
        body_obj = sc.finalize_group("body", voxel_size=0.013, smooth_iters=3, target_tris=3000, smooth_shade=True)
        gem_obj = sc.finalize_group("gem", voxel_size=None, smooth_iters=0, smooth_shade=True)
        wh_obj = sc.finalize_group("whiskers", voxel_size=None, smooth_iters=0, smooth_shade=True)
        group_objs = [("body", body_obj), ("gem", gem_obj), ("whiskers", wh_obj)]
    group_names = list(dict.fromkeys(g for g, _ in group_objs))

    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"

    face_box = (
        {"center": (0.0, -0.31, 0.70), "radius": (0.21, 0.22, 0.16)}
        if is_alola
        else {"center": (0.0, -0.31, 0.71), "radius": (0.15, 0.20, 0.14)}
    )

    tex_res = 512 if is_v5 else (1024 if version >= "V004" else 512)
    arm_obj, mesh_obj, mesh_stats, tex_stats = assemble_v2_creature(
        variant, group_objs, bones_spec, assign_persian_bone,
        make_persian_painter(is_alola, group_names), tex_res, tex_base, tex_shiny, tex_mer,
        face_box=face_box,
        articulated_rigid=is_v5,
    )

    # Reuse standardized quadruped animation set (minus evolution)
    anims = json.loads(json.dumps(make_eevee_animations()))
    anims.pop("evolution", None)
    if is_v5:
        anims = sanitize_rigid_animations(anims)
    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, anims, anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, tex_res, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out,
    )

    proto_dir = PROTOTYPES_DIR / "POKEMON_03" / "B2_EVOLUTIONS" / version
    preview_dir = proto_dir / "PREVIEWS"
    pose_act = "attack"
    raw_views = render_v2_daylight_previews(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_{version}.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out,
        GAMEREADY_DIR / "TEXTURES" / f"{variant}.texture_set.json" if tex_stats["mer_saved"] else None,
        GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.texture_set.json" if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_03",
        "milestone": "B2_EVOLUTIONS",
        "version": version,
        "creature_id": variant,
        "display_title": "Alolan Persian (#0053)" if is_alola else "Persian (#0053)",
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


def build_perrserker(version: str = "V003") -> dict[str, Any]:
    clear_scene()
    variant = "perrserker"
    sc = SculptBlockout(variant)

    # 1. Stocky armored Viking biped body + broad beard/chest + horned helmet head (all voxel-welded!)
    sc.add_loft(
        "body", "torso",
        [
            ((0.0, 0.0, 0.24), 0.175, 0.155, 0.0),
            ((0.0, -0.01, 0.42), 0.205, 0.180, 0.0),
            ((0.0, -0.02, 0.60), 0.220, 0.195, 0.0),
            ((0.0, -0.02, 0.74), 0.195, 0.175, 0.0),
            ((0.0, -0.01, 0.86), 0.125, 0.118, 0.0),
        ],
        segments=18,
    )
    # Viking helmet dome & two small inner spikes + two big curved outer Viking horns!
    sc.add_blob("body", "helm_peak", (0.0, -0.02, 0.87), (0.120, 0.125, 0.095), taper_z=-0.35)
    sc.add_spike("body", "helm_ear_l", (0.10, -0.02, 0.83), (0.135, -0.02, 0.95), 0.040, 0.036, mirror_x=True)
    sc.add_loft(
        "body", "viking_horn_l",
        [
            ((0.16, -0.01, 0.77), 0.068, 0.062, 0.0),
            ((0.26, -0.01, 0.82), 0.060, 0.056, 0.0),
            ((0.28, -0.01, 0.93), 0.048, 0.046, 0.0),
            ((0.33, -0.01, 1.02), 0.018, 0.018, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    # Huge jagged shaggy Viking beard encircling front face & chest!
    sc.add_blob("body", "beard_mass", (0.0, -0.10, 0.58), (0.255, 0.165, 0.200), flatten_front=0.25)
    for bi, (bx, bz, tx, tz) in enumerate((
        (0.0, 0.46, 0.0, 0.31),
        (0.08, 0.47, 0.11, 0.34),
        (0.16, 0.52, 0.24, 0.41),
        (0.21, 0.61, 0.33, 0.56),
        (0.22, 0.69, 0.34, 0.71),
    )):
        sc.add_spike("body", f"beard_sp_{bi}_l", (bx, -0.11, bz), (tx, -0.10, tz), 0.065, 0.048, mirror_x=(bx > 0))

    # 2. Muscular arms + shaggy dark wrist cuffs + clenched fists!
    sc.add_loft(
        "body", "arm_l",
        [
            ((0.18, -0.02, 0.56), 0.068, 0.064, 0.0),
            ((0.31, -0.06, 0.52), 0.072, 0.068, 0.0),
            ((0.40, -0.09, 0.49), 0.066, 0.062, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    # Shaggy wrist cuff spikes
    for ci, dz in enumerate((0.05, -0.05)):
        sc.add_spike("body", f"wcuff_{ci}_l", (0.28, -0.05, 0.53), (0.27, -0.05, 0.53 + dz * 1.8), 0.040, 0.036, mirror_x=True)

    # 3. Stocky Viking legs + shaggy ankle cuffs + broad clawed paws
    sc.add_loft(
        "body", "leg_l",
        [
            ((0.135, 0.0, 0.28), 0.078, 0.076, 0.0),
            ((0.155, 0.0, 0.16), 0.082, 0.080, 0.0),
            ((0.160, -0.02, 0.06), 0.064, 0.064, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    sc.add_blob("body", "foot_l", (0.168, -0.075, 0.050), (0.088, 0.110, 0.050), mirror_x=True)

    # 4. Big bushy jagged tail behind body
    sc.add_loft(
        "body", "tail",
        [
            ((0.0, 0.14, 0.28), 0.082, 0.078, 0.0),
            ((0.0, 0.30, 0.34), 0.125, 0.120, 0.0),
            ((0.0, 0.40, 0.48), 0.115, 0.110, 0.0),
            ((0.0, 0.44, 0.62), 0.038, 0.038, 0.0),
        ],
        segments=14,
    )

    # --- METALLIC EMBEDDED IRON FOREHEAD PLATE (plate group) ---
    sc.add_blob("plate", "iron_plate", (0.0, -0.105, 0.855), (0.058, 0.065, 0.088), rot_deg=(-14, 0, 0))

    # --- STATE 1 (IDLE): 3 DISTINCT CURVED DARK-STEEL CLAWS PER HAND (claws_idle group) ---
    for ci, (dz_root, dz_mid, dz_tip, dy_off, len_mul) in enumerate((
        (0.032, 0.056, 0.072, -0.014, 0.94),   # top claw
        (0.000, 0.012, 0.018, -0.022, 1.06),   # center claw (longest)
        (-0.032, -0.034, -0.042, -0.014, 0.94), # bottom claw
    )):
        sc.add_loft(
            "claws_idle", f"idle_claw_{ci}_l",
            [
                ((0.34, -0.07 + dy_off * 0.4, 0.49 + dz_root * 0.7), 0.014, 0.015, 0.0),
                ((0.40, -0.09 + dy_off * 0.7, 0.495 + dz_root * 0.85), 0.014, 0.015, 0.0),
                ((0.46, -0.11 + dy_off, 0.50 + dz_mid * 0.7), 0.013, 0.014, 0.0),
                ((0.36 + 0.18 * len_mul, -0.14 + dy_off * 1.4, 0.50 + dz_tip), 0.009, 0.010, 0.0),
                ((0.36 + 0.25 * len_mul, -0.17 + dy_off * 1.6, 0.49 + dz_tip * 1.15), 0.003, 0.003, 0.0),
            ],
            segments=8, mirror_x=True,
        )

    # --- STATE 2 (ATTACKING): 1 UNIFIED EXTENDED VIKING STEEL DAGGER-BLADE PER HAND (blade_attack group) ---
    sc.add_loft(
        "blade_attack", "attack_blade_l",
        [
            ((0.36, -0.08, 0.49), 0.024, 0.046, 0.0),
            ((0.49, -0.13, 0.54), 0.024, 0.068, 0.0),
            ((0.63, -0.18, 0.61), 0.016, 0.052, 0.0),
            ((0.75, -0.23, 0.68), 0.004, 0.009, 0.0),
        ],
        segments=10, mirror_x=True,
    )

    bones_spec = make_perrserker_bones()
    is_v5 = version >= "V005"
    if is_v5:
        from pokemon_v2_engine import reparent_for_articulated_rig, sanitize_rigid_animations
        bones_spec = reparent_for_articulated_rig(bones_spec)
        group_objs = []
        group_objs.extend(sc.finalize_group_articulated("body", bones_spec, assign_perrserker_bone, voxel_size=0.015, smooth_iters=3, target_tris=3400, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("plate", bones_spec, assign_perrserker_bone, voxel_size=None, smooth_iters=0, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("claws_idle", bones_spec, assign_perrserker_bone, voxel_size=None, smooth_iters=0, smooth_shade=True))
        group_objs.extend(sc.finalize_group_articulated("blade_attack", bones_spec, assign_perrserker_bone, voxel_size=None, smooth_iters=0, smooth_shade=True))
    else:
        body_obj = sc.finalize_group("body", voxel_size=0.015, smooth_iters=3, target_tris=3200, smooth_shade=True)
        plate_obj = sc.finalize_group("plate", voxel_size=None, smooth_iters=0, smooth_shade=True)
        claws_obj = sc.finalize_group("claws_idle", voxel_size=None, smooth_iters=0, smooth_shade=True)
        blade_obj = sc.finalize_group("blade_attack", voxel_size=None, smooth_iters=0, smooth_shade=True)
        group_objs = [("body", body_obj), ("plate", plate_obj), ("claws_idle", claws_obj), ("blade_attack", blade_obj)]
    group_names = list(dict.fromkeys(g for g, _ in group_objs))

    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"

    face_box = {"center": (0.0, -0.02, 0.68), "radius": (0.28, 0.26, 0.19)}

    tex_res = 512 if is_v5 else (1024 if version >= "V004" else 512)
    arm_obj, mesh_obj, mesh_stats, tex_stats = assemble_v2_creature(
        variant, group_objs, bones_spec, assign_perrserker_bone,
        make_perrserker_painter(group_names), tex_res, tex_base, tex_shiny, tex_mer,
        face_box=face_box,
        articulated_rigid=is_v5,
        relax_tpose_deg=34.0 if is_v5 else 0.0,
    )

    anims = json.loads(json.dumps(make_meowth_animations()))
    anims.pop("evolution", None)
    if is_v5:
        anims = sanitize_rigid_animations(anims)
    # 2-State Claw Toggle: IDLE/non-attack = 3 separate claws; ATTACK/SPECIAL_ATTACK = 1 unified dagger blade!
    for cname, cdata in anims.items():
        dur = float(cdata.get("duration", 1.0))
        is_atk = cname in ("attack", "special_attack")
        sc_idle = (0.0, 0.0, 0.0) if is_atk else (1.0, 1.0, 1.0)
        sc_blade = (1.0, 1.0, 1.0) if is_atk else (0.0, 0.0, 0.0)
        bones_map = cdata.setdefault("bones", {})
        for bname, sc_val in (
            ("claws_idle_l", sc_idle), ("claws_idle_r", sc_idle),
            ("blade_attack_l", sc_blade), ("blade_attack_r", sc_blade),
        ):
            bones_map.setdefault(bname, {})["scale"] = {0.0: sc_val, dur: sc_val}

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, anims, anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, tex_res, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out,
    )

    proto_dir = PROTOTYPES_DIR / "POKEMON_03" / "B2_EVOLUTIONS" / version
    preview_dir = proto_dir / "PREVIEWS"
    pose_act = "attack"
    raw_views = render_v2_daylight_previews(
        variant, arm_obj, mesh_obj, tex_shiny, preview_dir,
        pose_action_name=pose_act, idle_action_name="idle",
    )

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_{version}.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out,
        GAMEREADY_DIR / "TEXTURES" / f"{variant}.texture_set.json" if tex_stats["mer_saved"] else None,
        GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.texture_set.json" if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_03",
        "milestone": "B2_EVOLUTIONS",
        "version": version,
        "creature_id": variant,
        "display_title": "Perrserker (#0863)",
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
        build_persian(False, version="V005")
        build_persian(True, version="V005")
        build_perrserker(version="V005")
    elif "--v004" in sys.argv:
        build_persian(False, version="V004")
        build_persian(True, version="V004")
        build_perrserker(version="V004")
    elif "--persian-v004" in sys.argv:
        build_persian(False, version="V004")
        build_persian(True, version="V004")
    elif "--perrserker-v004" in sys.argv:
        build_perrserker(version="V004")
    else:
        build_persian(False, version="V003")
        build_persian(True, version="V003")
        build_perrserker(version="V003")
    sys.exit(0)

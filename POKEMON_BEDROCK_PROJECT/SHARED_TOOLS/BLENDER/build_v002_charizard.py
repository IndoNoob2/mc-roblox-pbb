#!/usr/bin/env python3
"""
Stage B — POKEMON 01 V002 Builder: Charizard, Mega Charizard X, Mega Charizard Y (+ Shinies).
Official 3DS/Switch/Game-Authentic Style:
  - Continuous OpenVDB voxel-welded smooth dragon body (ZERO balloon seams!)
  - Flush hand-painted anime eyes with crisp black outlines, nostrils, mouth line,
    and seamless cream/sky-blue belly + under-tail border painted directly onto the 512x512 UV map!
  - Vibrant matte anime-game shading + glowing gradient flames.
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

from build_prototype_01_charizard import make_charizard_animations, make_charizard_bones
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
    render_v2_daylight_previews,
)


def make_charizard_bone_assign(is_mx: bool, is_my: bool):
    neck_top = 1.48 if is_my else 1.44

    def assign(co: Vector, group: str) -> str:
        x, y, z = co.x, co.y, co.z
        if group == "flame":
            return "head" if z > 1.20 else "tail_flame"
        if group in ("wing_frame", "wing_mem"):
            side = "l" if x >= 0 else "r"
            return f"wing_outer_{side}" if abs(x) > 0.62 else f"wing_{side}"
        if group == "claws":
            if z > 1.25:
                return "head"
            if z > 0.50:
                return "forearm_l" if x >= 0 else "forearm_r"
            return "foot_l" if x >= 0 else "foot_r"
        if group == "shoulder_spikes":
            return "chest"
        # Welded body anatomical bone mapping
        if z > neck_top - 0.04 and y < 0.25:
            if z < neck_top + 0.015 and y < -0.18:
                return "jaw"
            return "head"
        if z > 1.07 and abs(x) < 0.20 and y < 0.16:
            return "neck"
        if z > 0.78 and abs(x) > 0.23 and y < 0.08:
            side = "l" if x >= 0 else "r"
            return f"forearm_{side}" if abs(x) > 0.40 else f"arm_{side}"
        if y > 0.24 and z < 0.76:
            if y > 1.02:
                return "tail_3"
            if y > 0.62:
                return "tail_2"
            return "tail_1"
        if z < 0.56 and abs(x) > 0.14 and y < 0.24:
            side = "l" if x >= 0 else "r"
            return f"foot_{side}" if z < 0.26 else f"leg_{side}"
        if z > 0.78:
            return "chest"
        return "pelvis"

    return assign


def make_charizard_painter(variant: str, group_names: list[str]):
    is_mx = variant == "charizard-mega-x"
    is_my = variant == "charizard-mega-y"
    hz = 1.54 if is_my else 1.50

    gid_body = group_names.index("body")
    gid_wframe = group_names.index("wing_frame")
    gid_wmem = group_names.index("wing_mem")
    gid_claws = group_names.index("claws")
    gid_flame = group_names.index("flame")
    gid_spikes = group_names.index("shoulder_spikes") if "shoulder_spikes" in group_names else -99

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 235  # Crisp matte anime finish (~0.92 roughness)

        # Vibrant 3DS/Switch Pokémon palettes
        if is_mx:
            c_body = np.array((24, 154, 118) if shiny else (52, 54, 62), dtype=np.float32)
            c_belly = np.array((198, 236, 230) if shiny else (126, 206, 245), dtype=np.float32)
            c_wmem = np.array((156, 42, 56) if shiny else (34, 96, 174), dtype=np.float32)
            c_accent = np.array((245, 86, 68) if shiny else (42, 204, 255), dtype=np.float32)
            c_iris = np.array((206, 54, 64) if shiny else (225, 38, 44), dtype=np.float32)
            c_fl_out = np.array((32, 172, 255), dtype=np.float32)
            c_fl_in = np.array((215, 250, 255), dtype=np.float32)
        elif is_my:
            c_body = np.array((92, 82, 108) if shiny else (244, 126, 52), dtype=np.float32)
            c_belly = np.array((224, 218, 190) if shiny else (250, 236, 174), dtype=np.float32)
            c_wmem = np.array((186, 42, 58) if shiny else (22, 118, 134), dtype=np.float32)
            c_accent = c_body
            c_iris = np.array((218, 42, 48) if shiny else (32, 148, 174), dtype=np.float32)
            c_fl_out = np.array((248, 76, 22), dtype=np.float32)
            c_fl_in = np.array((255, 246, 148), dtype=np.float32)
        else:
            c_body = np.array((48, 48, 54) if shiny else (244, 122, 48), dtype=np.float32)
            c_belly = np.array((244, 230, 176) if shiny else (250, 234, 168), dtype=np.float32)
            c_wmem = np.array((178, 38, 50) if shiny else (24, 126, 140), dtype=np.float32)
            c_accent = c_body
            c_iris = np.array((52, 168, 196) if shiny else (34, 138, 158), dtype=np.float32)
            c_fl_out = np.array((248, 76, 22), dtype=np.float32)
            c_fl_in = np.array((255, 246, 148), dtype=np.float32)

        # Subtle baked anime shading (top light lift + gentle bottom shadow, like 3DS textures!)
        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NY), 0.80, 1.08)[..., None]

        # 1. Base Body Coat
        is_body = GID == gid_body
        rgb[is_body] = (c_body * ao)[is_body]

        # 2. Smooth Anti-Aliased Cream / Sky-Blue Belly + Under-Tail + Neck Stripe (ZERO jagged seam!)
        abs_x = np.abs(X)
        belly_w = np.where(
            Z < 0.72,
            0.22 * np.clip(1.0 - ((Z - 0.56) / 0.28) ** 2, 0.0, 1.0) ** 0.5,
            0.16 * np.clip((1.12 - Z) / 0.42, 0.0, 1.0) ** 0.6,
        )
        belly_a = np.minimum.reduce([
            _sdf_alpha(Y + 0.04, 0.020),
            _sdf_alpha(NY + 0.18, 0.14),
            _sdf_alpha(0.34 - Z, 0.018),
            _sdf_alpha(Z - 1.08, 0.018),
            _sdf_alpha(abs_x - belly_w, 0.016),
        ])
        tail_a = np.minimum.reduce([
            _sdf_alpha(0.14 - Y, 0.020),
            _sdf_alpha(Z - 0.62, 0.020),
            _sdf_alpha(NZ + 0.22, 0.14),
            _sdf_alpha(abs_x - 0.14, 0.016),
        ])
        if is_mx or is_my:
            neck_a = np.minimum.reduce([
                _sdf_alpha(1.04 - Z, 0.018),
                _sdf_alpha(Z - (hz - 0.02), 0.018),
                _sdf_alpha(Y + 0.05, 0.018),
                _sdf_alpha(NY + 0.30, 0.14),
                _sdf_alpha(abs_x - 0.088, 0.014),
            ])
            jaw_a = np.minimum.reduce([
                _sdf_alpha((hz - 0.08) - Z, 0.016),
                _sdf_alpha(Z - (hz - 0.015), 0.016),
                _sdf_alpha(Y + 0.14, 0.018),
                _sdf_alpha(NZ - 0.15, 0.14),
                _sdf_alpha(abs_x - 0.11, 0.014),
            ])
            _blend_rgb(rgb, c_belly * ao, np.maximum.reduce([belly_a, tail_a, neck_a, jaw_a]), is_body)
        else:
            _blend_rgb(rgb, c_belly * ao, np.maximum(belly_a, tail_a), is_body)

        # Mega X horn tips painted bright glowing cyan / coral-red!
        if is_mx:
            horn_tip_mask = is_body & (Z > hz + 0.22) & (Y > 0.03)
            rgb[horn_tip_mask] = c_accent
            mer[horn_tip_mask, 1] = 85

        # 3. CRISP FLUSH-PAINTED ANIME DRAGON EYES (Exact Lapras/Switch style — ZERO bulging balls!)
        # Project onto angled cheek/brow planes on left & right of head (|X| > 0.05, Y in [-0.30, -0.13], Z around hz+0.045)
        eye_zone = is_body & (abs_x > 0.048) & (Y > -0.31) & (Y < -0.13) & (Z > hz - 0.01) & (Z < hz + 0.11) & (np.abs(NX) > 0.35)
        # Local 2D eye coords: u along snout (0=front, 1=back), v vertical (0=bottom, 1=top)
        eu = (Y - (-0.275)) / 0.095  # ~0..1
        ev = (Z - (hz + 0.012)) / 0.072  # ~0..1
        # Fierce angled dragon almond eye polygon (flat fierce top brow line sloping down toward snout!)
        brow_line = 0.25 + 0.68 * eu
        lower_arc = 0.08 + 0.22 * ((eu - 0.45) / 0.55) ** 2
        in_eye = eye_zone & (eu > 0.0) & (eu < 1.0) & (ev > lower_arc) & (ev < brow_line)
        # Crisp black anime eye outline!
        eye_border = eye_zone & (eu > -0.07) & (eu < 1.07) & (ev > lower_arc - 0.10) & (ev < brow_line + 0.12) & (~in_eye)
        rgb[eye_border] = (24, 24, 30)
        rgb[in_eye] = (250, 250, 248)
        # Colored iris + dark slit pupil + crisp white highlight inside sclera
        iris_d = ((eu - 0.56) / 0.26) ** 2 + ((ev - 0.44) / 0.34) ** 2
        in_iris = in_eye & (iris_d < 1.0)
        pupil_d = ((eu - 0.54) / 0.11) ** 2 + ((ev - 0.44) / 0.24) ** 2
        in_pupil = in_eye & (pupil_d < 1.0)
        glint_d = ((eu - 0.46) / 0.08) ** 2 + ((ev - 0.56) / 0.10) ** 2
        in_glint = in_eye & (glint_d < 1.0)
        rgb[in_iris] = c_iris
        rgb[in_pupil] = (18, 20, 26)
        rgb[in_glint] = (255, 255, 255)
        mer[in_eye, 2] = 60  # subtle eye gloss

        # 4. Crisp Flush-Painted Nostrils & Fierce Mouth Line!
        nostril_d = ((abs_x - 0.036) / 0.013) ** 2 + ((Y - (-0.375)) / 0.016) ** 2 + ((Z - (hz + 0.018)) / 0.016) ** 2
        rgb[is_body & (nostril_d < 1.0)] = (32, 24, 22)

        mouth_line = is_body & (Y < -0.17) & (Y > -0.42) & (np.abs(Z - (hz - 0.025 + 0.04 * (Y + 0.36))) < 0.0085) & (abs_x < 0.12)
        rgb[mouth_line] = (34, 24, 24)

        # 5. Wing Frame & Inner Wing Membrane (smooth slight wing-vein shading like official Charizard!)
        is_wf = GID == gid_wframe
        rgb[is_wf] = (c_body * ao)[is_wf]

        is_wm = GID == gid_wmem
        wing_grad = np.clip(0.84 + 0.24 * (Z - 0.65), 0.78, 1.10)[..., None]
        rgb[is_wm] = (c_wmem * wing_grad)[is_wm]

        # 6. Claws & Fangs
        is_cl = GID == gid_claws
        rgb[is_cl] = (np.array((246, 246, 248), dtype=np.float32) * ao)[is_cl]
        mer[is_cl, 2] = 110

        # 7. Mega X Shoulder Spikes
        if gid_spikes >= 0:
            is_sp = GID == gid_spikes
            tip_t = np.clip((Z - 1.04) / 0.14, 0.0, 1.0)[..., None]
            rgb[is_sp] = (c_body * (1.0 - tip_t) + c_accent * tip_t)[is_sp]
            mer[is_sp, 1] = (tip_t[:, :, 0] * 90).astype(np.uint8)[is_sp]

        # 8. Emissive Gradient Flames (Ceruledge-style vibrant smooth gradient!)
        is_fl = GID == gid_flame
        if np.any(is_fl):
            # Tail flame around z=0.62..1.00; mouth flame around z=hz..hz+0.25
            fl_t = np.where(Z > 1.15, np.clip((Z - (hz - 0.04)) / 0.28, 0.0, 1.0), np.clip((Z - 0.60) / 0.36, 0.0, 1.0))[..., None]
            rgb[is_fl] = (c_fl_in * (1.0 - fl_t) + c_fl_out * fl_t)[is_fl]
            mer[is_fl, 1] = 240
            mer[is_fl, 2] = 80

        return rgb, mer

    return paint


def build_charizard_v002(variant: str, version: str = "V003") -> dict[str, Any]:
    clear_scene()
    is_mx = variant == "charizard-mega-x"
    is_my = variant == "charizard-mega-y"
    display_map = {
        "charizard": "Charizard (#0006)",
        "charizard-mega-x": "Mega Charizard X (#0006)",
        "charizard-mega-y": "Mega Charizard Y (#0006)",
    }

    sc = SculptBlockout(variant)
    torso_w = 0.92 if is_my else 1.0
    neck_h = 1.48 if is_my else 1.44
    hz = neck_h + 0.06

    # --- GROUP "body" (VOXEL-WELDED CONTINUOUS ORGANIC DRAGON MESH!) ---
    # 1. Pear-shaped torso + chest + neck smoothly connected
    sc.add_loft(
        "body", "torso_neck",
        [
            ((0.0, 0.05, 0.36), 0.22 * torso_w, 0.22, 0.0),
            ((0.0, 0.02, 0.54), 0.33 * torso_w, 0.30, 0.0),
            ((0.0, 0.00, 0.74), 0.29 * torso_w, 0.26, 0.0),
            ((0.0, -0.02, 0.94), 0.22 * torso_w, 0.19, 0.0),
            ((0.0, -0.03, 1.08), 0.145 * torso_w, 0.145, 0.0),
            ((0.0, -0.06, 1.26), 0.112 * torso_w, 0.116, 0.0),
            ((0.0, -0.10, neck_h + (0.06 if version >= "V005" else 0.0)), 0.104 * torso_w, 0.108, 0.0),
        ],
        segments=18,
    )
    # 2. Sculpted Dragon Head, Taut Brow, Tapered Snout & Jaw (all welded seamlessly!)
    sc.add_blob("body", "cranium", (0.0, -0.13, hz + 0.03), (0.138, 0.150, 0.118))
    sc.add_loft(
        "body", "snout",
        [
            ((0.0, -0.17, hz + 0.015), 0.122, 0.088, 0.0),
            ((0.0, -0.29, hz - 0.002), 0.095, 0.066, 0.0),
            ((0.0, -0.40, hz - 0.012), 0.068, 0.048, 0.0),
        ],
        segments=14,
    )
    # Crisp angular brow ridges (gives Lapras/Charizard fierce eye plane!)
    sc.add_loft(
        "body", "brow_l",
        [((0.055, -0.26, hz + 0.082), 0.028, 0.022, 0.0), ((0.118, -0.19, hz + 0.098), 0.032, 0.024, 0.0), ((0.118, -0.10, hz + 0.095), 0.028, 0.022, 0.0)],
        segments=8, mirror_x=True,
    )
    # Horns welded right out of skull!
    if is_mx:
        sc.add_spike("body", "horn_l", (0.085, -0.07, hz + 0.09), (0.19, 0.17, hz + 0.36), 0.044, 0.034, mirror_x=True)
        sc.add_spike("body", "cheek_sp_l", (0.105, -0.06, hz + 0.01), (0.18, 0.08, hz + 0.07), 0.024, 0.020, mirror_x=True)
        for idx, (ny, nz, sl) in enumerate(((0.06, 1.15, 0.12), (0.04, 1.27, 0.11), (0.02, 1.38, 0.09))):
            sc.add_spike("body", f"neck_sp_{idx}", (0.0, ny, nz), (0.0, ny + sl, nz + 0.05), 0.034, 0.024)
    elif is_my:
        sc.add_spike("body", "horn_center", (0.0, -0.07, hz + 0.09), (0.0, 0.27, hz + 0.35), 0.048, 0.036)
        sc.add_spike("body", "horn_side_l", (0.085, -0.06, hz + 0.07), (0.18, 0.15, hz + 0.22), 0.034, 0.026, mirror_x=True)
    else:
        sc.add_spike("body", "horn_l", (0.080, -0.07, hz + 0.085), (0.145, 0.18, hz + 0.21), 0.038, 0.030, mirror_x=True)

    # 3. Muscular Legs & Feet welded smoothly to hips!
    sc.add_loft(
        "body", "leg_l",
        [
            ((0.18, 0.03, 0.58), 0.150, 0.148, 0.0),
            ((0.26, 0.00, 0.42), 0.128, 0.124, 0.0),
            ((0.28, -0.02, 0.26), 0.086, 0.084, 0.0),
            ((0.29, -0.04, 0.10), 0.074, 0.076, 0.0),
        ],
        segments=14, mirror_x=True,
    )
    sc.add_blob("body", "foot_l", (0.29, -0.10, 0.062), (0.096, 0.142, 0.062), mirror_x=True)

    # 4. Agile Arms welded smoothly to shoulders!
    sc.add_loft(
        "body", "arm_l",
        [
            ((0.16, -0.03, 1.00), 0.068, 0.062, 0.0),
            ((0.30, -0.11, 0.95), 0.052, 0.048, 0.0),
            ((0.41, -0.20, 0.90), 0.046, 0.044, 0.0),
            ((0.49, -0.29, 0.84), 0.054, 0.048, 0.0),
        ],
        segments=12, mirror_x=True,
    )
    if is_my:
        sc.add_spike("body", "forearm_fin_l", (0.42, -0.19, 0.90), (0.48, -0.01, 1.20), 0.052, 0.022, bend=(0.04, -0.04, 0.0), mirror_x=True)

    # 5. Thick Sweeping S-Curved Dragon Tail welded seamlessly to hips!
    sc.add_loft(
        "body", "tail",
        [
            ((0.0, 0.04 if version >= "V005" else 0.15, 0.48 if version >= "V005" else 0.46), 0.175, 0.165, 0.0),
            ((0.02, 0.38, 0.36), 0.142, 0.132, 0.0),
            ((0.06, 0.64, 0.33), 0.108, 0.102, 0.0),
            ((0.14, 0.92, 0.35), 0.076, 0.072, 0.0),
            ((0.24, 1.14, 0.46), 0.048, 0.046, 0.0),
            ((0.34, 1.32, 0.62), 0.026, 0.026, 0.0),
        ],
        segments=14,
    )
    if is_my:
        for k, (tx, ty, tz) in enumerate(((0.03, 0.46, 0.46), (0.09, 0.74, 0.41), (0.16, 0.96, 0.43))):
            sc.add_spike("body", f"tail_sp_{k}", (tx, ty, tz), (tx + 0.02, ty + 0.08, tz + 0.11), 0.030, 0.020)

    # --- GROUP "shoulder_spikes" (Mega X curved spikes deeply anchored inside chest/shoulders!) ---
    if is_mx:
        sc.add_spike("shoulder_spikes", "sh_sp_f_l", (0.14, -0.06, 0.96), (0.31, -0.19, 1.15), 0.048, 0.040, mirror_x=True)
        sc.add_spike("shoulder_spikes", "sh_sp_b_l", (0.13, 0.02, 1.00), (0.28, 0.13, 1.24), 0.046, 0.038, mirror_x=True)

    # --- GROUPS "wing_frame" & "wing_mem" (Continuous single-piece wing arms + membranes anchored deep into back!) ---
    if is_mx:
        sc.add_loft("wing_frame", "wf_full_l", [((0.08, 0.06, 0.98), 0.056, 0.050, 0.0), ((0.44, 0.20, 1.26), 0.046, 0.042, 0.0), ((0.64, 0.25, 1.50), 0.050, 0.044, 0.0), ((1.02, 0.30, 1.52), 0.034, 0.030, 0.0), ((1.32, 0.34, 1.42), 0.016, 0.015, 0.0)], segments=8, mirror_x=True)
        sc.add_spike("wing_frame", "whook_l", (0.62, 0.24, 1.47), (0.52, 0.14, 1.62), 0.038, 0.030, bend=(0.08, 0, 0.06), mirror_x=True)
        sc.add_wing_sheet("wing_mem", "wm_full_l", [(0.10, 0.08, 0.98), (0.40, 0.20, 1.24), (0.64, 0.25, 1.48), (0.98, 0.30, 1.50), (1.30, 0.34, 1.42)], [(0.10, 0.08, 0.72), (0.48, 0.22, 0.56), (0.68, 0.26, 0.80), (1.16, 0.32, 0.84), (1.38, 0.36, 1.18)], thickness=0.018, mirror_x=True)
        for k, (bx, by, bz, tx, tz) in enumerate(((0.56, 0.24, 0.92, 0.94, 0.54), (0.78, 0.28, 1.06, 1.26, 0.78), (0.98, 0.31, 1.22, 1.42, 1.08))):
            sc.add_spike("wing_mem", f"wblade_{k}_l", (bx, by, bz), (tx, 0.34, tz), 0.078, 0.026, segments=6, mirror_x=True)
    elif is_my:
        sc.add_loft("wing_frame", "wf_full_l", [((0.08, 0.06, 1.00), 0.056, 0.050, 0.0), ((0.46, 0.20, 1.32), 0.046, 0.042, 0.0), ((0.68, 0.24, 1.54), 0.052, 0.046, 0.0), ((1.06, 0.26, 1.38), 0.036, 0.032, 0.0), ((1.34, 0.28, 0.82), 0.016, 0.015, 0.0)], segments=8, mirror_x=True)
        sc.add_spike("wing_frame", "wspur_l", (0.66, 0.23, 1.50), (0.62, 0.22, 1.98), 0.048, 0.034, bend=(0.08, 0, 0.04), mirror_x=True)
        sc.add_wing_sheet("wing_mem", "wm_full_l", [(0.10, 0.08, 1.00), (0.44, 0.20, 1.30), (0.68, 0.24, 1.52), (1.04, 0.26, 1.36), (1.32, 0.28, 0.84)], [(0.10, 0.08, 0.76), (0.46, 0.22, 0.84), (0.70, 0.26, 0.68), (1.04, 0.28, 0.88), (1.32, 0.28, 0.74)], thickness=0.016, mirror_x=True)
    else:
        sc.add_loft("wing_frame", "wf_full_l", [((0.08, 0.06, 0.98), 0.054, 0.048, 0.0), ((0.40, 0.18, 1.24), 0.044, 0.040, 0.0), ((0.60, 0.23, 1.48), 0.046, 0.042, 0.0), ((0.96, 0.26, 1.32), 0.034, 0.030, 0.0), ((1.20, 0.28, 0.82), 0.015, 0.015, 0.0)], segments=8, mirror_x=True)
        sc.add_spike("wing_frame", "wspur_l", (0.58, 0.22, 1.44), (0.56, 0.22, 1.66), 0.034, 0.028, mirror_x=True)
        sc.add_wing_sheet("wing_mem", "wm_full_l", [(0.10, 0.08, 0.98), (0.40, 0.18, 1.24), (0.60, 0.23, 1.46), (0.96, 0.26, 1.30), (1.18, 0.28, 0.84)], [(0.10, 0.08, 0.74), (0.42, 0.20, 0.88), (0.64, 0.26, 0.68), (0.94, 0.28, 0.96), (1.18, 0.28, 0.76)], thickness=0.016, mirror_x=True)

    # --- GROUP "claws" (Deeply anchored inside snout, hands, and feet — ZERO floating gaps!) ---
    sc.add_spike("claws", "fang_l", (0.048, -0.32, hz - 0.008), (0.056, -0.33, hz - 0.062), 0.014, 0.012, segments=8, mirror_x=True)
    for k, (dx, dy, dz) in enumerate(((0.030, -0.04, -0.01), (0.0, -0.05, -0.015), (-0.028, -0.04, -0.01))):
        sc.add_spike("claws", f"hclaw_{k}_l", (0.47 + dx * 0.4, -0.28 + dy * 0.3, 0.845), (0.51 + dx * 1.4, -0.35 + dy * 1.2, 0.805 + dz), 0.015, 0.013, segments=10, mirror_x=True)
    for k, ox in enumerate((-0.050, 0.0, 0.050)):
        sc.add_spike("claws", f"tclaw_{k}_l", (0.29 + ox * 0.8, -0.17, 0.06), (0.29 + ox * 1.15, -0.30, 0.02), 0.025, 0.020, segments=10, mirror_x=True)

    # --- GROUP "flame" (Deeply anchored inside tail tip & mouth corners!) ---
    fl_h = 0.38 if (is_mx or is_my) else 0.32
    sc.add_loft("flame", "tail_fl_main", [((0.31, 1.28, 0.58), 0.040, 0.040, 0.0), ((0.35, 1.34, 0.61 + fl_h * 0.28), 0.088, 0.082, 0.0), ((0.38, 1.37, 0.61 + fl_h * 0.62), 0.056, 0.052, 0.0), ((0.36, 1.39, 0.61 + fl_h), 0.008, 0.008, 0.0)], segments=10)
    sc.add_spike("flame", "tail_fl_lick", (0.33, 1.30, 0.61), (0.44, 1.38, 0.61 + fl_h * 0.78), 0.038, 0.032, segments=8)
    if is_mx:
        sc.add_spike("flame", "mouth_fl_l", (0.045, -0.29, hz - 0.015), (0.28, -0.05, hz + 0.14), 0.050, 0.038, bend=(0.06, -0.04, -0.02), segments=8, mirror_x=True)

    bones_spec = make_charizard_bones()
    bone_assign = make_charizard_bone_assign(is_mx, is_my)
    is_v5 = version >= "V005"
    if is_v5:
        from pokemon_v2_engine import reparent_for_articulated_rig
        bones_spec = reparent_for_articulated_rig(bones_spec)

    # Finalize groups
    group_objs = []
    if is_v5:
        group_objs.extend(sc.finalize_group_articulated("body", bones_spec, bone_assign, voxel_size=0.020, smooth_iters=3, target_tris=3200, smooth_shade=True))
        for gname in ("shoulder_spikes", "wing_frame", "wing_mem", "claws", "flame"):
            if gname in sc.groups:
                group_objs.extend(sc.finalize_group_articulated(gname, bones_spec, bone_assign, voxel_size=None, smooth_shade=True))
    else:
        body_obj = sc.finalize_group("body", voxel_size=0.022, smooth_iters=8, target_tris=2800, smooth_shade=True)
        group_objs.append(("body", body_obj))
        for gname in ("shoulder_spikes", "wing_frame", "wing_mem", "claws", "flame"):
            if gname in sc.groups:
                obj = sc.finalize_group(gname, voxel_size=None, smooth_shade=True)
                if obj:
                    group_objs.append((gname, obj))

    group_names = list(dict.fromkeys(g for g, _ in group_objs))
    tex_base = GAMEREADY_DIR / "TEXTURES" / f"{variant}.png"
    tex_shiny = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.png"
    tex_mer = GAMEREADY_DIR / "TEXTURES" / f"{variant}_mer.png"

    tex_res = 512 if is_v5 else (1024 if version >= "V004" else 512)
    arm_obj, mesh_obj, mesh_stats, tex_stats = assemble_v2_creature(
        variant, group_objs, bones_spec,
        bone_assign,
        make_charizard_painter(variant, group_names),
        tex_res, tex_base, tex_shiny, tex_mer,
        face_box={"center": (0.0, -0.10, hz), "radius": (0.18, 0.30, 0.16)},
        articulated_rigid=is_v5,
    )

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anims_def = make_charizard_animations()
    if is_v5:
        from pokemon_v2_engine import sanitize_rigid_animations
        anims_def = sanitize_rigid_animations(anims_def)
    anim_stats = apply_animations_and_export_bedrock(variant, arm_obj, anims_def, anim_out, fps=24)

    geo_out = GAMEREADY_DIR / "MODELS" / f"{variant}.geo.json"
    ent_out = GAMEREADY_DIR / "ENTITIES" / f"{variant}.entity.json"
    rc_out = GAMEREADY_DIR / "RENDER_CONTROLLERS" / f"{variant}.render_controllers.json"
    ts_std = GAMEREADY_DIR / "TEXTURES" / f"{variant}.texture_set.json"
    ts_shy = GAMEREADY_DIR / "TEXTURES" / f"{variant}_shiny.texture_set.json"
    br_stats = export_bedrock_package(
        variant, arm_obj, mesh_obj, bones_spec, tex_res, tex_stats["mer_saved"],
        geo_out, ent_out, rc_out, ts_std, ts_shy,
    )

    proto_v2 = PROTOTYPES_DIR / "POKEMON_01" / version
    preview_dir = proto_v2 / "PREVIEWS"
    pose_act = "fly" if variant == "charizard" else ("special_attack" if is_mx else "mega_evolution")
    raw_views = render_v2_daylight_previews(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_{version}.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out, ts_std if tex_stats["mer_saved"] else None, ts_shy if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_01",
        "version": version,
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
    manifest_path = proto_v2 / f"{variant}_{version}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"[BUILT {version}] {variant}: tris={mesh_stats['triangles']}, bones={mesh_stats['bones']}, blend={save_stats['blend_bytes']/1024:.1f}KB, geo={br_stats['geo_bytes']/1024:.1f}KB")
    return manifest


def main() -> int:
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ver = "V005" if "--v005" in argv else ("V004" if "--v004" in argv else "V003")
    targets = ("charizard", "charizard-mega-x", "charizard-mega-y")
    if "--only" in argv:
        idx = argv.index("--only")
        if idx + 1 < len(argv):
            targets = tuple(argv[idx + 1].split(","))
    for v in targets:
        build_charizard_v002(v, version=ver)
    return 0


if __name__ == "__main__":
    sys.exit(main())

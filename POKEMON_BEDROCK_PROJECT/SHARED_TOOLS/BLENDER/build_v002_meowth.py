#!/usr/bin/env python3
"""
Stage B — POKEMON 03 V002 Builder: Meowth (Kanto), Alolan Meowth, Galarian Meowth (+ Shinies).
Official 3DS/Switch/Game-Authentic Style:
  - Continuous OpenVDB voxel-welded organic feline mesh (head + ears + body + limbs + curled tail!)
  - Crisp metallic koban coin, thin whiskers, and steel claws kept crisp
  - Flush hand-painted anime eyes (Kanto wide cat eyes, Alolan smug half-lidded eyes, Galarian fierce yellow/white eyes),
    flush painted open smile / smirk / jagged fanged grin (ZERO bulging bubblegum mouth!),
    and crisp leg-sock & curled-tail-tip paint borders on 512x512 UV map!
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

from build_prototype_03_meowth import make_meowth_animations, make_meowth_bones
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


def assign_meowth_bone(co: Vector, group: str) -> str:
    x, y, z = co.x, co.y, co.z
    if group in ("coin", "whiskers"):
        return "head"
    if group == "ears_in":
        return "ear_l" if x >= 0 else "ear_r"
    if group == "claws":
        return "hand_l" if x >= 0 else "hand_r"
    if z > 0.69 and abs(x) > 0.115 and y > -0.06:
        return "ear_l" if x >= 0 else "ear_r"
    if z > 0.45 and abs(x) < 0.24 and y < 0.20:
        return "head"
    if z > 0.34 and abs(x) >= 0.14 and y < 0.14:
        side = "l" if x >= 0 else "r"
        return f"hand_{side}" if abs(x) > 0.24 else f"arm_{side}"
    if y > 0.12 and z < 0.46:
        return "tail_2" if (y > 0.24 or x > 0.10) else "tail_1"
    if z < 0.24:
        side = "l" if x >= 0 else "r"
        return f"foot_{side}" if z < 0.11 else f"leg_{side}"
    return "chest" if z > 0.34 else "pelvis"


def make_meowth_painter(variant: str, group_names: list[str]):
    is_alola = variant == "meowth-alola"
    is_galar = variant == "meowth-galar"

    gid_body = group_names.index("body")
    gid_coin = group_names.index("coin")
    gid_whisk = group_names.index("whiskers") if "whiskers" in group_names else -99
    gid_claws = group_names.index("claws") if "claws" in group_names else -99
    gid_ears_in = group_names.index("ears_in") if "ears_in" in group_names else -99

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 236  # Clean matte anime finish

        if is_alola:
            c_body = np.array((98, 120, 198) if shiny else (178, 184, 206), dtype=np.float32)
            c_paw = np.array((112, 72, 174) if shiny else (238, 240, 248), dtype=np.float32)
            c_ear_out = np.array((52, 58, 72), dtype=np.float32)
            c_ear_in = np.array((112, 72, 174) if shiny else (218, 222, 232), dtype=np.float32)
            c_coin = np.array((250, 214, 62), dtype=np.float32)
        elif is_galar:
            c_body = np.array((238, 226, 150) if shiny else (156, 142, 128), dtype=np.float32)
            c_paw = np.array((50, 54, 58), dtype=np.float32)
            c_ear_out = np.array((54, 58, 62), dtype=np.float32)
            c_ear_in = np.array((234, 226, 218) if shiny else (216, 210, 204), dtype=np.float32)
            c_coin = np.array((68, 72, 78), dtype=np.float32)
        else:
            c_body = np.array((246, 232, 174) if shiny else (244, 236, 202), dtype=np.float32)
            c_paw = np.array((214, 102, 116) if shiny else (174, 126, 76), dtype=np.float32)
            c_ear_out = np.array((38, 34, 36), dtype=np.float32)
            c_ear_in = np.array((214, 118, 138) if shiny else (232, 148, 168), dtype=np.float32)
            c_coin = np.array((252, 218, 66) if shiny else (246, 206, 72), dtype=np.float32)

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]
        is_body = GID == gid_body
        rgb[is_body] = (c_body * ao)[is_body]
        abs_x = np.abs(X)

        # 1. Smooth anti-aliased Feet / Socks & Curled Tail Tip Color Borders!
        foot_a = np.minimum(_sdf_alpha(Z - (0.115 if is_galar else 0.135), 0.010), _sdf_alpha(Y - 0.12, 0.014))
        tail_a = np.minimum(_sdf_alpha(0.24 - Y, 0.012), _sdf_alpha(Z - 0.48, 0.014))
        _blend_rgb(rgb, c_paw * ao, np.maximum(foot_a, tail_a), is_body)

        # 2. Crisp anti-aliased Ears (black/slate outer ear + sculpted inner ear leaf!)
        ear_a = np.minimum.reduce([
            _sdf_alpha(0.655 - Z, 0.006),
            _sdf_alpha(0.118 - abs_x, 0.006),
            _sdf_alpha(-0.085 - Y, 0.010),
        ])
        _blend_rgb(rgb, c_ear_out * ao, ear_a, is_body)
        is_ein = GID == gid_ears_in
        rgb[is_ein] = (c_ear_in * ao)[is_ein]

        # 3. Smooth anti-aliased Galarian Viking Horn Tips!
        if is_galar:
            horn_a = np.minimum.reduce([
                _sdf_alpha(0.72 - Z, 0.012),
                _sdf_alpha(0.055 - abs_x, 0.010),
                _sdf_alpha(abs_x - 0.135, 0.010),
                _sdf_alpha(Y + 0.03, 0.012),
            ])
            _blend_rgb(rgb, c_ear_out * ao, horn_a, is_body)

        # 4. CRISP FLUSH-PAINTED ANIME FACIAL FEATURES (Eyes + Mouth + Fangs — ZERO bulging blobs!)
        if is_galar:
            face = is_body & (Y < -0.10) & (NY < -0.35) & (Z > 0.41) & (Z < 0.71)
            # Big yellow (or white on shiny) vertical oval eyes with crisp dark outline + slit pupil
            ex = (abs_x - 0.072) / 0.040
            ez = (Z - 0.595) / 0.052
            er2 = ex * ex + ez * ez
            in_eye = face & (er2 < 1.0)
            in_out = face & (er2 >= 1.0) & (er2 < 1.24)
            sclera = (250, 250, 248) if shiny else (244, 206, 56)
            rgb[in_out] = (24, 22, 24)
            rgb[in_eye] = sclera
            # Crisp vertical slit pupil + tiny catchlight
            slit = in_eye & (((ex / 0.18) ** 2 + (ez / 0.65) ** 2) < 1.0)
            glint = in_eye & ((((ex + 0.18) / 0.16) ** 2 + ((ez - 0.30) / 0.16) ** 2) < 1.0)
            rgb[slit] = (18, 18, 22)
            rgb[glint] = (255, 255, 255)
            mer[in_eye, 2] = 65

            # Wide arched jagged fanged grin painted crisp & flush on beard!
            mx = X / 0.115
            m_top = 0.520 - 0.030 * (mx ** 2)
            m_bot = 0.468 + 0.014 * (mx ** 2)
            in_mouth = face & (np.abs(mx) < 1.0) & (Z > m_bot) & (Z < m_top)
            m_border = face & (np.abs(mx) < 1.06) & (Z > m_bot - 0.008) & (Z < m_top + 0.008) & (~in_mouth)
            rgb[m_border] = (28, 26, 28)
            rgb[in_mouth] = (250, 250, 252)
            # Crisp zigzag tooth line across grin
            zig_t = 0.5 * (1.0 + np.abs(((mx * 2.5 + 2.5) % 1.0) * 2.0 - 1.0))
            zig_z = m_bot + (m_top - m_bot) * (0.15 + 0.72 * zig_t)
            rgb[in_mouth & (np.abs(Z - zig_z) < 0.005)] = (28, 26, 28)

        elif is_alola:
            face = is_body & (Y < -0.10) & (NY < -0.35) & (Z > 0.45) & (Z < 0.72)
            # Smug half-lidded horizontal-cut almond cat eyes!
            ex = (abs_x - 0.080) / 0.048
            ez = (Z - 0.592) / 0.044
            er2 = ex * ex + ez * ez
            lid_z = 0.606 - 0.006 * ex  # slight arrogant slant
            in_eye = face & (er2 < 1.0) & (Z < lid_z)
            in_out = face & (((er2 < 1.22) & (Z < lid_z + 0.007) & (~in_eye)) | ((er2 < 1.05) & (np.abs(Z - lid_z) < 0.006)))
            rgb[in_out] = (26, 26, 34)
            rgb[in_eye] = (250, 250, 252)
            slit = in_eye & (((ex / 0.13) ** 2 + ((ez + 0.12) / 0.68) ** 2) < 1.0)
            rgb[slit] = (20, 20, 26)
            # Subtle upper eyelid crease arc
            crease = face & (abs_x > 0.04) & (abs_x < 0.12) & (np.abs(Z - (0.632 - 0.015 * ((abs_x - 0.08) / 0.04) ** 2)) < 0.004)
            rgb[crease] = (54, 56, 74)
            mer[in_eye, 2] = 65

            # Crisp smug curved closed smirk + two little crisp white fangs!
            smirk_z = 0.514 + 0.018 * ((X / 0.062) ** 2)
            rgb[face & (abs_x < 0.062) & (np.abs(Z - smirk_z) < 0.0045)] = (30, 28, 38)
            # Two crisp white triangular fangs poking below smirk corners
            fang_u = (abs_x - 0.044) / 0.010
            fang_v = (0.520 - Z) / 0.018
            in_fang = face & (fang_v > 0.0) & (fang_v < 1.0) & (np.abs(fang_u) < (1.0 - fang_v))
            rgb[in_fang] = (252, 252, 255)

        else:
            # KANTO MEOWTH: Big cheerful oval cat eyes + crisp flush open D-mouth with pink tongue & fangs!
            face = is_body & (Y < -0.10) & (NY < -0.35) & (Z > 0.45) & (Z < 0.72)
            ex = (abs_x - 0.082) / 0.044
            ez = (Z - 0.598) / 0.056
            er2 = ex * ex + ez * ez
            in_eye = face & (er2 < 1.0)
            in_out = face & (er2 >= 1.0) & (er2 < 1.22)
            rgb[in_out] = (26, 24, 26)
            rgb[in_eye] = (250, 250, 248)
            slit = in_eye & (((ex / 0.14) ** 2 + (ez / 0.72) ** 2) < 1.0)
            glint = in_eye & ((((ex + 0.22) / 0.16) ** 2 + ((ez - 0.28) / 0.14) ** 2) < 1.0)
            rgb[slit] = (18, 18, 22)
            rgb[glint] = (255, 255, 255)
            mer[in_eye, 2] = 65

            # Flush cheerful open cat grin (D-shaped mouth with dark maroon interior, pink tongue & twin fangs!)
            mx = X / 0.068
            m_top = 0.530 - 0.008 * (mx ** 2)
            m_bot = 0.486 + 0.040 * (mx ** 2)
            in_m = face & (np.abs(mx) < 1.0) & (Z > m_bot) & (Z < m_top)
            m_out = face & (np.abs(mx) < 1.08) & (Z > m_bot - 0.006) & (Z < m_top + 0.006) & (~in_m)
            rgb[m_out] = (34, 24, 28)
            rgb[in_m] = (150, 74, 96)  # dark mouth interior
            tongue = in_m & (((mx / 0.72) ** 2 + ((Z - 0.494) / 0.024) ** 2) < 1.0)
            rgb[tongue] = (232, 138, 162)
            # Crisp white corner fangs inside top edge of grin
            fang_u = (abs_x - 0.050) / 0.010
            fang_v = (m_top - Z) / 0.016
            in_fang = in_m & (fang_v > 0.0) & (fang_v < 1.0) & (np.abs(fang_u) < (1.0 - fang_v))
            rgb[in_fang] = (254, 254, 255)

        # 5. Metallic Ribbed Koban Coin (Crisp horizontal grooves + true metallic MER!)
        is_coin = GID == gid_coin
        if np.any(is_coin):
            coin_shade = np.clip(0.86 + 0.22 * NZ + 0.12 * (-NY), 0.75, 1.15)[..., None]
            rgb[is_coin] = (c_coin * coin_shade)[is_coin]
            # 4 embossed horizontal coin lines
            cz_base = 0.72 if is_galar else 0.695
            rib = np.zeros_like(is_coin)
            for dz in (-0.036, -0.012, 0.012, 0.036):
                rib |= is_coin & (np.abs(Z - (cz_base + dz)) < 0.0042) & (abs_x < 0.042)
            rgb[rib] = (c_coin * 0.36)
            mer[is_coin, 0] = 220  # Metallic
            mer[is_coin, 2] = 62   # Satin metallic polish

        # 6. Thin Crisp Whiskers
        if gid_whisk >= 0:
            is_wh = GID == gid_whisk
            rgb[is_wh] = (c_body * ao)[is_wh]

        # 7. Galarian Sharp Metallic Steel Claws
        if gid_claws >= 0:
            is_cl = GID == gid_claws
            rgb[is_cl] = (np.array((46, 50, 56), dtype=np.float32) * ao)[is_cl]
            mer[is_cl, 0] = 195
            mer[is_cl, 2] = 72

        return rgb, mer

    return paint


def add_meowth_tail_to_body(sc: SculptBlockout, base_y: float = 0.05, base_z: float = 0.23) -> None:
    """Single continuous spline loft from inside pelvis all the way through the tight curled spiral (ZERO gap!)."""
    rings = [
        ((0.0, base_y, base_z), 0.032, 0.032, 0.0),
        ((0.04, base_y + 0.09, base_z - 0.01), 0.028, 0.028, 0.0),
        ((0.10, base_y + 0.17, base_z + 0.01), 0.028, 0.028, 0.0),
    ]
    cx, cy, cz = 0.16, base_y + 0.22, base_z + 0.10
    for i in range(11):
        t = i / 10.0
        ang = -math.pi * 0.68 + t * (math.pi * 2.10)
        rad = 0.092 * (1.0 - 0.50 * t)
        px = cx + math.cos(ang) * rad * 0.88
        py = cy + 0.016 * math.sin(t * math.pi)
        pz = cz + math.sin(ang) * rad
        rt = 0.028 + 0.014 * math.sin(t * math.pi * 0.75)
        rings.append(((px, py, pz), rt, rt, 0.0))
    sc.add_loft("body", "tail_full", rings, segments=10)


def build_meowth_v002(variant: str, version: str = "V003") -> dict[str, Any]:
    clear_scene()
    is_alola = variant == "meowth-alola"
    is_galar = variant == "meowth-galar"
    display_map = {
        "meowth": "Meowth - Kanto (#0052)",
        "meowth-alola": "Alolan Meowth (#0052)",
        "meowth-galar": "Galarian Meowth (#0052)",
    }

    sc = SculptBlockout(variant)

    if is_galar:
        # GALARIAN MEOWTH: Continuous voxel-welded stocky Viking body + shaggy sculpted beard + Viking horns!
        sc.add_loft("body", "torso", [((0.0, 0.0, 0.20), 0.108, 0.098, 0.0), ((0.0, 0.0, 0.34), 0.135, 0.125, 0.0), ((0.0, 0.0, 0.48), 0.125, 0.115, 0.0)], segments=14)
        sc.add_blob("body", "head_beard", (0.0, 0.0, 0.56), (0.205, 0.170, 0.180), flatten_front=0.22)
        for idx, (ang_deg, z_off, tip_len) in enumerate((
            (0, -0.14, 0.13), (32, -0.12, 0.14), (-32, -0.12, 0.14),
            (62, -0.06, 0.15), (-62, -0.06, 0.15),
            (84, 0.02, 0.15), (-84, 0.02, 0.15),
            (108, 0.09, 0.12), (-108, 0.09, 0.12),
        )):
            rad = math.radians(ang_deg)
            bx, by, bz = math.sin(rad) * 0.17, -0.05 - math.cos(rad) * 0.07, 0.54 + z_off
            sc.add_spike("body", f"beard_{idx}", (bx, by, bz), (bx + math.sin(rad) * tip_len, by - 0.02, bz - 0.07 + (0.05 if abs(ang_deg) > 80 else 0.0)), 0.058, 0.044)
        sc.add_spike("body", "vhorn_l", (0.075, -0.08, 0.69), (0.122, -0.09, 0.85), 0.044, 0.034, bend=(-0.03, 0, 0.02), mirror_x=True)
        sc.add_loft("body", "ear_l", [((0.12, 0.02, 0.65), 0.048, 0.028, -8), ((0.19, 0.03, 0.77), 0.064, 0.028, -8), ((0.24, 0.04, 0.87), 0.014, 0.012, -8)], segments=10, mirror_x=True)
        sc.add_loft("body", "arm_l", [((0.10, 0.0, 0.46), 0.048, 0.048, 0.0), ((0.28, -0.04, 0.44), 0.050, 0.046, 0.0)], segments=10, mirror_x=True)
        sc.add_loft("body", "leg_l", [((0.080, 0.0, 0.26), 0.050, 0.050, 0.0), ((0.095, 0.0, 0.10), 0.044, 0.044, 0.0)], segments=10, mirror_x=True)
        sc.add_blob("body", "foot_l", (0.095, -0.045, 0.052), (0.052, 0.076, 0.048), mirror_x=True)
        add_meowth_tail_to_body(sc, base_y=0.06, base_z=0.23)

        # Crisp metallic iron coin (firmly embedded in forehead!) + 3 sharp black steel claws deeply anchored INSIDE paws!
        sc.add_blob("coin", "koban_coin", (0.0, -0.118, 0.715), (0.050, 0.036, 0.076))
        for k, (dy, dz) in enumerate(((-0.015, 0.025), (-0.022, 0.0), (-0.015, -0.025))):
            sc.add_spike("claws", f"claw_{k}_l", (0.26, -0.038 + dy * 0.5, 0.44 + dz * 0.5), (0.41, -0.085 + dy, 0.45 + dz * 1.3), 0.016, 0.013, segments=10, mirror_x=True)
    else:
        # KANTO & ALOLAN MEOWTH: Continuous voxel-welded sleek feline!
        slim = 0.90 if is_alola else 1.0
        sc.add_loft(
            "body", "torso",
            [((0.0, 0.0, 0.21), 0.086 * slim, 0.080 * slim, 0.0), ((0.0, 0.0, 0.33), 0.104 * slim, 0.094 * slim, 0.0), ((0.0, 0.0, 0.47), 0.078 * slim, 0.074 * slim, 0.0)],
            segments=16,
        )
        # Smooth oval cat head with slightly flatter anime face plane (just like Pikachu/Corsola!)
        sc.add_blob("body", "head", (0.0, 0.0, 0.60), (0.195, 0.158, 0.154), flatten_front=0.22)
        sc.add_loft("body", "ear_l", [((0.125, 0.01, 0.68), 0.048, 0.028, -10), ((0.185, 0.02, 0.78), 0.068, 0.030, -10), ((0.240, 0.02, 0.89), 0.014, 0.012, -10)], segments=12, mirror_x=True)
        sc.add_loft(
            "ears_in", "inner_ear_l",
            [
                ((0.148, -0.012, 0.715), 0.026, 0.011, -10),
                ((0.185, -0.008, 0.780), 0.038, 0.012, -10),
                ((0.222, -0.006, 0.848), 0.008, 0.006, -10),
            ],
            segments=10, mirror_x=True,
        )
        sc.add_loft("body", "arm_l", [((0.082, 0.0, 0.44), 0.034, 0.034, 0.0), ((0.18, -0.02, 0.41), 0.029, 0.029, 0.0), ((0.27, -0.05, 0.385), 0.042, 0.038, 0.0)], segments=10, mirror_x=True)
        sc.add_loft("body", "leg_l", [((0.068, 0.0, 0.24), 0.038, 0.038, 0.0), ((0.078, 0.0, 0.13), 0.032, 0.032, 0.0), ((0.084, -0.02, 0.055), 0.036, 0.036, 0.0)], segments=10, mirror_x=True)
        sc.add_blob("body", "foot_l", (0.085, -0.065, 0.036), (0.044, 0.070, 0.034), mirror_x=True)
        add_meowth_tail_to_body(sc, base_y=0.07, base_z=0.23)

        # Crisp metallic gold koban coin + 6 crisp thin whiskers DEEPLY anchored inside forehead/cheeks!
        sc.add_blob("coin", "koban_coin", (0.0, -0.132, 0.695), (0.046, 0.030, 0.072))
        bend_w = (0.0, 0.0, 0.035) if is_alola else (0.0, 0.0, 0.0)
        sc.add_spike("whiskers", "w_top_l", (0.052, -0.09, 0.69), (0.102, -0.13, 0.90), 0.011, 0.009, bend=(-0.014, 0, 0) if is_alola else (0, 0, 0), segments=10, mirror_x=True)
        sc.add_spike("whiskers", "w_c1_l", (0.145, -0.05, 0.60), (0.31, -0.08, 0.66 if is_alola else 0.65), 0.011, 0.009, bend=bend_w, segments=10, mirror_x=True)
        sc.add_spike("whiskers", "w_c2_l", (0.145, -0.05, 0.56), (0.31, -0.08, 0.60 if is_alola else 0.54), 0.011, 0.009, bend=bend_w, segments=10, mirror_x=True)

    bones_spec = make_meowth_bones()
    is_v5 = version >= "V005"
    group_objs = []
    if is_v5:
        from pokemon_v2_engine import reparent_for_articulated_rig, sanitize_rigid_animations
        bones_spec = reparent_for_articulated_rig(bones_spec)
        group_objs.extend(sc.finalize_group_articulated("body", bones_spec, assign_meowth_bone, voxel_size=0.012, smooth_iters=3, target_tris=2800, smooth_shade=True))
        for gname in ("coin", "whiskers", "claws", "ears_in"):
            if gname in sc.groups:
                group_objs.extend(sc.finalize_group_articulated(gname, bones_spec, assign_meowth_bone, voxel_size=None, smooth_shade=True))
    else:
        body_obj = sc.finalize_group("body", voxel_size=0.012, smooth_iters=8, target_tris=2400, smooth_shade=True)
        group_objs.append(("body", body_obj))
        for gname in ("coin", "whiskers", "claws", "ears_in"):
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
        variant, group_objs, bones_spec, assign_meowth_bone,
        make_meowth_painter(variant, group_names), tex_res, tex_base, tex_shiny, tex_mer,
        face_box={"center": (0.0, 0.0, 0.58), "radius": (0.20, 0.18, 0.16)},
        articulated_rigid=is_v5,
        relax_tpose_deg=38.0 if is_v5 else 0.0,
    )

    anim_out = GAMEREADY_DIR / "ANIMATIONS" / f"{variant}.animation.json"
    anims_def = make_meowth_animations()
    if is_v5:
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

    proto_v2 = PROTOTYPES_DIR / "POKEMON_03" / version
    preview_dir = proto_v2 / "PREVIEWS"
    pose_act = "victory" if not is_galar else "attack"
    raw_views = render_v2_daylight_previews(variant, arm_obj, mesh_obj, tex_shiny, preview_dir, pose_action_name=pose_act)

    master_blend = MASTER_DIR / "MODELS" / f"{variant}_{version}.blend"
    save_stats = save_master_and_copy_to_runtime(
        variant, master_blend, tex_base, tex_shiny, tex_mer if tex_stats["mer_saved"] else None,
        geo_out, anim_out, ent_out, rc_out, ts_std if tex_stats["mer_saved"] else None, ts_shy if tex_stats["mer_saved"] else None,
    )

    manifest = {
        "prototype_slot": "POKEMON_03",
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
    for v in ("meowth", "meowth-alola", "meowth-galar"):
        build_meowth_v002(v, version=ver)
    return 0


if __name__ == "__main__":
    sys.exit(main())

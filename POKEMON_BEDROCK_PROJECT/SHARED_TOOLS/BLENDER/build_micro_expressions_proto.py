#!/usr/bin/env python3
"""
Stage B Micro-Expression Prototype Builder:
  - Charmander (#0004) + Shiny (5 micro-expression states)
  - Eevee (#0133) + Shiny (5 micro-expression states, upgraded to 4x seamless face UV + official Eevee eyes!)

States:
  0: neutral       - Default alert/cheerful expression
  1: blink_sleep   - Calm curved closed eyelids (auto periodic blink + sleep)
  2: happy         - Joyful '^ ^' smiling eyes + cheerful smile (victory / friendship)
  3: angry_attack  - Fierce furrowed brow + intense battle expression (attack / target)
  4: hurt_faint    - Tightly squeezed '> <' wince + grimace (damage / faint)

Exports:
  - 5 Standard + 5 Shiny 512x512 PNG textures per creature
  - Bedrock 1.10.0 .entity.json + 1.8.0 .render_controllers.json with live Molang auto-blink & state selector
  - 5-expression close-up EEVEE renders (Standard + Shiny) for visual review
"""

from __future__ import annotations

import json
import math
import sys
import zipfile
from pathlib import Path
from typing import Any

import bpy
import numpy as np
from mathutils import Euler, Vector

SCRIPT_DIR = Path(r"D:\POKEMON_BEDROCK_PROJECT\SHARED_TOOLS\BLENDER")
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from build_b2_charizard_line import (
    make_biped_lizard_animations,
    make_biped_lizard_bones,
    make_lizard_bone_assign,
)
from build_prototype_02_eevee import make_eevee_animations, make_eevee_bones
from build_v002_eevee import assign_eevee_bone
from pokemon_pipeline_core import (
    PROTOTYPES_DIR,
    _save_rgba_u8_png,
    apply_animations_and_export_bedrock,
    clear_scene,
    export_bedrock_package,
)
from pokemon_v2_engine import (
    SculptBlockout,
    _blend_rgb,
    _sdf_alpha,
    assemble_v2_creature,
    dilate_uv_islands,
    head_spherical_coords,
    paint_anime_eye_sdf,
)

EXPR_STATES = ("neutral", "blink_sleep", "happy", "angry_attack", "hurt_faint")
VERSION_TAG = "V002" if "--v002" in sys.argv else "V001"
TEX_SIZE = 1024 if VERSION_TAG == "V002" else 512
OUT_ROOT = PROTOTYPES_DIR / "MICRO_EXPRESSIONS" / VERSION_TAG


def rasterize_uv_buffers(mesh_obj: bpy.types.Object, group_names: list[str], tex_size: int = 512):
    """Rasterizes 3D surface position, normal, and group ID onto the UV grid ONCE for ultra-fast multi-expression baking."""
    mesh = mesh_obj.data
    mesh.calc_loop_triangles()
    uv_layer = mesh.uv_layers.active
    verts = mesh.vertices
    loops = mesh.loops

    pos_map = np.zeros((tex_size, tex_size, 3), dtype=np.float32)
    nrm_map = np.zeros((tex_size, tex_size, 3), dtype=np.float32)
    gid_map = np.full((tex_size, tex_size), -1, dtype=np.int32)
    valid = np.zeros((tex_size, tex_size), dtype=bool)

    slot_to_gid = {}
    for s_idx, mat in enumerate(mesh.materials):
        gname = mat.name.replace("tag_", "") if mat else ""
        slot_to_gid[s_idx] = group_names.index(gname) if gname in group_names else 0

    for tri in mesh.loop_triangles:
        li0, li1, li2 = tri.loops[0], tri.loops[1], tri.loops[2]
        vi0, vi1, vi2 = loops[li0].vertex_index, loops[li1].vertex_index, loops[li2].vertex_index
        uv0, uv1, uv2 = uv_layer.data[li0].uv, uv_layer.data[li1].uv, uv_layer.data[li2].uv

        x0, y0 = uv0[0] * (tex_size - 1), (1.0 - uv0[1]) * (tex_size - 1)
        x1, y1 = uv1[0] * (tex_size - 1), (1.0 - uv1[1]) * (tex_size - 1)
        x2, y2 = uv2[0] * (tex_size - 1), (1.0 - uv2[1]) * (tex_size - 1)

        min_x = max(0, int(math.floor(min(x0, x1, x2))))
        max_x = min(tex_size - 1, int(math.ceil(max(x0, x1, x2))))
        min_y = max(0, int(math.floor(min(y0, y1, y2))))
        max_y = min(tex_size - 1, int(math.ceil(max(y0, y1, y2))))
        if max_x < min_x or max_y < min_y:
            continue

        denom = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(denom) < 1e-8:
            continue

        ys = np.arange(min_y, max_y + 1, dtype=np.float32)[:, None]
        xs = np.arange(min_x, max_x + 1, dtype=np.float32)[None, :]
        w0 = ((y1 - y2) * (xs - x2) + (x2 - x1) * (ys - y2)) / denom
        w1 = ((y2 - y0) * (xs - x2) + (x0 - x2) * (ys - y2)) / denom
        w2 = 1.0 - w0 - w1
        inside = (w0 >= -0.002) & (w1 >= -0.002) & (w2 >= -0.002)
        if not np.any(inside):
            continue

        p0, p1, p2 = np.array(verts[vi0].co, np.float32), np.array(verts[vi1].co, np.float32), np.array(verts[vi2].co, np.float32)
        n0, n1, n2 = np.array(verts[vi0].normal, np.float32), np.array(verts[vi1].normal, np.float32), np.array(verts[vi2].normal, np.float32)
        sub_pos = w0[..., None] * p0 + w1[..., None] * p1 + w2[..., None] * p2
        sub_nrm = w0[..., None] * n0 + w1[..., None] * n1 + w2[..., None] * n2
        sub_nrm = sub_nrm / np.maximum(np.linalg.norm(sub_nrm, axis=-1, keepdims=True), 1e-6)
        gid = slot_to_gid.get(tri.material_index, 0)

        sl_y, sl_x = slice(min_y, max_y + 1), slice(min_x, max_x + 1)
        pos_map[sl_y, sl_x][inside] = sub_pos[inside]
        nrm_map[sl_y, sl_x][inside] = sub_nrm[inside]
        gid_map[sl_y, sl_x][inside] = gid
        valid[sl_y, sl_x][inside] = True

    return pos_map[:, :, 0], pos_map[:, :, 1], pos_map[:, :, 2], nrm_map[:, :, 0], nrm_map[:, :, 1], nrm_map[:, :, 2], gid_map, valid


def make_charmander_expr_painter(group_names: list[str], expr: str):
    gid_body = group_names.index("body")
    gid_claws = group_names.index("claws")
    gid_flame = group_names.index("flame")

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 234

        c_body = np.array((246, 224, 96) if shiny else (242, 138, 64), dtype=np.float32)
        c_belly = np.array((252, 246, 194) if shiny else (250, 236, 186), dtype=np.float32)
        c_fl_out = np.array((248, 76, 22), dtype=np.float32)
        c_fl_in = np.array((255, 246, 148), dtype=np.float32)

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]
        is_body = GID == gid_body
        rgb[is_body] = (c_body * ao)[is_body]
        abs_x = np.abs(X)

        belly_w = 0.115 * np.maximum(1.0 - ((Z - 0.30) / 0.21) ** 2, 0.0) ** 0.55
        belly_a = np.minimum.reduce([
            _sdf_alpha(Y + 0.02, 0.012),
            _sdf_alpha(NY + 0.20, 0.14),
            _sdf_alpha(0.12 - Z, 0.012),
            _sdf_alpha(Z - 0.49, 0.012),
            _sdf_alpha(abs_x - belly_w, 0.010),
        ])
        tail_a = np.minimum.reduce([
            _sdf_alpha(0.06 - Y, 0.012),
            _sdf_alpha(Z - 0.38, 0.012),
            _sdf_alpha(NZ + 0.20, 0.14),
            _sdf_alpha(abs_x - 0.075, 0.010),
        ])
        _blend_rgb(rgb, c_belly * ao, np.maximum(belly_a, tail_a), is_body)

        az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.055, 0.650))
        face = is_body & (dy > 0.02) & (Z > 0.54) & (Z < 0.78) & (NY < -0.10)

        paint_anime_eye_sdf(
            rgb, mer, az, dz, face,
            az_center=np.radians(33.0), dz_center=0.016, az_rx=np.radians(14.0), dz_ry=0.042,
            iris_color=(36, 138, 162), outline_color=(24, 18, 18),
            tilt_rad=np.radians(-4.0), style="charmander_classic", expr=expr,
        )

        # Expressive brows (neutral subtle ticks; angry fierce angled brows!)
        if expr == "neutral":
            brow_d = np.sqrt(((az - np.radians(22.0)) / np.radians(2.2)) ** 2 + ((dz - 0.058) / 0.011) ** 2) - 1.0
            _blend_rgb(rgb, (44, 28, 20), _sdf_alpha(brow_d, 0.22), face)
        elif expr == "angry_attack":
            bu = (az - np.radians(30.0)) / np.radians(14.0)
            b_line = 0.044 + 0.022 * bu
            brow_sdf = np.maximum(np.abs(dz - b_line) - 0.0045, (np.abs(bu) - 1.0) * 0.025)
            _blend_rgb(rgb, (34, 20, 16), _sdf_alpha(brow_sdf, 0.003), face)

        # Nostrils
        nos_d = np.sqrt(((az - np.radians(9.0)) / np.radians(2.8)) ** 2 + ((dz - (-0.024)) / 0.0045) ** 2) - 1.0
        _blend_rgb(rgb, (48, 28, 20), _sdf_alpha(nos_d, 0.22), face)

        # Expression-matched mouth!
        if expr == "blink_sleep":
            # Peaceful soft closed smile line
            mx = az / np.radians(24.0)
            m_z = -0.054 + 0.008 * (mx ** 2)
            _blend_rgb(rgb, (40, 24, 18), _sdf_alpha(np.maximum(np.abs(dz - m_z) - 0.0035, (mx - 1.0) * 0.025), 0.0025), face)
        elif expr == "hurt_faint":
            # Wavy grimacing ouch mouth
            mx = az / np.radians(26.0)
            m_z = -0.054 + 0.007 * np.cos(mx * 2.5 * np.pi)
            _blend_rgb(rgb, (36, 20, 18), _sdf_alpha(np.maximum(np.abs(dz - m_z) - 0.0042, (mx - 1.0) * 0.025), 0.0025), face)
        elif expr == "angry_attack":
            # Fierce open battle roar mouth with prominent fangs!
            mx = az / np.radians(32.0)
            m_top = -0.042 - 0.012 * (mx ** 2)
            m_bot = -0.082 + 0.022 * (mx ** 2)
            m_sdf = np.maximum(np.maximum(dz - m_top, m_bot - dz), (mx - 1.0) * 0.030)
            _blend_rgb(rgb, (32, 18, 16), _sdf_alpha(m_sdf - 0.0045, 0.003), face)
            in_m = _sdf_alpha(m_sdf, 0.003)
            _blend_rgb(rgb, (148, 62, 74), in_m, face)
            _blend_rgb(rgb, (218, 118, 134), np.minimum(in_m, _sdf_alpha(dz - (m_bot + 0.015), 0.003)), face)
            fu = (az - np.radians(20.0)) / np.radians(5.0)
            fv = (m_top - dz) / 0.014
            _blend_rgb(rgb, (252, 252, 252), np.minimum(in_m, _sdf_alpha(np.maximum(np.abs(fu) - (1.0 - fv), np.maximum(-fv, fv - 1.0)), 0.14)), face)
        else:
            # Neutral & Happy cheerful open D-smile (slightly wider/happier for 'happy'!)
            w_deg = 38.0 if expr == "happy" else 34.0
            mx = az / np.radians(w_deg)
            m_top = -0.044 + (0.020 if expr == "happy" else 0.016) * (mx ** 2)
            m_bot = (-0.078 if expr == "happy" else -0.072) + 0.036 * (mx ** 2)
            m_sdf = np.maximum(np.maximum(dz - m_top, m_bot - dz), (mx - 1.0) * 0.030)
            _blend_rgb(rgb, (38, 22, 18), _sdf_alpha(m_sdf - 0.0042, 0.003), face)
            in_m = _sdf_alpha(m_sdf, 0.003)
            _blend_rgb(rgb, (168, 86, 98), in_m, face)
            _blend_rgb(rgb, (226, 134, 148), np.minimum(in_m, _sdf_alpha(dz - (m_bot + 0.014), 0.003)), face)
            fu = (az - np.radians(23.0)) / np.radians(4.2)
            fv = (m_top - dz) / 0.010
            _blend_rgb(rgb, (252, 252, 252), np.minimum(in_m, _sdf_alpha(np.maximum(np.abs(fu) - (1.0 - fv), np.maximum(-fv, fv - 1.0)), 0.14)), face)

        is_cl = GID == gid_claws
        rgb[is_cl] = (np.array((248, 248, 246), dtype=np.float32) * ao)[is_cl]
        is_fl = GID == gid_flame
        if np.any(is_fl):
            ft = np.clip((Z - 0.39) / 0.22, 0.0, 1.0)[..., None]
            rgb[is_fl] = (c_fl_in * (1.0 - ft * 0.72) + c_fl_out * (ft * 0.72 + 0.28 * np.abs(NX)[..., None]))[is_fl]
            mer[is_fl, 1] = 245
            mer[is_fl, 2] = 75
        return rgb, mer

    return paint


def make_eevee_expr_painter(group_names: list[str], expr: str):
    gid_body = group_names.index("body")
    gid_ruff = group_names.index("ruff")
    gid_ears_in = group_names.index("ears_in") if "ears_in" in group_names else -99

    def paint(X, Y, Z, NX, NY, NZ, GID, shiny: bool):
        h, w = X.shape
        rgb = np.zeros((h, w, 3), dtype=np.float32)
        mer = np.zeros((h, w, 3), dtype=np.uint8)
        mer[:, :, 2] = 238

        c_fur = np.array((232, 224, 210) if shiny else (196, 134, 78), dtype=np.float32)
        c_cream = np.array((250, 249, 246) if shiny else (248, 236, 202), dtype=np.float32)
        c_ear_in = np.array((56, 48, 42) if shiny else (66, 36, 18), dtype=np.float32)

        ao = np.clip(0.90 + 0.14 * NZ - 0.04 * np.abs(NX), 0.80, 1.08)[..., None]
        is_body = GID == gid_body
        is_ruff = GID == gid_ruff
        rgb[is_body] = (c_fur * ao)[is_body]
        ruff_ao = np.clip(0.88 + 0.15 * NZ + 0.05 * (-NY), 0.80, 1.07)[..., None]
        rgb[is_ruff] = (c_cream * ruff_ao)[is_ruff]
        abs_x = np.abs(X)

        # Sculpted espresso inner ears (V004 standard — zero sawtooth, zero back bleed!)
        is_ein = GID == gid_ears_in
        rgb[is_ein] = (c_ear_in * ao)[is_ein]

        # Smooth anti-aliased wavy cream tail tip
        ang = np.arctan2(Z - 0.48, X)
        tail_prog = (Y - 0.44) * 0.75 + (Z - 0.50) * 0.85 + 0.036 * np.sin(ang * 5.0)
        tail_a = np.minimum.reduce([
            _sdf_alpha(0.24 - Y, 0.012),
            _sdf_alpha(0.26 - Z, 0.012),
            _sdf_alpha(0.015 - tail_prog, 0.010),
        ])
        _blend_rgb(rgb, c_cream * ao, tail_a, is_body)

        # High-Res Spherical Eevee Face (head centered at (0.0, -0.19, 0.56))
        az, dz, dy = head_spherical_coords(X, Y, Z, (0.0, -0.19, 0.56))
        face = is_body & (dy > 0.01) & (Z > 0.44) & (Z < 0.70) & (NY < -0.10)

        # Authentic Official Eevee Eyes: solid dark oval + warm chestnut lower crescent + bold white oval shine (NO human sclera!)
        paint_anime_eye_sdf(
            rgb, mer, az, dz, face,
            az_center=np.radians(28.5), dz_center=0.012, az_rx=np.radians(14.5), dz_ry=0.042,
            iris_color=(142, 78, 30), outline_color=(24, 16, 14),
            tilt_rad=np.radians(4.0), style="solid_black_crescent", expr=expr,
        )

        # Tiny triangular fox nose
        nos_d = np.sqrt((az / np.radians(5.2)) ** 2 + ((dz - (-0.028)) / 0.0075) ** 2) - 1.0
        _blend_rgb(rgb, (28, 20, 18), _sdf_alpha(nos_d, 0.20), face)

        # Expression-matched cute fox mouth!
        if expr == "happy":
            mx = az / np.radians(18.0)
            m_top = -0.044 - 0.005 * (mx ** 2)
            m_bot = -0.074 + 0.024 * (mx ** 2)
            m_sdf = np.maximum(np.maximum(dz - m_top, m_bot - dz), (mx - 1.0) * 0.020)
            _blend_rgb(rgb, (34, 22, 18), _sdf_alpha(m_sdf - 0.0035, 0.0025), face)
            in_m = _sdf_alpha(m_sdf, 0.0025)
            _blend_rgb(rgb, (176, 90, 108), in_m, face)
            _blend_rgb(rgb, (236, 148, 164), np.minimum(in_m, _sdf_alpha(dz - (m_bot + 0.012), 0.0025)), face)
        elif expr == "angry_attack":
            mx = az / np.radians(18.0)
            m_top = -0.044 - 0.010 * (mx ** 2)
            m_bot = -0.070 + 0.018 * (mx ** 2)
            m_sdf = np.maximum(np.maximum(dz - m_top, m_bot - dz), (mx - 1.0) * 0.020)
            _blend_rgb(rgb, (30, 18, 16), _sdf_alpha(m_sdf - 0.0038, 0.0025), face)
            _blend_rgb(rgb, (152, 68, 80), _sdf_alpha(m_sdf, 0.0025), face)
        elif expr == "hurt_faint":
            mx = az / np.radians(16.0)
            m_z = -0.056 + 0.006 * np.cos(mx * 2.5 * np.pi)
            _blend_rgb(rgb, (34, 22, 18), _sdf_alpha(np.maximum(np.abs(dz - m_z) - 0.0038, (mx - 1.0) * 0.018), 0.0025), face)
        else:
            # Cheerful upward-curving Eevee fox smile (not an inverted frown!)
            mx = az / np.radians(17.0)
            sm_z = -0.056 + 0.008 * (np.clip(mx, 0.0, 1.0) ** 2)
            _blend_rgb(rgb, (34, 22, 18), _sdf_alpha(np.maximum(np.abs(dz - sm_z) - 0.0034, (mx - 1.0) * 0.018), 0.0025), face)

        return rgb, mer

    return paint


def export_bedrock_expression_controller(
    creature_id: str,
    geo_out: Path,
    anim_out: Path,
    ent_out: Path,
    rc_out: Path,
    tex_rel_map: dict[str, str],
) -> None:
    """Writes Bedrock 1.10.0 .entity.json and 1.8.0 .render_controllers.json with live Molang auto-blink & 5-state expressions."""
    # Order matches index 0..4 (standard) and 5..9 (shiny)
    skin_keys = [f"std_{e}" for e in EXPR_STATES] + [f"shiny_{e}" for e in EXPR_STATES]
    tex_block = {k: tex_rel_map[k] for k in skin_keys}

    ent = {
        "format_version": "1.10.0",
        "minecraft:client_entity": {
            "description": {
                "identifier": f"pokemon:{creature_id}",
                "materials": {"default": "entity_alphatest"},
                "textures": tex_block,
                "geometry": {"default": f"geometry.{creature_id}"},
                "animations": {
                    "idle": f"animation.{creature_id}.idle",
                    "walk": f"animation.{creature_id}.walk",
                    "run": f"animation.{creature_id}.run",
                    "attack": f"animation.{creature_id}.attack",
                    "sleep": f"animation.{creature_id}.sleep",
                    "victory": f"animation.{creature_id}.victory",
                    "faint": f"animation.{creature_id}.faint",
                },
                "render_controllers": [f"controller.render.{creature_id}_expr"],
            }
        },
    }
    ent_out.parent.mkdir(parents=True, exist_ok=True)
    ent_out.write_text(json.dumps(ent, indent=2), encoding="utf-8")

    # Molang expression priority: faint/hurt (4) > sleep (1) > angry/attack (3) > happy (2) > periodic auto-blink (1) > neutral (0)
    molang_expr = (
        "Array.skins[query.variant * 5 + ("
        "!query.is_alive ? 4 : "
        "(query.hurt_time > 0 ? 4 : "
        "(query.is_sleeping ? 1 : "
        "(query.is_angry || query.has_target ? 3 : "
        "(query.is_celebrating ? 2 : "
        "(math.mod(math.floor(query.life_time * 10), 42) == 0 ? 1 : 0))))))]"
    )
    rc = {
        "format_version": "1.8.0",
        "render_controllers": {
            f"controller.render.{creature_id}_expr": {
                "arrays": {
                    "textures": {
                        "Array.skins": [f"Texture.{k}" for k in skin_keys]
                    }
                },
                "geometry": "Geometry.default",
                "materials": [{"*": "Material.default"}],
                "textures": [molang_expr],
            }
        },
    }
    rc_out.parent.mkdir(parents=True, exist_ok=True)
    rc_out.write_text(json.dumps(rc, indent=2), encoding="utf-8")


def render_expression_shots(
    creature_id: str,
    mesh_obj: bpy.types.Object,
    tex_paths: dict[str, Path],
    preview_dir: Path,
    head_target: tuple[float, float, float],
    cam_dist: float,
) -> dict[str, str]:
    """Renders crisp close-up 3/4 face portraits for all 5 Standard + 5 Shiny expressions."""
    preview_dir.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 384
    scene.render.resolution_y = 384
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"

    world = bpy.data.worlds.new("ExprWorld")
    scene.world = world
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.28, 0.42, 0.58, 1.0)
    bg.inputs["Strength"].default_value = 0.95

    sun_d = bpy.data.lights.new("SunKey", type="SUN")
    sun_d.energy = 2.6
    sun_o = bpy.data.objects.new("SunKey", sun_d)
    scene.collection.objects.link(sun_o)
    sun_o.rotation_euler = Euler((math.radians(48), math.radians(-18), math.radians(32)), "XYZ")

    fill_d = bpy.data.lights.new("SkyFill", type="SUN")
    fill_d.energy = 0.9
    fill_o = bpy.data.objects.new("SkyFill", fill_d)
    scene.collection.objects.link(fill_o)
    fill_o.rotation_euler = Euler((math.radians(65), math.radians(20), math.radians(-140)), "XYZ")

    cam_d = bpy.data.cameras.new("ExprCam")
    cam_d.lens = 55.0
    cam_o = bpy.data.objects.new("ExprCam", cam_d)
    scene.collection.objects.link(cam_o)
    scene.camera = cam_o

    target = Vector(head_target)
    az, el = math.radians(22.0), math.radians(8.0)
    cam_o.location = Vector((
        target.x + math.sin(az) * math.cos(el) * cam_dist,
        target.y - math.cos(az) * math.cos(el) * cam_dist,
        target.z + math.sin(el) * cam_dist,
    ))
    cam_o.rotation_euler = (target - cam_o.location).to_track_quat("-Z", "Y").to_euler()

    mat = mesh_obj.data.materials[0]
    tex_node = mat.node_tree.nodes.get("BaseColorTex")

    shots = {}
    for key, pth in tex_paths.items():
        img = bpy.data.images.load(str(pth), check_existing=False)
        tex_node.image = img
        out_f = preview_dir / f"_raw_{creature_id}_{key}.png"
        scene.render.filepath = str(out_f)
        bpy.ops.render.render(write_still=True)
        shots[key] = str(out_f)
        bpy.data.images.remove(img)
    return shots


def build_creature_expr_proto(cid: str) -> dict[str, Any]:
    clear_scene()
    sc = SculptBlockout(cid)

    if cid == "charmander":
        sc.add_loft("body", "torso", [((0.0, 0.03, 0.16), 0.135, 0.125, 0.0), ((0.0, 0.01, 0.27), 0.155, 0.140, 0.0), ((0.0, -0.01, 0.40), 0.125, 0.115, 0.0), ((0.0, -0.03, 0.50), 0.088, 0.085, 0.0), ((0.0, -0.04, 0.56), 0.075, 0.075, 0.0)], segments=16)
        sc.add_blob("body", "head", (0.0, -0.055, 0.655), (0.118, 0.128, 0.132), taper_z=-0.16)
        sc.add_blob("body", "snout", (0.0, -0.115, 0.608), (0.098, 0.088, 0.072), flatten_front=0.14)
        sc.add_loft("body", "arm_l", [((0.10, -0.01, 0.44), 0.050, 0.048, 0.0), ((0.20, -0.04, 0.42), 0.040, 0.038, 0.0), ((0.28, -0.06, 0.41), 0.034, 0.030, 0.0)], segments=12, mirror_x=True)
        for fi, (dx, dy, dz) in enumerate(((0.038, -0.01, 0.016), (0.044, -0.01, 0.0), (0.038, -0.01, -0.016))):
            sc.add_spike("body", f"finger_{fi}_l", (0.27, -0.06, 0.41), (0.28 + dx, -0.06 + dy, 0.41 + dz), 0.014, 0.012, mirror_x=True)
        sc.add_loft("body", "leg_l", [((0.105, 0.02, 0.24), 0.072, 0.078, 0.0), ((0.130, 0.01, 0.14), 0.055, 0.060, 0.0), ((0.135, -0.01, 0.05), 0.044, 0.048, 0.0)], segments=12, mirror_x=True)
        sc.add_blob("body", "foot_l", (0.140, -0.055, 0.042), (0.052, 0.078, 0.038), mirror_x=True)
        for ci, ox in enumerate((-0.026, 0.0, 0.026)):
            sc.add_spike("claws", f"fclaw_{ci}_l", (0.140 + ox, -0.085, 0.036), (0.140 + ox * 1.15, -0.155, 0.022), 0.014, 0.012, mirror_x=True)
        sc.add_loft("body", "tail", [((0.0, 0.10, 0.21), 0.082, 0.076, 0.0), ((0.02, 0.26, 0.17), 0.060, 0.056, 0.0), ((0.06, 0.40, 0.22), 0.042, 0.040, 0.0), ((0.10, 0.50, 0.32), 0.028, 0.028, 0.0), ((0.12, 0.54, 0.42), 0.018, 0.018, 0.0)], segments=12)
        sc.add_loft("flame", "tail_flame_main", [((0.12, 0.54, 0.395), 0.028, 0.028, 0.0), ((0.12, 0.54, 0.455), 0.062, 0.058, 0.0), ((0.13, 0.55, 0.535), 0.044, 0.040, 0.0), ((0.12, 0.55, 0.625), 0.008, 0.008, 0.0)], segments=10)
        sc.add_spike("flame", "tail_flame_lick_l", (0.11, 0.54, 0.43), (0.165, 0.56, 0.57), 0.030, 0.026)
        sc.add_spike("flame", "tail_flame_lick_r", (0.12, 0.54, 0.43), (0.075, 0.54, 0.555), 0.026, 0.024)
        group_objs = [
            ("body", sc.finalize_group("body", voxel_size=0.011, smooth_iters=3, target_tris=2850, smooth_shade=True)),
            ("claws", sc.finalize_group("claws", voxel_size=None, smooth_iters=0, smooth_shade=True)),
            ("flame", sc.finalize_group("flame", voxel_size=0.010, smooth_iters=2, target_tris=320, smooth_shade=True)),
        ]
        face_box = {"center": (0.0, -0.055, 0.650), "radius": (0.14, 0.18, 0.14)}
        bones_spec = make_biped_lizard_bones(False)
        bone_fn = make_lizard_bone_assign(False)
        anims = make_biped_lizard_animations()
        painter_factory = make_charmander_expr_painter
        head_target = (0.0, -0.07, 0.63)
        cam_dist = 0.72
    else:
        # Eevee (#0133)
        sc.add_loft("body", "torso", [((0.0, 0.22, 0.28), 0.115, 0.110, 0.0), ((0.0, 0.08, 0.29), 0.142, 0.132, 0.0), ((0.0, -0.08, 0.31), 0.136, 0.130, 0.0), ((0.0, -0.19, 0.34), 0.112, 0.112, 0.0), ((0.0, -0.18, 0.46), 0.088, 0.088, 0.0)], segments=16)
        sc.add_blob("body", "head", (0.0, -0.19, 0.56), (0.165, 0.155, 0.146), taper_z=-0.08, flatten_front=0.22)
        sc.add_blob("body", "muzzle", (0.0, -0.30, 0.52), (0.068, 0.052, 0.044))
        for idx, (tx, tz, tip_x, tip_z) in enumerate(((0.0, 0.68, 0.0, 0.765), (0.042, 0.675, 0.068, 0.745), (-0.042, 0.675, -0.068, 0.745))):
            sc.add_spike("body", f"tuft_{idx}", (tx, -0.18, tz), (tip_x, -0.16, tip_z), 0.028, 0.024)
        sc.add_loft("body", "ear_l", [((0.095, -0.16, 0.65), 0.048, 0.026, -14.0), ((0.165, -0.14, 0.76), 0.076, 0.032, -14.0), ((0.245, -0.12, 0.88), 0.058, 0.024, -14.0), ((0.315, -0.10, 0.99), 0.012, 0.010, -14.0)], segments=12, mirror_x=True)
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
        sc.add_loft("body", "front_leg_l", [((0.092, -0.14, 0.28), 0.052, 0.055, 0.0), ((0.092, -0.15, 0.14), 0.040, 0.042, 0.0), ((0.092, -0.16, 0.04), 0.038, 0.042, 0.0)], segments=12, mirror_x=True)
        sc.add_blob("body", "front_paw_l", (0.092, -0.19, 0.034), (0.044, 0.056, 0.034), mirror_x=True)
        sc.add_loft("body", "back_leg_l", [((0.102, 0.12, 0.28), 0.068, 0.076, 0.0), ((0.102, 0.18, 0.16), 0.046, 0.050, 0.0), ((0.102, 0.14, 0.04), 0.038, 0.042, 0.0)], segments=12, mirror_x=True)
        sc.add_blob("body", "back_paw_l", (0.102, 0.11, 0.034), (0.044, 0.056, 0.034), mirror_x=True)
        sc.add_loft("body", "tail", [((0.0, 0.19, 0.29), 0.058, 0.058, 0.0), ((0.0, 0.34, 0.38), 0.132, 0.130, 0.0), ((0.0, 0.47, 0.50), 0.146, 0.142, 0.0), ((0.0, 0.55, 0.62), 0.088, 0.085, 0.0), ((0.0, 0.59, 0.74), 0.014, 0.014, 0.0)], segments=16)
        sc.add_blob("ruff", "ruff_core", (0.0, -0.17, 0.39), (0.205, 0.175, 0.105), taper_z=0.18)
        sc.add_blob("ruff", "ruff_front_bib", (0.0, -0.27, 0.35), (0.135, 0.105, 0.135), rot_deg=(18, 0, 0), taper_z=0.35)
        sc.add_spike("ruff", "ruff_point_center", (0.0, -0.31, 0.30), (0.0, -0.34, 0.17), 0.085, 0.052)
        for idx, ang_deg in enumerate((38, 78, 122)):
            rad = math.radians(ang_deg)
            lx, ly = math.sin(rad) * 0.175, -0.16 - math.cos(rad) * 0.155
            sc.add_blob("ruff", f"ruff_sw_{idx}_l", (lx, ly, 0.39), (0.095, 0.090, 0.092), mirror_x=True)
            sc.add_spike("ruff", f"ruff_fl_{idx}_l", (lx * 1.05, ly, 0.36), (lx * 1.28, ly - 0.01, 0.27), 0.054, 0.044, mirror_x=True)
        group_objs = [
            ("body", sc.finalize_group("body", voxel_size=0.012, smooth_iters=3, target_tris=2400, smooth_shade=True)),
            ("ruff", sc.finalize_group("ruff", voxel_size=0.012, smooth_iters=3, target_tris=1000, smooth_shade=True)),
            ("ears_in", sc.finalize_group("ears_in", voxel_size=None, smooth_iters=1, target_tris=160, smooth_shade=True)),
        ]
        face_box = {"center": (0.0, -0.19, 0.56), "radius": (0.17, 0.20, 0.16)}
        bones_spec = make_eevee_bones()
        bone_fn = assign_eevee_bone
        anims = make_eevee_animations()
        painter_factory = make_eevee_expr_painter
        head_target = (0.0, -0.20, 0.58)
        cam_dist = 0.96

    group_names = [g for g, _ in group_objs]
    tex_dir = OUT_ROOT / "TEXTURES" / cid
    tex_dir.mkdir(parents=True, exist_ok=True)
    tex_base = tex_dir / f"{cid}_neutral.png"
    tex_shiny = tex_dir / f"{cid}_shiny_neutral.png"
    tex_mer = tex_dir / f"{cid}_mer.png"

    # Assemble neutral creature & high-res face UV
    arm_obj, mesh_obj, mesh_stats, tex_stats = assemble_v2_creature(
        cid, group_objs, bones_spec, bone_fn,
        painter_factory(group_names, "neutral"), TEX_SIZE, tex_base, tex_shiny, tex_mer,
        face_box=face_box,
    )

    # Restore tag material mapping ONLY for rasterization? Actually we only need to rasterize BEFORE assemble replaces materials,
    # OR even simpler: use material_index=0 for body and separate buffers — wait: for Charmander claws/flame & Eevee ruff,
    # let's paint the 4 extra expression textures by reusing the already-painted neutral PNGs and ONLY overwriting the face_box region!
    # WAIT A SECOND!! That's even cleaner AND 5x faster:
    # Actually let's check: mesh_obj now has 1 material, so we can just pass `group_names`? No, claws/flame/ruff are outside face_box!
    # Better: paint all 5 expressions cleanly by loading the neutral PNG as the base canvas and only rasterizing the face triangles (within face_box)!
    # Let's do full exact rasterization on the face polygons (all body polygons!) while keeping the non-face pixels copied straight from neutral!
    tex_paths: dict[str, Path] = {"std_neutral": tex_base, "shiny_neutral": tex_shiny}

    # Load neutral Standard & Shiny PNGs back from disk via Blender so body/claws/flame/ruff are 100% preserved
    def load_png_u8(p: Path) -> np.ndarray:
        im = bpy.data.images.load(str(p), check_existing=False)
        w, h = im.size
        arr = np.empty(w * h * 4, dtype=np.float32)
        im.pixels.foreach_get(arr)
        bpy.data.images.remove(im)
        u8 = np.clip(arr.reshape((h, w, 4)) * 255.0, 0, 255).astype(np.uint8)
        return np.flipud(u8)

    base_std_u8 = load_png_u8(tex_base)
    base_shy_u8 = load_png_u8(tex_shiny)

    # Rasterize 3D coords of mesh (gid=0 everywhere, which is 'body' — we only update pixels inside face_mask!)
    X, Y, Z, NX, NY, NZ, GID, valid = rasterize_uv_buffers(mesh_obj, ["body"], TEX_SIZE)
    cx, cy, cz = face_box["center"]
    rx, ry, rz = face_box["radius"]
    in_face_uv = valid & (np.abs(X - cx) <= rx) & ((cy - Y) >= 0.0) & ((cy - Y) <= ry) & (np.abs(Z - cz) <= rz) & (NY < -0.08)

    # Preserve exact 3D BVH AO + curvature from neutral base: compute neutral flat-vs-BVH skin ratio once
    pfn_neu = painter_factory(group_names, "neutral")
    neu_s, _ = pfn_neu(X, Y, Z, NX, NY, NZ, np.zeros_like(GID), False)
    neu_h, _ = pfn_neu(X, Y, Z, NX, NY, NZ, np.zeros_like(GID), True)
    ratio_s = np.clip((base_std_u8[:, :, :3].astype(np.float32) + 1.0) / np.maximum(neu_s, 1.0), 0.70, 1.20)
    ratio_h = np.clip((base_shy_u8[:, :, :3].astype(np.float32) + 1.0) / np.maximum(neu_h, 1.0), 0.70, 1.20)

    for expr in EXPR_STATES[1:]:
        pfn = painter_factory(group_names, expr)
        rgb_s, _ = pfn(X, Y, Z, NX, NY, NZ, np.zeros_like(GID), False)
        rgb_h, _ = pfn(X, Y, Z, NX, NY, NZ, np.zeros_like(GID), True)

        chg_s = in_face_uv & (np.max(np.abs(rgb_s - neu_s), axis=-1) > 1.0)
        chg_h = in_face_uv & (np.max(np.abs(rgb_h - neu_h), axis=-1) > 1.0)

        out_s = base_std_u8.copy()
        out_s[chg_s, :3] = np.clip(rgb_s[chg_s] * ratio_s[chg_s], 0, 255).astype(np.uint8)
        out_s = dilate_uv_islands(out_s, valid, iterations=4)
        p_s = tex_dir / f"{cid}_{expr}.png"
        _save_rgba_u8_png(out_s, p_s)

        out_h = base_shy_u8.copy()
        out_h[chg_h, :3] = np.clip(rgb_h[chg_h] * ratio_h[chg_h], 0, 255).astype(np.uint8)
        out_h = dilate_uv_islands(out_h, valid, iterations=4)
        p_h = tex_dir / f"{cid}_shiny_{expr}.png"
        _save_rgba_u8_png(out_h, p_h)

        tex_paths[f"std_{expr}"] = p_s
        tex_paths[f"shiny_{expr}"] = p_h

    # Export Bedrock geo, anim, and live Molang expression entity + render_controller!
    br_dir = OUT_ROOT / "BEDROCK" / cid
    geo_out = br_dir / f"{cid}.geo.json"
    anim_out = br_dir / f"{cid}.animation.json"
    ent_out = br_dir / f"{cid}.entity.json"
    rc_out = br_dir / f"{cid}.render_controllers.json"

    apply_animations_and_export_bedrock(cid, arm_obj, anims, anim_out, fps=24)
    br_stats = export_bedrock_package(cid, arm_obj, mesh_obj, bones_spec, TEX_SIZE, tex_stats["mer_saved"], geo_out, ent_out, rc_out)
    tex_rel_map = {k: f"textures/entity/pokemon/{cid}/{p.stem}" for k, p in tex_paths.items()}
    export_bedrock_expression_controller(cid, geo_out, anim_out, ent_out, rc_out, tex_rel_map)

    # Render all 10 expression portraits (5 Standard + 5 Shiny)!
    preview_dir = OUT_ROOT / "PREVIEWS"
    shots = render_expression_shots(cid, mesh_obj, tex_paths, preview_dir, head_target, cam_dist)

    # Measure exact raw & ZIP-compressed storage cost of the 5-expression set!
    raw_std_kb = round(sum(tex_paths[f"std_{e}"].stat().st_size for e in EXPR_STATES) / 1024.0, 1)
    raw_all_kb = round(sum(p.stat().st_size for p in tex_paths.values()) / 1024.0, 1)
    test_zip = OUT_ROOT / f"_tmp_{cid}_expr.zip"
    with zipfile.ZipFile(test_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for p in tex_paths.values():
            zf.write(p, arcname=p.name)
    zip_all_kb = round(test_zip.stat().st_size / 1024.0, 1)
    test_zip.unlink()

    return {
        "creature_id": cid,
        "triangles": mesh_stats["triangles"],
        "bones": mesh_stats["bones"],
        "expression_states": list(EXPR_STATES),
        "raw_5_std_kb": raw_std_kb,
        "raw_10_std_shiny_kb": raw_all_kb,
        "zip_10_std_shiny_kb": zip_all_kb,
        "extra_vram_mb": 0.0,  # Only 1 texture bound at runtime!
        "shots": shots,
        "entity_json": str(ent_out),
        "render_controller_json": str(rc_out),
    }


def main() -> int:
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    results = [build_creature_expr_proto(cid) for cid in ("charmander", "eevee")]
    mpath = OUT_ROOT / "micro_expressions_manifest.json"
    mpath.write_text(json.dumps({"version": VERSION_TAG, "tex_size": TEX_SIZE, "prototypes": results}, indent=2), encoding="utf-8")
    for r in results:
        print(
            f"[EXPR PROTO] {r['creature_id']}: 5 std + 5 shiny PNGs | "
            f"raw={r['raw_10_std_shiny_kb']} KB, zip={r['zip_10_std_shiny_kb']} KB, extra_vram=0.0 MB"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Core Blender 5.3.0 + Minecraft Bedrock Stylized Smooth 3D Production Toolkit.
Zero external dependencies inside Blender (uses built-in bpy, bmesh, mathutils, numpy).
Provides:
  - Smooth organic spline-lofting, sculpted ellipsoid, curved spike/horn/claw, sculpted ear,
    solid wing membrane, and layered flame builders
  - Stylized 512x512 (or 1024x1024) region-packed UV atlas + fast NumPy Base Color / Shiny / MER PNG generator
  - Species-appropriate Armature builder + bone-weight assignment
  - Blender 5.3.0 Action keyframer + Bedrock 1.8.0 .animation.json exporter
  - Minecraft Bedrock 1.12.0 poly_mesh (.geo.json), .entity.json, .render_controllers.json, .texture_set.json exporter
  - Studio multi-angle EEVEE preview renderer (composited cleanly by composite_previews.py)
"""

from __future__ import annotations

import json
import math
import shutil
from pathlib import Path
from typing import Any

import bmesh
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

PROJECT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT")
BLOCK_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON"
MASTER_DIR = BLOCK_DIR / "MASTER_ASSETS"
GAMEREADY_DIR = BLOCK_DIR / "GAME_READY_ASSETS"
RUNTIME_RP = BLOCK_DIR / "RUNTIME_PACKAGE" / "resource_pack"
PROTOTYPES_DIR = BLOCK_DIR / "PROTOTYPES"


def clear_scene() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)


# ---------------------------------------------------------------------------
# Fast NumPy + Blender Stylized Texture Atlas System (512x512 / 1024x1024)
# ---------------------------------------------------------------------------

def _save_rgba_u8_png(arr_u8: np.ndarray, out_path: Path) -> None:
    """
    Saves an (H, W, 4) uint8 RGBA image (top-to-bottom row order) as a compressed PNG using Blender.
    """
    h, w, _ = arr_u8.shape
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Blender Image.pixels expects bottom-to-top float32 RGBA
    flipped = np.flipud(arr_u8).astype(np.float32) / 255.0
    img = bpy.data.images.new(name=f"_tmp_save_{out_path.stem}", width=w, height=h, alpha=True)
    img.pixels.foreach_set(flipped.ravel())
    img.filepath_raw = str(out_path)
    img.file_format = "PNG"
    img.save()
    bpy.data.images.remove(img)


class StylizedAtlas:
    """
    Packs stylized material regions into a 4x4 grid (16 tiles) on a single 512x512 (or 1024x1024)
    texture sheet. Clean stylized Loomian-Legacy-inspired color blocking with smooth shading
    and crisp custom painters (expressive eyes, koban coin ridges, flame gradients, jagged grin).
    """

    def __init__(self, size: int = 512, grid: int = 4) -> None:
        self.size = size
        self.grid = grid
        self.tile_px = size // grid
        self.regions: dict[str, dict[str, Any]] = {}
        self.order: list[str] = []

    def add_region(
        self,
        name: str,
        color: tuple[int, int, int],
        shiny_color: tuple[int, int, int] | None = None,
        roughness: float = 0.70,
        metallic: float = 0.0,
        emissive: float = 0.0,
        shade_bottom: float = 0.85,
        shade_top: float = 1.07,
        custom_painter: str | None = None,
        painter_params: dict[str, Any] | None = None,
    ) -> int:
        if name in self.regions:
            return self.regions[name]["index"]
        idx = len(self.order)
        if idx >= self.grid * self.grid:
            raise ValueError(f"Atlas grid {self.grid}x{self.grid} exceeded adding '{name}'")
        self.order.append(name)
        self.regions[name] = {
            "index": idx,
            "color": color,
            "shiny_color": shiny_color if shiny_color is not None else color,
            "roughness": roughness,
            "metallic": metallic,
            "emissive": emissive,
            "shade_bottom": shade_bottom,
            "shade_top": shade_top,
            "custom_painter": custom_painter,
            "painter_params": painter_params or {},
        }
        return idx

    def uv_bounds(self, name: str, pad: float = 0.015) -> tuple[float, float, float, float]:
        idx = self.regions[name]["index"]
        col = idx % self.grid
        row_from_top = idx // self.grid
        u0 = col / self.grid + pad
        u1 = (col + 1) / self.grid - pad
        v1 = 1.0 - (row_from_top / self.grid) - pad
        v0 = 1.0 - ((row_from_top + 1) / self.grid) + pad
        return u0, v0, u1, v1

    @staticmethod
    def _fill_ellipse(tile: np.ndarray, cx: float, cy: float, rx: float, ry: float, rgb: tuple[int, int, int]) -> None:
        h, w, _ = tile.shape
        yy, xx = np.ogrid[:h, :w]
        u = (xx + 0.5) / w
        v = (yy + 0.5) / h
        mask = ((u - cx) / max(rx, 1e-4)) ** 2 + ((v - cy) / max(ry, 1e-4)) ** 2 <= 1.0
        tile[mask, 0] = rgb[0]
        tile[mask, 1] = rgb[1]
        tile[mask, 2] = rgb[2]

    def _paint_tile(self, canvas: np.ndarray, mer_canvas: np.ndarray, info: dict[str, Any], shiny: bool) -> None:
        idx = info["index"]
        col = idx % self.grid
        row = idx // self.grid
        tp = self.tile_px
        y0, y1 = row * tp, (row + 1) * tp
        x0, x1 = col * tp, (col + 1) * tp

        rgb = np.array(info["shiny_color"] if shiny else info["color"], dtype=np.float32)
        t_vert = np.linspace(1.0, 0.0, tp, dtype=np.float32)[:, None, None]  # 1 at top, 0 at bottom
        mult = info["shade_bottom"] + (info["shade_top"] - info["shade_bottom"]) * (t_vert ** 0.85)
        tile = np.zeros((tp, tp, 4), dtype=np.uint8)
        tile[:, :, :3] = np.clip(rgb[None, None, :] * mult, 0, 255).astype(np.uint8)
        tile[:, :, 3] = 255

        m_val = int(max(0, min(255, round(info["metallic"] * 255))))
        e_val = int(max(0, min(255, round(info["emissive"] * 255))))
        r_val = int(max(0, min(255, round(info["roughness"] * 255))))
        mer_tile = np.zeros((tp, tp, 4), dtype=np.uint8)
        mer_tile[:, :, 0] = m_val
        mer_tile[:, :, 1] = e_val
        mer_tile[:, :, 2] = r_val
        mer_tile[:, :, 3] = 255

        painter = info.get("custom_painter")
        params = info.get("painter_params", {})

        if painter == "koban_coin":
            line_rgb = np.clip(rgb * 0.38, 0, 255).astype(np.uint8)
            hi_rgb = np.clip(rgb * 1.24, 0, 255).astype(np.uint8)
            thick = max(2, tp // 32)
            for frac in (0.28, 0.44, 0.60, 0.76):
                yy = int(tp * frac)
                tile[max(0, yy - thick // 2):min(tp, yy + thick // 2 + 1), int(tp * 0.14):int(tp * 0.86), :3] = line_rgb
            # Subtle vertical metallic shine strip
            tile[int(tp * 0.12):int(tp * 0.88), int(tp * 0.22):int(tp * 0.30), :3] = hi_rgb

        elif painter == "eevee_eye":
            iris_col = params.get("iris_color", (105, 56, 22))
            tile[:, :, :3] = (24, 18, 16)
            self._fill_ellipse(tile, 0.50, 0.66, 0.34, 0.26, iris_col)
            self._fill_ellipse(tile, 0.50, 0.48, 0.24, 0.28, (16, 13, 14))
            self._fill_ellipse(tile, 0.40, 0.28, 0.15, 0.16, (255, 255, 255))
            self._fill_ellipse(tile, 0.66, 0.68, 0.06, 0.06, (240, 224, 198))

        elif painter == "slit_eye":
            sclera = params.get("shiny_sclera", params.get("sclera", (248, 248, 245))) if shiny else params.get("sclera", (248, 248, 245))
            iris = params.get("shiny_iris", params.get("iris", sclera)) if shiny else params.get("iris", sclera)
            eyelid_frac = float(params.get("eyelid_frac", 0.0))
            eyelid_col = params.get("shiny_eyelid", params.get("eyelid", tuple(int(c) for c in rgb))) if shiny else params.get("eyelid", tuple(int(c) for c in rgb))
            tile[:, :, :3] = sclera
            if iris != sclera:
                self._fill_ellipse(tile, 0.50, 0.50, 0.34, 0.36, iris)
            self._fill_ellipse(tile, 0.50, 0.50, 0.075, 0.38, (18, 18, 22))
            self._fill_ellipse(tile, 0.38, 0.34, 0.08, 0.08, (255, 255, 255))
            if eyelid_frac > 0.0:
                lid_y = int(tp * eyelid_frac)
                tile[:lid_y, :, :3] = eyelid_col
                tile[max(0, lid_y - 2):min(tp, lid_y + 2), :, :3] = (28, 28, 36)

        elif painter == "dragon_eye":
            iris = params.get("shiny_iris", params.get("iris", (36, 132, 148))) if shiny else params.get("iris", (36, 132, 148))
            tile[:, :, :3] = (246, 246, 242)
            self._fill_ellipse(tile, 0.52, 0.52, 0.28, 0.34, iris)
            self._fill_ellipse(tile, 0.54, 0.50, 0.11, 0.24, (18, 20, 24))
            self._fill_ellipse(tile, 0.40, 0.34, 0.08, 0.08, (255, 255, 255))

        elif painter == "flame_grad":
            inner = np.array(params.get("shiny_inner", params.get("inner", (255, 248, 168))) if shiny else params.get("inner", (255, 248, 168)), dtype=np.float32)
            outer = np.array(params.get("shiny_outer", params.get("outer", (245, 78, 22))) if shiny else params.get("outer", (245, 78, 22)), dtype=np.float32)
            t = np.linspace(0.0, 1.0, tp, dtype=np.float32)[:, None, None]  # 0 top (outer), 1 bottom (core)
            grad = outer[None, None, :] * (1.0 - t) + inner[None, None, :] * t
            tile[:, :, :3] = np.clip(grad, 0, 255).astype(np.uint8)
            mer_tile[:, :, 0] = 0
            mer_tile[:, :, 1] = 240
            mer_tile[:, :, 2] = 75

        elif painter == "fanged_mouth":
            tile[:, :, :3] = (248, 248, 248)
            # Crisp stylized zigzag teeth pattern
            yy, xx = np.ogrid[:tp, :tp]
            u = (xx + 0.5) / tp
            v = (yy + 0.5) / tp
            zig = 0.25 + 0.50 * np.abs(((u * 3.0) % 1.0) * 2.0 - 1.0)
            line_mask = np.abs(v - zig) < 0.045
            border_mask = (v < 0.08) | (v > 0.92) | (u < 0.05) | (u > 0.95)
            tile[line_mask | border_mask, :3] = (32, 30, 34)

        canvas[y0:y1, x0:x1] = tile
        mer_canvas[y0:y1, x0:x1] = mer_tile

    def render_textures(self, base_path: Path, shiny_path: Path, mer_path: Path | None = None) -> dict[str, Any]:
        base_arr = np.full((self.size, self.size, 4), (128, 128, 128, 255), dtype=np.uint8)
        shiny_arr = np.full((self.size, self.size, 4), (128, 128, 128, 255), dtype=np.uint8)
        mer_arr = np.full((self.size, self.size, 4), (0, 0, 185, 255), dtype=np.uint8)
        dummy_mer = np.zeros_like(mer_arr)

        for name in self.order:
            info = self.regions[name]
            self._paint_tile(base_arr, mer_arr, info, shiny=False)
            self._paint_tile(shiny_arr, dummy_mer, info, shiny=True)

        _save_rgba_u8_png(base_arr, base_path)
        _save_rgba_u8_png(shiny_arr, shiny_path)

        has_special_mer = any(
            self.regions[n]["metallic"] > 0.05 or self.regions[n]["emissive"] > 0.05
            for n in self.order
        )
        mer_saved = False
        if mer_path is not None and has_special_mer:
            _save_rgba_u8_png(mer_arr, mer_path)
            mer_saved = True

        vram_one_map_mb = round((self.size * self.size * 4 * (4.0 / 3.0)) / (1024 * 1024), 2)
        return {
            "resolution": f"{self.size}x{self.size}",
            "base_color_bytes": base_path.stat().st_size,
            "shiny_color_bytes": shiny_path.stat().st_size,
            "mer_saved": mer_saved,
            "mer_bytes": mer_path.stat().st_size if mer_saved and mer_path else 0,
            "estimated_vram_mb": round(vram_one_map_mb * (2 if mer_saved else 1), 2),
        }


# ---------------------------------------------------------------------------
# Smooth Anatomical Mesh Builder
# ---------------------------------------------------------------------------

class CreatureBuilder:
    def __init__(self, name: str, atlas: StylizedAtlas) -> None:
        self.name = name
        self.atlas = atlas
        self.parts: list[dict[str, Any]] = []

    def _finalize_part(
        self,
        bm: bmesh.types.BMesh,
        part_name: str,
        bone: str,
        region: str,
        smooth: bool = True,
        subdiv: int = 0,
        uv_mode: str = "box_cyl",
        mirror_x: bool = False,
    ) -> bpy.types.Object:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh = bpy.data.meshes.new(f"{self.name}_{part_name}_mesh")
        bm.to_mesh(mesh)
        bm.free()

        obj = bpy.data.objects.new(f"{self.name}_{part_name}", mesh)
        bpy.context.scene.collection.objects.link(obj)

        if subdiv > 0:
            mod = obj.modifiers.new("Subsurf", "SUBSURF")
            mod.levels = subdiv
            mod.render_levels = subdiv
            bpy.context.view_layer.objects.active = obj
            obj.select_set(True)
            bpy.ops.object.modifier_apply(modifier=mod.name)
            obj.select_set(False)

        obj.data.polygons.foreach_set("use_smooth", [bool(smooth)] * len(obj.data.polygons))
        self._assign_tile_uvs(obj.data, region, uv_mode)
        self.parts.append({"name": part_name, "bone": bone, "region": region, "obj": obj})

        if mirror_x:
            m_obj = obj.copy()
            m_obj.data = obj.data.copy()
            m_obj.name = f"{self.name}_{part_name}_R"
            bpy.context.scene.collection.objects.link(m_obj)
            bm_m = bmesh.new()
            bm_m.from_mesh(m_obj.data)
            for v in bm_m.verts:
                v.co.x = -v.co.x
            bmesh.ops.reverse_faces(bm_m, faces=bm_m.faces)
            bmesh.ops.recalc_face_normals(bm_m, faces=bm_m.faces)
            bm_m.to_mesh(m_obj.data)
            bm_m.free()
            m_obj.data.polygons.foreach_set("use_smooth", [bool(smooth)] * len(m_obj.data.polygons))
            r_bone = bone.replace("_l", "_r") if bone.endswith("_l") else bone
            self.parts.append({"name": f"{part_name}_R", "bone": r_bone, "region": region, "obj": m_obj})

        return obj

    def _assign_tile_uvs(self, mesh: bpy.types.Mesh, region: str, uv_mode: str) -> None:
        u0, v0, u1, v1 = self.atlas.uv_bounds(region)
        uv_layer = mesh.uv_layers.active or mesh.uv_layers.new(name="UVMap")
        verts = mesh.vertices
        if not verts:
            return
        xs = [v.co.x for v in verts]
        ys = [v.co.y for v in verts]
        zs = [v.co.z for v in verts]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        min_z, max_z = min(zs), max(zs)
        dx = max(max_x - min_x, 1e-4)
        dy = max(max_y - min_y, 1e-4)
        dz = max(max_z - min_z, 1e-4)

        for poly in mesh.polygons:
            for li in poly.loop_indices:
                co = verts[mesh.loops[li].vertex_index].co
                if uv_mode == "front_plane":
                    nu = (co.x - min_x) / dx
                    nv = (co.z - min_z) / dz
                elif uv_mode == "side_plane":
                    nu = (co.y - min_y) / dy
                    nv = (co.z - min_z) / dz
                else:
                    nu = 0.5 * ((co.x - min_x) / dx) + 0.5 * ((co.y - min_y) / dy)
                    nv = (co.z - min_z) / dz
                u = u0 + max(0.0, min(1.0, nu)) * (u1 - u0)
                v = v0 + max(0.0, min(1.0, nv)) * (v1 - v0)
                uv_layer.data[li].uv = (u, v)

    def add_loft(
        self,
        part_name: str,
        bone: str,
        region: str,
        rings: list[tuple[tuple[float, float, float], float, float, float]],
        segments: int = 12,
        cap_start: bool = True,
        cap_end: bool = True,
        smooth: bool = True,
        subdiv: int = 0,
        mirror_x: bool = False,
        uv_mode: str = "box_cyl",
    ) -> bpy.types.Object:
        bm = bmesh.new()
        centers = [Vector(r[0]) for r in rings]
        n = len(rings)
        ring_verts: list[list[bmesh.types.BMVert]] = []

        prev_u: Vector | None = None
        for i, (pos, rx, ry, rot_deg) in enumerate(rings):
            c = centers[i]
            if i == 0:
                tangent = (centers[1] - centers[0]).normalized() if n > 1 else Vector((0, 0, 1))
            elif i == n - 1:
                tangent = (centers[-1] - centers[-2]).normalized()
            else:
                tangent = (centers[i + 1] - centers[i - 1]).normalized()
            if tangent.length < 1e-6:
                tangent = Vector((0, 0, 1))

            # Parallel transport frame to prevent twisting kinks along curved tails/necks/limbs
            if prev_u is None:
                ref = Vector((1, 0, 0)) if abs(tangent.dot(Vector((1, 0, 0)))) < 0.90 else Vector((0, 0, 1))
                u_axis = (ref - tangent * ref.dot(tangent)).normalized()
            else:
                proj = prev_u - tangent * prev_u.dot(tangent)
                if proj.length < 1e-4:
                    ref = Vector((1, 0, 0)) if abs(tangent.dot(Vector((1, 0, 0)))) < 0.90 else Vector((0, 0, 1))
                    proj = ref - tangent * ref.dot(tangent)
                u_axis = proj.normalized()
            prev_u = u_axis
            v_axis = tangent.cross(u_axis).normalized()

            if abs(rot_deg) > 1e-3:
                rot_m = Matrix.Rotation(math.radians(rot_deg), 3, tangent)
                u_draw = rot_m @ u_axis
                v_draw = rot_m @ v_axis
            else:
                u_draw, v_draw = u_axis, v_axis

            verts_i: list[bmesh.types.BMVert] = []
            for s in range(segments):
                ang = 2.0 * math.pi * s / segments
                offset = u_draw * (math.cos(ang) * rx) + v_draw * (math.sin(ang) * ry)
                verts_i.append(bm.verts.new(c + offset))
            ring_verts.append(verts_i)

        for i in range(n - 1):
            r0 = ring_verts[i]
            r1 = ring_verts[i + 1]
            for s in range(segments):
                sn = (s + 1) % segments
                bm.faces.new((r0[s], r0[sn], r1[sn], r1[s]))

        if cap_start:
            c0 = centers[0]
            t0 = (centers[1] - centers[0]).normalized() if n > 1 else Vector((0, 0, 1))
            tip0 = bm.verts.new(c0 - t0 * min(rings[0][1], rings[0][2]) * 0.42)
            for s in range(segments):
                sn = (s + 1) % segments
                bm.faces.new((ring_verts[0][sn], ring_verts[0][s], tip0))

        if cap_end:
            c1 = centers[-1]
            t1 = (centers[-1] - centers[-2]).normalized() if n > 1 else Vector((0, 0, 1))
            tip1 = bm.verts.new(c1 + t1 * min(rings[-1][1], rings[-1][2]) * 0.42)
            for s in range(segments):
                sn = (s + 1) % segments
                bm.faces.new((ring_verts[-1][s], ring_verts[-1][sn], tip1))

        return self._finalize_part(bm, part_name, bone, region, smooth=smooth, subdiv=subdiv, uv_mode=uv_mode, mirror_x=mirror_x)

    def add_ellipsoid(
        self,
        part_name: str,
        bone: str,
        region: str,
        center: tuple[float, float, float],
        scale: tuple[float, float, float],
        rot_deg: tuple[float, float, float] = (0.0, 0.0, 0.0),
        segments: int = 16,
        ring_count: int = 10,
        smooth: bool = True,
        subdiv: int = 0,
        uv_mode: str = "box_cyl",
        mirror_x: bool = False,
        taper_y: float = 0.0,
        taper_z: float = 0.0,
    ) -> bpy.types.Object:
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=ring_count, radius=1.0)
        rot_m = Euler([math.radians(a) for a in rot_deg], "XYZ").to_matrix().to_4x4()
        c_vec = Vector(center)
        sx, sy, sz = scale

        for v in bm.verts:
            x, y, z = v.co.x, v.co.y, v.co.z
            if abs(taper_z) > 1e-4:
                f = max(0.22, 1.0 + taper_z * z)
                x *= f
                y *= f
            if abs(taper_y) > 1e-4:
                f = max(0.22, 1.0 + taper_y * y)
                x *= f
                z *= f
            v.co = (rot_m @ Vector((x * sx, y * sy, z * sz))) + c_vec

        return self._finalize_part(bm, part_name, bone, region, smooth=smooth, subdiv=subdiv, uv_mode=uv_mode, mirror_x=mirror_x)

    def add_cone_spike(
        self,
        part_name: str,
        bone: str,
        region: str,
        base: tuple[float, float, float],
        tip: tuple[float, float, float],
        radius_x: float,
        radius_y: float | None = None,
        segments: int = 8,
        bend: tuple[float, float, float] = (0.0, 0.0, 0.0),
        smooth: bool = True,
        mirror_x: bool = False,
    ) -> bpy.types.Object:
        ry = radius_y if radius_y is not None else radius_x
        p0 = Vector(base)
        p2 = Vector(tip)
        mid = (p0 + p2) * 0.5 + Vector(bend)
        rings = []
        for t in (0.0, 0.35, 0.72, 0.96):
            omt = 1.0 - t
            pt = (omt * omt) * p0 + (2.0 * omt * t) * mid + (t * t) * p2
            sc = max(0.08, (1.0 - t) ** 0.85)
            rings.append(((pt.x, pt.y, pt.z), radius_x * sc, ry * sc, 0.0))
        return self.add_loft(part_name, bone, region, rings, segments=segments, smooth=smooth, mirror_x=mirror_x)

    def add_wing_membrane(
        self,
        part_name: str,
        bone: str,
        region: str,
        top_curve: list[tuple[float, float, float]],
        bottom_curve: list[tuple[float, float, float]],
        thickness: float = 0.018,
        smooth: bool = True,
        mirror_x: bool = False,
    ) -> bpy.types.Object:
        bm = bmesh.new()
        n = len(top_curve)
        front_top, front_bot, back_top, back_bot = [], [], [], []
        half_t = thickness * 0.5
        for i in range(n):
            pt = Vector(top_curve[i])
            pb = Vector(bottom_curve[i])
            nrm = Vector((0.0, 1.0, 0.0))
            if i < n - 1:
                c = (Vector(top_curve[i + 1]) - pt).cross(pb - pt)
                if c.length > 1e-5:
                    nrm = c.normalized()
            front_top.append(bm.verts.new(pt + nrm * half_t))
            back_top.append(bm.verts.new(pt - nrm * half_t))
            front_bot.append(bm.verts.new(pb + nrm * half_t))
            back_bot.append(bm.verts.new(pb - nrm * half_t))

        for i in range(n - 1):
            bm.faces.new((front_top[i], front_top[i + 1], front_bot[i + 1], front_bot[i]))
            bm.faces.new((back_top[i + 1], back_top[i], back_bot[i], back_bot[i + 1]))
            bm.faces.new((front_top[i + 1], front_top[i], back_top[i], back_top[i + 1]))
            bm.faces.new((front_bot[i], front_bot[i + 1], back_bot[i + 1], back_bot[i]))

        bm.faces.new((front_top[0], front_bot[0], back_bot[0], back_top[0]))
        bm.faces.new((front_top[-1], back_top[-1], back_bot[-1], front_bot[-1]))
        return self._finalize_part(bm, part_name, bone, region, smooth=smooth, mirror_x=mirror_x)

    def add_sculpted_ear(
        self,
        part_name: str,
        bone: str,
        outer_region: str,
        inner_region: str,
        base: tuple[float, float, float],
        tip: tuple[float, float, float],
        width: float,
        depth: float,
        tilt_deg: float = 0.0,
        mirror_x: bool = True,
    ) -> None:
        p0 = Vector(base)
        p1 = Vector(tip)
        axis = p1 - p0
        length = axis.length
        dir_v = axis.normalized()

        rings_outer = []
        for t, w_mul, d_mul in ((0.0, 0.56, 0.72), (0.34, 1.0, 1.0), (0.70, 0.76, 0.72), (0.96, 0.14, 0.18)):
            pt = p0 + dir_v * (length * t)
            rings_outer.append(((pt.x, pt.y, pt.z), width * w_mul, depth * d_mul, tilt_deg))
        self.add_loft(part_name, bone, outer_region, rings_outer, segments=12, smooth=True, mirror_x=mirror_x)

        rings_inner = []
        for t, w_mul, d_mul in ((0.16, 0.42, 0.28), (0.40, 0.66, 0.36), (0.70, 0.46, 0.28), (0.88, 0.12, 0.14)):
            pt = p0 + dir_v * (length * t) + Vector((0.0, -depth * 0.72, 0.0))
            rings_inner.append(((pt.x, pt.y, pt.z), width * w_mul, depth * d_mul, tilt_deg))
        self.add_loft(f"{part_name}_inner", bone, inner_region, rings_inner, segments=10, smooth=True, mirror_x=mirror_x)

    def add_flame(
        self,
        part_name: str,
        bone: str,
        outer_region: str,
        core_region: str,
        origin: tuple[float, float, float],
        height: float = 0.28,
        radius: float = 0.085,
        direction: tuple[float, float, float] = (0.0, 0.15, 1.0),
    ) -> None:
        o = Vector(origin)
        d = Vector(direction).normalized()
        side = d.cross(Vector((1, 0, 0)))
        if side.length < 1e-4:
            side = d.cross(Vector((0, 1, 0)))
        side.normalize()

        rings_main = [
            ((o.x, o.y, o.z), radius * 0.45, radius * 0.45, 0.0),
            (tuple(o + d * (height * 0.25)), radius * 1.0, radius * 0.92, 0.0),
            (tuple(o + d * (height * 0.58) + side * (radius * 0.22)), radius * 0.68, radius * 0.62, 0.0),
            (tuple(o + d * (height * 0.96) - side * (radius * 0.12)), radius * 0.10, radius * 0.10, 0.0),
        ]
        self.add_loft(f"{part_name}_outer", bone, outer_region, rings_main, segments=10, smooth=True)

        rings_lick = [
            (tuple(o + d * (height * 0.18) + side * (radius * 0.45)), radius * 0.42, radius * 0.38, 0.0),
            (tuple(o + d * (height * 0.48) + side * (radius * 0.72)), radius * 0.28, radius * 0.25, 0.0),
            (tuple(o + d * (height * 0.76) + side * (radius * 0.52)), radius * 0.06, radius * 0.06, 0.0),
        ]
        self.add_loft(f"{part_name}_lick", bone, outer_region, rings_lick, segments=8, smooth=True)

        rings_core = [
            (tuple(o + d * (height * 0.08)), radius * 0.35, radius * 0.35, 0.0),
            (tuple(o + d * (height * 0.28)), radius * 0.60, radius * 0.56, 0.0),
            (tuple(o + d * (height * 0.54)), radius * 0.12, radius * 0.12, 0.0),
        ]
        self.add_loft(f"{part_name}_core", bone, core_region, rings_core, segments=8, smooth=True)

    def build_unified_mesh_and_rig(
        self,
        bones_spec: list[dict[str, Any]],
        base_tex_path: Path,
        mer_tex_path: Path | None = None,
    ) -> tuple[bpy.types.Object, bpy.types.Object, dict[str, Any]]:
        arm_data = bpy.data.armatures.new(f"{self.name}_ArmatureData")
        arm_obj = bpy.data.objects.new(f"{self.name}_Rig", arm_data)
        bpy.context.scene.collection.objects.link(arm_obj)
        bpy.context.view_layer.objects.active = arm_obj
        bpy.ops.object.mode_set(mode="EDIT")

        ebones: dict[str, bpy.types.EditBone] = {}
        for bs in bones_spec:
            eb = arm_data.edit_bones.new(bs["name"])
            eb.head = Vector(bs["head"])
            tail = Vector(bs["tail"])
            if (tail - eb.head).length < 0.02:
                tail = eb.head + Vector((0, 0, 0.08))
            eb.tail = tail
            ebones[bs["name"]] = eb

        for bs in bones_spec:
            parent_name = bs.get("parent")
            if parent_name and parent_name in ebones:
                ebones[bs["name"]].parent = ebones[parent_name]
                ebones[bs["name"]].use_connect = False

        bpy.ops.object.mode_set(mode="OBJECT")
        valid_bones = {bs["name"] for bs in bones_spec}

        part_objs = []
        for p in self.parts:
            obj = p["obj"]
            bname = p["bone"] if p["bone"] in valid_bones else bones_spec[0]["name"]
            vg = obj.vertex_groups.new(name=bname)
            vg.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
            part_objs.append(obj)

        bpy.ops.object.select_all(action="DESELECT")
        for obj in part_objs:
            obj.select_set(True)
        bpy.context.view_layer.objects.active = part_objs[0]
        bpy.ops.object.join()

        mesh_obj = bpy.context.view_layer.objects.active
        mesh_obj.name = f"{self.name}_Mesh"
        mesh_obj.data.name = f"{self.name}_MeshData"

        bm = bmesh.new()
        bm.from_mesh(mesh_obj.data)
        loose_verts = [v for v in bm.verts if not v.link_faces]
        if loose_verts:
            bmesh.ops.delete(bm, geom=loose_verts, context="VERTS")
        bm.to_mesh(mesh_obj.data)
        bm.free()

        mesh_obj.parent = arm_obj
        arm_mod = mesh_obj.modifiers.new("Armature", "ARMATURE")
        arm_mod.object = arm_obj

        mat = bpy.data.materials.new(name=f"{self.name}_Mat")
        nodes = mat.node_tree.nodes
        links = mat.node_tree.links
        bsdf = nodes.get("Principled BSDF")
        bsdf.inputs["Roughness"].default_value = 0.66
        bsdf.inputs["Specular IOR Level"].default_value = 0.36

        tex_node = nodes.new("ShaderNodeTexImage")
        tex_node.name = "BaseColorTex"
        tex_node.image = bpy.data.images.load(str(base_tex_path), check_existing=True)
        tex_node.location = (-400, 200)
        links.new(tex_node.outputs["Color"], bsdf.inputs["Base Color"])

        if mer_tex_path is not None and mer_tex_path.exists():
            mer_node = nodes.new("ShaderNodeTexImage")
            mer_node.name = "MERTex"
            mer_img = bpy.data.images.load(str(mer_tex_path), check_existing=True)
            mer_img.colorspace_settings.name = "Non-Color"
            mer_node.image = mer_img
            mer_node.location = (-650, -150)

            sep = nodes.new("ShaderNodeSeparateColor")
            sep.location = (-360, -150)
            links.new(mer_node.outputs["Color"], sep.inputs["Color"])
            links.new(sep.outputs["Red"], bsdf.inputs["Metallic"])
            links.new(sep.outputs["Blue"], bsdf.inputs["Roughness"])

            em_mul = nodes.new("ShaderNodeMath")
            em_mul.operation = "MULTIPLY"
            em_mul.inputs[1].default_value = 2.4
            em_mul.location = (-160, -180)
            links.new(sep.outputs["Green"], em_mul.inputs[0])
            links.new(tex_node.outputs["Color"], bsdf.inputs["Emission Color"])
            links.new(em_mul.outputs["Value"], bsdf.inputs["Emission Strength"])

        mesh_obj.data.materials.clear()
        mesh_obj.data.materials.append(mat)

        deps = bpy.context.evaluated_depsgraph_get()
        eval_mesh = mesh_obj.evaluated_get(deps).to_mesh()
        eval_mesh.calc_loop_triangles()
        stats = {
            "vertices": len(mesh_obj.data.vertices),
            "polygons": len(mesh_obj.data.polygons),
            "triangles": len(eval_mesh.loop_triangles),
            "bones": len(bones_spec),
            "materials": len(mesh_obj.data.materials),
            "dimensions_m": [round(d, 3) for d in mesh_obj.dimensions],
        }
        mesh_obj.evaluated_get(deps).to_mesh_clear()
        return arm_obj, mesh_obj, stats


# ---------------------------------------------------------------------------
# Blender 5.3.0 Action Keyframer + Bedrock .animation.json Exporter
# ---------------------------------------------------------------------------

def apply_animations_and_export_bedrock(
    creature_id: str,
    arm_obj: bpy.types.Object,
    animations_spec: dict[str, dict[str, Any]],
    out_anim_path: Path,
    fps: int = 24,
) -> dict[str, Any]:
    bpy.context.scene.render.fps = fps
    arm_obj.animation_data_create()
    valid_pose_bones = {pb.name: pb for pb in arm_obj.pose.bones}
    for pb in valid_pose_bones.values():
        pb.rotation_mode = "XYZ"

    bedrock_anims: dict[str, Any] = {}
    anim_summary: list[dict[str, Any]] = []

    for clip_name, clip in animations_spec.items():
        duration = float(clip["duration"])
        loop = bool(clip.get("loop", True))
        bones_data = clip.get("bones", {})

        act = bpy.data.actions.new(name=f"anim_{creature_id}_{clip_name}")
        act.use_fake_user = True
        arm_obj.animation_data.action = act

        for pb in valid_pose_bones.values():
            pb.location = (0.0, 0.0, 0.0)
            pb.rotation_euler = (0.0, 0.0, 0.0)
            pb.scale = (1.0, 1.0, 1.0)

        br_bones: dict[str, Any] = {}
        tracked_bones: list[str] = []

        for bname, tracks in bones_data.items():
            if bname not in valid_pose_bones:
                continue
            tracked_bones.append(bname)
            pb = valid_pose_bones[bname]
            br_bone_entry: dict[str, Any] = {}

            if "rotation" in tracks:
                br_rot = {}
                for t_sec, deg_xyz in sorted(tracks["rotation"].items()):
                    frame = max(1, int(round(float(t_sec) * fps)) + 1)
                    pb.rotation_euler = Euler([math.radians(a) for a in deg_xyz], "XYZ")
                    pb.keyframe_insert(data_path="rotation_euler", frame=frame)
                    br_rot[f"{float(t_sec):.3f}"] = [round(float(a), 2) for a in deg_xyz]
                br_bone_entry["rotation"] = br_rot

            if "position" in tracks:
                br_pos = {}
                for t_sec, pos_bu in sorted(tracks["position"].items()):
                    frame = max(1, int(round(float(t_sec) * fps)) + 1)
                    pb.location = Vector((pos_bu[0] / 16.0, pos_bu[2] / 16.0, pos_bu[1] / 16.0))
                    pb.keyframe_insert(data_path="location", frame=frame)
                    br_pos[f"{float(t_sec):.3f}"] = [round(float(a), 3) for a in pos_bu]
                br_bone_entry["position"] = br_pos

            if "scale" in tracks:
                br_scale = {}
                for t_sec, sc_xyz in sorted(tracks["scale"].items()):
                    frame = max(1, int(round(float(t_sec) * fps)) + 1)
                    pb.scale = Vector(sc_xyz)
                    pb.keyframe_insert(data_path="scale", frame=frame)
                    br_scale[f"{float(t_sec):.3f}"] = [round(float(a), 3) for a in sc_xyz]
                br_bone_entry["scale"] = br_scale

            br_bones[bname] = br_bone_entry

        bedrock_anims[f"animation.{creature_id}.{clip_name}"] = {
            "loop": loop,
            "animation_length": round(duration, 3),
            "bones": br_bones,
        }
        anim_summary.append(
            {
                "name": clip_name,
                "duration_sec": duration,
                "fps": fps,
                "loop": loop,
                "bone_tracks": len(tracked_bones),
            }
        )

    arm_obj.animation_data.action = None
    for pb in valid_pose_bones.values():
        pb.location = (0.0, 0.0, 0.0)
        pb.rotation_euler = (0.0, 0.0, 0.0)
        pb.scale = (1.0, 1.0, 1.0)

    out_anim_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"format_version": "1.8.0", "animations": bedrock_anims}
    out_anim_path.write_text(json.dumps(payload, separators=(",", ":")), encoding="utf-8")

    return {
        "clip_count": len(anim_summary),
        "clips": anim_summary,
        "bedrock_animation_bytes": out_anim_path.stat().st_size,
    }


# ---------------------------------------------------------------------------
# Minecraft Bedrock Smooth poly_mesh Exporter (.geo.json + entity + RC)
# ---------------------------------------------------------------------------

def _blender_to_bedrock_vec(v: Vector) -> list[float]:
    return [round(-v.x * 16.0, 4), round(v.z * 16.0, 4), round(v.y * 16.0, 4)]


def _blender_to_bedrock_nrm(n: Vector) -> list[float]:
    nn = Vector((-n.x, n.z, n.y))
    if nn.length > 1e-6:
        nn.normalize()
    return [round(nn.x, 4), round(nn.y, 4), round(nn.z, 4)]


def export_bedrock_package(
    creature_id: str,
    arm_obj: bpy.types.Object,
    mesh_obj: bpy.types.Object,
    bones_spec: list[dict[str, Any]],
    tex_size: int,
    has_mer: bool,
    geo_out: Path,
    entity_out: Path,
    rc_out: Path,
    tex_set_std_out: Path | None = None,
    tex_set_shiny_out: Path | None = None,
) -> dict[str, Any]:
    mesh = mesh_obj.data
    uv_layer = mesh.uv_layers.active
    vg_names = {vg.index: vg.name for vg in mesh_obj.vertex_groups}

    default_bone = bones_spec[0]["name"]
    vert_bone: list[str] = []
    for v in mesh.vertices:
        if v.groups:
            best = max(v.groups, key=lambda g: g.weight)
            vert_bone.append(vg_names.get(best.group, default_bone))
        else:
            vert_bone.append(default_bone)

    bone_polys: dict[str, list[bpy.types.MeshPolygon]] = {bs["name"]: [] for bs in bones_spec}
    for poly in mesh.polygons:
        b = vert_bone[poly.vertices[0]]
        bone_polys.setdefault(b, []).append(poly)

    bedrock_bones: list[dict[str, Any]] = []
    total_exported_tris = 0

    for bs in bones_spec:
        bname = bs["name"]
        pivot = _blender_to_bedrock_vec(Vector(bs["head"]))
        b_entry: dict[str, Any] = {"name": bname, "pivot": pivot}
        if bs.get("parent"):
            b_entry["parent"] = bs["parent"]

        polys = bone_polys.get(bname, [])
        if polys:
            positions: list[list[float]] = []
            normals: list[list[float]] = []
            uvs: list[list[float]] = []
            poly_indices: list[list[list[int]]] = []

            pos_map: dict[int, int] = {}
            nrm_map: dict[tuple[float, float, float], int] = {}
            uv_map: dict[tuple[float, float], int] = {}

            for poly in polys:
                l_idx = list(poly.loop_indices)
                v_idx = list(poly.vertices)
                if len(v_idx) < 3:
                    continue
                for k in range(1, len(v_idx) - 1):
                    tri_refs = []
                    for idx_local in (0, k + 1, k):
                        vi = v_idx[idx_local]
                        li = l_idx[idx_local]
                        if vi not in pos_map:
                            pos_map[vi] = len(positions)
                            positions.append(_blender_to_bedrock_vec(mesh.vertices[vi].co))
                        pi = pos_map[vi]

                        n_br = _blender_to_bedrock_nrm(mesh.vertices[vi].normal if poly.use_smooth else poly.normal)
                        nk = (n_br[0], n_br[1], n_br[2])
                        if nk not in nrm_map:
                            nrm_map[nk] = len(normals)
                            normals.append(n_br)
                        ni = nrm_map[nk]

                        uv_co = uv_layer.data[li].uv if uv_layer else (0.5, 0.5)
                        uk = (round(float(uv_co[0]), 4), round(float(uv_co[1]), 4))
                        if uk not in uv_map:
                            uv_map[uk] = len(uvs)
                            uvs.append([uk[0], uk[1]])
                        ui = uv_map[uk]

                        tri_refs.append([pi, ni, ui])
                    poly_indices.append(tri_refs)
                    total_exported_tris += 1

            b_entry["poly_mesh"] = {
                "normalized_uvs": True,
                "positions": positions,
                "normals": normals,
                "uvs": uvs,
                "polys": poly_indices,
            }
        bedrock_bones.append(b_entry)

    dims = mesh_obj.dimensions
    vw = round(max(dims.x, dims.y, 0.6) * 1.4, 2)
    vh = round(max(dims.z, 0.6) * 1.3, 2)

    geo_payload = {
        "format_version": "1.12.0",
        "minecraft:geometry": [
            {
                "description": {
                    "identifier": f"geometry.pokemon.{creature_id}",
                    "texture_width": tex_size,
                    "texture_height": tex_size,
                    "visible_bounds_width": vw,
                    "visible_bounds_height": vh,
                    "visible_bounds_offset": [0.0, round(vh * 0.5, 2), 0.0],
                },
                "bones": bedrock_bones,
            }
        ],
    }
    geo_out.parent.mkdir(parents=True, exist_ok=True)
    geo_out.write_text(json.dumps(geo_payload, separators=(",", ":")), encoding="utf-8")

    entity_payload = {
        "format_version": "1.10.0",
        "minecraft:client_entity": {
            "description": {
                "identifier": f"pokemon:{creature_id}",
                "materials": {"default": "entity_alphatest"},
                "textures": {
                    "default": f"textures/entity/pokemon/{creature_id}",
                    "shiny": f"textures/entity/pokemon/{creature_id}_shiny",
                },
                "geometry": {"default": f"geometry.pokemon.{creature_id}"},
                "animations": {
                    "idle": f"animation.{creature_id}.idle",
                    "walk": f"animation.{creature_id}.walk",
                    "run": f"animation.{creature_id}.run",
                    "attack": f"animation.{creature_id}.attack",
                },
                "scripts": {"animate": ["idle"]},
                "render_controllers": [f"controller.render.pokemon.{creature_id}"],
            }
        },
    }
    entity_out.parent.mkdir(parents=True, exist_ok=True)
    entity_out.write_text(json.dumps(entity_payload, indent=2), encoding="utf-8")

    rc_payload = {
        "format_version": "1.8.0",
        "render_controllers": {
            f"controller.render.pokemon.{creature_id}": {
                "arrays": {"textures": {"Array.variants": ["Texture.default", "Texture.shiny"]}},
                "geometry": "Geometry.default",
                "materials": [{"*": "Material.default"}],
                "textures": ["Array.variants[query.variant]"],
            }
        },
    }
    rc_out.parent.mkdir(parents=True, exist_ok=True)
    rc_out.write_text(json.dumps(rc_payload, indent=2), encoding="utf-8")

    if has_mer and tex_set_std_out and tex_set_shiny_out:
        for out_p, col_name in (
            (tex_set_std_out, creature_id),
            (tex_set_shiny_out, f"{creature_id}_shiny"),
        ):
            out_p.parent.mkdir(parents=True, exist_ok=True)
            ts = {
                "format_version": "1.16.100",
                "minecraft:texture_set": {
                    "color": col_name,
                    "metalness_emissive_roughness": f"{creature_id}_mer",
                },
            }
            out_p.write_text(json.dumps(ts, indent=2), encoding="utf-8")

    return {
        "geo_bytes": geo_out.stat().st_size,
        "exported_bones": len(bedrock_bones),
        "exported_triangles": total_exported_tris,
        "uses_cuboids": False,
        "uses_poly_mesh": True,
    }


# ---------------------------------------------------------------------------
# Studio Multi-Angle EEVEE Raw Frame Renderer (composited by Pillow script)
# ---------------------------------------------------------------------------

def render_raw_preview_views(
    creature_id: str,
    arm_obj: bpy.types.Object,
    mesh_obj: bpy.types.Object,
    shiny_tex_path: Path,
    preview_dir: Path,
    pose_action_name: str | None = None,
) -> dict[str, str]:
    preview_dir.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False

    world = bpy.data.worlds.new("StudioWorld")
    scene.world = world
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.14, 0.17, 0.23, 1.0)
    bg.inputs["Strength"].default_value = 0.90

    bbox = [mesh_obj.matrix_world @ Vector(c) for c in mesh_obj.bound_box]
    bmin = Vector((min(v.x for v in bbox), min(v.y for v in bbox), min(v.z for v in bbox)))
    bmax = Vector((max(v.x for v in bbox), max(v.y for v in bbox), max(v.z for v in bbox)))
    center = (bmin + bmax) * 0.5
    extent = bmax - bmin
    radius = max(extent.x, extent.y, extent.z) * 0.56
    cam_dist = max(radius * 3.10, 1.25)

    def add_light(name: str, loc: tuple[float, float, float], energy: float, color: tuple[float, float, float], size: float) -> bpy.types.Object:
        ld = bpy.data.lights.new(name, type="AREA")
        ld.energy = energy
        ld.color = color
        ld.size = size
        lo = bpy.data.objects.new(name, ld)
        scene.collection.objects.link(lo)
        lo.location = Vector(loc)
        lo.rotation_euler = (center - lo.location).to_track_quat("-Z", "Y").to_euler()
        return lo

    lights = [
        add_light("KeyLight", (center.x + cam_dist * 0.85, center.y - cam_dist * 1.10, center.z + cam_dist * 0.80), 210 * (cam_dist ** 1.3), (1.0, 0.97, 0.93), 2.5),
        add_light("FillLight", (center.x - cam_dist * 1.05, center.y - cam_dist * 0.70, center.z + cam_dist * 0.35), 95 * (cam_dist ** 1.3), (0.85, 0.92, 1.0), 3.0),
        add_light("RimLight", (center.x - cam_dist * 0.40, center.y + cam_dist * 1.15, center.z + cam_dist * 0.85), 145 * (cam_dist ** 1.3), (0.95, 0.97, 1.0), 2.2),
    ]

    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius * 1.85, depth=0.02, location=(center.x, center.y, bmin.z - 0.01))
    floor = bpy.context.active_object
    fmat = bpy.data.materials.new("FloorMat")
    fbsdf = fmat.node_tree.nodes.get("Principled BSDF")
    fbsdf.inputs["Base Color"].default_value = (0.10, 0.12, 0.17, 1.0)
    fbsdf.inputs["Roughness"].default_value = 0.88
    floor.data.materials.append(fmat)

    cam_data = bpy.data.cameras.new("StudioCam")
    cam_data.lens = 52.0
    cam_obj = bpy.data.objects.new("StudioCam", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj

    def snap(azim_deg: float, elev_deg: float, out_file: Path) -> str:
        az = math.radians(azim_deg)
        el = math.radians(elev_deg)
        cam_obj.location = Vector((
            center.x + math.sin(az) * math.cos(el) * cam_dist,
            center.y - math.cos(az) * math.cos(el) * cam_dist,
            center.z + math.sin(el) * cam_dist,
        ))
        cam_obj.rotation_euler = (center - cam_obj.location).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = str(out_file)
        bpy.ops.render.render(write_still=True)
        return str(out_file)

    out_views = {
        "front": snap(0.0, 10.0, preview_dir / f"_raw_{creature_id}_front.png"),
        "hero": snap(34.0, 14.0, preview_dir / f"_raw_{creature_id}_hero.png"),
        "side": snap(90.0, 10.0, preview_dir / f"_raw_{creature_id}_side.png"),
        "back": snap(180.0, 12.0, preview_dir / f"_raw_{creature_id}_back.png"),
    }

    # Shiny hero render (swap texture only!)
    mat = mesh_obj.data.materials[0]
    tex_node = mat.node_tree.nodes.get("BaseColorTex")
    orig_img = tex_node.image
    shiny_img = bpy.data.images.load(str(shiny_tex_path), check_existing=True)
    tex_node.image = shiny_img
    out_views["shiny"] = snap(34.0, 14.0, preview_dir / f"_raw_{creature_id}_shiny.png")
    tex_node.image = orig_img
    bpy.data.images.remove(shiny_img)

    # Action pose render
    act = bpy.data.actions.get(f"anim_{creature_id}_{pose_action_name}") if pose_action_name else None
    if act:
        arm_obj.animation_data.action = act
        scene.frame_set(12)
        out_views["pose"] = snap(-30.0, 16.0, preview_dir / f"_raw_{creature_id}_pose.png")
        arm_obj.animation_data.action = None
        for pb in arm_obj.pose.bones:
            pb.location = (0.0, 0.0, 0.0)
            pb.rotation_euler = (0.0, 0.0, 0.0)
            pb.scale = (1.0, 1.0, 1.0)
        scene.frame_set(1)
    else:
        out_views["pose"] = snap(-34.0, 14.0, preview_dir / f"_raw_{creature_id}_pose.png")

    for obj in lights + [floor, cam_obj]:
        bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.worlds.remove(world, do_unlink=True)
    return out_views


def save_master_and_copy_to_runtime(
    creature_id: str,
    blend_master_path: Path,
    base_tex_src: Path,
    shiny_tex_src: Path,
    mer_tex_src: Path | None,
    geo_src: Path,
    anim_src: Path,
    entity_src: Path,
    rc_src: Path,
    ts_std_src: Path | None,
    ts_shiny_src: Path | None,
) -> dict[str, Any]:
    blend_master_path.parent.mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(blend_master_path), compress=True)

    copies = [
        (geo_src, RUNTIME_RP / "models" / "entity" / f"{creature_id}.geo.json"),
        (anim_src, RUNTIME_RP / "animations" / f"{creature_id}.animation.json"),
        (entity_src, RUNTIME_RP / "entity" / f"{creature_id}.entity.json"),
        (rc_src, RUNTIME_RP / "render_controllers" / f"{creature_id}.render_controllers.json"),
        (base_tex_src, RUNTIME_RP / "textures" / "entity" / "pokemon" / f"{creature_id}.png"),
        (shiny_tex_src, RUNTIME_RP / "textures" / "entity" / "pokemon" / f"{creature_id}_shiny.png"),
    ]
    if mer_tex_src and mer_tex_src.exists():
        copies.append((mer_tex_src, RUNTIME_RP / "textures" / "entity" / "pokemon" / f"{creature_id}_mer.png"))
    if ts_std_src and ts_std_src.exists():
        copies.append((ts_std_src, RUNTIME_RP / "textures" / "entity" / "pokemon" / f"{creature_id}.texture_set.json"))
    if ts_shiny_src and ts_shiny_src.exists():
        copies.append((ts_shiny_src, RUNTIME_RP / "textures" / "entity" / "pokemon" / f"{creature_id}_shiny.texture_set.json"))

    for src, dst in copies:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

    return {"blend_bytes": blend_master_path.stat().st_size, "runtime_files": len(copies)}

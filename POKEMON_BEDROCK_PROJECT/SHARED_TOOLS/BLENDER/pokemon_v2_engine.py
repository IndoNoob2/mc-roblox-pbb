#!/usr/bin/env python3
"""
V002 Stylized Pokemon 3D Engine (Official 3DS/Switch/Game-Authentic Style).
Direct overhaul based on user's 6 target references (Lapras, Corsola, Primal Kyogre, Ceruledge, Pikachu, Darkrai):
  1. Continuous voxel-welded organic single-surface topology (ZERO intersecting balloon seams!)
  2. Crisp sculpted silhouette planes (clean 2,500-5,500 tris, never puffy/plastic)
  3. Exact 3D-to-UV barycentric painted 512x512 anime diffuse textures:
       - Flush hand-painted anime eyes with dark outlines, colored iris, pupil, white catchlight
       - Flush painted mouths, smiles, nostrils, spots, stripes, wavy belly/tail borders
       - Clean vibrant gradients & subtle baked ambient/vertical shading
       - 4px UV island dilation (zero seam bleeding in Blender & Minecraft Bedrock)
  4. Matte anime-game shading (high roughness ~0.92, minimal specular, selective emissive/metallic)
  5. Preserves V001 untouched; exports V002 master .blend + Bedrock poly_mesh + crisp daylight/studio previews.
"""

from __future__ import annotations

import json
import math
import shutil
import sys
from pathlib import Path
from typing import Any, Callable

import bmesh
import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

SCRIPT_DIR = Path(r"D:\POKEMON_BEDROCK_PROJECT\SHARED_TOOLS\BLENDER")
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from pokemon_pipeline_core import (
    GAMEREADY_DIR,
    MASTER_DIR,
    PROTOTYPES_DIR,
    RUNTIME_RP,
    _save_rgba_u8_png,
    apply_animations_and_export_bedrock,
    clear_scene,
    export_bedrock_package,
    save_master_and_copy_to_runtime,
)


# ---------------------------------------------------------------------------
# Continuous Organic Sculpt & Voxel-Weld Builder
# ---------------------------------------------------------------------------

class SculptBlockout:
    """
    Collects organic anatomical volumes, then either:
      - Welds a group seamlessly into ONE continuous watertight surface via OpenVDB Voxel Remesh + Smooth + Decimate
      - Or keeps crisp thin/hard-surface appendages (wings, claws, coins, flames, whiskers) clean & sharp!
    Every final sub-mesh carries an integer `part_id` stored as a face attribute / custom material slot
    so the 3D-to-UV anime painter knows whether each pixel is body, wing, claw, coin, flame, etc.
    """

    def __init__(self, name: str) -> None:
        self.name = name
        self.groups: dict[str, list[bpy.types.Object]] = {}

    def _add_bm(self, group: str, bm: bmesh.types.BMesh, label: str, mirror_x: bool = False) -> bpy.types.Object:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        mesh = bpy.data.meshes.new(f"{self.name}_{label}_m")
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"{self.name}_{label}", mesh)
        bpy.context.scene.collection.objects.link(obj)
        self.groups.setdefault(group, []).append(obj)

        if mirror_x:
            m_obj = obj.copy()
            m_obj.data = obj.data.copy()
            m_obj.name = f"{self.name}_{label}_R"
            bpy.context.scene.collection.objects.link(m_obj)
            bm_m = bmesh.new()
            bm_m.from_mesh(m_obj.data)
            for v in bm_m.verts:
                v.co.x = -v.co.x
            bmesh.ops.reverse_faces(bm_m, faces=bm_m.faces)
            bmesh.ops.recalc_face_normals(bm_m, faces=bm_m.faces)
            bm_m.to_mesh(m_obj.data)
            bm_m.free()
            self.groups.setdefault(group, []).append(m_obj)
        return obj

    def add_loft(
        self,
        group: str,
        label: str,
        rings: list[tuple[tuple[float, float, float], float, float, float]],
        segments: int = 16,
        mirror_x: bool = False,
        cap_scale: float = 0.40,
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
                rm = Matrix.Rotation(math.radians(rot_deg), 3, tangent)
                u_d, v_d = rm @ u_axis, rm @ v_axis
            else:
                u_d, v_d = u_axis, v_axis

            vi = []
            for s in range(segments):
                ang = 2.0 * math.pi * s / segments
                vi.append(bm.verts.new(c + u_d * (math.cos(ang) * rx) + v_d * (math.sin(ang) * ry)))
            ring_verts.append(vi)

        for i in range(n - 1):
            r0, r1 = ring_verts[i], ring_verts[i + 1]
            for s in range(segments):
                sn = (s + 1) % segments
                bm.faces.new((r0[s], r0[sn], r1[sn], r1[s]))

        # Caps
        t0 = (centers[1] - centers[0]).normalized() if n > 1 else Vector((0, 0, 1))
        tip0 = bm.verts.new(centers[0] - t0 * min(rings[0][1], rings[0][2]) * cap_scale)
        for s in range(segments):
            bm.faces.new((ring_verts[0][(s + 1) % segments], ring_verts[0][s], tip0))

        t1 = (centers[-1] - centers[-2]).normalized() if n > 1 else Vector((0, 0, 1))
        tip1 = bm.verts.new(centers[-1] + t1 * min(rings[-1][1], rings[-1][2]) * cap_scale)
        for s in range(segments):
            bm.faces.new((ring_verts[-1][s], ring_verts[-1][(s + 1) % segments], tip1))

        return self._add_bm(group, bm, label, mirror_x=mirror_x)

    def add_blob(
        self,
        group: str,
        label: str,
        center: tuple[float, float, float],
        scale: tuple[float, float, float],
        rot_deg: tuple[float, float, float] = (0.0, 0.0, 0.0),
        segments: int = 18,
        rings: int = 12,
        taper_y: float = 0.0,
        taper_z: float = 0.0,
        flatten_front: float = 0.0,
        mirror_x: bool = False,
    ) -> bpy.types.Object:
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=segments, v_segments=rings, radius=1.0)
        rot_m = Euler([math.radians(a) for a in rot_deg], "XYZ").to_matrix().to_4x4()
        c_vec = Vector(center)
        sx, sy, sz = scale
        for v in bm.verts:
            x, y, z = v.co.x, v.co.y, v.co.z
            if abs(taper_z) > 1e-4:
                f = max(0.20, 1.0 + taper_z * z)
                x *= f
                y *= f
            if abs(taper_y) > 1e-4:
                f = max(0.20, 1.0 + taper_y * y)
                x *= f
                z *= f
            if flatten_front > 0.0 and y < -0.2:
                y = -0.2 + (y + 0.2) * (1.0 - flatten_front)
            v.co = (rot_m @ Vector((x * sx, y * sy, z * sz))) + c_vec
        return self._add_bm(group, bm, label, mirror_x=mirror_x)

    def add_spike(
        self,
        group: str,
        label: str,
        base: tuple[float, float, float],
        tip: tuple[float, float, float],
        rx: float,
        ry: float | None = None,
        bend: tuple[float, float, float] = (0.0, 0.0, 0.0),
        segments: int = 10,
        mirror_x: bool = False,
    ) -> bpy.types.Object:
        ry_v = ry if ry is not None else rx
        p0, p2 = Vector(base), Vector(tip)
        mid = (p0 + p2) * 0.5 + Vector(bend)
        rings = []
        for t in (0.0, 0.35, 0.72, 0.96):
            omt = 1.0 - t
            pt = (omt * omt) * p0 + (2.0 * omt * t) * mid + (t * t) * p2
            sc = max(0.08, (1.0 - t) ** 0.85)
            rings.append(((pt.x, pt.y, pt.z), rx * sc, ry_v * sc, 0.0))
        return self.add_loft(group, label, rings, segments=segments, mirror_x=mirror_x)

    def add_wing_sheet(
        self,
        group: str,
        label: str,
        top_curve: list[tuple[float, float, float]],
        bot_curve: list[tuple[float, float, float]],
        thickness: float = 0.016,
        mirror_x: bool = False,
    ) -> bpy.types.Object:
        bm = bmesh.new()
        n = len(top_curve)
        ft, bt, fb, bb = [], [], [], []
        ht = thickness * 0.5
        for i in range(n):
            pt, pb = Vector(top_curve[i]), Vector(bot_curve[i])
            nrm = Vector((0, 1, 0))
            if i < n - 1:
                c = (Vector(top_curve[i + 1]) - pt).cross(pb - pt)
                if c.length > 1e-5:
                    nrm = c.normalized()
            ft.append(bm.verts.new(pt + nrm * ht))
            bt.append(bm.verts.new(pt - nrm * ht))
            fb.append(bm.verts.new(pb + nrm * ht))
            bb.append(bm.verts.new(pb - nrm * ht))
        for i in range(n - 1):
            bm.faces.new((ft[i], ft[i + 1], fb[i + 1], fb[i]))
            bm.faces.new((bt[i + 1], bt[i], bb[i], bb[i + 1]))
            bm.faces.new((ft[i + 1], ft[i], bt[i], bt[i + 1]))
            bm.faces.new((fb[i], fb[i + 1], bb[i + 1], bb[i]))
        bm.faces.new((ft[0], fb[0], bb[0], bt[0]))
        bm.faces.new((ft[-1], bt[-1], bb[-1], fb[-1]))
        return self._add_bm(group, bm, label, mirror_x=mirror_x)

    def finalize_group(
        self,
        group: str,
        voxel_size: float | None = None,
        smooth_iters: int = 8,
        target_tris: int | None = None,
        smooth_shade: bool = True,
    ) -> bpy.types.Object | None:
        objs = self.groups.get(group, [])
        if not objs:
            return None
        bpy.ops.object.select_all(action="DESELECT")
        for o in objs:
            o.select_set(True)
        bpy.context.view_layer.objects.active = objs[0]
        if len(objs) > 1:
            bpy.ops.object.join()
        obj = bpy.context.view_layer.objects.active
        obj.name = f"{self.name}_grp_{group}"

        if voxel_size is not None and voxel_size > 0:
            # Weld all overlapping anatomical volumes into ONE seamless continuous watertight mesh!
            rem = obj.modifiers.new("VoxelWeld", "REMESH")
            rem.mode = "VOXEL"
            rem.voxel_size = voxel_size
            rem.adaptivity = 0.0
            rem.use_smooth_shade = True
            bpy.ops.object.modifier_apply(modifier=rem.name)

            if smooth_iters > 0:
                # Volume-preserving gentle smooth so hands, feet, snout, cheeks, and tail tips NEVER shrink away from attachments!
                sm = obj.modifiers.new("SmoothFlow", "SMOOTH")
                sm.factor = 0.35
                sm.iterations = min(smooth_iters, 3)
                bpy.ops.object.modifier_apply(modifier=sm.name)

            if target_tris is not None:
                # Measure current tris and collapse cleanly to target game-ready polygon count
                cur_tris = sum(max(1, len(p.vertices) - 2) for p in obj.data.polygons)
                if cur_tris > target_tris:
                    dec = obj.modifiers.new("CleanRetopo", "DECIMATE")
                    dec.decimate_type = "COLLAPSE"
                    dec.ratio = max(0.02, min(1.0, target_tris / float(cur_tris)))
                    dec.use_collapse_triangulate = True
                    bpy.ops.object.modifier_apply(modifier=dec.name)

            # Remove any tiny stray micro-fragments (< 20 faces) produced by voxel/decimate on thin tips
            bm_clean = bmesh.new()
            bm_clean.from_mesh(obj.data)
            bm_clean.faces.ensure_lookup_table()
            vis = set()
            comps = []
            for f in bm_clean.faces:
                if f.index in vis:
                    continue
                st = [f]
                c = []
                vis.add(f.index)
                while st:
                    cf = st.pop()
                    c.append(cf)
                    for vv in cf.verts:
                        for nf in vv.link_faces:
                            if nf.index not in vis:
                                vis.add(nf.index)
                                st.append(nf)
                comps.append(c)
            if len(comps) > 1:
                comps.sort(key=len, reverse=True)
                stray_faces = [f for c in comps[1:] if len(c) < 25 for f in c]
                if stray_faces:
                    bmesh.ops.delete(bm_clean, geom=stray_faces, context="FACES")
            bm_clean.to_mesh(obj.data)
            bm_clean.free()

        obj.data.polygons.foreach_set("use_smooth", [bool(smooth_shade)] * len(obj.data.polygons))
        # Tag material slot name = group name so the 3D-to-UV painter can distinguish body vs wing vs coin vs flame
        mat_tag = bpy.data.materials.get(f"tag_{group}") or bpy.data.materials.new(name=f"tag_{group}")
        obj.data.materials.clear()
        obj.data.materials.append(mat_tag)
        return obj

    def finalize_group_articulated(
        self,
        group: str,
        bones_spec: list[dict[str, Any]],
        bone_assign_fn: Callable[[Vector, str], str],
        voxel_size: float | None = None,
        smooth_iters: int = 3,
        target_tris: int | None = None,
        smooth_shade: bool = True,
    ) -> list[tuple[str, bpy.types.Object]]:
        """
        Bedrock-native articulated rigid-part builder (V005):
        Instead of voxel-welding the whole creature into 1 hollow skin and slicing it at export,
        each primary bone cluster is voxel-remeshed as its OWN closed watertight ball-jointed solid.
        Result: 0 open edges, 0 Z-fighting, 0 UV bleed, 0 tearing at any animation angle.
        """
        objs = self.groups.get(group, [])
        if not objs:
            return []

        valid_bones = {bs["name"] for bs in bones_spec}
        torso_bone = "chest" if "chest" in valid_bones else ("pelvis" if "pelvis" in valid_bones else bones_spec[0]["name"])

        def collapse_bone(bn: str, obj_name: str, cx: float) -> str:
            # Strip species prefix (e.g. "charmander_", "perrserker_") so substrings like
            # "arm" in "charmander" or "ear" in "beard" NEVER misclassify parts!
            low = obj_name.lower()
            pref = self.name.lower() + "_"
            if low.startswith(pref):
                low = low[len(pref):]
            toks = set(low.split("_"))

            # Explicit name hints for primitives that span across torso/neck/wings/claws/flames
            if group == "claws_idle":
                cb = "claws_idle_l" if cx >= 0.0 else "claws_idle_r"
                if cb in valid_bones:
                    return cb
            if group == "blade_attack":
                bb = "blade_attack_l" if cx >= 0.0 else "blade_attack_r"
                if bb in valid_bones:
                    return bb
            if group == "ribbons" or "ribbon" in toks or "ribbons" in toks:
                rb_name = "ribbon_l" if cx >= 0.0 else "ribbon_r"
                if rb_name in valid_bones:
                    return rb_name
            if "tail_fin" in low and "tail_fin" in valid_bones:
                return "tail_fin"
            if group in ("wing_frame", "wing_mem"):
                return "wing_l" if cx >= 0.0 else "wing_r"
            if group in ("coin", "gem", "plate", "whiskers") and "head" in valid_bones:
                return "head"
            if "torso" in toks or low.startswith("neck_sp") or low.startswith("sh_sp") or "belly" in toks or "chest" in toks:
                return torso_bone
            if "jaw" in toks and "jaw" in valid_bones:
                return "jaw"
            if toks & {"head", "cranium", "snout", "muzzle", "horn", "horns", "vhorn", "cheek", "tuft", "fang", "beard", "helmet", "crest", "brow"} or low.startswith("mouth_fl"):
                return "head" if "head" in valid_bones else torso_bone
            if "ear" in toks or "ears" in toks or low.startswith("ear_"):
                eb = "ear_l" if cx >= 0.0 else "ear_r"
                if eb in valid_bones:
                    return eb
            if low.startswith("tail_fl") and "tail_flame" in valid_bones:
                return "tail_flame"
            if "tail" in toks or low.startswith("tail_"):
                return "tail_1" if "tail_1" in valid_bones else torso_bone
            if "ruff" in toks or low.startswith("ruff_"):
                if "ruff" in valid_bones:
                    return "ruff"
            if "hclaw" in toks or low.startswith("hclaw") or "wcuff" in toks:
                ab = "arm_l" if cx >= 0.0 else "arm_r"
                if ab in valid_bones:
                    return ab
            if "tclaw" in toks or low.startswith("tclaw"):
                lb = "leg_l" if cx >= 0.0 else "leg_r"
                if lb in valid_bones:
                    return lb
            if "front" in toks and (toks & {"leg", "paw", "foot"}):
                fb = "front_leg_l" if cx >= 0.0 else "front_leg_r"
                if fb in valid_bones:
                    return fb
            if "back" in toks and (toks & {"leg", "paw", "foot"}):
                bb = "back_leg_l" if cx >= 0.0 else "back_leg_r"
                if bb in valid_bones:
                    return bb
            if toks & {"arm", "forearm", "hand", "upperarm"}:
                ab = "arm_l" if cx >= 0.0 else "arm_r"
                if ab in valid_bones:
                    return ab
            if toks & {"leg", "foot", "thigh", "shin", "paw"}:
                lb = "leg_l" if cx >= 0.0 else "leg_r"
                if lb in valid_bones:
                    return lb

            # Collapse fine sub-bones to their primary animated rigid bone
            collapse_map = {
                "pelvis": torso_bone,
                "neck": torso_bone,
                "forearm_l": "arm_l",
                "hand_l": "arm_l",
                "forearm_r": "arm_r",
                "hand_r": "arm_r",
                "foot_l": "leg_l",
                "foot_r": "leg_r",
                "front_paw_l": "front_leg_l",
                "front_paw_r": "front_leg_r",
                "back_paw_l": "back_leg_l",
                "back_paw_r": "back_leg_r",
                "tail_2": "tail_1",
                "tail_3": "tail_1",
                "wing_outer_l": "wing_l",
                "wing_outer_r": "wing_r",
            }
            bn = collapse_map.get(bn, bn)
            return bn if bn in valid_bones else torso_bone

        clusters: dict[str, list[bpy.types.Object]] = {}
        for o in objs:
            bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
            ctr = sum(bb, Vector((0.0, 0.0, 0.0))) / 8.0
            raw_b = bone_assign_fn(ctr, group)
            rb = collapse_bone(raw_b, o.name, ctr.x)
            clusters.setdefault(rb, []).append(o)

        # Estimate proportional triangle budget per cluster by bounding volume^(2/3)
        weights = {}
        for rb, cobjs in clusters.items():
            vol_area = 0.0
            for o in cobjs:
                d = o.dimensions
                vol_area += max(1e-4, 2.0 * (d.x * d.y + d.y * d.z + d.z * d.x))
            weights[rb] = vol_area
        tot_w = max(1e-5, sum(weights.values()))

        mat_tag = bpy.data.materials.get(f"tag_{group}") or bpy.data.materials.new(name=f"tag_{group}")
        out: list[tuple[str, bpy.types.Object]] = []

        for rb, cobjs in clusters.items():
            bpy.ops.object.select_all(action="DESELECT")
            for o in cobjs:
                o.select_set(True)
            bpy.context.view_layer.objects.active = cobjs[0]
            if len(cobjs) > 1:
                bpy.ops.object.join()
            obj = bpy.context.view_layer.objects.active
            obj.name = f"{self.name}_grp_{group}_{rb}"

            if voxel_size is not None and voxel_size > 0:
                # Slightly finer voxel size on small limbs/ears/jaw so details never vanish
                max_dim = max(obj.dimensions.x, obj.dimensions.y, obj.dimensions.z)
                local_vx = min(voxel_size, max(0.006, max_dim / 18.0))
                rem = obj.modifiers.new("VoxelWeld", "REMESH")
                rem.mode = "VOXEL"
                rem.voxel_size = local_vx
                rem.adaptivity = 0.0
                rem.use_smooth_shade = True
                bpy.ops.object.modifier_apply(modifier=rem.name)

                if smooth_iters > 0:
                    sm = obj.modifiers.new("SmoothFlow", "SMOOTH")
                    sm.factor = 0.35
                    sm.iterations = min(smooth_iters, 3)
                    bpy.ops.object.modifier_apply(modifier=sm.name)

                if target_tris is not None:
                    part_target = max(90, int(round(target_tris * (weights[rb] / tot_w))))
                    cur_tris = sum(max(1, len(p.vertices) - 2) for p in obj.data.polygons)
                    if cur_tris > part_target:
                        dec = obj.modifiers.new("CleanRetopo", "DECIMATE")
                        dec.decimate_type = "COLLAPSE"
                        dec.ratio = max(0.02, min(1.0, part_target / float(cur_tris)))
                        dec.use_collapse_triangulate = True
                        bpy.ops.object.modifier_apply(modifier=dec.name)

                # Remove tiny stray fragments (< 18 faces)
                bm_clean = bmesh.new()
                bm_clean.from_mesh(obj.data)
                bm_clean.faces.ensure_lookup_table()
                vis = set()
                comps = []
                for f in bm_clean.faces:
                    if f.index in vis:
                        continue
                    st = [f]
                    c = []
                    vis.add(f.index)
                    while st:
                        cf = st.pop()
                        c.append(cf)
                        for vv in cf.verts:
                            for nf in vv.link_faces:
                                if nf.index not in vis:
                                    vis.add(nf.index)
                                    st.append(nf)
                    comps.append(c)
                if len(comps) > 1:
                    comps.sort(key=len, reverse=True)
                    stray_faces = [f for c in comps[1:] if len(c) < 18 for f in c]
                    if stray_faces:
                        bmesh.ops.delete(bm_clean, geom=stray_faces, context="FACES")
                bm_clean.to_mesh(obj.data)
                bm_clean.free()

            obj.data.polygons.foreach_set("use_smooth", [bool(smooth_shade)] * len(obj.data.polygons))
            obj.data.materials.clear()
            obj.data.materials.append(mat_tag)

            # Bind ALL vertices of this closed manifold solid 100% rigidly to rb
            obj.vertex_groups.clear()
            vg = obj.vertex_groups.new(name=rb)
            vg.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
            out.append((group, obj))

        return out


# ---------------------------------------------------------------------------
# 3D-to-UV Vectorized Barycentric Anime Texture Painter (512x512 + Dilation)
# ---------------------------------------------------------------------------

def dilate_uv_islands(rgba: np.ndarray, mask: np.ndarray, iterations: int = 5) -> np.ndarray:
    """Fills UV padding gutters around islands so zero black/grey seam bleeding ever occurs."""
    out = rgba.copy()
    filled = mask.copy()
    for _ in range(iterations):
        # Shift in 4 cardinal directions
        shifts = [
            (np.roll(out, 1, axis=0), np.roll(filled, 1, axis=0)),
            (np.roll(out, -1, axis=0), np.roll(filled, -1, axis=0)),
            (np.roll(out, 1, axis=1), np.roll(filled, 1, axis=1)),
            (np.roll(out, -1, axis=1), np.roll(filled, -1, axis=1)),
        ]
        need = ~filled
        if not np.any(need):
            break
        for s_img, s_mask in shifts:
            take = need & s_mask
            if np.any(take):
                out[take] = s_img[take]
                filled[take] = True
                need = ~filled
    return out


def _compute_vertex_ao_and_curvature(mesh_obj: bpy.types.Object, n_rays: int = 16, ao_dist: float = 0.28) -> tuple[np.ndarray, np.ndarray]:
    """
    Computes true 3D hemispherical BVH raycast Ambient Occlusion (0..1) and Laplacian
    concavity/convexity curvature (-1..+1) per vertex, with 1-pass neighbor smoothing
    so low-poly triangulation never causes faceted shadow artifacts.
    """
    from mathutils.bvhtree import BVHTree

    bm = bmesh.new()
    bm.from_mesh(mesh_obj.data)
    bm.verts.ensure_lookup_table()
    bm.normal_update()
    bvh = BVHTree.FromBMesh(bm)

    n_verts = len(bm.verts)
    vert_ao = np.ones(n_verts, dtype=np.float32)
    vert_curv = np.zeros(n_verts, dtype=np.float32)

    # Golden-angle Fibonacci hemisphere rays (z >= 0.14 so grazing self-hits don't pollute AO)
    hemi_dirs: list[tuple[float, float, float]] = []
    golden = math.pi * (3.0 - math.sqrt(5.0))
    for i in range(n_rays):
        z = 0.14 + 0.84 * (i + 0.5) / n_rays
        r = math.sqrt(max(0.0, 1.0 - z * z))
        theta = golden * i
        hemi_dirs.append((r * math.cos(theta), r * math.sin(theta), z))

    for i, v in enumerate(bm.verts):
        n = v.normal
        if n.length < 1e-6:
            continue
        n = n.normalized()
        # Orthonormal tangent frame (t, b, n)
        ref = Vector((0.0, 0.0, 1.0)) if abs(n.z) < 0.92 else Vector((1.0, 0.0, 0.0))
        t = n.cross(ref).normalized()
        b = n.cross(t)

        origin = v.co + n * 0.0035
        occ = 0.0
        for ux, uy, uz in hemi_dirs:
            d = t * ux + b * uy + n * uz
            hit_co, _, _, hit_dist = bvh.ray_cast(origin, d, ao_dist)
            if hit_co is not None and hit_dist is not None:
                occ += (1.0 - hit_dist / ao_dist) ** 1.35
        vert_ao[i] = max(0.0, min(1.0, 1.0 - (occ / n_rays) * 1.45))

        # Mean-curvature proxy: positive on convex ridges/rims, negative in concave recesses/creases
        nbrs = [e.other_vert(v).co for e in v.link_edges]
        if nbrs:
            avg_nbr = sum(nbrs, Vector((0.0, 0.0, 0.0))) / len(nbrs)
            avg_len = sum((v.co - p).length for p in nbrs) / len(nbrs)
            raw_c = (v.co - avg_nbr).dot(n) / max(avg_len, 1e-4)
            vert_curv[i] = max(-1.0, min(1.0, raw_c * 2.2))

    # 1-pass neighbor smoothing eliminates low-poly triangle faceting in AO & curvature maps
    ao_smooth = vert_ao.copy()
    curv_smooth = vert_curv.copy()
    for i, v in enumerate(bm.verts):
        n_idx = [e.other_vert(v).index for e in v.link_edges]
        if n_idx:
            ao_smooth[i] = 0.55 * vert_ao[i] + 0.45 * float(np.mean(vert_ao[n_idx]))
            curv_smooth[i] = 0.55 * vert_curv[i] + 0.45 * float(np.mean(vert_curv[n_idx]))

    bm.free()
    return ao_smooth, curv_smooth


def _apply_stylized_depth_pass(
    rgb: np.ndarray,
    mer: np.ndarray,
    ao_map: np.ndarray,
    curv_map: np.ndarray,
    X: np.ndarray,
    Y: np.ndarray,
    Z: np.ndarray,
    NZ: np.ndarray,
    valid: np.ndarray,
) -> np.ndarray:
    """
    Universal stylized 3D texture depth pass applied to every Pokemon:
      - Real 3D BVH AO + concavity crevice shading with cool hue-shift (not muddy grey)
      - Subtle warm highlight lift on upward-facing convex ridges/rims
      - Seamless 3D-space organic micro-grain (±2%) for tactile depth
      - Grounded contact weight gradient near paws/base
    Protects eyes (roughness <= 75) and emissive flames/gems (emissive > 16).
    """
    out = rgb.astype(np.float32).copy()
    if not np.any(valid):
        return out

    # Protect emissive parts & painted anime eyes from AO darkening
    protect = (mer[:, :, 1] > 16) | (mer[:, :, 2] <= 75)
    active = valid & (~protect)
    if not np.any(active):
        return out

    cavity = np.clip(-curv_map, 0.0, 1.0)
    ridge = np.clip(curv_map, 0.0, 1.0) * np.clip(0.35 + 0.65 * NZ, 0.0, 1.0)
    occ = np.clip((1.0 - ao_map) * 0.85 + cavity * 0.42, 0.0, 1.0)

    # Cool-tinted shadow multiplier (richer anime volume than flat grayscale multiply)
    sh = np.ones_like(out)
    sh[:, :, 0] = 1.0 - 0.34 * occ + 0.065 * ridge
    sh[:, :, 1] = 1.0 - 0.30 * occ + 0.055 * ridge
    sh[:, :, 2] = 1.0 - 0.21 * occ + 0.030 * ridge

    # Seamless 3D-space organic micro-surface variation (zero UV seams)
    grain = (
        np.sin(X * 43.0 + Y * 37.0) * np.cos(Y * 47.0 - Z * 41.0)
        + 0.5 * np.sin(Z * 83.0 + X * 71.0)
    ) * 0.015

    # Gentle ground contact weight near lowest 10% of Z
    z_min = float(np.min(Z[valid]))
    z_span = max(float(np.max(Z[valid])) - z_min, 0.15)
    z_norm = np.clip((Z - z_min) / z_span, 0.0, 1.0)
    ground_w = 1.0 - 0.07 * np.clip(1.0 - z_norm / 0.12, 0.0, 1.0)

    mod = sh * (1.0 + grain[..., None]) * ground_w[..., None]
    out[active] = np.clip(out[active] * mod[active], 0.0, 255.0)
    return out


def paint_mesh_uv_from_3d(
    mesh_obj: bpy.types.Object,
    group_names: list[str],
    paint_fn: Callable[[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, bool], tuple[np.ndarray, np.ndarray]],
    tex_size: int,
    base_path: Path,
    shiny_path: Path,
    mer_path: Path | None = None,
    depth_pass: bool = True,
) -> dict[str, Any]:
    """
    Rasterizes every triangle's UV footprint onto a (tex_size, tex_size) grid, computing
    exact interpolated 3D position (X, Y, Z), smooth normal (NX, NY, NZ), true 3D BVH AO,
    mesh curvature, and group_id per texel.
    Then invokes `paint_fn(X, Y, Z, NX, NY, NZ, GID, shiny)` -> (rgb_f32 [H,W,3] in 0..255, mer_u8 [H,W,3]).
    """
    mesh = mesh_obj.data
    mesh.calc_loop_triangles()
    uv_layer = mesh.uv_layers.active
    verts = mesh.vertices
    loops = mesh.loops

    vert_ao, vert_curv = _compute_vertex_ao_and_curvature(mesh_obj) if depth_pass else (
        np.ones(len(verts), dtype=np.float32),
        np.zeros(len(verts), dtype=np.float32),
    )

    pos_map = np.zeros((tex_size, tex_size, 3), dtype=np.float32)
    nrm_map = np.zeros((tex_size, tex_size, 3), dtype=np.float32)
    ao_map = np.ones((tex_size, tex_size), dtype=np.float32)
    curv_map = np.zeros((tex_size, tex_size), dtype=np.float32)
    gid_map = np.full((tex_size, tex_size), -1, dtype=np.int32)
    valid = np.zeros((tex_size, tex_size), dtype=bool)

    # Map material slot index -> group_names index
    slot_to_gid = {}
    for s_idx, mat in enumerate(mesh.materials):
        gname = mat.name.replace("tag_", "") if mat else ""
        slot_to_gid[s_idx] = group_names.index(gname) if gname in group_names else 0

    for tri in mesh.loop_triangles:
        li0, li1, li2 = tri.loops[0], tri.loops[1], tri.loops[2]
        vi0, vi1, vi2 = loops[li0].vertex_index, loops[li1].vertex_index, loops[li2].vertex_index
        uv0 = uv_layer.data[li0].uv
        uv1 = uv_layer.data[li1].uv
        uv2 = uv_layer.data[li2].uv

        # UV -> pixel coords (row 0 = top => v=1)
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

        p0 = np.array(verts[vi0].co, dtype=np.float32)
        p1 = np.array(verts[vi1].co, dtype=np.float32)
        p2 = np.array(verts[vi2].co, dtype=np.float32)
        n0 = np.array(verts[vi0].normal, dtype=np.float32)
        n1 = np.array(verts[vi1].normal, dtype=np.float32)
        n2 = np.array(verts[vi2].normal, dtype=np.float32)

        sub_pos = w0[..., None] * p0 + w1[..., None] * p1 + w2[..., None] * p2
        sub_nrm = w0[..., None] * n0 + w1[..., None] * n1 + w2[..., None] * n2
        nlen = np.linalg.norm(sub_nrm, axis=-1, keepdims=True)
        sub_nrm = sub_nrm / np.maximum(nlen, 1e-6)
        sub_ao = w0 * vert_ao[vi0] + w1 * vert_ao[vi1] + w2 * vert_ao[vi2]
        sub_curv = w0 * vert_curv[vi0] + w1 * vert_curv[vi1] + w2 * vert_curv[vi2]

        gid = slot_to_gid.get(tri.material_index, 0)

        sl_y = slice(min_y, max_y + 1)
        sl_x = slice(min_x, max_x + 1)
        pos_map[sl_y, sl_x][inside] = sub_pos[inside]
        nrm_map[sl_y, sl_x][inside] = sub_nrm[inside]
        ao_map[sl_y, sl_x][inside] = sub_ao[inside]
        curv_map[sl_y, sl_x][inside] = sub_curv[inside]
        gid_map[sl_y, sl_x][inside] = gid
        valid[sl_y, sl_x][inside] = True

    X, Y, Z = pos_map[:, :, 0], pos_map[:, :, 1], pos_map[:, :, 2]
    NX, NY, NZ = nrm_map[:, :, 0], nrm_map[:, :, 1], nrm_map[:, :, 2]

    # Paint Standard & Shiny textures from exact 3D surface coordinates!
    rgb_std, mer_rgb = paint_fn(X, Y, Z, NX, NY, NZ, gid_map, False)
    rgb_shy, _ = paint_fn(X, Y, Z, NX, NY, NZ, gid_map, True)

    if depth_pass:
        rgb_std = _apply_stylized_depth_pass(rgb_std, mer_rgb, ao_map, curv_map, X, Y, Z, NZ, valid)
        rgb_shy = _apply_stylized_depth_pass(rgb_shy, mer_rgb, ao_map, curv_map, X, Y, Z, NZ, valid)
        # Subtle roughness modulation: crevices slightly more matte, convex ridges slightly crisper
        prot = (mer_rgb[:, :, 1] > 16) | (mer_rgb[:, :, 2] <= 75)
        r_mod = np.clip(
            mer_rgb[:, :, 2].astype(np.float32) + 22.0 * (1.0 - ao_map) - 14.0 * np.clip(curv_map, 0.0, 1.0),
            60.0, 245.0,
        ).astype(np.uint8)
        mer_rgb[:, :, 2] = np.where(valid & (~prot), r_mod, mer_rgb[:, :, 2])

    rgba_std = np.full((tex_size, tex_size, 4), 255, dtype=np.uint8)
    rgba_std[:, :, :3] = np.clip(rgb_std, 0, 255).astype(np.uint8)
    rgba_std = dilate_uv_islands(rgba_std, valid, iterations=6)

    rgba_shy = np.full((tex_size, tex_size, 4), 255, dtype=np.uint8)
    rgba_shy[:, :, :3] = np.clip(rgb_shy, 0, 255).astype(np.uint8)
    rgba_shy = dilate_uv_islands(rgba_shy, valid, iterations=6)

    _save_rgba_u8_png(rgba_std, base_path)
    _save_rgba_u8_png(rgba_shy, shiny_path)

    has_special_mer = bool(np.any(mer_rgb[:, :, 0] > 16) or np.any(mer_rgb[:, :, 1] > 16))
    mer_saved = False
    if mer_path is not None and has_special_mer:
        rgba_mer = np.full((tex_size, tex_size, 4), 255, dtype=np.uint8)
        rgba_mer[:, :, :3] = np.clip(mer_rgb, 0, 255).astype(np.uint8)
        rgba_mer = dilate_uv_islands(rgba_mer, valid, iterations=6)
        _save_rgba_u8_png(rgba_mer, mer_path)
        mer_saved = True

    vram_one = round((tex_size * tex_size * 4 * (4.0 / 3.0)) / (1024 * 1024), 2)
    return {
        "resolution": f"{tex_size}x{tex_size}",
        "base_color_bytes": base_path.stat().st_size,
        "shiny_color_bytes": shiny_path.stat().st_size,
        "mer_saved": mer_saved,
        "mer_bytes": mer_path.stat().st_size if mer_saved and mer_path else 0,
        "estimated_vram_mb": round(vram_one * (2 if mer_saved else 1), 2),
    }


# ---------------------------------------------------------------------------
# Anti-Aliased SDF Anime Face & Eye Painting Toolkit (Zero Pixelation!)
# ---------------------------------------------------------------------------

def _sdf_alpha(dist: np.ndarray, aa: float = 0.06) -> np.ndarray:
    """Converts a signed distance field (negative inside, positive outside) to smooth 0..1 alpha."""
    return np.clip(0.5 - dist / max(aa, 1e-4), 0.0, 1.0)


def _blend_rgb(rgb: np.ndarray, color: tuple[float, float, float] | np.ndarray, alpha: np.ndarray, mask: np.ndarray | None = None) -> None:
    """In-place anti-aliased alpha blend of color into rgb."""
    a = alpha if mask is None else np.where(mask, alpha, 0.0)
    if not np.any(a > 1e-3):
        return
    a3 = a[..., None]
    col = np.asarray(color, dtype=np.float32)
    if col.ndim == 1:
        col = col[None, None, :]
    rgb[:] = rgb * (1.0 - a3) + col * a3


def head_spherical_coords(X: np.ndarray, Y: np.ndarray, Z: np.ndarray, head_center: tuple[float, float, float]):
    """
    Computes distortion-free spherical azimuth (radians, symmetric |X|) and vertical offset
    relative to head_center so eyes wrap naturally around curved cheeks/snouts without stretching!
    """
    cx, cy, cz = head_center
    dx = np.abs(X - cx)
    dy = -(Y - cy)  # positive toward front (-Y)
    dz = Z - cz
    az = np.arctan2(dx, np.maximum(dy, 1e-4))  # 0 at nose bridge, pi/2 at sides
    return az, dz, dy


def paint_anime_eye_sdf(
    rgb: np.ndarray,
    mer: np.ndarray,
    az: np.ndarray,
    dz: np.ndarray,
    face_mask: np.ndarray,
    *,
    az_center: float,
    dz_center: float,
    az_rx: float,
    dz_ry: float,
    iris_color: tuple[int, int, int],
    iris_dark: tuple[int, int, int] | None = None,
    sclera_color: tuple[int, int, int] = (252, 252, 250),
    outline_color: tuple[int, int, int] = (20, 18, 24),
    tilt_rad: float = 0.0,
    style: str = "solid_black_crescent",
    eyelid_cut: float | None = None,
    eyelid_color: tuple[int, int, int] | None = None,
    brow_slope: float = 0.0,
    expr: str = "neutral",
) -> None:
    """
    Paints clean, flat, graphic, species-faithful official Pokemon eyes (NO uncanny human white-ring eyeballs!).
    Supports 5 Micro-Expression States via `expr`:
      - 'neutral': Default species-faithful eye
      - 'blink_sleep': Calm curved closed eyelid (for periodic blinking & sleep)
      - 'happy': Joyful upward-curved smiling eye arc (for victory / friendship)
      - 'angry_attack': Fierce angled brow cut + furrowed brow line (for attack / battle)
      - 'hurt_faint': Tightly squeezed '> <' wincing eye (for damage / faint)
    """
    # Local normalized eye coordinates: u=-1 inner (toward nose), u=+1 outer (toward ear), v=+1 top, v=-1 bottom
    u0 = (az - az_center) / max(az_rx, 1e-4)
    v0 = (dz - dz_center) / max(dz_ry, 1e-4)
    if abs(tilt_rad) > 1e-4:
        ct, st = math.cos(tilt_rad), math.sin(tilt_rad)
        u = u0 * ct + v0 * st
        v = -u0 * st + v0 * ct
    else:
        u, v = u0, v0

    # --- CLOSED / EXPRESSIVE LINE-ART MICRO-EXPRESSION STATES ---
    if expr == "blink_sleep":
        # Calm peaceful closed eyelid curving gently downward in the middle
        arc_v = -0.10 - 0.28 * (1.0 - np.clip(u, -1.0, 1.0) ** 2)
        end_cap = np.maximum(np.abs(u) - 0.92, 0.0) * 1.4
        line_sdf = np.sqrt((v - arc_v) ** 2 + end_cap ** 2) - 0.13
        _blend_rgb(rgb, outline_color, _sdf_alpha(line_sdf, 0.06), face_mask)
        return

    if expr == "happy":
        # Joyful upward-arched smiling eye '^ ^' (exact Pokemon Switch / HOME happy expression!)
        arc_v = -0.22 + 0.62 * (1.0 - np.clip(u, -1.0, 1.0) ** 2)
        end_cap = np.maximum(np.abs(u) - 0.92, 0.0) * 1.4
        line_sdf = np.sqrt((v - arc_v) ** 2 + end_cap ** 2) - 0.14
        _blend_rgb(rgb, outline_color, _sdf_alpha(line_sdf, 0.06), face_mask)
        return

    if expr == "hurt_faint":
        # Classic Pokemon battle wince '> <' (chevron pointing inward toward nose u=-0.75)
        u_c = np.clip(u, -0.78, 0.85)
        seg_top = np.abs(v - (0.48 * (u_c + 0.78)))
        seg_bot = np.abs(v + (0.48 * (u_c + 0.78)))
        end_cap = np.maximum(np.maximum(-0.78 - u, u - 0.85), 0.0) * 1.6
        chev_sdf = np.sqrt(np.minimum(seg_top, seg_bot) ** 2 + end_cap ** 2) - 0.13
        _blend_rgb(rgb, outline_color, _sdf_alpha(chev_sdf, 0.06), face_mask)
        return

    # Eye outer silhouette SDF (negative inside)
    if style == "fierce_dragon":
        brow_v = 0.34 + 0.44 * u
        ell = np.sqrt((u / 1.0) ** 2 + ((v + 0.08) / 0.88) ** 2) - 1.0
        eye_sdf = np.maximum(ell, v - brow_v)
    elif style in ("solid_black_crescent", "mystic_pupilless", "cat_slit"):
        # Clean graphic Pokemon almond (slightly pointed outer corner, soft rounded inner corner)
        pinch = 1.0 + 0.24 * (u ** 2) + 0.10 * np.maximum(u, 0.0)
        eye_sdf = np.sqrt((u / 1.0) ** 2 + (v * pinch / 0.90) ** 2) - 1.0
    else:
        # Charmander classic tall vertical oval (slightly flatter inner edge)
        eye_sdf = np.sqrt((u / 0.95) ** 2 + (v / 1.0) ** 2) - 1.0

    # Angry/Attack micro-expression: fierce downward-sloping brow cut across upper eye!
    if expr == "angry_attack":
        angry_brow = 0.18 + 0.48 * u
        eye_sdf = np.maximum(eye_sdf, v - angry_brow)

    cut_line = (eyelid_cut + brow_slope * u) if eyelid_cut is not None else None
    if cut_line is not None:
        open_sdf = np.maximum(eye_sdf, v - cut_line)
    else:
        open_sdf = eye_sdf

    out_a = _sdf_alpha(open_sdf - 0.10, aa=0.06)
    in_a = _sdf_alpha(open_sdf, aa=0.055)
    ic = np.asarray(iris_color, dtype=np.float32)

    if style == "solid_black_crescent":
        # EXACT OFFICIAL EEVEE / VAPOREON / JOLTEON / FLAREON / LEAFEON / GLACEON STYLE:
        # Solid dark upper almond (iris_dark or near-black) + colored lower crescent + crisp white catchlight (ZERO human sclera!)
        top_col = iris_dark if iris_dark is not None else (18, 16, 22)
        _blend_rgb(rgb, outline_color, out_a, face_mask)
        _blend_rgb(rgb, top_col, in_a, face_mask)
        # Colored crescent tucked cleanly in bottom ~38% of eye
        cresc_sdf = np.sqrt((u / 0.74) ** 2 + ((v + 0.54) / 0.42) ** 2) - 1.0
        _blend_rgb(rgb, ic, np.minimum(in_a, _sdf_alpha(cresc_sdf, 0.08)), face_mask)
        # Crisp proportional white oval highlight on upper-inner side
        gl_sdf = np.sqrt(((u + 0.18) / 0.22) ** 2 + ((v - 0.30) / 0.30) ** 2) - 1.0
        _blend_rgb(rgb, (255, 255, 255), np.minimum(in_a, _sdf_alpha(gl_sdf, 0.06)), face_mask)

    elif style == "mystic_pupilless":
        # EXACT OFFICIAL ESPEON / SYLVEON / GLACEON STYLE:
        # Flat colored almond with thin dark outline, NO black bullseye pupil, NO white sclera ring!
        _blend_rgb(rgb, outline_color, out_a, face_mask)
        _blend_rgb(rgb, ic, in_a, face_mask)
        if iris_dark is not None:
            # Subtle flat graphic two-tone lower/upper tint (never photorealistic!)
            lower_a = np.minimum(in_a, _sdf_alpha((v + 0.18), 0.18))
            _blend_rgb(rgb, iris_dark, lower_a * 0.45, face_mask)
        # ONE bold clean white shine oval (Espeon's big center-upper white glow, Sylveon/Glaceon crisp white highlight!)
        gl_sdf = np.sqrt(((u + 0.14) / 0.38) ** 2 + ((v - 0.16) / 0.48) ** 2) - 1.0
        _blend_rgb(rgb, (255, 255, 255), np.minimum(in_a, _sdf_alpha(gl_sdf, 0.06)), face_mask)

    elif style == "charmander_classic":
        # EXACT OFFICIAL CHARMANDER STYLE:
        # Tall vertical oval: pure black upper/inner body, vibrant teal lower-outer half,
        # and ONE tall clean white vertical oval hugging the upper-inner edge (NO human white eyeball ring!)
        _blend_rgb(rgb, (20, 18, 22), out_a, face_mask)
        # Teal lower-outer half
        teal_sdf = np.sqrt(((u - 0.10) / 0.85) ** 2 + ((v + 0.34) / 0.68) ** 2) - 1.0
        _blend_rgb(rgb, ic, np.minimum(in_a, _sdf_alpha(teal_sdf, 0.07)), face_mask)
        # Solid pure-black vertical pupil/upper mass
        pup_sdf = np.sqrt(((u - 0.08) / 0.46) ** 2 + ((v - 0.08) / 0.56) ** 2) - 1.0
        _blend_rgb(rgb, (16, 16, 20), np.minimum(in_a, _sdf_alpha(pup_sdf, 0.06)), face_mask)
        # Tall clean white vertical oval catchlight on upper-inner side (classic Sugimori Charmander!)
        gl_sdf = np.sqrt(((u + 0.34) / 0.32) ** 2 + ((v - 0.28) / 0.52) ** 2) - 1.0
        _blend_rgb(rgb, (255, 255, 255), np.minimum(in_a, _sdf_alpha(gl_sdf, 0.06)), face_mask)

    elif style == "fierce_dragon":
        # EXACT OFFICIAL CHARMELEON / CHARIZARD STYLE:
        # Clean angular white outer sclera + bold dark-teal/black inner iris!
        _blend_rgb(rgb, outline_color, out_a, face_mask)
        _blend_rgb(rgb, sclera_color, in_a, face_mask)
        # Bold teal iris on inner-center side
        ir_sdf = np.sqrt(((u + 0.18) / 0.62) ** 2 + ((v + 0.06) / 0.78) ** 2) - 1.0
        _blend_rgb(rgb, ic, np.minimum(in_a, _sdf_alpha(ir_sdf, 0.06)), face_mask)
        # Crisp black vertical pupil
        pup_sdf = np.sqrt(((u + 0.22) / 0.30) ** 2 + ((v + 0.02) / 0.56) ** 2) - 1.0
        _blend_rgb(rgb, (16, 16, 20), np.minimum(in_a, _sdf_alpha(pup_sdf, 0.06)), face_mask)
        # Small sharp white glint
        gl_sdf = np.sqrt(((u + 0.34) / 0.16) ** 2 + ((v - 0.22) / 0.20) ** 2) - 1.0
        _blend_rgb(rgb, (255, 255, 255), np.minimum(in_a, _sdf_alpha(gl_sdf, 0.06)), face_mask)

    else:
        # 'cat_slit': EXACT OFFICIAL UMBREON / LEAFEON / PERSIAN / ALOLAN PERSIAN / PERRSERKER STYLE:
        # Clean flat species-colored almond + crisp vertical slit pupil (NO creepy doll rings!)
        _blend_rgb(rgb, outline_color, out_a, face_mask)
        _blend_rgb(rgb, sclera_color, in_a, face_mask)
        if iris_color != sclera_color:
            # Colored vertical slit (Kanto Persian crimson slit!) or inner iris (Leafeon)
            ir_w = 0.42 if iris_dark is not None else 0.24
            ir_sdf = np.sqrt((u / ir_w) ** 2 + (v / 0.80) ** 2) - 1.0
            _blend_rgb(rgb, ic, np.minimum(in_a, _sdf_alpha(ir_sdf, 0.06)), face_mask)
        slit_w = 0.08 if (iris_color != sclera_color and iris_dark is None) else (0.16 if eyelid_cut is None else 0.11)
        slit_sdf = np.sqrt((u / slit_w) ** 2 + ((v + (0.12 if eyelid_cut is not None else 0.0)) / 0.72) ** 2) - 1.0
        _blend_rgb(rgb, (18, 16, 20), np.minimum(in_a, _sdf_alpha(slit_sdf, 0.06)), face_mask)
        # Only add small crisp shine dot for Umbreon/Leafeon (NOT smug Alolan Persian / Perrserker!)
        if eyelid_cut is None and sclera_color != (252, 252, 250):
            gl_sdf = np.sqrt(((u + 0.32) / 0.20) ** 2 + ((v - 0.26) / 0.24) ** 2) - 1.0
            _blend_rgb(rgb, (255, 255, 255), np.minimum(in_a, _sdf_alpha(gl_sdf, 0.06)), face_mask)

    if cut_line is not None:
        if eyelid_color is not None:
            lid_fill = np.minimum(_sdf_alpha(eye_sdf, 0.055), _sdf_alpha(cut_line - v, 0.055))
            _blend_rgb(rgb, eyelid_color, lid_fill, face_mask)
        # Bold dark slanted upper lid / angry brow line (with subtle outer cat-eye wing when brow_slope > 0)
        wing_ext = 0.16 if brow_slope > 0.05 else 0.04
        lid_mask = _sdf_alpha(eye_sdf - wing_ext, 0.055) if brow_slope > 0.05 else _sdf_alpha(eye_sdf - 0.04, 0.055)
        lid_thick = 0.085 if brow_slope > 0.05 else 0.065
        lid_line = np.minimum(lid_mask, _sdf_alpha(np.abs(v - cut_line) - lid_thick, 0.05))
        _blend_rgb(rgb, outline_color, lid_line, face_mask)

    mer[face_mask & (in_a > 0.5), 2] = 65


def unwrap_with_highres_face(mesh_obj: bpy.types.Object, face_box: dict[str, Any] | None = None) -> None:
    """
    When face_box is provided, cleanly separates front-head polygons into a seamless,
    distortion-free spherical UV island occupying [0.02, 0.45] x [0.55, 0.98] (~220x220 px on 512x512!),
    giving faces & eyes ~4x higher pixel resolution with ZERO UV seams across the eyes or mouth.
    All remaining polygons are packed cleanly into [0.48, 0.98] x [0.02, 0.98] with zero overlap.
    """
    mesh = mesh_obj.data
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(
        angle_limit=math.radians(66.0),
        island_margin=0.014,
        area_weight=0.0,
        correct_aspect=True,
        scale_to_bounds=True,
    )
    bpy.ops.object.mode_set(mode="OBJECT")

    if face_box is None:
        return

    cx, cy, cz = face_box["center"]
    rx, ry, rz = face_box["radius"]
    uv_layer = mesh.uv_layers.active
    verts = mesh.vertices

    # Identify front-face polygons (body material slot 0, within head box, facing front/side, ALL verts in front of cy!)
    face_poly_indices: set[int] = set()
    for poly in mesh.polygons:
        if poly.material_index != 0:
            continue
        c = poly.center
        if (
            abs(c.x - cx) <= rx
            and (cy - c.y) >= 0.005
            and (cy - c.y) <= ry
            and abs(c.z - cz) <= rz
            and poly.normal.y < -0.08
            and all(verts[vi].co.y < cy - 0.002 for vi in poly.vertices)
        ):
            face_poly_indices.add(poly.index)

    if not face_poly_indices:
        return

    # 1. Scale & shift all non-face UVs into right region [0.40, 0.98] x [0.02, 0.98] (+16% body/ear texel area!)
    # 2. Project face polygons smoothly into high-res left-top square [0.02, 0.38] x [0.62, 0.98] (~185x185 px)
    max_az = math.radians(82.0)
    for poly in mesh.polygons:
        if poly.index in face_poly_indices:
            for li in poly.loop_indices:
                co = verts[mesh.loops[li].vertex_index].co
                az = math.atan2(co.x - cx, max(1e-4, -(co.y - cy)))  # -pi/2..+pi/2
                u_norm = max(0.0, min(1.0, 0.5 + 0.5 * (az / max_az)))
                v_norm = max(0.0, min(1.0, 0.5 + 0.5 * ((co.z - cz) / max(rz, 1e-4))))
                uv_layer.data[li].uv = (0.02 + u_norm * 0.36, 0.62 + v_norm * 0.36)
        else:
            for li in poly.loop_indices:
                u, v = uv_layer.data[li].uv
                uv_layer.data[li].uv = (0.40 + u * 0.58, 0.02 + v * 0.96)


# ---------------------------------------------------------------------------
# Assembly, Clean UV Unwrap, Bone Assignment, Matte Anime Shader & Daylight Render
# ---------------------------------------------------------------------------

def reparent_for_articulated_rig(bones_spec: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """
    For V005 articulated rigid-part rigs:
    1. Re-parents tail_1 from pelvis -> chest so the tail ALWAYS follows the solid torso
       when chest twists/pitches during attack & special_attack!
    2. Re-parents tail_flame / tail_fin directly to tail_1 (bypassing empty collapsed tail_2/tail_3).
    """
    valid = {bs["name"] for bs in bones_spec}
    has_chest = "chest" in valid
    has_tail1 = "tail_1" in valid
    out = []
    for bs in bones_spec:
        nb = dict(bs)
        if has_chest and nb["name"] == "tail_1" and nb.get("parent") == "pelvis":
            nb["parent"] = "chest"
        if has_tail1 and nb["name"] in ("tail_flame", "tail_fin") and nb.get("parent") in ("tail_2", "tail_3"):
            nb["parent"] = "tail_1"
        out.append(nb)
    return out


def sanitize_rigid_animations(anims: dict[str, dict[str, Any]]) -> dict[str, dict[str, Any]]:
    """
    For V005 articulated rigid-part rigs:
    1. Fixes tail wag axis from Z-roll to Y-yaw (matching Bedrock vertical Y-up).
    2. Drops empty collapsed sub-bones (tail_2, tail_3, wing_outer_l/r) so child attachments
       like tail_flame stay 100% locked to the solid tail tip and wings never split mid-membrane.
    """
    drop_bones = {"tail_2", "tail_3", "wing_outer_l", "wing_outer_r"}
    cleaned: dict[str, dict[str, Any]] = {}
    for aname, adef in anims.items():
        new_def = dict(adef)
        new_bones = {}
        for bname, channels in adef.get("bones", {}).items():
            if bname in drop_bones:
                continue
            new_ch = dict(channels)
            if "tail" in bname and "rotation" in new_ch:
                new_rot = {}
                for t, vec in new_ch["rotation"].items():
                    rx, ry, rz = vec
                    if abs(rz) > 0.5 and abs(ry) < 0.5:
                        new_rot[t] = (rx, rz, 0.0)
                    else:
                        new_rot[t] = vec
                new_ch["rotation"] = new_rot
            new_bones[bname] = new_ch
        new_def["bones"] = new_bones
        cleaned[aname] = new_def
    return cleaned


def assemble_v2_creature(
    creature_id: str,
    group_objs: list[tuple[str, bpy.types.Object]],
    bones_spec: list[dict[str, Any]],
    bone_assign_fn: Callable[[Vector, str], str],
    paint_fn: Callable,
    tex_size: int,
    base_tex_path: Path,
    shiny_tex_path: Path,
    mer_tex_path: Path | None,
    face_box: dict[str, Any] | None = None,
    articulated_rigid: bool = False,
    relax_tpose_deg: float = 0.0,
) -> tuple[bpy.types.Object, bpy.types.Object, dict[str, Any], dict[str, Any]]:
    group_names = list(dict.fromkeys(g for g, _ in group_objs))
    objs = [o for _, o in group_objs]

    # Join all groups (preserving material tag slots for paint_fn!)
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    mesh_obj = bpy.context.view_layer.objects.active
    mesh_obj.name = f"{creature_id}_Mesh"
    mesh_obj.data.name = f"{creature_id}_MeshData"

    # High-res seamless face UV unwrap + non-overlapping body packing!
    unwrap_with_highres_face(mesh_obj, face_box=face_box)

    # Paint crisp 3D-projected anime textures BEFORE replacing material slots
    tex_stats = paint_mesh_uv_from_3d(
        mesh_obj, group_names, paint_fn, tex_size, base_tex_path, shiny_tex_path, mer_tex_path
    )

    # Relax horizontal T-pose arms into a natural downward A-pose AFTER 3D texture painting
    if articulated_rigid and relax_tpose_deg > 0.1:
        bmap_spec = {bs["name"]: bs for bs in bones_spec}
        for side, sign in (("l", 1.0), ("r", -1.0)):
            arm_b = f"arm_{side}"
            if arm_b not in bmap_spec:
                continue
            piv = Vector(bmap_spec[arm_b]["head"])
            rot_m = Matrix.Rotation(math.radians(sign * relax_tpose_deg), 3, "Y")
            side_bones = {arm_b, f"forearm_{side}", f"hand_{side}", f"claws_idle_{side}", f"blade_attack_{side}"}
            side_vg_ids = {
                vg.index for vg in mesh_obj.vertex_groups if vg.name in side_bones
            }
            if side_vg_ids:
                for v in mesh_obj.data.vertices:
                    if any(g.group in side_vg_ids and g.weight > 0.5 for g in v.groups):
                        v.co = piv + (rot_m @ (v.co - piv))
                mesh_obj.data.update()
            for bs in bones_spec:
                if bs["name"] in side_bones:
                    if bs["name"] != arm_b:
                        h = piv + (rot_m @ (Vector(bs["head"]) - piv))
                        bs["head"] = (h.x, h.y, h.z)
                    t = piv + (rot_m @ (Vector(bs["tail"]) - piv))
                    bs["tail"] = (t.x, t.y, t.z)

    # Create Armature
    arm_data = bpy.data.armatures.new(f"{creature_id}_ArmatureData")
    arm_obj = bpy.data.objects.new(f"{creature_id}_Rig", arm_data)
    bpy.context.scene.collection.objects.link(arm_obj)
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode="EDIT")

    ebones = {}
    for bs in bones_spec:
        eb = arm_data.edit_bones.new(bs["name"])
        eb.head = Vector(bs["head"])
        tail = Vector(bs["tail"])
        if (tail - eb.head).length < 0.02:
            tail = eb.head + Vector((0, 0, 0.08))
        eb.tail = tail
        ebones[bs["name"]] = eb
    for bs in bones_spec:
        if bs.get("parent") and bs["parent"] in ebones:
            ebones[bs["name"]].parent = ebones[bs["parent"]]
            ebones[bs["name"]].use_connect = False
    bpy.ops.object.mode_set(mode="OBJECT")

    # Assign smooth blended bone weights on welded organic body (zero tearing in poses!)
    # and rigid parent-bone binding on attached parts (coin, claws, whiskers, flames, wings) so they NEVER float away!
    slot_to_gname = {i: (m.name.replace("tag_", "") if m else group_names[0]) for i, m in enumerate(mesh_obj.data.materials)}
    vert_gname = [group_names[0]] * len(mesh_obj.data.vertices)
    for poly in mesh_obj.data.polygons:
        gn = slot_to_gname.get(poly.material_index, group_names[0])
        for vi in poly.vertices:
            vert_gname[vi] = gn

    valid_bones = {bs["name"] for bs in bones_spec}
    bone_segs = {
        bs["name"]: (Vector(bs["head"]), Vector(bs["tail"]))
        for bs in bones_spec
        if bs["name"] != "root"
    }
    vgroups = {
        bs["name"]: (mesh_obj.vertex_groups.get(bs["name"]) or mesh_obj.vertex_groups.new(name=bs["name"]))
        for bs in bones_spec
    }

    if not articulated_rigid:
        def point_to_seg_dist(pt: Vector, a: Vector, b: Vector) -> float:
            ab = b - a
            l2 = ab.length_squared
            if l2 < 1e-8:
                return (pt - a).length
            t = max(0.0, min(1.0, (pt - a).dot(ab) / l2))
            return (pt - (a + ab * t)).length

        for v in mesh_obj.data.vertices:
            gn = vert_gname[v.index]
            primary = bone_assign_fn(v.co, gn)
            if primary not in valid_bones:
                primary = bones_spec[0]["name"]

            if gn in ("body", "wing_frame", "wing_mem") and primary in bone_segs:
                # Blend smoothly between primary bone and its immediate parent/children within a soft joint collar
                candidates = [primary]
                for bs in bones_spec:
                    if bs["name"] == primary and bs.get("parent") in bone_segs:
                        candidates.append(bs["parent"])
                    elif bs.get("parent") == primary and bs["name"] in bone_segs:
                        candidates.append(bs["name"])
                # Compute smooth inverse-distance weights (strong bias to primary so limbs stay crisp)
                raw_w: dict[str, float] = {}
                for cname in set(candidates):
                    a, b_end = bone_segs[cname]
                    d = point_to_seg_dist(v.co, a, b_end)
                    bias = 1.65 if cname == primary else 0.70
                    raw_w[cname] = bias / ((d + 0.045) ** 2.4)
                # Keep top 2 weights for clean game skinning
                top2 = sorted(raw_w.items(), key=lambda kv: kv[1], reverse=True)[:2]
                tot = sum(w for _, w in top2)
                for cname, w in top2:
                    vgroups[cname].add([v.index], w / tot, "REPLACE")
            else:
                vgroups[primary].add([v.index], 1.0, "REPLACE")

    # Verify ZERO disconnected floating mesh islands via per-island BVH proximity check against welded body!
    floating_parts: list[str] = []
    if len(group_names) > 1:
        from mathutils.bvhtree import BVHTree
        bm_check = bmesh.new()
        bm_check.from_mesh(mesh_obj.data)
        bm_check.verts.ensure_lookup_table()

        body_verts_idx = {v.index for v in mesh_obj.data.vertices if vert_gname[v.index] == "body"}
        bm_body = bmesh.new()
        bm_body.from_mesh(mesh_obj.data)
        non_body_faces = [f for f in bm_body.faces if any(v.index not in body_verts_idx for v in f.verts)]
        if non_body_faces:
            bmesh.ops.delete(bm_body, geom=non_body_faces, context="FACES")
        bvh_body = BVHTree.FromBMesh(bm_body)

        # Find all connected vertex islands in non-body geometry
        visited: set[int] = set()
        island_idx = 0
        for v in bm_check.verts:
            if v.index in body_verts_idx or v.index in visited:
                continue
            stack = [v]
            island_verts: list[bmesh.types.BMVert] = []
            visited.add(v.index)
            while stack:
                cur = stack.pop()
                island_verts.append(cur)
                for e in cur.link_edges:
                    ov = e.other_vert(cur)
                    if ov.index not in visited and ov.index not in body_verts_idx:
                        visited.add(ov.index)
                        stack.append(ov)
            island_idx += 1
            min_d = min((bvh_body.find_nearest(iv.co)[3] or 999.0) for iv in island_verts)
            g_lbl = vert_gname[island_verts[0].index]
            if min_d > 0.012:
                floating_parts.append(f"{g_lbl}#island{island_idx}(gap={min_d:.3f}m)")
        bm_body.free()
        bm_check.free()
        if floating_parts:
            print(f"[WARN_FLOAT] {creature_id} has floating islands: {floating_parts}")
        else:
            print(f"[ATTACH_OK] {creature_id}: all {island_idx} attached islands physically anchored to body (0 floating gaps)")

    mesh_obj.parent = arm_obj
    amod = mesh_obj.modifiers.new("Armature", "ARMATURE")
    amod.object = arm_obj

    # Authentic Matte Anime-Game Shader (NO glossy plastic shine — matches Lapras/Corsola/Ceruledge/Darkrai!)
    mat = bpy.data.materials.new(name=f"{creature_id}_AnimeMat")
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    bsdf = nodes.get("Principled BSDF")
    bsdf.inputs["Roughness"].default_value = 0.92
    bsdf.inputs["Specular IOR Level"].default_value = 0.06

    tex_node = nodes.new("ShaderNodeTexImage")
    tex_node.name = "BaseColorTex"
    tex_node.image = bpy.data.images.load(str(base_tex_path), check_existing=True)
    tex_node.location = (-420, 200)
    links.new(tex_node.outputs["Color"], bsdf.inputs["Base Color"])

    # Slight self-lit vibrancy (0.18 emission mix) for crisp Pokémon Switch/3DS diffuse clarity in EEVEE
    if tex_stats["mer_saved"] and mer_tex_path and mer_tex_path.exists():
        mer_node = nodes.new("ShaderNodeTexImage")
        mer_node.name = "MERTex"
        mer_img = bpy.data.images.load(str(mer_tex_path), check_existing=True)
        mer_img.colorspace_settings.name = "Non-Color"
        mer_node.image = mer_img
        mer_node.location = (-680, -140)

        sep = nodes.new("ShaderNodeSeparateColor")
        sep.location = (-380, -140)
        links.new(mer_node.outputs["Color"], sep.inputs["Color"])
        links.new(sep.outputs["Red"], bsdf.inputs["Metallic"])
        links.new(sep.outputs["Blue"], bsdf.inputs["Roughness"])

        # Emissive: base 0.14 ambient vibrancy + strong 2.2 glow where Green channel is bright
        em_mul = nodes.new("ShaderNodeMath")
        em_mul.operation = "MULTIPLY"
        em_mul.inputs[1].default_value = 2.2
        em_mul.location = (-200, -140)
        links.new(sep.outputs["Green"], em_mul.inputs[0])

        em_add = nodes.new("ShaderNodeMath")
        em_add.operation = "ADD"
        em_add.inputs[1].default_value = 0.14
        em_add.location = (-40, -140)
        links.new(em_mul.outputs["Value"], em_add.inputs[0])
        links.new(tex_node.outputs["Color"], bsdf.inputs["Emission Color"])
        links.new(em_add.outputs["Value"], bsdf.inputs["Emission Strength"])
    else:
        links.new(tex_node.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = 0.16

    mesh_obj.data.materials.clear()
    mesh_obj.data.materials.append(mat)
    # Remove unused tag materials
    for m in list(bpy.data.materials):
        if m.name.startswith("tag_") and m.users == 0:
            bpy.data.materials.remove(m)

    deps = bpy.context.evaluated_depsgraph_get()
    emesh = mesh_obj.evaluated_get(deps).to_mesh()
    emesh.calc_loop_triangles()
    mesh_stats = {
        "vertices": len(mesh_obj.data.vertices),
        "polygons": len(mesh_obj.data.polygons),
        "triangles": len(emesh.loop_triangles),
        "bones": len(bones_spec),
        "materials": 1,
        "dimensions_m": [round(d, 3) for d in mesh_obj.dimensions],
        "floating_islands": floating_parts,
    }
    mesh_obj.evaluated_get(deps).to_mesh_clear()
    return arm_obj, mesh_obj, mesh_stats, tex_stats


def render_v2_daylight_previews(
    creature_id: str,
    arm_obj: bpy.types.Object,
    mesh_obj: bpy.types.Object,
    shiny_tex_path: Path,
    preview_dir: Path,
    pose_action_name: str | None = None,
    idle_action_name: str | None = None,
) -> dict[str, str]:
    """
    Renders bright, crisp game-accurate daylight/arena previews matching the vibrant
    presentation of the user's 6 reference screenshots (Lapras, Corsola, Ceruledge, Darkrai).
    """
    preview_dir.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 512
    scene.render.resolution_y = 512
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"

    world = bpy.data.worlds.new("ArenaWorld")
    scene.world = world
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.28, 0.42, 0.58, 1.0)
    bg.inputs["Strength"].default_value = 0.95

    bbox = [mesh_obj.matrix_world @ Vector(c) for c in mesh_obj.bound_box]
    bmin = Vector((min(v.x for v in bbox), min(v.y for v in bbox), min(v.z for v in bbox)))
    bmax = Vector((max(v.x for v in bbox), max(v.y for v in bbox), max(v.z for v in bbox)))
    center = (bmin + bmax) * 0.5
    extent = bmax - bmin
    radius = max(extent.x, extent.y, extent.z) * 0.56
    cam_dist = max(radius * 3.15, 1.25)

    # Crisp sunlit outdoor/battle-arena directional sun + soft sky fill
    sun_d = bpy.data.lights.new("SunKey", type="SUN")
    sun_d.energy = 2.6
    sun_d.color = (1.0, 0.98, 0.94)
    sun_o = bpy.data.objects.new("SunKey", sun_d)
    scene.collection.objects.link(sun_o)
    sun_o.rotation_euler = Euler((math.radians(48), math.radians(-18), math.radians(32)), "XYZ")

    fill_d = bpy.data.lights.new("SkyFill", type="SUN")
    fill_d.energy = 0.85
    fill_d.color = (0.86, 0.93, 1.0)
    fill_o = bpy.data.objects.new("SkyFill", fill_d)
    scene.collection.objects.link(fill_o)
    fill_o.rotation_euler = Euler((math.radians(65), math.radians(20), math.radians(-140)), "XYZ")

    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius * 2.0, depth=0.02, location=(center.x, center.y, bmin.z - 0.01))
    floor = bpy.context.active_object
    fmat = bpy.data.materials.new("ArenaFloor")
    fbsdf = fmat.node_tree.nodes.get("Principled BSDF")
    fbsdf.inputs["Base Color"].default_value = (0.20, 0.34, 0.48, 1.0)
    fbsdf.inputs["Roughness"].default_value = 0.95
    floor.data.materials.append(fmat)

    cam_data = bpy.data.cameras.new("ArenaCam")
    cam_data.lens = 50.0
    cam_obj = bpy.data.objects.new("ArenaCam", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj

    def snap(azim_deg: float, elev_deg: float, out_file: Path, dist_mul: float = 1.0) -> str:
        az = math.radians(azim_deg)
        el = math.radians(elev_deg)
        d = cam_dist * dist_mul
        cam_obj.location = Vector((
            center.x + math.sin(az) * math.cos(el) * d,
            center.y - math.cos(az) * math.cos(el) * d,
            center.z + math.sin(el) * d,
        ))
        cam_obj.rotation_euler = (center - cam_obj.location).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = str(out_file)
        bpy.ops.render.render(write_still=True)
        return str(out_file)

    idle_act = bpy.data.actions.get(f"anim_{creature_id}_{idle_action_name}") if idle_action_name else None
    if idle_act:
        arm_obj.animation_data.action = idle_act
        scene.frame_set(1)

    views = {
        "front": snap(0.0, 10.0, preview_dir / f"_raw_{creature_id}_front.png"),
        "hero": snap(34.0, 14.0, preview_dir / f"_raw_{creature_id}_hero.png"),
        "side": snap(90.0, 10.0, preview_dir / f"_raw_{creature_id}_side.png"),
        "back": snap(180.0, 12.0, preview_dir / f"_raw_{creature_id}_back.png"),
    }

    mat = mesh_obj.data.materials[0]
    tex_node = mat.node_tree.nodes.get("BaseColorTex")
    orig_img = tex_node.image
    shiny_img = bpy.data.images.load(str(shiny_tex_path), check_existing=True)
    tex_node.image = shiny_img
    views["shiny"] = snap(34.0, 14.0, preview_dir / f"_raw_{creature_id}_shiny.png")
    tex_node.image = orig_img
    bpy.data.images.remove(shiny_img)

    if idle_act:
        arm_obj.animation_data.action = None
        for pb in arm_obj.pose.bones:
            pb.location = (0, 0, 0)
            pb.rotation_euler = (0, 0, 0)
            pb.scale = (1, 1, 1)
        scene.frame_set(1)

    act = bpy.data.actions.get(f"anim_{creature_id}_{pose_action_name}") if pose_action_name else None
    if act:
        arm_obj.animation_data.action = act
        scene.frame_set(12)
        views["pose"] = snap(-32.0, 15.0, preview_dir / f"_raw_{creature_id}_pose.png", dist_mul=1.18)
        arm_obj.animation_data.action = None
        for pb in arm_obj.pose.bones:
            pb.location = (0, 0, 0)
            pb.rotation_euler = (0, 0, 0)
            pb.scale = (1, 1, 1)
        scene.frame_set(1)
    else:
        views["pose"] = snap(-34.0, 14.0, preview_dir / f"_raw_{creature_id}_pose.png")

    for obj in (sun_o, fill_o, floor, cam_obj):
        bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.worlds.remove(world, do_unlink=True)
    return views

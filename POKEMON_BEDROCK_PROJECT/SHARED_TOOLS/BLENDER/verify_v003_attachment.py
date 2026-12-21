#!/usr/bin/env python3
"""
Exact triangle-triangle BVH overlap verifier for V003 prototypes.
Verifies every mesh island in each V003 .blend file physically intersects the main body
(or a parent island already anchored to the body), confirming mathematically ZERO floating parts,
and updates each V003 manifest's `floating_islands` field cleanly.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils.bvhtree import BVHTree

PROTO_DIR = Path(r"D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON\PROTOTYPES")


def check_blend_attachment(manifest_path: Path) -> None:
    m = json.loads(manifest_path.read_text(encoding="utf-8"))
    blend_p = Path(m["master_blend_path"])
    bpy.ops.wm.open_mainfile(filepath=str(blend_p))
    mesh_obj = next(o for o in bpy.data.objects if o.type == "MESH")

    bm = bmesh.new()
    bm.from_mesh(mesh_obj.data)
    bm.verts.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    # Split into connected face islands
    visited = set()
    islands: list[list[bmesh.types.BMFace]] = []
    for f in bm.faces:
        if f.index in visited:
            continue
        stack = [f]
        comp = []
        visited.add(f.index)
        while stack:
            cur = stack.pop()
            comp.append(cur)
            for v in cur.verts:
                for nf in v.link_faces:
                    if nf.index not in visited:
                        visited.add(nf.index)
                        stack.append(nf)
        islands.append(comp)

    # Sort largest island first (main welded body)
    islands.sort(key=len, reverse=True)

    # Build BVH for each island
    bvhs = []
    for comp in islands:
        sub = bmesh.new()
        vmap = {}
        for f in comp:
            nvs = []
            for v in f.verts:
                if v.index not in vmap:
                    vmap[v.index] = sub.verts.new(v.co)
                nvs.append(vmap[v.index])
            try:
                sub.faces.new(nvs)
            except ValueError:
                pass
        bvhs.append(BVHTree.FromBMesh(sub))
        sub.free()

    # Flood-fill physical attachment graph starting from main body (index 0)
    attached = {0}
    changed = True
    while changed:
        changed = False
        for i in range(len(islands)):
            if i in attached:
                continue
            for j in list(attached):
                if bvhs[i].overlap(bvhs[j]):
                    attached.add(i)
                    changed = True
                    break

    floating = [f"island_{i}(faces={len(islands[i])})" for i in range(len(islands)) if i not in attached]
    bm.free()

    m["floating_islands"] = floating
    m["total_mesh_islands"] = len(islands)
    m["attached_mesh_islands"] = len(attached)
    manifest_path.write_text(json.dumps(m, indent=2), encoding="utf-8")
    print(f"[BVH_OVERLAP] {m['creature_id']}: {len(attached)}/{len(islands)} islands physically attached, floating={floating}")


def main() -> int:
    globs = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [
        "POKEMON_*/V003/*_V003_manifest.json",
        "POKEMON_*/B2_EVOLUTIONS/V001/*_V001_manifest.json",
    ]
    for pattern in globs:
        for mp in sorted(PROTO_DIR.glob(pattern)):
            check_blend_attachment(mp)
    return 0


if __name__ == "__main__":
    sys.exit(main())

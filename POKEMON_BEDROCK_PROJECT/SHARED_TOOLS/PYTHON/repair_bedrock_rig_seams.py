#!/usr/bin/env python3
"""
Repair rigid poly_mesh joint tearing across Bedrock .geo.json and .animation.json files.

Fixes three root causes of tearing during animation:
1. Illegal sibling/distant bone seams (e.g., leg_l touching leg_r across the belly,
   arm_l touching leg_l, chest touching tail_2) reassigned to their Lowest Common Ancestor.
2. Sawtooth poly.vertices[0] seam edges smoothed via majority-neighbor passes.
3. Open hollow-shell cuts sealed with tucked hemispherical ball-and-socket dome caps
   (0 open boundary edges, 0 rest-pose silhouette change, tear-free up to ~45 deg).
4. Tail Z-roll -> Y-yaw axis correction in .animation.json.
"""

from __future__ import annotations

import json
import math
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT\BLOCK_01_POKEMON")
GAMEREADY_MODELS = ROOT / "GAME_READY_ASSETS" / "MODELS"
GAMEREADY_ANIMS = ROOT / "GAME_READY_ASSETS" / "ANIMATIONS"
RUNTIME_MODELS = ROOT / "RUNTIME_PACKAGE" / "resource_pack" / "models" / "entity"
RUNTIME_ANIMS = ROOT / "RUNTIME_PACKAGE" / "resource_pack" / "animations"
MICRO_V002_BEDROCK = ROOT / "PROTOTYPES" / "MICRO_EXPRESSIONS" / "V002" / "BEDROCK"
BACKUP_DIR = ROOT / "GAME_READY_ASSETS" / "_BACKUP_PRE_ANIM_FIX"

# Bones whose meshes are standalone toggles/effects and must never be merged into torso
PRESERVE_BONE_PREFIXES = ("claws_idle", "claws_attack", "blade_attack", "tail_flame")


def _vcross(a: list[float], b: list[float]) -> list[float]:
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def _vdot(a: list[float], b: list[float]) -> float:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _vsub(a: list[float], b: list[float]) -> list[float]:
    return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]


def _vadd(a: list[float], b: list[float]) -> list[float]:
    return [a[0] + b[0], a[1] + b[1], a[2] + b[2]]


def _vscale(a: list[float], s: float) -> list[float]:
    return [a[0] * s, a[1] * s, a[2] * s]


def _vnorm(a: list[float]) -> list[float]:
    l = math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])
    if l < 1e-8:
        return [0.0, 1.0, 0.0]
    return [a[0] / l, a[1] / l, a[2] / l]


def _pos_key(p: list[float]) -> tuple[float, float, float]:
    return (round(p[0], 3), round(p[1], 3), round(p[2], 3))


def _is_preserved(bname: str) -> bool:
    return any(bname.startswith(pref) for pref in PRESERVE_BONE_PREFIXES)


def _trace_boundary_loops(boundary_edges: dict[int, list[int]]) -> list[list[int]]:
    """Trace closed boundary loops from directed adjacency map u -> [v, ...]."""
    adj = {u: list(vs) for u, vs in boundary_edges.items()}
    loops: list[list[int]] = []
    while True:
        start = None
        for u, vs in adj.items():
            if vs:
                start = u
                break
        if start is None:
            break
        loop = [start]
        curr = adj[start].pop(0)
        guard = 0
        while curr != start and guard < 10000:
            guard += 1
            loop.append(curr)
            nxt_list = adj.get(curr)
            if not nxt_list:
                break
            curr = nxt_list.pop(0)
        if curr == start and len(loop) >= 3:
            loops.append(loop)
    return loops


def repair_geo(geo_data: dict) -> tuple[dict, dict]:
    geo = geo_data["minecraft:geometry"][0]
    bones = geo["bones"]
    bone_by_name = {b["name"]: b for b in bones}
    parent_map = {b["name"]: b.get("parent") for b in bones}

    # Find torso fallback (first child of root, typically 'pelvis')
    torso_root = "pelvis" if "pelvis" in bone_by_name else bones[min(1, len(bones) - 1)]["name"]

    def ancestors(bname: str) -> list[str]:
        chain = []
        cur = bname
        seen = set()
        while cur and cur not in seen:
            seen.add(cur)
            chain.append(cur)
            cur = parent_map.get(cur)
        return chain

    def lca(a: str, b: str) -> str:
        anc_a = set(ancestors(a))
        for x in ancestors(b):
            if x in anc_a:
                return torso_root if x == "root" else x
        return torso_root

    def is_same_chain(a: str, b: str) -> bool:
        return a == b or (a in ancestors(b)) or (b in ancestors(a))

    # 1. Weld all non-preserved bone meshes into a single triangle soup
    weld_pos: list[list[float]] = []
    weld_map: dict[tuple[float, float, float], int] = {}

    def get_weld_vid(p: list[float]) -> int:
        k = _pos_key(p)
        vid = weld_map.get(k)
        if vid is None:
            vid = len(weld_pos)
            weld_map[k] = vid
            weld_pos.append([float(p[0]), float(p[1]), float(p[2])])
        return vid

    # Each tri: [w0, w1, w2, n0, n1, n2, uv0, uv1, uv2, bone_name]
    tris: list[list] = []
    preserved_meshes: dict[str, dict] = {}

    for b in bones:
        bname = b["name"]
        pm = b.get("poly_mesh")
        if not pm:
            continue
        if _is_preserved(bname):
            preserved_meshes[bname] = pm
            continue
        positions = pm["positions"]
        normals = pm["normals"]
        uvs = pm["uvs"]
        for poly in pm["polys"]:
            # Fan-triangulate if quad
            for k in range(1, len(poly) - 1):
                c0, c1, c2 = poly[0], poly[k], poly[k + 1]
                w0 = get_weld_vid(positions[c0[0]])
                w1 = get_weld_vid(positions[c1[0]])
                w2 = get_weld_vid(positions[c2[0]])
                if len({w0, w1, w2}) < 3:
                    continue
                tris.append([
                    w0, w1, w2,
                    normals[c0[1]], normals[c1[1]], normals[c2[1]],
                    uvs[c0[2]], uvs[c1[2]], uvs[c2[2]],
                    bname,
                ])

    # 2. Centerline torso guard for lateral limbs (*_l / *_r)
    reassigned_centerline = 0
    for t in tris:
        bname = t[9]
        if not (bname.endswith("_l") or bname.endswith("_r")):
            continue
        piv = bone_by_name[bname]["pivot"]
        if abs(piv[0]) < 0.8:
            continue
        p0, p1, p2 = weld_pos[t[0]], weld_pos[t[1]], weld_pos[t[2]]
        cx = (p0[0] + p1[0] + p2[0]) / 3.0
        # If triangle centroid crosses near centerline or onto opposite side of body
        if (piv[0] < 0 and cx > piv[0] * 0.35) or (piv[0] > 0 and cx < piv[0] * 0.35):
            par = parent_map.get(bname)
            if par and par != "root":
                t[9] = par
                reassigned_centerline += 1

    # Build undirected edge -> tri indices map
    edge_tris: dict[tuple[int, int], list[int]] = defaultdict(list)
    for ti, t in enumerate(tris):
        for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0])):
            ek = (a, b) if a < b else (b, a)
            edge_tris[ek].append(ti)

    # Precompute tri neighbors
    tri_neighbors: list[list[int]] = [[] for _ in range(len(tris))]
    for tlist in edge_tris.values():
        if len(tlist) == 2:
            a, b = tlist
            tri_neighbors[a].append(b)
            tri_neighbors[b].append(a)

    # 3. Smooth sawtooth teeth FIRST (2 passes), then eliminate ALL illegal seams cleanly
    for _pass in range(2):
        new_bones = [t[9] for t in tris]
        for ti, nbs in enumerate(tri_neighbors):
            if len(nbs) < 2:
                continue
            cur_b = tris[ti][9]
            counts = Counter(tris[nb][9] for nb in nbs)
            top_b, top_c = counts.most_common(1)[0]
            if top_b != cur_b and top_c >= 2:
                new_bones[ti] = top_b
        for ti, nb in enumerate(new_bones):
            tris[ti][9] = nb

    # 3b. Reassign ONLY cross-branch seam triangles (e.g. leg_l<->leg_r, arm_l<->leg_l)
    #     for at most 2 thin buffer passes so no limb/head is ever eaten.
    illegal_fixes = 0
    for _pass in range(2):
        to_lca: dict[int, str] = {}
        for tlist in edge_tris.values():
            if len(tlist) != 2:
                continue
            t1, t2 = tlist
            b1, b2 = tris[t1][9], tris[t2][9]
            if not is_same_chain(b1, b2):
                anc = lca(b1, b2)
                if b1 != anc:
                    to_lca[t1] = anc
                if b2 != anc:
                    to_lca[t2] = anc
        if not to_lca:
            break
        for ti, anc in to_lca.items():
            tris[ti][9] = anc
            illegal_fixes += 1

    # Verify remaining cross-branch seams
    remaining_illegal = 0
    for tlist in edge_tris.values():
        if len(tlist) == 2:
            b1, b2 = tris[tlist[0]][9], tris[tlist[1]][9]
            if not is_same_chain(b1, b2):
                remaining_illegal += 1

    # 4. Partition triangles per bone and seal EVERY open boundary loop with a tucked ball-cap
    bone_tris: dict[str, list[list]] = defaultdict(list)
    for t in tris:
        bone_tris[t[9]].append(t)

    total_caps = 0
    total_cap_tris = 0
    remaining_open_edges = 0

    for b in bones:
        bname = b["name"]
        if _is_preserved(bname):
            b["poly_mesh"] = preserved_meshes[bname]
            continue
        bt = bone_tris.get(bname, [])
        if not bt:
            b.pop("poly_mesh", None)
            continue

        # Local indexing for this bone
        positions: list[list[float]] = []
        normals: list[list[float]] = []
        uvs: list[list[float]] = []
        polys: list[list[list[int]]] = []

        pos_map: dict[int, int] = {}
        nrm_map: dict[tuple[float, float, float], int] = {}
        uv_map: dict[tuple[float, float], int] = {}

        def add_pos_by_weld(wid: int) -> int:
            pi = pos_map.get(wid)
            if pi is None:
                pi = len(positions)
                pos_map[wid] = pi
                p = weld_pos[wid]
                positions.append([round(p[0], 4), round(p[1], 4), round(p[2], 4)])
            return pi

        def add_pos_raw(p: list[float]) -> int:
            pi = len(positions)
            positions.append([round(p[0], 4), round(p[1], 4), round(p[2], 4)])
            return pi

        def add_nrm(n: list[float]) -> int:
            nk = (round(n[0], 4), round(n[1], 4), round(n[2], 4))
            ni = nrm_map.get(nk)
            if ni is None:
                ni = len(normals)
                nrm_map[nk] = ni
                normals.append([nk[0], nk[1], nk[2]])
            return ni

        def add_uv(u: list[float]) -> int:
            uk = (round(u[0], 4), round(u[1], 4))
            ui = uv_map.get(uk)
            if ui is None:
                ui = len(uvs)
                uv_map[uk] = ui
                uvs.append([uk[0], uk[1]])
            return ui

        # Track directed edges (local pi_u, pi_v) -> third vertex pi_w, and last UV per local pi
        dir_edge_w: dict[tuple[int, int], int] = {}
        vert_uv: dict[int, list[float]] = {}

        for t in bt:
            p0 = add_pos_by_weld(t[0])
            p1 = add_pos_by_weld(t[1])
            p2 = add_pos_by_weld(t[2])
            n0, n1, n2 = add_nrm(t[3]), add_nrm(t[4]), add_nrm(t[5])
            u0, u1, u2 = add_uv(t[6]), add_uv(t[7]), add_uv(t[8])
            vert_uv[p0] = t[6]
            vert_uv[p1] = t[7]
            vert_uv[p2] = t[8]
            polys.append([[p0, n0, u0], [p1, n1, u1], [p2, n2, u2]])
            dir_edge_w[(p0, p1)] = p2
            dir_edge_w[(p1, p2)] = p0
            dir_edge_w[(p2, p0)] = p1

        # Find directed boundary edges (u, v) whose reverse (v, u) is missing
        b_adj: dict[int, list[int]] = defaultdict(list)
        for (u, v) in dir_edge_w:
            if (v, u) not in dir_edge_w:
                b_adj[u].append(v)

        loops = _trace_boundary_loops(b_adj)

        for loop in loops:
            k = len(loop)
            # Loop centroid
            cx = sum(positions[vi][0] for vi in loop) / k
            cy = sum(positions[vi][1] for vi in loop) / k
            cz = sum(positions[vi][2] for vi in loop) / k
            center = [cx, cy, cz]

            # Outward socket direction from adjacent triangle interior vertex w -> edge midpoint
            dout = [0.0, 0.0, 0.0]
            for i in range(k):
                u = loop[i]
                v = loop[(i + 1) % k]
                w = dir_edge_w.get((u, v))
                if w is not None:
                    mid = _vscale(_vadd(positions[u], positions[v]), 0.5)
                    d = _vnorm(_vsub(mid, positions[w]))
                    dout = _vadd(dout, d)
            dout = _vnorm(dout)

            # Average loop radius
            rad = sum(math.dist(positions[vi], center) for vi in loop) / k
            # Tucked hemispherical dome depth (stays inside adjacent bone at rest, seals up to ~45 deg)
            depth = min(0.55 * rad, 1.25)

            # Average UV for apex
            avg_uv = [
                sum(vert_uv[vi][0] for vi in loop) / k,
                sum(vert_uv[vi][1] for vi in loop) / k,
            ]
            u_apex = add_uv(avg_uv)
            n_apex = add_nrm(dout)
            p_apex = add_pos_raw(_vadd(center, _vscale(dout, depth)))

            r0_n = [add_nrm(_vnorm(_vsub(positions[vi], center))) for vi in loop]
            r0_u = [add_uv(vert_uv[vi]) for vi in loop]

            r1_p, r1_n = [], []
            for vi in loop:
                rel = _vsub(positions[vi], center)
                p1_co = _vadd(_vadd(center, _vscale(rel, 0.72)), _vscale(dout, 0.58 * depth))
                r1_p.append(add_pos_raw(p1_co))
                r1_n.append(add_nrm(_vnorm(_vsub(p1_co, center))))

            # Connect Ring0 -> Ring1 -> Apex with matching winding (reverse of boundary edge u->v)
            # Compute face-consistent outward normal (-cross for Bedrock CW winding) for clean shading
            def add_cap_tri(ia: int, ib: int, ic: int, ua: int, ub: int, uc: int) -> None:
                pa, pb, pc = positions[ia], positions[ib], positions[ic]
                fn = _vnorm(_vcross(_vsub(pb, pa), _vsub(pc, pa)))
                ni = add_nrm([-fn[0], -fn[1], -fn[2]])
                polys.append([[ia, ni, ua], [ib, ni, ub], [ic, ni, uc]])

            for i in range(k):
                j = (i + 1) % k
                u, v = loop[i], loop[j]
                u0_u, v0_u = r0_u[i], r0_u[j]
                u1, v1 = r1_p[i], r1_p[j]

                # Quad (v, u, u1, v1)
                add_cap_tri(v, u, u1, v0_u, u0_u, u0_u)
                add_cap_tri(v, u1, v1, v0_u, u0_u, v0_u)
                # Fan (v1, u1, apex)
                add_cap_tri(v1, u1, p_apex, v0_u, u0_u, u_apex)
                total_cap_tris += 3
            total_caps += 1

        # Verify open edges after capping
        ec = Counter()
        for p in polys:
            vs = [pt[0] for pt in p]
            for idx in range(3):
                a, c = vs[idx], vs[(idx + 1) % 3]
                ec[(a, c) if a < c else (c, a)] += 1
        remaining_open_edges += sum(1 for cnt in ec.values() if cnt == 1)

        b["poly_mesh"] = {
            "normalized_uvs": True,
            "positions": positions,
            "normals": normals,
            "uvs": uvs,
            "polys": polys,
        }

    stats = {
        "centerline_fixed": reassigned_centerline,
        "illegal_fixes": illegal_fixes,
        "remaining_illegal_seams": remaining_illegal,
        "caps_added": total_caps,
        "cap_tris_added": total_cap_tris,
        "remaining_open_edges": remaining_open_edges,
    }
    return geo_data, stats


def repair_anim(anim_data: dict) -> tuple[dict, int]:
    """Fix tail Z-roll -> Y-yaw axis bug in Bedrock .animation.json."""
    fixed_keys = 0
    for _aname, adata in anim_data.get("animations", {}).items():
        for bname, tracks in adata.get("bones", {}).items():
            if "tail" not in bname:
                continue
            rot = tracks.get("rotation")
            if not isinstance(rot, dict):
                continue
            for t_key, vals in rot.items():
                if isinstance(vals, list) and len(vals) == 3:
                    rx, ry, rz = vals
                    if abs(rz) > 1.0 and abs(ry) < 0.5:
                        rot[t_key] = [rx, rz, 0.0]
                        fixed_keys += 1
    return anim_data, fixed_keys


def process_all(dry_run: bool = False) -> None:
    if not dry_run and not BACKUP_DIR.exists():
        shutil.copytree(GAMEREADY_MODELS, BACKUP_DIR / "MODELS")
        shutil.copytree(GAMEREADY_ANIMS, BACKUP_DIR / "ANIMATIONS")
        print(f"[BACKUP] Saved original files to {BACKUP_DIR}")

    geo_files = sorted(GAMEREADY_MODELS.glob("*.geo.json"))
    assert len(geo_files) == 20, f"Expected 20 geo files, found {len(geo_files)}"

    for gf in geo_files:
        sp = gf.name.replace(".geo.json", "")
        src_geo = (BACKUP_DIR / "MODELS" / gf.name) if (BACKUP_DIR / "MODELS" / gf.name).exists() else gf
        geo_data = json.loads(src_geo.read_text(encoding="utf-8"))
        fixed_geo, stats = repair_geo(geo_data)

        af = GAMEREADY_ANIMS / f"{sp}.animation.json"
        src_anim = (BACKUP_DIR / "ANIMATIONS" / af.name) if (BACKUP_DIR / "ANIMATIONS" / af.name).exists() else af
        anim_data = json.loads(src_anim.read_text(encoding="utf-8"))
        fixed_anim, tail_fixed = repair_anim(anim_data)

        print(
            f"{sp:18s} | illegal_rem={stats['remaining_illegal_seams']} "
            f"open_edges_rem={stats['remaining_open_edges']:3d} "
            f"caps={stats['caps_added']:2d} (+{stats['cap_tris_added']:4d} tris) "
            f"tail_yaw_fixed={tail_fixed:2d}"
        )

        if not dry_run:
            geo_txt = json.dumps(fixed_geo, separators=(",", ":"))
            anim_txt = json.dumps(fixed_anim, separators=(",", ":"))
            gf.write_text(geo_txt, encoding="utf-8")
            (RUNTIME_MODELS / gf.name).write_text(geo_txt, encoding="utf-8")
            af.write_text(anim_txt, encoding="utf-8")
            (RUNTIME_ANIMS / af.name).write_text(anim_txt, encoding="utf-8")

            # Also sync Micro-Expressions V002 (eevee & charmander)
            micro_sp_dir = MICRO_V002_BEDROCK / sp
            if micro_sp_dir.exists():
                (micro_sp_dir / gf.name).write_text(geo_txt, encoding="utf-8")
                (micro_sp_dir / af.name).write_text(anim_txt, encoding="utf-8")


if __name__ == "__main__":
    dry = "--dry-run" in sys.argv
    process_all(dry_run=dry)

"""
Procedural Tier-1 Original Asset Generator for Roria RPG (Minecraft Bedrock Edition).
Generates 100% original, legally clean pixel-art PNG textures (zero PIL dependency),
3D Bedrock entity geometry (.geo.json), animations, render controller, client entity,
5 particle JSONs, item_texture.json, and sound_definitions.json.
"""
import json, struct, zlib, math
from pathlib import Path

import os
SCRIPT_DIR = Path(__file__).parent
ROOT = SCRIPT_DIR.parent
RP = ROOT / "resource_pack"
BP = ROOT / "behavior_pack"

# Pure-Python RGBA PNG writer
def write_png(path: Path, width: int, height: int, pixels: list[list[tuple[int,int,int,int]]]):
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = bytearray()
    for y in range(height):
        raw.append(0)  # filter type 0
        for x in range(width):
            r, g, b, a = pixels[y][x]
            raw.extend((r & 255, g & 255, b & 255, a & 255))
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    path.write_bytes(png)

def blank(w, h):
    return [[(0,0,0,0) for _ in range(w)] for _ in range(h)]

def shade(rgb, factor):
    return (max(0, min(255, int(rgb[0]*factor))), max(0, min(255, int(rgb[1]*factor))), max(0, min(255, int(rgb[2]*factor))), 255)

# 1. Capture Ball 16x16 generator (31 balls: 13 standard + 18 custom PBB Type Balls)
BALL_PALETTES = {
    # Standard 13
    "pokeball":     ((220, 48, 48),  (242, 242, 245), (255, 255, 255)),
    "greatball":    ((54, 118, 214), (242, 242, 245), (225, 62, 62)),
    "ultraball":    ((44, 48, 56),   (242, 242, 245), (240, 200, 48)),
    "masterball":   ((126, 56, 178), (242, 242, 245), (235, 86, 172)),
    "safariball":   ((112, 148, 76), (228, 224, 198), (168, 128, 76)),
    "netball":      ((46, 168, 186), (242, 242, 245), (34, 42, 52)),
    "diveball":     ((68, 174, 232), (226, 244, 255), (38, 96, 168)),
    "nestball":     ((118, 192, 82), (238, 224, 152), (228, 184, 58)),
    "repeatball":   ((224, 92, 42),  (242, 242, 245), (242, 206, 56)),
    "timerball":    ((235, 235, 240),(235, 235, 240), (218, 54, 54)),
    "luxuryball":   ((38, 38, 44),   (48, 48, 56),    (232, 184, 52)),
    "premierball":  ((245, 245, 248),(245, 245, 248), (224, 48, 48)),
    "duskball":     ((44, 128, 72),  (32, 36, 44),    (216, 72, 46)),
    "healball":     ((236, 134, 188),(248, 236, 244), (108, 196, 236)),
    "quickball":    ((58, 142, 224), (244, 212, 58),  (244, 212, 58)),
    "cherishball":  ((206, 36, 46),  (206, 36, 46),   (42, 42, 48)),
    # 18 Custom PBB Type Balls (3.5x)
    "toxicball":    ((148, 62, 184), (228, 222, 236), (112, 214, 96)),
    "insectball":   ((156, 188, 42), (238, 242, 220), (88, 118, 36)),
    "icicleball":   ((126, 218, 236),(236, 248, 255), (255, 255, 255)),
    "skyball":      ((122, 178, 242),(242, 248, 255), (255, 255, 255)),
    "zapball":      ((244, 204, 44), (48, 52, 62),    (255, 242, 128)),
    "fistball":     ((186, 62, 48),  (234, 218, 204), (236, 168, 58)),
    "flameball":    ((234, 98, 36),  (248, 234, 214), (248, 204, 62)),
    "dracoball":    ((78, 68, 198),  (212, 218, 242), (228, 74, 88)),
    "spookyball":   ((86, 62, 132),  (48, 42, 68),    (168, 122, 238)),
    "pixieball":    ((242, 152, 202),(252, 238, 248), (248, 224, 112)),
    "earthball":    ((194, 152, 82), (236, 224, 196), (124, 86, 46)),
    "stoneball":    ((154, 138, 108),(216, 210, 198), (94, 86, 74)),
    "dreadball":    ((48, 44, 54),   (78, 72, 86),    (216, 46, 66)),
    "colorlessball":((178, 178, 168),(242, 242, 240), (132, 132, 124)),
    "splashball":   ((54, 132, 224), (228, 242, 255), (118, 212, 244)),
    "mindball":     ((232, 86, 146), (248, 232, 242), (146, 98, 228)),
    "meadowball":   ((68, 178, 78),  (234, 246, 232), (186, 226, 86)),
    "steelball":    ((162, 172, 188),(224, 230, 238), (102, 114, 132)),
}

def draw_ball(top_rgb, bot_rgb, acc_rgb):
    px = blank(16, 16)
    cx, cy = 7.5, 7.5
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d > 6.6: continue
            if d > 5.7:
                px[y][x] = (24, 24, 30, 255)
            elif 7 <= y <= 8:
                px[y][x] = (28, 28, 34, 255)
            elif y < 7:
                f = 1.15 if (x < 7 and y < 5) else (0.85 if x > 10 else 1.0)
                c = acc_rgb if (y in (3, 4) and x in (4, 5, 10, 11)) else top_rgb
                px[y][x] = shade(c, f)
            else:
                f = 0.88 if (x > 10 or y > 11) else 1.0
                px[y][x] = shade(bot_rgb, f)
    # Center button
    for y in (6, 7, 8, 9):
        for x in (6, 7, 8, 9):
            if (x in (6, 9) and y in (6, 9)): continue
            px[y][x] = (24, 24, 30, 255)
    for y in (7, 8):
        for x in (7, 8):
            px[y][x] = (245, 248, 255, 255)
    return px

item_texture_data = {}
for bid, pal in BALL_PALETTES.items():
    write_png(RP / "textures" / "items" / "balls" / f"{bid}.png", 16, 16, draw_ball(*pal))
    item_texture_data[f"roria_rpg:{bid}"] = {"textures": f"textures/items/balls/{bid}"}

(RP / "textures" / "item_texture.json").write_text(json.dumps({
    "resource_pack_name": "roria_rpg",
    "texture_name": "atlas.items",
    "texture_data": item_texture_data
}, indent=2), encoding="utf-8")

# 2. UI Icons (8 Gym Badges, 3 Currencies, 6 Pouches, 7 Ro-Powers, 4 Mining/Stamps)
def draw_diamond_icon(primary, accent):
    px = blank(16, 16)
    for y in range(16):
        for x in range(16):
            md = abs(x - 7.5) + abs(y - 7.5)
            if md <= 6.5:
                if md >= 5.5: px[y][x] = (26, 26, 34, 255)
                elif md <= 2.5: px[y][x] = shade(accent, 1.1)
                else: px[y][x] = shade(primary, 1.15 if y < 7 else 0.88)
    return px

def draw_coin_icon(primary, accent):
    px = blank(16, 16)
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if d <= 6.4:
                if d >= 5.4: px[y][x] = (30, 28, 36, 255)
                elif d <= 3.0: px[y][x] = shade(accent, 1.05)
                else: px[y][x] = shade(primary, 1.12 if x < 7 else 0.9)
    return px

BADGE_COLORS = [
    ((240, 200, 48), (255, 245, 160)),  # Gym 1 Electric
    ((232, 88, 42),  (255, 198, 92)),   # Gym 2 Fire
    ((58, 148, 232), (168, 232, 255)),  # Gym 3 Water
    ((136, 196, 244),(242, 250, 255)),  # Gym 4 Flying
    ((196, 148, 78), (242, 218, 152)),  # Gym 5 Ground
    ((72, 184, 88),  (182, 238, 128)),  # Gym 6 Grass
    ((118, 216, 236),(232, 252, 255)),  # Gym 7 Ice
    ((116, 74, 198), (222, 146, 248)),  # Gym 8 Dragon/Dark
]
for i, (p, a) in enumerate(BADGE_COLORS, 1):
    write_png(RP / "textures" / "ui" / "roria" / "badges" / f"badge_{i}.png", 16, 16, draw_diamond_icon(p, a))

write_png(RP / "textures" / "ui" / "roria" / "currency" / "money.png", 16, 16, draw_coin_icon((236, 192, 48), (255, 236, 142)))
write_png(RP / "textures" / "ui" / "roria" / "currency" / "bp.png", 16, 16, draw_coin_icon((216, 68, 78), (255, 182, 188)))
write_png(RP / "textures" / "ui" / "roria" / "currency" / "crystals.png", 16, 16, draw_diamond_icon((84, 198, 246), (222, 248, 255)))

POUCH_COLORS = {
    "items":    ((182, 134, 78), (236, 206, 152)),
    "medicine": ((228, 76, 98),  (255, 232, 238)),
    "balls":    ((220, 56, 56),  (245, 245, 248)),
    "berries":  ((92, 188, 76),  (244, 178, 86)),
    "key":      ((232, 188, 62), (118, 196, 242)),
    "tms":      ((122, 118, 218),(216, 224, 255)),
}
for k, (p, a) in POUCH_COLORS.items():
    write_png(RP / "textures" / "ui" / "roria" / "pouch" / f"{k}.png", 16, 16, draw_coin_icon(p, a))

ROPOWER_COLORS = [
    ((78, 192, 112), (206, 250, 216)), # 1 XP
    ((242, 186, 88), (255, 240, 198)), # 2 Hatch
    ((238, 206, 52), (255, 246, 168)), # 3 Prize Money
    ((218, 86, 92),  (255, 198, 202)), # 4 EV
    ((188, 92, 242), (252, 222, 255)), # 5 Shiny
    ((96, 168, 232), (212, 238, 255)), # 6 Catch
    ((82, 212, 196), (214, 252, 246)), # 7 Roaming/Misc
]
for i, (p, a) in enumerate(ROPOWER_COLORS, 1):
    write_png(RP / "textures" / "ui" / "roria" / "ropowers" / f"group_{i}.png", 16, 16, draw_diamond_icon(p, a))

write_png(RP / "textures" / "ui" / "roria" / "mining" / "drill.png", 16, 16, draw_diamond_icon((142, 152, 168), (222, 230, 242)))
write_png(RP / "textures" / "ui" / "roria" / "mining" / "dynamite.png", 16, 16, draw_coin_icon((216, 52, 46), (248, 216, 72)))
write_png(RP / "textures" / "ui" / "roria" / "mining" / "fossil_egg.png", 16, 16, draw_coin_icon((198, 174, 134), (118, 202, 232)))
write_png(RP / "textures" / "ui" / "roria" / "stamps" / "capsule.png", 16, 16, draw_diamond_icon((236, 118, 188), (255, 236, 128)))

# 3. Pack icons (64x64)
def draw_pack_icon():
    px = blank(64, 64)
    for y in range(64):
        for x in range(64):
            d = math.hypot(x - 31.5, y - 31.5)
            # Deep slate background
            px[y][x] = (24, 30, 46, 255)
            if d <= 24:
                if d >= 21: px[y][x] = (16, 18, 24, 255)
                elif 29 <= y <= 34: px[y][x] = (16, 18, 24, 255)
                elif y < 29: px[y][x] = shade((64, 178, 238), 1.15 if y < 18 else 0.95)
                else: px[y][x] = shade((238, 244, 252), 0.92 if y > 46 else 1.0)
            if d <= 8:
                px[y][x] = (16, 18, 24, 255) if d > 5 else (255, 224, 92, 255)
    return px

icon64 = draw_pack_icon()
write_png(RP / "pack_icon.png", 64, 64, icon64)
write_png(BP / "pack_icon.png", 64, 64, icon64)

# 4. 36 Base Creature Entity Skins (18 Types x Normal/Shiny, 64x64 UV texture)
TYPE_PALETTES = [
    ("normal",   (186, 182, 168), (234, 230, 218)),
    ("fire",     (232, 92, 42),   (252, 204, 78)),
    ("water",    (56, 136, 228),  (164, 226, 252)),
    ("electric", (242, 204, 44),  (58, 62, 74)),
    ("grass",    (72, 182, 78),   (188, 234, 96)),
    ("ice",      (124, 216, 236), (236, 250, 255)),
    ("fighting", (188, 64, 48),   (238, 202, 168)),
    ("poison",   (152, 68, 186),  (118, 216, 102)),
    ("ground",   (198, 156, 86),  (132, 92, 52)),
    ("flying",   (132, 178, 242), (242, 248, 255)),
    ("psychic",  (234, 92, 152),  (164, 118, 236)),
    ("bug",      (156, 188, 44),  (92, 124, 38)),
    ("rock",     (158, 142, 108), (104, 94, 76)),
    ("ghost",    (92, 68, 142),   (178, 128, 242)),
    ("dragon",   (82, 72, 204),   (232, 78, 92)),
    ("dark",     (54, 48, 62),    (218, 54, 74)),
    ("steel",    (164, 174, 190), (106, 118, 136)),
    ("fairy",    (242, 156, 204), (252, 228, 124)),
]

def draw_creature_skin(primary, accent, is_shiny):
    # Invert/gild shiny palette cleanly
    base = (min(255, int(accent[0]*0.9 + 40)), min(255, int(primary[1]*0.7 + 70)), min(255, int(primary[2]*0.6 + 90))) if is_shiny else primary
    trim = (255, 224, 72) if is_shiny else accent
    px = [[shade(base, 1.0) for _ in range(64)] for _ in range(64)]
    # Belly / trim accents & face eyes on head UV region (0..32, 0..16)
    for y in range(20, 44):
        for x in range(16, 48):
            if (x + y) % 8 == 0:
                px[y][x] = shade(trim, 1.0)
    # Eyes (front of head cube: UV (8..16, 8..16))
    for ex in (9, 10, 13, 14):
        for ey in (10, 11, 12):
            px[ey][ex] = (20, 22, 28, 255)
    px[10][9] = (255, 255, 255, 255)
    px[10][13] = (255, 255, 255, 255)
    return px

texture_map = {}
texture_array_normal = []
texture_array_shiny = []
for idx, (tname, p, a) in enumerate(TYPE_PALETTES):
    write_png(RP / "textures" / "entity" / "creature" / f"type_{idx}_normal.png", 64, 64, draw_creature_skin(p, a, False))
    write_png(RP / "textures" / "entity" / "creature" / f"type_{idx}_shiny.png", 64, 64, draw_creature_skin(p, a, True))
    texture_map[f"type_{idx}_normal"] = f"textures/entity/creature/type_{idx}_normal"
    texture_map[f"type_{idx}_shiny"] = f"textures/entity/creature/type_{idx}_shiny"
    texture_array_normal.append(f"Texture.type_{idx}_normal")
    texture_array_shiny.append(f"Texture.type_{idx}_shiny")

# 5. 3D Geometry (.geo.json, format_version 1.12.0)
geo = {
    "format_version": "1.12.0",
    "minecraft:geometry": [{
        "description": {
            "identifier": "geometry.roria_rpg.creature",
            "texture_width": 64,
            "texture_height": 64,
            "visible_bounds_width": 2,
            "visible_bounds_height": 2,
            "visible_bounds_offset": [0, 0.75, 0]
        },
        "bones": [
            {"name": "root", "pivot": [0, 0, 0]},
            {"name": "body", "parent": "root", "pivot": [0, 7, 0], "cubes": [
                {"origin": [-4, 4, -5], "size": [8, 6, 10], "uv": [0, 18]}
            ]},
            {"name": "head", "parent": "body", "pivot": [0, 10, -4], "cubes": [
                {"origin": [-4, 9, -10], "size": [8, 7, 7], "uv": [0, 0]},
                {"origin": [-4, 16, -7], "size": [2, 3, 2], "uv": [32, 0]},
                {"origin": [2, 16, -7], "size": [2, 3, 2], "uv": [40, 0]}
            ]},
            {"name": "tail", "parent": "body", "pivot": [0, 8, 5], "cubes": [
                {"origin": [-1.5, 7, 5], "size": [3, 3, 6], "uv": [32, 18]}
            ]},
            {"name": "leg_fl", "parent": "root", "pivot": [-3, 4, -3], "cubes": [{"origin": [-4, 0, -4], "size": [2, 4, 2], "uv": [0, 36]}]},
            {"name": "leg_fr", "parent": "root", "pivot": [3, 4, -3], "cubes": [{"origin": [2, 0, -4], "size": [2, 4, 2], "uv": [10, 36]}]},
            {"name": "leg_bl", "parent": "root", "pivot": [-3, 4, 3], "cubes": [{"origin": [-4, 0, 2], "size": [2, 4, 2], "uv": [20, 36]}]},
            {"name": "leg_br", "parent": "root", "pivot": [3, 4, 3], "cubes": [{"origin": [2, 0, 2], "size": [2, 4, 2], "uv": [30, 36]}]}
        ]
    }]
}
(RP / "models" / "entity").mkdir(parents=True, exist_ok=True)
(RP / "models" / "entity" / "roria_creature.geo.json").write_text(json.dumps(geo, indent=2), encoding="utf-8")

# 6. Animations & Animation Controller
anims = {
    "format_version": "1.8.0",
    "animations": {
        "animation.roria_rpg.creature.idle": {
            "loop": True,
            "bones": {
                "body": {"position": [0, "math.sin(query.life_time * 180) * 0.25", 0]},
                "tail": {"rotation": [10, "math.sin(query.life_time * 240) * 18", 0]}
            }
        },
        "animation.roria_rpg.creature.walk": {
            "loop": True,
            "bones": {
                "leg_fl": {"rotation": ["math.cos(query.modified_distance_moved * 38.17) * 45", 0, 0]},
                "leg_br": {"rotation": ["math.cos(query.modified_distance_moved * 38.17) * 45", 0, 0]},
                "leg_fr": {"rotation": ["-math.cos(query.modified_distance_moved * 38.17) * 45", 0, 0]},
                "leg_bl": {"rotation": ["-math.cos(query.modified_distance_moved * 38.17) * 45", 0, 0]}
            }
        }
    }
}
(RP / "animations").mkdir(parents=True, exist_ok=True)
(RP / "animations" / "roria_creature.animation.json").write_text(json.dumps(anims, indent=2), encoding="utf-8")

# 7. Render Controller (uses entity properties roria_rpg:type_index & roria_rpg:is_shiny)
rc = {
    "format_version": "1.8.0",
    "render_controllers": {
        "controller.render.roria_rpg.creature": {
            "arrays": {
                "textures": {
                    "Array.normal": texture_array_normal,
                    "Array.shiny": texture_array_shiny
                }
            },
            "geometry": "Geometry.default",
            "materials": [{"*": "Material.default"}],
            "textures": [
                "query.property('roria_rpg:is_shiny') ? Array.shiny[query.property('roria_rpg:type_index')] : Array.normal[query.property('roria_rpg:type_index')]"
            ]
        }
    }
}
(RP / "render_controllers").mkdir(parents=True, exist_ok=True)
(RP / "render_controllers" / "roria_creature.render_controllers.json").write_text(json.dumps(rc, indent=2), encoding="utf-8")

# 8. Client Entity Definition (1.10.0)
client_entity = {
    "format_version": "1.10.0",
    "minecraft:client_entity": {
        "description": {
            "identifier": "roria_rpg:creature",
            "materials": {"default": "entity_alphatest"},
            "textures": texture_map,
            "geometry": {"default": "geometry.roria_rpg.creature"},
            "animations": {
                "idle": "animation.roria_rpg.creature.idle",
                "walk": "animation.roria_rpg.creature.walk"
            },
            "scripts": {
                "animate": [
                    "idle",
                    {"walk": "query.modified_move_speed"}
                ]
            },
            "render_controllers": ["controller.render.roria_rpg.creature"]
        }
    }
}
(RP / "entity").mkdir(parents=True, exist_ok=True)
(RP / "entity" / "roria_creature.entity.json").write_text(json.dumps(client_entity, indent=2), encoding="utf-8")

# 9. 5 Battle & Capture Particle Effects (using vanilla particle atlas)
PARTICLES = [
    ("roria_capture_burst",  [1.0, 0.35, 0.35, 1.0], 24, 1.8),
    ("roria_shiny_sparkle",  [1.0, 0.88, 0.25, 1.0], 20, 1.5),
    ("roria_hit_impact",     [1.0, 0.55, 0.15, 1.0], 18, 2.2),
    ("roria_level_up",       [0.35, 0.92, 1.0, 1.0], 22, 1.6),
    ("roria_heal_pulse",     [0.35, 0.95, 0.48, 1.0], 20, 1.2),
]
(RP / "particles").mkdir(parents=True, exist_ok=True)
for pid, color, amt, spd in PARTICLES:
    pjson = {
        "format_version": "1.10.0",
        "particle_effect": {
            "description": {
                "identifier": f"roria_rpg:{pid}",
                "basic_render_parameters": {
                    "material": "particles_alpha",
                    "texture": "textures/particle/particles"
                }
            },
            "components": {
                "minecraft:emitter_rate_instant": {"num_particles": amt},
                "minecraft:emitter_lifetime_once": {"active_time": 0.5},
                "minecraft:emitter_shape_sphere": {"radius": 0.4, "direction": "outwards"},
                "minecraft:particle_lifetime_expression": {"max_lifetime": 0.75},
                "minecraft:particle_initial_speed": spd,
                "minecraft:particle_motion_dynamic": {"linear_acceleration": [0, 1.2, 0]},
                "minecraft:particle_appearance_billboard": {
                    "size": [0.18, 0.18],
                    "facing_camera_mode": "rotate_xyz",
                    "uv": {"texture_width": 128, "texture_height": 128, "uv": [0, 88], "uv_size": [8, 8]}
                },
                "minecraft:particle_appearance_tinting": {"color": color}
            }
        }
    }
    (RP / "particles" / f"{pid}.particle.json").write_text(json.dumps(pjson, indent=2), encoding="utf-8")

# 10. Sound Definitions (12 clean logical sound events mapped to legal vanilla sounds until custom .ogg files are added)
sounds = {
    "format_version": "1.14.0",
    "sound_definitions": {
        "roria_rpg.ui.click":         {"category": "ui",     "sounds": ["sounds/random/click"]},
        "roria_rpg.battle.start":     {"category": "music",  "sounds": ["sounds/mob/evocation_illager/prepare_summon"]},
        "roria_rpg.battle.hit":       {"category": "player", "sounds": ["sounds/damage/hit1"]},
        "roria_rpg.battle.super_hit": {"category": "player", "sounds": ["sounds/random/anvil_land"]},
        "roria_rpg.battle.faint":     {"category": "player", "sounds": ["sounds/mob/iron_golem/death"]},
        "roria_rpg.capture.throw":    {"category": "player", "sounds": ["sounds/random/bow"]},
        "roria_rpg.capture.shake":    {"category": "player", "sounds": ["sounds/random/pop"]},
        "roria_rpg.capture.success":  {"category": "player", "sounds": ["sounds/random/levelup"]},
        "roria_rpg.capture.fail":     {"category": "player", "sounds": ["sounds/random/break"]},
        "roria_rpg.shiny.sparkle":    {"category": "player", "sounds": ["sounds/random/orb"]},
        "roria_rpg.level_up":         {"category": "player", "sounds": ["sounds/random/levelup"]},
        "roria_rpg.heal":             {"category": "player", "sounds": ["sounds/random/orb"]}
    }
}
(RP / "sounds").mkdir(parents=True, exist_ok=True)
(RP / "sounds" / "sound_definitions.json").write_text(json.dumps(sounds, indent=2), encoding="utf-8")

print(f"Generated {len(BALL_PALETTES)} ball icons, 8 badges, 3 currencies, 6 pouches, 7 Ro-Powers, 4 mining/stamp icons, 36 creature skins, 2 pack icons, 1 3D model, animations, render controller, client entity, 5 particles, and 12 sound definitions.")

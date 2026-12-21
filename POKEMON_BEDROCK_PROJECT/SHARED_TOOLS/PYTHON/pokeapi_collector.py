#!/usr/bin/env python3
"""
Reusable PokeAPI collector for BLOCK_01_POKEMON.
Fetches species, pokemon varieties, forms, and evolution chains via PokeAPI GraphQL v1beta2,
caches raw responses on Drive D, and builds normalized database JSONs + DATABASE_REPORT.md.
"""

from __future__ import annotations

import argparse
import datetime
import gzip
import json
import sys
from pathlib import Path
from typing import Any

import requests

PROJECT_ROOT = Path(r"D:\POKEMON_BEDROCK_PROJECT")
CACHE_DIR = PROJECT_ROOT / "CACHE" / "pokeapi"
DB_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON" / "DATABASE"
REPORTS_DIR = PROJECT_ROOT / "BLOCK_01_POKEMON" / "REPORTS"
GRAPHQL_URL = "https://graphql.pokeapi.co/v1beta2"
USER_AGENT = "PokemonBedrockProject/1.0 (Local Asset Pipeline)"

REGIONAL_PREFIXES = ("alola", "galar", "hisui", "paldea")

QUERIES: dict[str, str] = {
    "species": """
    query AllSpecies {
      pokemonspecies(order_by: {id: asc}) {
        id
        name
        order
        generation_id
        generation { name }
        evolution_chain_id
        evolves_from_species_id
        forms_switchable
        gender_rate
        has_gender_differences
        is_baby
        is_legendary
        is_mythical
        capture_rate
        base_happiness
        hatch_counter
        pokemoncolor { name }
        pokemonshape { name }
        pokemonhabitat { name }
        pokemonspeciesnames(where: {language_id: {_eq: 9}}) {
          name
          genus
        }
        pokemons(order_by: {id: asc}) {
          id
          name
          is_default
        }
      }
    }
    """,
    "pokemon": """
    query AllPokemon {
      pokemon(order_by: {id: asc}) {
        id
        name
        pokemon_species_id
        is_default
        order
        height
        weight
        base_experience
        pokemontypes(order_by: {slot: asc}) {
          slot
          type { name }
        }
        pokemonstats(order_by: {stat_id: asc}) {
          base_stat
          effort
          stat { name }
        }
        pokemonabilities(order_by: {slot: asc}) {
          slot
          is_hidden
          ability { name }
        }
        pokemonsprites {
          sprites
        }
        pokemonforms(order_by: {id: asc}) {
          id
          name
          form_name
          is_default
          is_mega
          is_battle_only
        }
      }
    }
    """,
    "forms": """
    query AllForms {
      pokemonform(order_by: {id: asc}) {
        id
        name
        form_name
        pokemon_id
        form_order
        order
        is_default
        is_battle_only
        is_mega
        version_group_id
        versiongroup { name }
        pokemon {
          id
          name
          pokemon_species_id
        }
        pokemonformtypes(order_by: {slot: asc}) {
          slot
          type { name }
        }
        pokemonformnames(where: {language_id: {_eq: 9}}) {
          name
          pokemon_name
        }
        pokemonformsprites {
          sprites
        }
      }
    }
    """,
    "evolution": """
    query AllEvolutionChains {
      evolutionchain(order_by: {id: asc}) {
        id
        item { name }
        pokemonspecies(order_by: {id: asc}) {
          id
          name
          evolves_from_species_id
          pokemonevolutions(order_by: {id: asc}) {
            id
            min_level
            min_happiness
            min_beauty
            min_affection
            min_steps
            min_move_count
            min_damage_taken
            time_of_day
            needs_overworld_rain
            needs_multiplayer
            turn_upside_down
            relative_physical_stats
            evolutiontrigger { name }
            item { name }
            ItemByHeldItemId { name }
            move { name }
            usedmove { name }
            type { name }
            location { name }
            gender { name }
            region { name }
            PokemonspecyByPartySpeciesId { id name }
            TypeByPartyTypeId { name }
            PokemonspecyByTradeSpeciesId { id name }
            required_pokemon_form { id name }
            evolved_pokemon_form { id name }
          }
        }
      }
    }
    """,
}


def fetch_or_load(name: str, query: str, refresh: bool = False) -> dict[str, Any]:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    gz_path = CACHE_DIR / f"graphql_{name}.json.gz"
    legacy_path = CACHE_DIR / f"graphql_{name}.json"
    if gz_path.exists() and not refresh:
        print(f"[CACHE HIT] {gz_path}")
        with gzip.open(gz_path, "rt", encoding="utf-8") as fh:
            return json.load(fh)
    if legacy_path.exists() and not refresh:
        print(f"[CACHE HIT -> GZIP] {legacy_path}")
        payload = json.loads(legacy_path.read_text(encoding="utf-8"))
        with gzip.open(gz_path, "wt", encoding="utf-8", compresslevel=6) as fh:
            json.dump(payload, fh, separators=(",", ":"))
        return payload

    print(f"[FETCH] Querying PokeAPI GraphQL for '{name}'...")
    resp = requests.post(
        GRAPHQL_URL,
        json={"query": query},
        headers={"User-Agent": USER_AGENT, "Content-Type": "application/json"},
        timeout=90,
    )
    resp.raise_for_status()
    payload = resp.json()
    if "errors" in payload:
        raise RuntimeError(f"GraphQL errors for '{name}': {payload['errors']}")

    with gzip.open(gz_path, "wt", encoding="utf-8", compresslevel=6) as fh:
        json.dump(payload, fh, separators=(",", ":"))
    print(f"[CACHED] Saved {gz_path} ({gz_path.stat().st_size:,} bytes)")
    return payload


def classify_form(form_name: str, full_name: str, is_default: bool, is_mega: bool) -> dict[str, Any]:
    fn = (form_name or "").lower()
    nm = (full_name or "").lower()

    regional_region = None
    for region in REGIONAL_PREFIXES:
        if fn == region or fn.startswith(f"{region}-") or f"-{region}" in nm:
            regional_region = region
            break

    is_gmax = fn == "gmax" or "-gmax" in nm
    is_primal = fn == "primal" or "-primal" in nm
    is_totem = "totem" in fn or "-totem" in nm
    is_mega_flag = bool(is_mega) or fn.startswith("mega") or "-mega" in nm

    if is_mega_flag:
        category = "mega_evolution"
    elif regional_region:
        category = "regional_form"
    elif is_gmax:
        category = "gigantamax"
    elif is_primal:
        category = "primal"
    elif is_totem:
        category = "totem"
    elif is_default:
        category = "standard"
    else:
        category = "alternate_form"

    return {
        "category": category,
        "is_regional": regional_region is not None,
        "region": regional_region,
        "is_mega": is_mega_flag,
        "is_gigantamax": is_gmax,
        "is_primal": is_primal,
    }


def extract_sprite_summary(sprites_list: list[dict[str, Any]]) -> dict[str, Any]:
    if not sprites_list:
        return {
            "official_artwork_default": None,
            "official_artwork_shiny": None,
            "home_default": None,
            "home_shiny": None,
            "home_female": None,
            "home_shiny_female": None,
            "front_default": None,
            "front_shiny": None,
            "back_default": None,
            "back_shiny": None,
            "front_female": None,
            "front_shiny_female": None,
            "shiny_reference_available": False,
        }

    raw = sprites_list[0].get("sprites")
    if isinstance(raw, str):
        raw = json.loads(raw)
    if not isinstance(raw, dict):
        raw = {}

    other = raw.get("other") or {}
    official = other.get("official-artwork") or {}
    home = other.get("home") or {}

    summary = {
        "official_artwork_default": official.get("front_default"),
        "official_artwork_shiny": official.get("front_shiny"),
        "home_default": home.get("front_default"),
        "home_shiny": home.get("front_shiny"),
        "home_female": home.get("front_female"),
        "home_shiny_female": home.get("front_shiny_female"),
        "front_default": raw.get("front_default"),
        "front_shiny": raw.get("front_shiny"),
        "back_default": raw.get("back_default"),
        "back_shiny": raw.get("back_shiny"),
        "front_female": raw.get("front_female"),
        "front_shiny_female": raw.get("front_shiny_female"),
    }
    summary["shiny_reference_available"] = any(
        summary[k]
        for k in (
            "official_artwork_shiny",
            "home_shiny",
            "front_shiny",
            "back_shiny",
        )
    )
    return summary


def clean_evolution_detail(ev: dict[str, Any]) -> dict[str, Any]:
    detail: dict[str, Any] = {
        "trigger": (ev.get("evolutiontrigger") or {}).get("name"),
        "min_level": ev.get("min_level"),
        "min_happiness": ev.get("min_happiness"),
        "min_beauty": ev.get("min_beauty"),
        "min_affection": ev.get("min_affection"),
        "min_steps": ev.get("min_steps"),
        "min_move_count": ev.get("min_move_count"),
        "min_damage_taken": ev.get("min_damage_taken"),
        "time_of_day": ev.get("time_of_day") or None,
        "needs_overworld_rain": bool(ev.get("needs_overworld_rain")),
        "needs_multiplayer": bool(ev.get("needs_multiplayer")),
        "turn_upside_down": bool(ev.get("turn_upside_down")),
        "relative_physical_stats": ev.get("relative_physical_stats"),
        "item": (ev.get("item") or {}).get("name"),
        "held_item": (ev.get("ItemByHeldItemId") or {}).get("name"),
        "known_move": (ev.get("move") or {}).get("name"),
        "used_move": (ev.get("usedmove") or {}).get("name"),
        "known_move_type": (ev.get("type") or {}).get("name"),
        "location": (ev.get("location") or {}).get("name"),
        "gender": (ev.get("gender") or {}).get("name"),
        "region": (ev.get("region") or {}).get("name"),
        "party_species": (ev.get("PokemonspecyByPartySpeciesId") or {}).get("name"),
        "party_type": (ev.get("TypeByPartyTypeId") or {}).get("name"),
        "trade_species": (ev.get("PokemonspecyByTradeSpeciesId") or {}).get("name"),
        "required_pokemon_form": (ev.get("required_pokemon_form") or {}).get("name"),
        "evolved_pokemon_form": (ev.get("evolved_pokemon_form") or {}).get("name"),
    }
    return {k: v for k, v in detail.items() if v not in (None, False, "")}


def build_database(refresh: bool = False) -> None:
    timestamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds")

    raw_species = fetch_or_load("species", QUERIES["species"], refresh)["data"]["pokemonspecies"]
    raw_pokemon = fetch_or_load("pokemon", QUERIES["pokemon"], refresh)["data"]["pokemon"]
    raw_forms = fetch_or_load("forms", QUERIES["forms"], refresh)["data"]["pokemonform"]
    raw_chains = fetch_or_load("evolution", QUERIES["evolution"], refresh)["data"]["evolutionchain"]

    species_by_id: dict[int, dict[str, Any]] = {}
    for s in raw_species:
        en_name_obj = (s.get("pokemonspeciesnames") or [{}])[0]
        species_by_id[s["id"]] = {
            "national_dex_id": s["id"],
            "name": s["name"],
            "display_name": en_name_obj.get("name") or s["name"].title(),
            "genus": en_name_obj.get("genus"),
            "generation": (s.get("generation") or {}).get("name"),
            "generation_id": s.get("generation_id"),
            "evolution_chain_id": s.get("evolution_chain_id"),
            "evolves_from_species_id": s.get("evolves_from_species_id"),
            "forms_switchable": bool(s.get("forms_switchable")),
            "gender_rate": s.get("gender_rate"),
            "has_gender_differences": bool(s.get("has_gender_differences")),
            "is_baby": bool(s.get("is_baby")),
            "is_legendary": bool(s.get("is_legendary")),
            "is_mythical": bool(s.get("is_mythical")),
            "color": (s.get("pokemoncolor") or {}).get("name"),
            "shape": (s.get("pokemonshape") or {}).get("name"),
            "habitat": (s.get("pokemonhabitat") or {}).get("name"),
            "varieties": [
                {"pokemon_id": p["id"], "name": p["name"], "is_default": bool(p["is_default"])}
                for p in (s.get("pokemons") or [])
            ],
        }

    pokemon_records: list[dict[str, Any]] = []
    shiny_available_count = 0
    mega_pokemon_count = 0
    regional_pokemon_count = 0
    gmax_pokemon_count = 0

    for p in raw_pokemon:
        sp = species_by_id.get(p["pokemon_species_id"], {})
        forms_info = p.get("pokemonforms") or []
        primary_form = forms_info[0] if forms_info else {}
        classification = classify_form(
            primary_form.get("form_name", ""),
            p["name"],
            bool(p["is_default"]),
            bool(primary_form.get("is_mega", False)),
        )
        sprites = extract_sprite_summary(p.get("pokemonsprites") or [])
        if sprites["shiny_reference_available"]:
            shiny_available_count += 1
        if classification["is_mega"]:
            mega_pokemon_count += 1
        if classification["is_regional"]:
            regional_pokemon_count += 1
        if classification["is_gigantamax"]:
            gmax_pokemon_count += 1

        stats_map = {st["stat"]["name"]: st["base_stat"] for st in (p.get("pokemonstats") or [])}
        rec = {
            "pokemon_id": p["id"],
            "national_dex_id": p["pokemon_species_id"],
            "name": p["name"],
            "species_name": sp.get("name"),
            "display_name": sp.get("display_name"),
            "generation": sp.get("generation"),
            "generation_id": sp.get("generation_id"),
            "is_default": bool(p["is_default"]),
            "form_classification": classification,
            "height_dm": p.get("height"),
            "weight_hg": p.get("weight"),
            "base_experience": p.get("base_experience"),
            "types": [t["type"]["name"] for t in (p.get("pokemontypes") or [])],
            "base_stats": stats_map,
            "base_stat_total": sum(stats_map.values()),
            "abilities": [
                {
                    "name": ab["ability"]["name"],
                    "is_hidden": bool(ab["is_hidden"]),
                    "slot": ab["slot"],
                }
                for ab in (p.get("pokemonabilities") or [])
            ],
            "evolution_chain_id": sp.get("evolution_chain_id"),
            "has_gender_differences": sp.get("has_gender_differences", False),
            "shiny_reference_available": sprites["shiny_reference_available"],
            "sprites": sprites,
            "form_ids": [f["id"] for f in forms_info],
        }
        pokemon_records.append(rec)

    forms_records: list[dict[str, Any]] = []
    form_category_counts: dict[str, int] = {}
    for f in raw_forms:
        p_ref = f.get("pokemon") or {}
        classification = classify_form(
            f.get("form_name", ""),
            f["name"],
            bool(f["is_default"]),
            bool(f["is_mega"]),
        )
        cat = classification["category"]
        form_category_counts[cat] = form_category_counts.get(cat, 0) + 1
        sprites = extract_sprite_summary(f.get("pokemonformsprites") or [])
        en_form_name = (f.get("pokemonformnames") or [{}])[0]
        forms_records.append(
            {
                "form_id": f["id"],
                "name": f["name"],
                "form_name": f.get("form_name") or None,
                "display_form_name": en_form_name.get("name"),
                "display_pokemon_name": en_form_name.get("pokemon_name"),
                "pokemon_id": f["pokemon_id"],
                "pokemon_name": p_ref.get("name"),
                "national_dex_id": p_ref.get("pokemon_species_id"),
                "is_default": bool(f["is_default"]),
                "is_battle_only": bool(f["is_battle_only"]),
                "is_mega": classification["is_mega"],
                "is_regional": classification["is_regional"],
                "region": classification["region"],
                "is_gigantamax": classification["is_gigantamax"],
                "category": cat,
                "types": [t["type"]["name"] for t in (f.get("pokemonformtypes") or [])],
                "version_group": (f.get("versiongroup") or {}).get("name"),
                "shiny_reference_available": sprites["shiny_reference_available"],
                "sprites": sprites,
            }
        )

    evolution_records: list[dict[str, Any]] = []
    branching_chains = 0
    total_edges = 0
    for ch in raw_chains:
        nodes = ch.get("pokemonspecies") or []
        by_parent: dict[int | None, list[dict[str, Any]]] = {}
        for n in nodes:
            by_parent.setdefault(n.get("evolves_from_species_id"), []).append(n)

        edges: list[dict[str, Any]] = []
        is_branching = False
        for parent_id, children in by_parent.items():
            if parent_id is not None and len(children) > 1:
                is_branching = True
            for child in children:
                if parent_id is not None:
                    reqs = [clean_evolution_detail(ev) for ev in (child.get("pokemonevolutions") or [])]
                    edges.append(
                        {
                            "from_species_id": parent_id,
                            "from_species_name": species_by_id.get(parent_id, {}).get("name"),
                            "to_species_id": child["id"],
                            "to_species_name": child["name"],
                            "requirements": reqs,
                        }
                    )
                    total_edges += 1

        if is_branching:
            branching_chains += 1

        evolution_records.append(
            {
                "evolution_chain_id": ch["id"],
                "baby_trigger_item": (ch.get("item") or {}).get("name"),
                "species_ids": [n["id"] for n in nodes],
                "species_names": [n["name"] for n in nodes],
                "is_branching": is_branching,
                "edges": edges,
            }
        )

    DB_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    species_list = list(species_by_id.values())
    (DB_DIR / "species.json").write_text(json.dumps(species_list, indent=2), encoding="utf-8")
    (DB_DIR / "pokemon.json").write_text(json.dumps(pokemon_records, indent=2), encoding="utf-8")
    (DB_DIR / "forms.json").write_text(json.dumps(forms_records, indent=2), encoding="utf-8")
    (DB_DIR / "evolution.json").write_text(json.dumps(evolution_records, indent=2), encoding="utf-8")

    generations_count: dict[str, int] = {}
    gender_diff_count = 0
    for s in species_list:
        g = s["generation"] or "unknown"
        generations_count[g] = generations_count.get(g, 0) + 1
        if s["has_gender_differences"]:
            gender_diff_count += 1

    index_obj = {
        "generated_at": timestamp,
        "source": {
            "name": "PokeAPI",
            "endpoint": GRAPHQL_URL,
            "cached_raw_dir": str(CACHE_DIR),
        },
        "files": {
            "species": "DATABASE/species.json",
            "pokemon": "DATABASE/pokemon.json",
            "forms": "DATABASE/forms.json",
            "evolution": "DATABASE/evolution.json",
        },
        "counts": {
            "species": len(species_list),
            "pokemon_entries": len(pokemon_records),
            "forms": len(forms_records),
            "evolution_chains": len(evolution_records),
            "evolution_edges": total_edges,
            "branching_evolution_chains": branching_chains,
            "species_with_gender_differences": gender_diff_count,
            "pokemon_with_shiny_reference": shiny_available_count,
            "mega_pokemon_entries": mega_pokemon_count,
            "regional_pokemon_entries": regional_pokemon_count,
            "gigantamax_pokemon_entries": gmax_pokemon_count,
        },
        "form_categories": form_category_counts,
        "species_by_generation": generations_count,
        "known_api_limitations": [
            "PokeAPI provides 2D sprites and official artwork/Home renders, NOT 3D meshes, rigs, or animations.",
            "Some newer Scarlet/Violet DLC or battle-only forms may have null official-artwork shiny URLs or missing back sprites.",
            "Evolution requirements for certain regional evolutions or multi-condition triggers may omit in-game flavor nuances; recorded directly from API fields without fabrication.",
            "PokeAPI does not provide 3D turnaround sheets (side/back orthographic blueprints) or PBR surface material maps.",
        ],
    }
    (DB_DIR / "database_index.json").write_text(json.dumps(index_obj, indent=2), encoding="utf-8")

    # Verify prototype families from live DB
    proto_species_names = {"charmander", "charmeleon", "charizard", "eevee", "meowth", "persian", "perrserker"}
    proto_chain_ids = {
        s["evolution_chain_id"]
        for s in species_list
        if s["name"] in {"charizard", "eevee", "meowth"}
    }
    proto_chains = [c for c in evolution_records if c["evolution_chain_id"] in proto_chain_ids]
    proto_species_ids = {sid for c in proto_chains for sid in c["species_ids"]}
    proto_pokemon = [p for p in pokemon_records if p["national_dex_id"] in proto_species_ids]

    report_lines = [
        "# Pokémon Database Report — Phase A2",
        "",
        f"**Generated At**: `{timestamp}`  ",
        f"**Primary Source**: PokéAPI (`{GRAPHQL_URL}`)  ",
        f"**Raw Cache**: `D:\\POKEMON_BEDROCK_PROJECT\\CACHE\\pokeapi\\`",
        "",
        "## 1. Database Inventory",
        "| File | Records | Size (KB) |",
        "| :--- | ---: | ---: |",
    ]
    for fname, cnt in [
        ("species.json", len(species_list)),
        ("pokemon.json", len(pokemon_records)),
        ("forms.json", len(forms_records)),
        ("evolution.json", len(evolution_records)),
        ("database_index.json", 1),
    ]:
        size_kb = (DB_DIR / fname).stat().st_size / 1024.0
        report_lines.append(f"| `DATABASE/{fname}` | {cnt:,} | {size_kb:,.1f} |")

    report_lines.extend(
        [
            "",
            "## 2. Dataset Coverage Summary",
            f"- **National Pokédex Species**: `{len(species_list):,}`",
            f"- **Total Pokémon Varieties/Entries**: `{len(pokemon_records):,}`",
            f"- **Total Form Records**: `{len(forms_records):,}`",
            f"- **Evolution Chains**: `{len(evolution_records):,}` (`{total_edges:,}` evolution transitions, `{branching_chains:,}` branching chains)",
            f"- **Species with Gender Differences**: `{gender_diff_count:,}`",
            f"- **Pokémon Entries with Shiny Reference Available**: `{shiny_available_count:,}` / `{len(pokemon_records):,}`",
            f"- **Mega Evolution Entries**: `{mega_pokemon_count:,}`",
            f"- **Regional Form Entries**: `{regional_pokemon_count:,}`",
            f"- **Gigantamax Entries**: `{gmax_pokemon_count:,}`",
            "",
            "### Species by Generation",
            "| Generation | Species Count |",
            "| :--- | ---: |",
        ]
    )
    for gen, cnt in generations_count.items():
        report_lines.append(f"| `{gen}` | {cnt:,} |")

    report_lines.extend(
        [
            "",
            "### Form Categories (`forms.json`)",
            "| Category | Form Records |",
            "| :--- | ---: |",
        ]
    )
    for cat, cnt in sorted(form_category_counts.items()):
        report_lines.append(f"| `{cat}` | {cnt:,} |")

    report_lines.extend(
        [
            "",
            "## 3. Proposed Prototype Families Verified in Database",
            f"Found `{len(proto_chains)}` evolution chains covering `{len(proto_species_ids)}` species and `{len(proto_pokemon)}` Pokémon variety entries:",
            "",
        ]
    )
    for ch in proto_chains:
        report_lines.append(f"### Evolution Chain #{ch['evolution_chain_id']} (`{', '.join(ch['species_names'])}`)")
        report_lines.append(f"- **Branching**: `{ch['is_branching']}`")
        for edge in ch["edges"]:
            req_str = ", ".join(
                "; ".join(f"{k}={v}" for k, v in r.items()) for r in edge["requirements"]
            ) or "none reported by API"
            report_lines.append(
                f"  - `{edge['from_species_name']}` -> `{edge['to_species_name']}` ({req_str})"
            )
        fam_pokes = [p for p in proto_pokemon if p["national_dex_id"] in ch["species_ids"]]
        report_lines.append(
            "- **Varieties in API**: "
            + ", ".join(
                f"`{p['name']}` ({p['form_classification']['category']}, shiny={'yes' if p['shiny_reference_available'] else 'no'})"
                for p in fam_pokes
            )
        )
        report_lines.append("")

    report_lines.extend(
        [
            "## 4. Unavailable Data & Honest API Limitations",
            "- PokéAPI does **not** supply 3D geometry, topology, UV maps, rigs, animations, or PBR textures.",
            "- PokéAPI does **not** supply orthographic side-view turnaround sheets; side/3D proportions must be derived during Blender modeling from official artwork + Home 3D renders + anatomical analysis.",
            "- Entries lacking `official_artwork_shiny` or `back_default` are recorded honestly as `null` rather than fabricated.",
            "- Certain regional/event-specific evolution conditions are stored verbatim as returned by PokéAPI.",
        ]
    )

    (REPORTS_DIR / "DATABASE_REPORT.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print(f"[DONE] Database built successfully: {len(species_list)} species, {len(pokemon_records)} pokemon, {len(forms_records)} forms, {len(evolution_records)} chains.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build BLOCK_01_POKEMON database from PokeAPI.")
    parser.add_argument("--refresh", action="store_true", help="Ignore local cache and re-fetch from PokeAPI.")
    args = parser.parse_args()
    build_database(refresh=args.refresh)
    return 0


if __name__ == "__main__":
    sys.exit(main())

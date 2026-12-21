import sys
sys.path.insert(0, r'D:\ATLAS\SYSTEMS\DISCORD_MANAGER\scripts')
from dashboard import sanitize_embed

huge = {
    "title": "T" * 400,
    "description": "D" * 5000,
    "fields": [
        {"name": "", "value": "", "inline": False},
        *[{"name": f"F{i}", "value": "X" * 1500, "inline": False} for i in range(30)],
    ],
    "footer": {"text": "F" * 3000},
    "timestamp": "",
}
clean = sanitize_embed(huge)

# Simulate steps
def _embed_len(emb):
    total = len(emb.get("title", "") or "") + len(emb.get("description", "") or "")
    total += len((emb.get("footer") or {}).get("text", "") or "")
    for fld in emb.get("fields", []):
        total += len(fld.get("name", "")) + len(fld.get("value", ""))
    return total

print("Initial total:", _embed_len(huge))

# After sanitize
print("Final total:", _embed_len(clean))
print("Description length:", len(clean.get("description", "")))
print("Footer length:", len(clean.get("footer", {}).get("text", "")))
print("Fields count:", len(clean.get("fields", [])))
for i, f in enumerate(clean["fields"]):
    print(f"Field {i}: name={len(f['name'])}, value={len(f['value'])}")

# Let's manually step through sanitize_embed
import copy
clean2 = copy.deepcopy(huge)

# Apply field truncation first (as in sanitize_embed)
raw_fields = clean2.get("fields") or []
sanitized_fields = []
for f in raw_fields[:25]:
    if not isinstance(f, dict):
        continue
    name = str(f.get("name") or "").strip() or "Field"
    val = str(f.get("value") or "").strip() or "N/A"
    sanitized_fields.append({
        "name": name[:256],
        "value": val[:1024],
        "inline": bool(f.get("inline", False)),
    })
clean2["fields"] = sanitized_fields
clean2["title"] = clean2["title"][:256] if clean2.get("title") else None
clean2["description"] = clean2["description"][:4096] if clean2.get("description") else None
if isinstance(clean2.get("footer"), dict) and "text" in clean2["footer"]:
    clean2["footer"]["text"] = clean2["footer"]["text"][:2048]
if not clean2.get("timestamp"):
    clean2.pop("timestamp", None)

print("\nAfter initial truncation total:", _embed_len(clean2))
print("Description len:", len(clean2.get("description", "")))

# Now apply total reduction loop
def debug_sanitize(embed):
    from dashboard import _truncate_text
    clean = dict(embed)
    # field truncation as above
    raw_fields = clean.get("fields") or []
    sanitized_fields = []
    for f in raw_fields[:25]:
        if not isinstance(f, dict):
            continue
        name = _truncate_text(str(f.get("name") or "").strip() or "Field", 256)
        val = _truncate_text(str(f.get("value") or "").strip() or "N/A", 1024)
        sanitized_fields.append({
            "name": name,
            "value": val,
            "inline": bool(f.get("inline", False)),
        })
    clean["fields"] = sanitized_fields
    if "title" in clean and clean["title"] is not None:
        clean["title"] = _truncate_text(clean["title"], 256)
    if "description" in clean and clean["description"] is not None:
        clean["description"] = _truncate_text(clean["description"], 4096)
    if isinstance(clean.get("footer"), dict) and "text" in clean["footer"]:
        clean["footer"] = {
            **clean["footer"],
            "text": _truncate_text(clean["footer"]["text"], 2048),
        }
    if not clean.get("timestamp"):
        clean.pop("timestamp", None)
    
    print("After individual limits total:", _embed_len(clean))
    
    while _embed_len(clean) > 6000 and clean["fields"]:
        overflow = _embed_len(clean) - 6000
        longest = max(clean["fields"], key=lambda x: len(x["value"]))
        if len(longest["value"]) <= 4:
            break
        new_len = max(4, len(longest["value"]) - overflow)
        longest["value"] = _truncate_text(longest["value"], new_len)
        print("Field reduction step, total:", _embed_len(clean))
    
    if _embed_len(clean) > 6000 and clean.get("description"):
        overflow = _embed_len(clean) - 6000
        clean["description"] = _truncate_text(clean["description"], max(0, len(clean["description"]) - overflow))
        print("Description reduction, total:", _embed_len(clean))
    if _embed_len(clean) > 6000 and isinstance(clean.get("footer"), dict) and clean["footer"].get("text"):
        overflow = _embed_len(clean) - 6000
        clean["footer"]["text"] = _truncate_text(clean["footer"]["text"], max(0, len(clean["footer"]["text"]) - overflow))
        print("Footer reduction, total:", _embed_len(clean))
    while _embed_len(clean) > 6000 and clean["fields"]:
        clean["fields"].pop()
        print("Field pop, total:", _embed_len(clean))
    
    return clean

print("\n--- Debugging sanitize_embed ---")
result = debug_sanitize(huge)
print("Final total:", _embed_len(result))
print("Fields remaining:", len(result["fields"]))
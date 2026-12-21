import sys
sys.path.insert(0, r'D:\ATLAS\SYSTEMS\DISCORD_MANAGER\scripts')
from dashboard import sanitize_embed

# Exact same huge embed as test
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

# Compute total as test does
total = (
    len(clean["title"]) + len(clean["description"]) + len(clean["footer"]["text"])
    + sum(len(f["name"]) + len(f["value"]) for f in clean["fields"])
)
print("Total per test formula:", total)
print("Fields count:", len(clean["fields"]))

# Also compute _embed_len
def _embed_len(emb):
    total = len(emb.get("title", "") or "") + len(emb.get("description", "") or "")
    total += len((emb.get("footer") or {}).get("text", "") or "")
    for fld in emb.get("fields", []):
        total += len(fld.get("name", "")) + len(fld.get("value", ""))
    return total
print("Total via _embed_len:", _embed_len(clean))

# Print lengths
print("Title len:", len(clean["title"]))
print("Description len:", len(clean["description"]))
print("Footer len:", len(clean["footer"]["text"]))
for i, f in enumerate(clean["fields"]):
    print(f"Field {i}: name={len(f['name'])}, value={len(f['value'])}")
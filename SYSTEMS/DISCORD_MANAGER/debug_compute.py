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

title_len = len(clean["title"])
desc_len = len(clean["description"])
footer_len = len(clean["footer"]["text"])
fields_sum = sum(len(f["name"]) + len(f["value"]) for f in clean["fields"])
total = title_len + desc_len + footer_len + fields_sum
print("Title:", title_len)
print("Description:", desc_len)
print("Footer:", footer_len)
print("Fields sum:", fields_sum)
print("Total:", total)
print("Fields count:", len(clean["fields"]))
for i, f in enumerate(clean["fields"]):
    print(f"Field {i}: name={len(f['name'])}, value={len(f['value'])}")
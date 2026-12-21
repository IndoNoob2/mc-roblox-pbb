import requests

URL = "https://graphql.pokeapi.co/v1beta2"
TYPES = [
    "pokemonspecies",
    "pokemon",
    "pokemonform",
    "evolutionchain",
    "pokemonevolution",
    "pokemonsprites",
    "pokemonformsprites",
]

query = "{\n" + "\n".join(
    f'  t{i}: __type(name: "{t}") {{ name fields {{ name type {{ name kind ofType {{ name kind }} }} }} }}'
    for i, t in enumerate(TYPES)
) + "\n}"

resp = requests.post(URL, json={"query": query}, timeout=30)
resp.raise_for_status()
data = resp.json()["data"]
for t_key, info in data.items():
    if not info:
        print(f"{t_key}: NOT FOUND")
        continue
    fields = [f["name"] for f in info["fields"]]
    print(f"{info['name']}: {fields}")

import json

with open("shop_ch1.json") as f:
    data = json.load (f)

print(f"Shop: {data['name']}")
print(f"City: {data['city']}")
print(f"Menu items: {len(data['menu'])}")

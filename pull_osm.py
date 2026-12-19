import json, urllib.request, urllib.parse
q = """
[out:json][timeout:120];
rel(9686809); map_to_area->.kab;
(
  relation["admin_level"="6"](area.kab);
  node["amenity"~"^(hospital|clinic)$"](area.kab);
  way["amenity"~"^(hospital|clinic)$"](area.kab);
);
out center tags;
"""
data = urllib.parse.urlencode({"data": q}).encode()
req = urllib.request.Request("https://overpass-api.de/api/interpreter", data=data, headers={"User-Agent":"eday25-data-viz/1.0"})
with urllib.request.urlopen(req, timeout=180) as r:
    j = json.load(r)
json.dump(j, open("osm-raw.json","w"))
els = j["elements"]
rels = [e for e in els if e["type"]=="relation"]
pts = [e for e in els if e["type"] in ("node","way")]
named = [e for e in pts if e.get("tags",{}).get("name")]
pusk = [e for e in named if "puskesmas" in e["tags"]["name"].lower() or "pustu" in e["tags"]["name"].lower()]
rs = [e for e in named if "rumah sakit" in e["tags"]["name"].lower() or e["tags"]["name"].strip().upper().startswith("RS")]
print("kecamatan relations:", len(rels), sorted(e["tags"].get("name","?") for e in rels))
print("facility points:", len(pts), "named:", len(named), "unnamed:", len(pts)-len(named))
print("puskesmas-named:", len(pusk), [e["tags"]["name"] for e in pusk])
print("hospital-named:", len(rs), [e["tags"]["name"] for e in rs])

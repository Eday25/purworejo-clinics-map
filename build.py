import json
j=json.load(open("osm-raw.json"))
pts=[]
for e in j["elements"]:
    if e["type"] not in ("node","way"): continue
    lat=e.get("lat") or e.get("center",{}).get("lat"); lon=e.get("lon") or e.get("center",{}).get("lon")
    if lat is None: continue
    name=e.get("tags",{}).get("name","")
    kind="unnamed"
    low=name.lower()
    if "puskesmas" in low or "pustu" in low: kind="puskesmas"
    elif name: kind="named"
    pts.append({"lat":lat,"lon":lon,"name":name,"kind":kind,"amenity":e["tags"].get("amenity","")})
json.dump(pts,open("points.json","w"),indent=1)
print(len(pts), {k:sum(1 for p in pts if p["kind"]==k) for k in ("puskesmas","named","unnamed")})

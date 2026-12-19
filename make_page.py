import json
pts=json.load(open("points.json"))
named=sorted([p for p in pts if p["name"]], key=lambda p:p["name"])
rows="".join(f"<tr><td>{p['name']}</td><td>{'Puskesmas (community health center)' if p['kind']=='puskesmas' else 'Other named facility'}</td><td>{p['lat']:.4f}, {p['lon']:.4f}</td></tr>" for p in named)
html=f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Clinics the Map Can't See — Purworejo, Indonesia</title>
<meta name="description" content="Purworejo Regency has 27 community health centers for about 795,000 people. The open map names only eight of them. A data visualization by Edi Sulistiyanto, December 2026.">
<style>
body{{font-family:Georgia,serif;margin:0;background:#faf7f0;color:#1c2420;line-height:1.55}}
main{{max-width:860px;margin:0 auto;padding:28px 20px 60px}}
h1{{font-size:2.2rem;line-height:1.15;margin:.2em 0}}
.dek{{font-size:1.15rem;color:#44514a}}
.stats{{display:flex;gap:14px;flex-wrap:wrap;margin:26px 0}}
.stat{{flex:1 1 160px;background:#fff;border:1px solid #ddd3c0;border-radius:12px;padding:16px}}
.stat b{{font-size:2rem;display:block}}
canvas{{width:100%;height:auto;background:#eef3ec;border:1px solid #cbd8c6;border-radius:12px}}
.legend span{{display:inline-block;margin-right:18px}}
.dot{{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:6px;vertical-align:-1px}}
table{{width:100%;border-collapse:collapse;background:#fff;font-size:.92rem}}
td,th{{border-bottom:1px solid #e5ddcb;padding:7px 9px;text-align:left}}
.small{{font-size:.88rem;color:#55625a}}
.bar{{height:26px;border-radius:6px;overflow:hidden;display:flex;margin:10px 0 4px}}
.bar div{{height:100%}}
</style></head><body><main>
<p class="small">DATA VISUALIZATION · PURWOREJO REGENCY, CENTRAL JAVA, INDONESIA · DECEMBER 2026</p>
<h1>The clinics the map can't see</h1>
<p class="dek">Purworejo Regency runs <b>27 puskesmas</b> — public community health centers — for roughly <b>795,000 people</b> across 16 districts. But when a resident opens the open map that many health apps are built on, most of those clinics have no name. Some have no pin at all.</p>
<div class="stats">
<div class="stat"><b>27</b>puskesmas officially operating (Central Java Health Office)</div>
<div class="stat"><b>8</b>points on OpenStreetMap actually named “Puskesmas”</div>
<div class="stat"><b>44</b>hospital/clinic points mapped in the regency</div>
<div class="stat"><b>23</b>of those 44 points have no name at all</div>
</div>
<h2>Every mapped health facility, by what the map calls it</h2>
<p class="legend"><span><i class="dot" style="background:#0b7a55"></i>Named puskesmas (8)</span><span><i class="dot" style="background:#2563eb"></i>Other named facility (13)</span><span><i class="dot" style="background:#d97706"></i>Unnamed point (23)</span></p>
<canvas id="map" width="1000" height="640"></canvas>
<p class="small">Each dot is one OpenStreetMap point tagged amenity=hospital or amenity=clinic inside Purworejo Regency, pulled 20 December 2026 via the Overpass API. Position is geographic; north is up. Hover/tap a dot for its name. The unnamed orange points are real mapped buildings whose identity the open data does not record — a resident searching by name will not find them.</p>
<h2>The naming gap, in one bar</h2>
<div class="bar"><div style="background:#0b7a55;width:18.2%"></div><div style="background:#2563eb;width:29.5%"></div><div style="background:#d97706;width:52.3%"></div></div>
<p class="small">Share of the 44 mapped facility points: 18% named puskesmas · 30% other named · 52% unnamed. Against the official count, at most 8 of 27 puskesmas (30%) are findable by name on the open map — and one of the eight is a sub-center (puskesmas pembantu), so the true figure is lower.</p>
<h2>Why it matters</h2>
<p>A puskesmas is where most Indonesians first meet the health system: vaccinations, maternal care, referrals. In a regency of about 795,000 people, 27 centers mean roughly one per 29,000 residents — before geography, hills in the north and the coast in the south, stretches that distance further. When the open map cannot name a clinic, routing apps, aid dashboards and residents themselves plan around a blank. The fix is unglamorous and local: someone who knows the building adds its name. This page is an invitation to do exactly that, district by district.</p>
<h2>The 21 facilities the map can name</h2>
<table><tr><th>Name as mapped</th><th>Type</th><th>Coordinates</th></tr>{rows}</table>
<h2>Method &amp; sources</h2>
<p class="small">Facility points: OpenStreetMap (© OpenStreetMap contributors, ODbL), Overpass API query for amenity=hospital/clinic within the Purworejo Regency boundary relation, 20 December 2026; 44 points, classified by whether the name tag exists and contains “Puskesmas”. Official puskesmas count (27): Central Java Provincial Health Office, Buku Data Dasar Puskesmas &amp; RS and provincial health profiles. Population (~795,033, 2024): BPS–Statistics Indonesia, Purworejo Regency in Figures 2025. Counts were recomputed from the raw pull for this page; the pull script and raw data are in the project repository.</p>
<p class="small">By Edi Sulistiyanto, Grabag, Purworejo. Produced with AI assistance for data pulling, counting and page building; every figure was checked against the sources above before publication. Published December 2026.</p>
</main>
<script>
const pts={json.dumps(pts)};
const c=document.getElementById('map'),x=c.getContext('2d');
const lats=pts.map(p=>p.lat),lons=pts.map(p=>p.lon);
const la0=Math.min(...lats)-.02,la1=Math.max(...lats)+.02,lo0=Math.min(...lons)-.02,lo1=Math.max(...lons)+.02;
const col={{puskesmas:'#0b7a55',named:'#2563eb',unnamed:'#d97706'}};
function draw(hi){{
 x.clearRect(0,0,c.width,c.height);
 x.strokeStyle='#d7e2d2';for(let i=1;i<6;i++){{x.beginPath();x.moveTo(c.width*i/6,0);x.lineTo(c.width*i/6,c.height);x.stroke();x.beginPath();x.moveTo(0,c.height*i/6);x.lineTo(c.width,c.height*i/6);x.stroke();}}
 pts.forEach((p,i)=>{{const px=(p.lon-lo0)/(lo1-lo0)*c.width,py=(1-(p.lat-la0)/(la1-la0))*c.height;p._x=px;p._y=py;
  x.beginPath();x.arc(px,py,i===hi?13:9,0,7);x.fillStyle=col[p.kind];x.globalAlpha=i===hi?1:.82;x.fill();x.globalAlpha=1;x.strokeStyle='#fff';x.lineWidth=2;x.stroke();}});
 if(hi>=0){{const p=pts[hi],t=p.name||'(unnamed facility point)';x.font='bold 21px Georgia';const w=x.measureText(t).width+22;
  let bx=Math.min(Math.max(p._x-w/2,6),c.width-w-6),by=p._y-58<6?p._y+22:p._y-58;
  x.fillStyle='#1c2420';x.beginPath();x.roundRect(bx,by,w,36,8);x.fill();x.fillStyle='#fff';x.fillText(t,bx+11,by+24);}}
}}
draw(-1);
function pick(e){{const r=c.getBoundingClientRect(),mx=(e.clientX-r.left)*c.width/r.width,my=(e.clientY-r.top)*c.height/r.height;
 let best=-1,bd=1e9;pts.forEach((p,i)=>{{const d=(p._x-mx)**2+(p._y-my)**2;if(d<bd){{bd=d;best=i;}}}});draw(bd<1600?best:-1);}}
c.addEventListener('mousemove',pick);c.addEventListener('click',pick);c.addEventListener('mouseleave',()=>draw(-1));
</script></body></html>"""
open("index.html","w").write(html)
print("index.html",len(html))

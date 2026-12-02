# 지도 모양 자료(geojson) → index.html 안에 넣을 SVG 경로를 만드는 도구 (그림으로 보기 > 지도 화살표)
# 쓰는 법: python3 tools/make-map-paths.py (shapely 필요). 웹앱 ①의 map-data/ 를 읽기만 하고, 이 앱 index.html 의 const MAPS= 한 줄을 바꿔 넣음
# 투영 공식은 index.html 의 KPROJ / WPROJ 와 똑같아야 한다.
import json, math, os
from shapely.geometry import shape, box, Polygon, MultiPolygon
from shapely.ops import transform
from shapely.validation import make_valid
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'food-distance-map', 'map-data')
OUT_HTML = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html')

# (가) 한반도 지도: 등장방형 + 위도 36도 보정  x=(lon-124)*cos36*100, y=(39.2-lat)*100
K = math.cos(math.radians(36))
def kxy(lon, lat): return ((lon-124)*K*100, (39.2-lat)*100)
# (나) 세계 지도: 등장방형  x=lon*4 (경도 0~360, 서경은 +360), y=(75-lat)*4
def wxy(lon, lat): return (lon*4, (75-lat)*4)

def to_path(geom, fn, nd=1):
    polys = [geom] if isinstance(geom, Polygon) else list(geom.geoms) if hasattr(geom,'geoms') else []
    out = []
    for p in polys:
        if not isinstance(p, Polygon) or p.is_empty: continue
        for ring in [p.exterior]:
            pts = [fn(x, y) for x, y in ring.coords]
            s = 'M' + 'L'.join(f'{x:.{nd}f} {y:.{nd}f}' for x, y in pts[:-1]) + 'Z'
            out.append(s)
    return ''.join(out)

def load(geom):
    polys = [geom['coordinates']] if geom['type'] == 'Polygon' else geom['coordinates']
    ps = []
    for rings in polys:
        rings = [r for r in rings if len(r) >= 4]
        if rings: ps.append(Polygon(rings[0], rings[1:]))
    return make_valid(MultiPolygon(ps))

res = {'korea': {}, 'world': {}}
ea = json.load(open(os.path.join(here, 'east-asia-50m.geojson'), encoding='utf-8'))
clip = box(117.5, 29.5, 140.5, 44.5)
for f in ea['features']:
    g = load(f["geometry"]).intersection(clip)
    if g.is_empty: continue
    g = g.simplify(0.006, preserve_topology=True)
    res['korea'][f['properties']['iso']] = to_path(g, kxy)

w = json.load(open(os.path.join(here, 'world-110m.geojson'), encoding='utf-8'))
wclip = box(-180, -58, 180, 78)
for f in w['features']:
    iso = f['properties']['iso']
    g = load(f["geometry"]).intersection(wclip)
    if g.is_empty: continue
    g = g.simplify(0.12, preserve_topology=True)
    # 작은 섬은 지움(필리핀·일본·뉴질랜드는 남김)
    if hasattr(g, 'geoms'):
        keep = [p for p in g.geoms if isinstance(p, Polygon) and (p.area > 0.25 or iso in ('PHL','JPN','NZL','KOR','IDN','TWN'))]
        g = MultiPolygon(keep) if keep else g
    key = iso if iso not in res['world'] else iso + '_'
    res['world'][key] = res['world'].get(key, '') + to_path(g, wxy)

# index.html 의 'const MAPS=' 줄을 새 경로로 바꿔 넣는다
import re
js = 'const MAPS=/*MAPS*/' + json.dumps(res, ensure_ascii=False, separators=(',', ':')) + ';'
ip = OUT_HTML
html = open(ip, encoding='utf-8').read()
html, n = re.subn(r'^const MAPS=/\*MAPS\*/.*;$', lambda m: js, html, count=1, flags=re.M)
assert n == 1, 'index.html 에서 const MAPS= 줄을 못 찾음'
open(ip, 'w', encoding='utf-8').write(html)
print('korea', sum(len(v) for v in res['korea'].values()), 'world', sum(len(v) for v in res['world'].values()))
print(sorted(res['world'].keys()))

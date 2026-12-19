"""annot_src.tsv (hand transcription, crop-relative positions) -> annotations.csv + annotations.geojson.
Main-map items are placed by the georef.json polynomial; inset items get their inset's anchor town (jittered);
notes-box, table, diagram and title items get no coordinates. python3 -I build_annotations.py"""
import csv, json, math, os, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
geo = json.load(open(os.path.join(HERE, 'georef.json')))
def terms(x, y): return np.stack([np.ones_like(x), x, y, x * x, x * y, y * y], -1)
off = np.array(geo['pixel_norm']['offset']); sc = geo['pixel_norm']['scale']; cf = np.array(geo['forward_coeffs'])
def px2ll(x, y):
    q = (np.array([x, y], float) - off) / sc
    X, Y = (terms(np.array([q[0]]), np.array([q[1]])) @ cf)[0]
    return math.degrees(2 * math.atan(math.exp(Y / 6378137.0)) - math.pi / 2), math.degrees(X / 6378137.0)
ANCHOR = {'Patani': (6.869, 101.250), 'Singora': (7.198, 100.595), 'KotaBharu': (6.170, 102.220), 'Kuantan': (3.800, 103.345),
          'Mersing': (2.430, 103.840), 'BatuPahat': (1.840, 102.920), 'SingaporeWest': (1.275, 103.800), 'SingaporeEast': (1.330, 103.960)}
rows = list(csv.DictReader(open(os.path.join(HERE, 'annot_src.tsv')), delimiter='\t'))
out = []; cnt = collections.Counter()
for i, r in enumerate(rows):
    X = int(r['x0']) + 2 * int(r['u']); Y = int(r['y0']) + 2 * int(r['v'])
    kind = r['kind']; ja = r['text_ja']
    if kind in ('terrain', 'note', 'road') and ('徒渉' in ja): kind = 'ford'
    if kind == 'road' and ja.count('/') == 1 and ja.replace('/', '').isdigit(): kind = 'river'
    area = r['area']; lat = lon = ''; how = ''
    if area == 'main':
        lat, lon = px2ll(X, Y); how = 'polynomial'
    elif area.startswith('inset:'):
        a = ANCHOR[area.split(':')[1]]; k = cnt[area]; cnt[area] += 1
        ang = k * 2.39996; rr = 0.004 * math.sqrt(k)  # golden-angle spiral so markers do not stack
        lat, lon = a[0] + rr * math.sin(ang), a[1] + rr * math.cos(ang); how = 'inset_anchor'
    out.append(dict(id='JG%04d' % (i + 1), kind=kind, text_ja=ja, text_en=r['text_en'], value=r['value'], pixel_x=X, pixel_y=Y,
                    lat=round(lat, 5) if lat != '' else '', lon=round(lon, 5) if lon != '' else '', conf=r['conf'], area=area, placement=how))
fields = ['id', 'kind', 'text_ja', 'text_en', 'value', 'pixel_x', 'pixel_y', 'lat', 'lon', 'conf', 'area', 'placement']
with open(os.path.join(HERE, 'annotations.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=fields); w.writeheader(); w.writerows(out)
feats = []
for o in out:
    props = {k: o[k] for k in fields if k not in ('lat', 'lon')}
    g = {'type': 'Point', 'coordinates': [o['lon'], o['lat']]} if o['lat'] != '' else None
    feats.append({'type': 'Feature', 'geometry': g, 'properties': props})
json.dump({'type': 'FeatureCollection', 'name': 'jp_geog_1m_annotations',
           'source': 'JACAR C14110770800, 英領馬来兵要地誌図 1:1,000,000, 25th Army HQ, 1 Oct 1941',
           'features': feats}, open(os.path.join(HERE, 'annotations.geojson'), 'w'), ensure_ascii=False, indent=0)
print(len(out), collections.Counter(o['kind'] for o in out), collections.Counter(o['placement'] or 'none' for o in out))

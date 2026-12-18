"""Write map/viewer/index.html: Leaflet viewer of warped pilot sheets over OSM, with check points.

Inputs: map/viewer/<layer>.png + .json (from warp.py), map/frames/<frame>_check.json (towncheck.py).
Re-run: python map/build_viewer.py
"""
import json, pathlib

V = pathlib.Path(__file__).with_name("viewer")
F = pathlib.Path(__file__).with_name("frames")
LAYERS = [  # (png, label, check json, datum key)
    ("hind1076_3B.png", "HIND 1076 sheet 3B Kuala Lumpur (1945, 1:253,440)", "hind1076_3B_check.json", "kertau"),
    ("gsgs4253_pahang1.png", "GSGS 4253 Pahang sheet 1 (War Office reprint Jan 1942 of FMS 1928)", "gsgs4253_pahang1_check.json", "kertau"),
]
layers = []
for png, label, chk, datum in LAYERS:
    meta = json.loads((V / png.replace(".png", ".json")).read_text())
    c = json.loads((F / chk).read_text())[datum]
    layers.append(dict(png=png, label=label, bounds=meta["bounds_wgs84"], stats=c["stats"],
                       points=[dict(name=p["name"], kind=p["kind"], true=p["true"], map=p["map"], de=p["de"], dn=p["dn"],
                                    d=p["d"], used=p["used"]) for p in c["points"]]))

HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Malaya 1942 map pilot</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
 html,body{margin:0;height:100%;font:13px/1.35 system-ui,sans-serif}
 #map{position:absolute;inset:0}
 #panel{position:absolute;z-index:1000;top:10px;right:10px;background:#fffffff0;padding:10px 12px;border-radius:6px;
        box-shadow:0 1px 4px #0004;max-width:330px}
 #panel h3{margin:0 0 6px;font-size:14px} #panel label{display:block;margin:4px 0}
 .note{color:#555;font-size:12px}
</style></head><body>
<div id="map"></div>
<div id="panel">
 <h3>Malaya 1942: georeferencing pilot</h3>
 <div id="layers"></div>
 <label>Sheet opacity <input id="op" type="range" min="0" max="1" step="0.05" value="0.75"></label>
 <label>Residual vectors &times; <select id="ex"><option>1</option><option>5</option><option selected>10</option><option>20</option></select></label>
 <div class="note">Green dot = true (modern WGS84) position. Line points to where the warped sheet puts the
 feature (scaled). Dashed = railway station, cross-track component only. Click for numbers.</div>
 <div id="stats" class="note"></div>
</div>
<script>
const LAYERS = __LAYERS__;
const map = L.map('map').setView([3.6, 101.6], 9);
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {maxZoom: 18,
  attribution: '&copy; OpenStreetMap contributors | sheets: ANU Map Collection (HIND 1076, copyright expired), UT PCL (GSGS 4253, AMS reprint)'}).addTo(map);
const overlays = [], vecs = L.layerGroup().addTo(map);
const box = document.getElementById('layers');
LAYERS.forEach((ly, i) => {
  const o = L.imageOverlay(ly.png, ly.bounds, {opacity: 0.75});
  if (i === 0) o.addTo(map);
  overlays.push(o);
  const id = 'ly' + i;
  box.insertAdjacentHTML('beforeend', `<label><input type="checkbox" id="${id}" ${i === 0 ? 'checked' : ''}> ${ly.label}</label>`);
  document.getElementById(id).onchange = e => { e.target.checked ? o.addTo(map) : map.removeLayer(o); draw(); };
});
document.getElementById('op').oninput = e => overlays.forEach(o => o.setOpacity(+e.target.value));
document.getElementById('ex').onchange = draw;
function draw() {
  vecs.clearLayers();
  const k = +document.getElementById('ex').value; let s = '';
  LAYERS.forEach((ly, i) => {
    if (!map.hasLayer(overlays[i])) return;
    const st = ly.stats;
    s += `<p><b>${ly.png}</b>: ${st.n_point} point features RMS ${st.rms_point} m (max ${st.max_point} m, mean shift E ${st.mean_de} / N ${st.mean_dn} m); ` +
         `${st.n_track} stations, median cross-track ${st.median_track_d} m.</p>`;
    ly.points.forEach(p => {
      const t = p.true, dlat = p.dn / 110574 * k, dlon = p.de / (111320 * Math.cos(t[0] * Math.PI / 180)) * k;
      const col = !p.used ? '#999' : (p.d < 150 ? '#1a9641' : p.d < 350 ? '#e6a700' : '#d7191c');
      const pop = `<b>${p.name}</b><br>${p.kind === 'track' ? 'cross-track ' : ''}residual ${p.d.toFixed(0)} m ` +
                  `(E ${p.de.toFixed(0)}, N ${p.dn.toFixed(0)})${p.used ? '' : '<br>excluded from stats'}`;
      L.circleMarker(t, {radius: 4, color: '#063', fillColor: '#2c2', fillOpacity: 1, weight: 1}).bindPopup(pop).addTo(vecs);
      L.polyline([t, [t[0] + dlat, t[1] + dlon]], {color: col, weight: 3, dashArray: p.kind === 'track' ? '4 4' : null})
        .bindPopup(pop).addTo(vecs);
    });
  });
  document.getElementById('stats').innerHTML = s;
}
draw();
</script></body></html>
"""
(V / "index.html").write_text(HTML.replace("__LAYERS__", json.dumps(layers)))
print("wrote", V / "index.html")

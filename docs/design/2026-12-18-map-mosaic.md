# Map underlay: HIND 1076 mosaic

Date: 2026-12-18. Scope: the game's map underlay. This is a seamless, georeferenced mosaic of the period quarter-inch series **HIND 1076** (Survey of India edition of GSGS 4218, Malaya, 1:253,440, 1944–45), built from the ANU scans. It follows the pilot in `docs/design/2026-12-18-map-pilot.md`.

Everything large is in `cache/` (git-ignored). The scripts are in `map/`, and the small outputs are in `map/mosaic/`.

## 1. Result

| Output | Where | Size |
|---|---|---|
| 22 warped sheets (EPSG:3857, 25 m/px, RGBA, WebP-compressed GeoTIFF q90, plus a `.json` world file each) | `cache/maps/warped/<key>_3857.tif/.json` | 155 MB |
| XYZ tile pyramid, 256 px WebP q80, transparent where there is no data, z6–z12 | `cache/maps/tiles/{z}/{x}/{y}.webp` + `tiles.json` | 4,036 tiles, 51.7 MB |
| Preview of the whole mosaic: 100 m/px, 5566 × 7640 px, WebP q75, alpha | `map/mosaic/preview.webp` + `preview.json` | 3.7 MB |
| Viewer (tiles ↔ preview toggle) | `map/mosaic/viewer.html` | |
| Per-sheet fit, station checks, seam picks | `map/mosaic/sheets_fit.csv`, `stationcheck.csv`, `seam_picks.csv` | |
| Seam crops | `map/mosaic/samples/*.jpg` | 52–64 kB each |

Tiles per zoom:

| z | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|
| tiles | 4 | 8 | 17 | 57 | 202 | 783 | 2,965 |
| MB | 0.01 | 0.03 | 0.12 | 0.54 | 2.3 | 8.7 | 40.0 |

**Coverage:** 100–105°E, 1°10′–8°N (WGS84). This is the whole peninsula from Singora/Hat Yai to Singapore, in one uniform 1944–45 series except for sheet 2A (see §5).

## 2. Pipeline (`map/mosaic.py`)

The pipeline handles one sheet at a time and is resumable: a sheet whose warped GeoTIFF and world file already exist is skipped. For each sheet it does the following.

1. **Download** the 300 dpi TIFF from ANU into `cache/maps/anu/`.
   - The DSpace server limits each connection to about 0.6–1 MB/s, so the next 3 sheets download in parallel threads.
   - At most 4 raw TIFFs (about 0.5 GB) are on disk at once.
   - Downloads resume with HTTP Range after a connection reset; there was one reset in this run.
2. **Fit the neatline** with `fitframe.py`, writing `map/frames/<key>.json`. Two changes from the pilot made it work on all sheets:
   - **Robust border detection.** The thick border is found per segment and the median taken, because a 0.4° scan rotation smeared the full-width profile on 2F.
   - **A black-ink mask** (max(R,G,B) < 140) replaces grey < 110. On some sheets (2F) the neatline scans at about (138,134,112), too light for the old threshold, so the fit locked onto the 10,000-yd grid line inside it. Purple grid figures in the margin are now ignored.
   - On 3B the new fit moves the corners by under 0.5 px.
3. **Gate the fit.** A sheet is accepted only if all of the following hold:
   - every edge fits a straight line within 3 px RMS;
   - the face is within 2% of its nominal size, computed from the sheet-plane projection of the corner graticule;
   - the corners are square within 1°.

   Otherwise the raw TIFF is kept and the sheet is reported as failed.
4. **Warp** (`warp.py`) to EPSG:3857 at 25 m/px, clipped to the neatline.
   - The output sits on one global 25 m grid (origin 0,0), so neighbours abut pixel for pixel with no overlap.
   - The datum shift is Kertau 1968 → WGS84 (EPSG:4245 → 4326), as in the pilot.
5. **Check** with `towncheck.py` where hand-picked checkpoints exist (3B), then **delete the raw TIFF**.

### Sheets with a short face

The gate caught 4 sheets whose printed face is not the full degree square. The corner values were read off the scans, and the remainder of each square is open sea. They are listed in `inventory_bbox.FACE`:

| Sheet | Face |
|---|---|
| 3F Port Dickson | 101–102°E, **2°15′**–3°N |
| 3 G & K Malacca | 102–103°E, **1°45′**–3°N (1.25°, not 2° as assumed in the pilot) |
| 3L Singapore | 103–104°E, **1°10′**–2°N |
| 4I Sedili Besar | 104–105°E, **1°10′**–2°N |

2F's face is sheared by 0.39°: its top and bottom edges are tilted and its sides are vertical. The projective fit absorbs this, so the squareness gate was relaxed from 0.3° to 1°.

Processing: 22 of 22 sheets (21 HIND 1076 + the 2A stand-in), with no failures after these fixes. Run time was about 25 minutes, almost all of it downloading.

## 3. Accuracy

### 3.1 Frame fit (`map/mosaic/sheets_fit.csv`)

- **Edge-line RMS:** 0.3–1.7 px on every edge of every sheet. That is 7–36 m on the ground (1 px = 21.5 m).
- **Face size against nominal:** E–W −0.6% to +0.3%; N–S −0.4% to −1.0% (typically −0.8%). The N–S figure is the paper shrinkage the pilot found on 3B. The projective fit removes it.
- **Squareness:** within 0.4° on every sheet.

| Sheet | Edge RMS px (t b l r) | dW % | dH % | Skew ° |
|---|---|---|---|---|
| 2E Alor Star | 0.48 0.76 0.67 0.66 | +0.10 | −0.90 | −0.27 |
| 2F Yala | 1.00 0.79 1.00 0.60 | −0.58 | −0.57 | −0.39 |
| 2G Kota Bharu | 0.60 1.24 1.17 1.70 | −0.13 | −0.63 | −0.15 |
| 2I Penang | 0.78 0.76 0.62 0.50 | −0.19 | −0.66 | +0.01 |
| 2J Grik | 0.75 1.00 0.61 1.35 | −0.22 | −0.41 | −0.10 |
| 2K Tanah Merah | 0.65 1.29 0.81 0.45 | −0.20 | −0.81 | −0.23 |
| 2L Kuala Trengganu | 0.68 1.23 0.40 0.49 | +0.02 | −0.88 | −0.15 |
| 2M Matang | 0.76 1.33 1.38 1.26 | +0.11 | −0.63 | −0.04 |
| 2N Ipoh | 1.19 0.76 1.38 1.44 | +0.06 | −0.74 | −0.04 |
| 2O Kuala Lipis | 0.75 1.22 0.65 1.32 | −0.11 | −0.80 | −0.05 |
| 2P Chukai | 0.66 1.31 0.67 0.57 | +0.02 | −0.79 | −0.21 |
| 3A Bagan Datoh | 0.89 0.74 0.36 0.56 | +0.15 | −0.89 | −0.08 |
| 3B Kuala Lumpur | 0.53 1.62 0.52 1.11 | +0.27 | −0.82 | +0.07 |
| 3C Temerloh | 0.84 0.75 0.90 0.85 | −0.28 | −0.83 | −0.14 |
| 3D Kuantan | 1.09 1.16 1.07 0.91 | +0.15 | −0.61 | −0.07 |
| 3F Port Dickson | 0.77 1.19 0.53 0.93 | +0.26 | −1.03 | −0.18 |
| 3 G & K Malacca | 0.98 1.40 0.84 1.08 | +0.03 | −0.78 | −0.19 |
| 3H Mersing | 0.52 1.04 0.89 0.49 | −0.03 | −0.80 | −0.07 |
| 3L Singapore | 0.55 0.78 0.59 0.49 | +0.10 | −0.59 | −0.27 |
| 4E Pulau Tioman | 0.62 0.68 0.78 0.69 | −0.05 | −0.44 | −0.01 |
| 4I Sedili Besar | 1.28 0.50 0.61 1.07 | −0.07 | −0.61 | −0.07 |
| 2A stand-in: L509 NB 47-3 | 1.28 0.45 0.30 0.44 | −0.62 | −0.87 | −0.12 |

The 3B point check (`towncheck.py`, 7 points and 6 stations) is unchanged from the pilot within rounding: point RMS 346 m, cross-track median 32 m.

### 3.2 Railway stations (`map/stationcheck.py`, `map/mosaic/stationcheck.csv`)

The check uses 20 stations with Wikipedia coordinates on 13 sheets, 19 of them usable (Tumpat is a terminus and was not used).

Because the raw scans are deleted, the check is done on the warped mosaic:
- a 3 km crop around each modern position is made, with a crosshair;
- the **cross-track** distance to the railway's centreline is read by eye, to about ±25 m.

As in the pilot, a station's position along the track is not usable at this scale.

**Results:** median **72 m**; RMS 156 m; mean shift E +21 m, N +14 m (no systematic bias).

| Residual | Stations |
|---|---|
| ≤ 110 m | 14 of 19: Hat Yai 25, Padang Besar 48, Alor Setar 72, Gurun 32, Yala 86, Su-ngai Kolok 17, Ipoh 75, Kuala Lipis 42, Mentakab 12, Seremban 108, Tampin 105, Gemas 12, Segamat 59, Kluang 12 |
| 140–200 m | Kulai 143, Tapah Road 199 |
| ≥ 250 m | Bukit Mertajam 249 and Labis 300 (both rebuilt in the 2010s double-tracking; picks ambiguous); Pattani/Khok Pho 446 (Wikipedia gives only 4 decimals; the crosshair sits clear of the line) |

### 3.3 Seams (`map/seams.py`, `map/mosaic/seam_picks.csv`, `map/mosaic/samples/`)

At 15 crossings of roads, railways or rivers over 14 sheet joins, the offset along the join was read from ×3 crops:
- **median 25 m, mean 58 m**;
- 12 of 15 are ≤ 55 m, 2 are 100–150 m;
- one is 330 m: a jungle track and river at G Lebah on the 2N/3B join (101.53°E), hill-country detail.

The trunk road and railway cross every join they meet within 0–80 m:

| Join | Place | Road | Rail |
|---|---|---|---|
| 2E/2I | Alor Star–Gurun | +35 m | +80 m |
| 2N/3B | Sungkai | +40 m | 0 m |
| 3B/3F | Kajang | +40 m | 0 m |
| 3GK/3H | Labis | | 0 m |
| 3GK/3L | Ayer Hitam | +40 m | |
| 3H/3L | Rengam | | +25 m |

The sheets were evidently compiled to join. The offsets show **no systematic per-sheet pattern**, so no per-sheet shifts were applied. `georef.Sheet` and `warp.py --shift E N` support them if a later check finds one.

An automatic seam matcher was tried and dropped. It cross-correlated colour-masked roads, rivers and contours along each join, and also tried line-crossing matching. Crossings at a join are sparse, contours are ambiguous, and its results scattered by 80–250 m. Black ink has to be excluded in any case: **the 10,000-yd grid is printed independently on each sheet and visibly does not join** (by up to about 275 m). That is consistent with the pilot's finding that the grid is worse than the graticule.

**Visible seam artefact:** each sheet keeps its thin neatline, so joins show as a hairline. The sheets also differ slightly in paper tone and printing density (2J and 3B are darker). Both are cosmetic.

Samples (each about 60 kB):
- `seam_2N-3B_sungkai.jpg`
- `seam_3B-3F_kajang.jpg`
- `seam_2A-2E_hatyai_standin.jpg`

## 4. Zoom levels

The source is 25 m/px. In Web Mercator, z12 is about 38 m/px at 4°N and z13 is about 19 m/px. **z12 was chosen as the top zoom.**

- **The trade-off.** z12 downsamples the sheets by 1.5×. All lettering, road classes and 250-ft contours stay legible (checked in the viewer at Sungkai/Trolak). z13 would upsample, adding about 12,000 tiles and roughly 150 MB with no new information. Leaflet overzooms z12 to z13–14 if wanted.
- **For the game (5–10 km hexes):**
  - z9 (305 m/px) gives 16–33 px per hex. Use it for the theatre view.
  - **z10–z11 (153–76 m/px) give 33–130 px per hex.** This is the natural play scale: towns, roads and rail read clearly.
  - z12 is for close reading of the period detail.
  - Recommended range is **z7–z12**, defaulting to z10.
- **The preview** is at 100 m/px, between z10 and z11. It is good enough for the artifact at the operational scale. Fine lettering needs the tiles.

## 5. Gap: sheet 2A (Singora / Hat Yai)

**ANU has no HIND 1076 2A.** ANU's open API was searched for "Songkhla", "Singora", "Hat Yai", "L509" and "NB 47-4". It holds only two other Thai sheets:
- the AMS L509 sheet **NB 47-3 "Changwat Songkhla"** (1st edn 1964, 1:250,000, 165 MB);
- NB 47-2 Phuket, which is out of the area.

ANU also has a 1966 1:1M sheet NB 47, which is too coarse to be useful.

**NB 47-3 covers 99°30′–101°E, 7–8°N, so it covers all of 2A.** This includes Singora, Hat Yai, Phatthalung, Thale Sap and the Songkhla branch. It was processed as a **stand-in, flagged in its metadata** (`standin` in `preview.json` and in the warped sheet's `.json`; dashed orange outline in the viewer):

- Frame: the same `fitframe.py` neatline fit with corner values 99.5–101°E, 7–8°N. Edge RMS was 0.3–1.3 px and the face was −0.6% / −0.9% against nominal.
- Projection: Transverse Mercator (UTM zone 47, Everest 1830; `proj`/`ellps` keys in the frame JSON).
- Datum: Indian 1954 (EPSG:4239) → WGS84. The margin names only the Everest spheroid. Indian 1975 would put it about 180 m further NE.
- Clip:
  - E–W: clipped to 100–101°E (the Kertau meridians), so it lines up with the HIND sheets.
  - N–S: clipped at its own 7°N neatline.
- Check: Hat Yai Junction is 25 m cross-track. The Hat Yai–Padang Besar railway lines up across the join.

**Remaining gap:** a **~350 m no-data strip** separates 2A from 2E along 7°N.
- About 300 m of this is real. The L509 face ends at 7°N (Indian 1954), while 2E ends at 7°N (Kertau), and in WGS84 the two parallels are about 300 m apart.
- The other 33 m is the inset that drops the L509 neatline.
- The strip was left transparent rather than filled with the L509 collar.

**Caveat:** the stand-in shows 1964 content, not 1941: post-war roads, the modern town extents and the Thai railway as of 1964. It looks different from the HIND sheets (green tint and UTM grid). It is a geographic placeholder only. The 1941 network north of the frontier still needs building from Kirby Map 5/8 and the 1942 sources, as the pilot proposed.

## 6. Viewer (`map/mosaic/viewer.html`)

The viewer is Leaflet from cdnjs, with no external tiles. It has:

- **Period map:** a radio toggle between the **tile pyramid** and the **single preview**.
  - Tiles are read from `../../cache/maps/tiles` (override with `?tiles=<url>`). When serving the repo root locally, tiles are the default.
  - If `tiles.json` is not reachable, as in an artifact, the tile option is disabled and the preview is shown.
- **Map opacity** slider.
- **Natural Earth reference** toggle (coast, roads, rail, towns from `basemap.json`). The viewer tries `basemap.json` beside the page first, then `../viewer/basemap.json`.
- **Sheet outlines and labels**, with the stand-in dashed.

**To publish as an artifact,** upload these four files flat: `viewer.html`, `preview.webp`, `preview.json` and `map/viewer/basemap.json`.

Tested with headless Playwright (Chromium, Leaflet routed to a local npm copy):
- tiles at z7 and z12 (Sungkai/Trolak);
- the preview with the Natural Earth overlay;
- the flat artifact layout, where the tile option is correctly disabled and the preview shows.

The only console errors are the expected 404s:
- the `tiles.json` probe when tiles are absent;
- sea tiles that were never written;
- the first `basemap.json` path when the page runs from the repo.

## 7. Re-running

```
.venv-map/bin/pip install numpy pillow requests rasterio pyproj scipy      # as in the pilot
.venv-map/bin/python map/mosaic.py            # download -> fit -> warp -> check -> delete; resumable; ~25 min
                                              #   --only 2F 3L ... | --redo | --keep-raw | --ahead 3
.venv-map/bin/python map/tiles.py --preview-res 100   # preview (map/mosaic/) + tiles z6-12 (cache/maps/tiles/), ~3 min
.venv-map/bin/python map/stationcheck.py crops --outdir /tmp/st && .venv-map/bin/python map/stationcheck.py report
.venv-map/bin/python map/seams.py crops --outdir /tmp/seams && .venv-map/bin/python map/seams.py report
.venv-map/bin/python map/seams.py samples     # map/mosaic/samples/
python3 -m http.server   # from the repo root; open /map/mosaic/viewer.html
```

The picks in `stationcheck.csv` and `seam_picks.csv` were read by eye from the crops, so a re-run regenerates the crops but not the picks. Delete a warped sheet's `.tif` to force it through the pipeline again.

## 8. Next steps

- **2A, 1941 content:** if a HIND 1076 / GSGS 4218 2A turns up (BL, AWM, Library of Congress), add it with `mosaic.py`. It drops into the grid without other changes.
- **Hairline neatlines at joins:** optional cosmetic pass. Inpaint 1–2 px along each join from both sides.
- **Tonal balance:** optional. Match each sheet's paper colour to a common reference before tiling.

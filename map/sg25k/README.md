# Singapore island 1:25,000 (JACAR C14110770300): stitch and georeference

Source: JACAR C14110770300, シンガポール（昭南島）全図（１／２．５万）, 28 images, Boeicho Boei Kenkyujo,
南西-マレー・ジャワ-406.

## Status (2026-12-19)

**Secondary and optional. Not built.** The island-zoom base layer of the campaign viewer is the British
HIND 1035 sheet 3L/12 "Singapore & Johore Bahru" (4th edn 1945), georeferenced in `map/hind1035/`. This
pipeline would add the Japanese 1:25k as an extra overlay. The scripts are complete and pass the synthetic test
below (seam 0.0 px, georef RMS 13.9 m against an expected ~12 m). The scans can be fetched from JACAR's
`/content/` URLs; the `das/` viewer URLs return 403:

- cover: `https://www.jacar.archives.go.jp/content/item/aj12/C200131977600/raw/C14110770400.c1228300007.nansei-malayjava-025.nansei-malayjava-025_0105_01.pdf`
- sheets (28 images, 8 MB): `https://www.jacar.archives.go.jp/content/item/aj12/C200131977700/raw/C14110770500.c1228300007.nansei-malayjava-025.nansei-malayjava-025_0106_01.pdf`

Save them to `cache/uploads/jacar/map_sg_25k/` (gitignored). Building the layer then needs 15-30 control points
read by hand. To show it, add an `optLayer` in `map/campaign/index.html` pointing at `sg25k/tilepack.json`
(the old hook was re-pointed to 3L/12).

```sh
python3 -m venv .venv-sg && .venv-sg/bin/pip install opencv-python-headless numpy pillow scipy tifffile imagecodecs
.venv-sg/bin/python -I map/sg25k/pages.py cache/uploads/jacar/map_sg_25k   # -> cache/sg25k/pages/, pages.csv
#   check cache/sg25k/pages.csv: kind = tile / target / cover (edit by hand if a guess is wrong)
.venv-sg/bin/python -I map/sg25k/stitch.py                                    # -> cache/sg25k/mosaic.png, stitch.json (seam report)
#   read px,py on cache/sg25k/mosaic.png for 15-30 control points into map/sg25k/gcps.csv (see below)
.venv-sg/bin/python -I map/sg25k/georef.py --order 2                          # -> georef.json (RMS report), gcps_report.csv, cache/sg25k/tiles/
python3 map/pack_tiles.py cache/sg25k/tiles map/sg25k --groups 11-13 14 15    # -> map/sg25k/tilepack.json + tp_*.webp
```

## Method

- **Pages** (`pages.py`): `pdfimages -all`, one PNG per scan image, with a guessed kind. JACAR shoots sheets larger
  than A3 as an overlapping grid preceded by a target card (as with the 1:1M sheet in `map/jp_geog_1m/`).
- **Stitch** (`stitch.py`): the `map/jp_geog_1m/stitch.py` + `mosaic.py` method generalised to any page set:
  SIFT on each tile at 1/4 scale with the JACAR footer masked, every pair matched (RANSAC similarity), pairs with
  at least 120 inliers and a scale within 15% kept, one global least-squares similarity per tile, composite from
  the tile whose edge is furthest. The report gives the mean and worst seam residual in full-resolution pixels.
- **Control points**: a 1:25,000 sheet needs control to about 25 m to be worth showing at island zoom, so
  modern coastal features are excluded. **Since 1942 the coast has moved by up to several kilometres**
  (Jurong and Tuas reclamation, Changi airport, Marina Bay, Punggol, Pasir Ris, Sungei Kadut / Kranji, the
  Southern Islands). Use only:
  - **hill tops**: `gcp_hills.csv`, the 25 highest summits of the Copernicus GLO-30 surface model on the island
    (`hill_gcps.py`; a surface model, so some "summits" are forest canopy or buildings: use only those that
    match a hill drawn with a spot height or form lines on the sheet);
  - **inland road junctions** that kept their place: Bukit Timah Road / Dunearn Road at Newton, Bukit Timah
    village (Jurong Road), Bukit Panjang (Woodlands / Choa Chu Kang / Upper Bukit Timah roads), Mandai Road /
    Woodlands Road, Nee Soon (Sembawang / Yio Chu Kang / Mandai roads), Thomson / Braddell, Paya Lebar /
    Upper Serangoon, Holland Road / Farrer Road. Take their coordinates from a modern map and give `ref`.
  - reservoir dams (MacRitchie, Peirce, Seletar) only if the dam is clearly the 1942 one.
- **Model** (`georef.py`): 2nd-order polynomial, pixel to EPSG:3857 (the repo's mosaic CRS), iterative rejection
  (> 3 x median and > 150 m), leave-one-out RMS for orders 1-3, Jacobian sign check, implied scale (should be
  close to 1:25,000 at 400 ppi = 2.54 m per pixel). Tiles are cut straight from the mosaic through the inverse
  polynomial (no intermediate raster), white outside the sheet made transparent.

`gcps.csv` columns: `name,kind,px,py,lat,lon,acc_m,use,ref` (pixels on `cache/sg25k/mosaic.png`, x right, y down).

## Test (synthetic, 2026-12-19)

`test_synthetic.py` cuts a fake 3 x 2 split shot (overlap 40-50%, rotations up to 1.5 deg, scale noise 0.5%,
a fake footer) out of a HIND 1076 render of the island, writes the pages, runs `stitch.py`, projects the
`gcp_hills.csv` summits and a few junctions into the mosaic through the known transform with 1.5 px of noise,
and runs `georef.py`. See the result block at the end of this file.

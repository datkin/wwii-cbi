# map/geodata: modern physical layers for the campaign map

Relief, contours, rivers and land cover for the Leaflet campaign map (`map/campaign/index.html`, bounds lat 1.15–8.0,
lon 99.9–105.0). All of it comes from **modern** data (DEM 2011–2015, land cover 2021). It is for orientation
under the period map (HIND 1076, 1944–45), and it does not show the ground as it was in 1941. See the caveats below.

Only the outputs and the build scripts are committed. Downloads and intermediate rasters live in `cache/geodata/`
(gitignored), one directory per dataset.

## Outputs

| Path | Size | What |
|---|---|---|
| `hillshade/tilepack.json` + `tp_6-10_*.webp`, `tp_11_*.webp` | 4.3 MB | Relief shading, XYZ z6–z11, 876 tiles of 256 px |
| `contours.geojson` | 2.4 MB | Contours at 100–500 m every 100 m, then 750–2000 m every 250 m |
| `rivers.geojson` | 0.53 MB | DEM-derived river network, catchment ≥ 100 km², 747 reaches, 16 named rivers |
| `landcover/tilepack.json` + `tp_6-10_*.webp` | 0.39 MB | MODERN land cover, XYZ z6–z10, 272 tiles, 7 classes |

The tile packs use the `map/pack_tiles.py` format (WebP sprite sheets plus a `z/x/y → [bundle, col, row]` index). The
campaign map's `packLayer` reads them unchanged. Tiles that are fully transparent are left out of the index, and
`packLayer` already draws nothing for a missing key. `tilepack_meta.py` adds `label`, `modern`, `note`, `attribution`
and, for land cover, a `legend` list (`code`, `label`, `color`, `worldcover`). Viewers can ignore these keys.

### Styling reference

- **Hillshade**: one dark ink colour (rgb 28,30,36). Alpha carries the shadow strength (up to 0.78). Flat ground, sunlit
  slopes and sea are transparent, so it can sit straight over the period map. Try layer opacity 0.5–0.8. Use
  `maxNativeZoom: 11`, since Leaflet upsamples it above that.
- **Contours**: one `MultiLineString` per level. Properties are `elev` (m), `major` (true at 500, 1000, 1500 and
  2000), and `interval` (100 or 250).
- **Rivers**: one `LineString` per reach. A reach is a stretch of constant Strahler order on one main stem, ending
  where it joins a larger river, changes order, or reaches the sea. Properties:
  - `name`: string or null.
  - `area_km2`: upstream area at the reach's downstream end. Good for line width; log-scale it.
  - `strahler`: 1–4, counted on the ≥ 100 km² network.
  - `major`: area_km2 ≥ 1000.
  - `basin`: the named river the reach drains to, or null.

  Features are sorted by `area_km2` ascending, so the big rivers draw last. For labels, take the longest feature with a
  given `name`.
- **Land cover**: opaque RGBA (sea transparent), stored as lossless WebP. Set layer opacity in the viewer. Label it
  MODERN in the UI. `tilepack.json` has `label: "MODERN land cover (ESA WorldCover 2021) - not 1941"`.

| code | class | WorldCover classes | colour |
|---|---|---|---|
| 1 | Tree cover (incl. rubber, oil palm) | 10 | #3e783c |
| 2 | Shrub, grass, bare | 20, 30, 60, 70, 100 | #c4c078 |
| 3 | Cropland (incl. padi) | 40 | #eccd5f |
| 4 | Built-up | 50 | #c43430 |
| 5 | Herbaceous wetland | 90 | #78b2b0 |
| 6 | Mangrove | 95 | #1c8476 |
| 7 | Inland water | 80 (not sea) | #4880c8 |

## Sources and licences

| Dataset | URL | Version | Licence / attribution |
|---|---|---|---|
| Copernicus DEM GLO-30 (DSM, 1 arcsec) | `https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N0{1..7}_00_E{099..104}_00_DEM/…_DEM.tif` (AWS Open Data; 31 land tiles in the box) | As served by the bucket on 2026-12-19. The files carry no release tag. Source data 2011–2015 (TanDEM-X). | Free licence for GLO-30/GLO-90 (worldwide, commercial use allowed, attribution required): "© DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved" |
| ESA WorldCover 10 m 2021 | `https://esa-worldcover.s3.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_{N00E099,N00E102,N03E099,N03E102,N06E099,N06E102}_Map.tif` | v200 (algorithm V2.0.0) | CC BY 4.0: "© ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium" (from the GeoTIFF tags) |
| Natural Earth 10m rivers | `https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_rivers_lake_centerlines{,_scale_rank}.geojson`, `ne_10m_rivers_australia.geojson` | master, fetched 2026-12-19 | Public domain. **Checked, not used**: only the Pahang is named in the box, plus four unnamed rank-8 lines. The Australia/Oceania supplement has nothing in the box. |
| Overture Maps base/water | s3://overturemaps-us-west-2 | not used | Not attempted. Overture's base theme is derived from OSM and is published under ODbL; this was not verified here. The DEM network was enough. |

The campaign map's attribution line should add: *Relief: Copernicus DEM GLO-30 © DLR/Airbus, Copernicus programme;
Land cover (modern): ESA WorldCover 2021, CC BY 4.0.*

## Processing

1. `dem.py` mosaics the 31 GLO-30 tiles into an EPSG:4326 1-arcsec raster over lon 99.8–105.0, lat 1.0–8.0
   (`dem30.tif`, 18720×25200). It makes a 3-arcsec (~90 m) version by 3×3 mean (`dem90.tif`). It then builds the sea
   mask `sea90.tif`: missing ocean tiles plus ground ≤ 0.5 m connected to them. The DEM flattens wide rivers to about
   0 m, which would run the "sea" tens of km up the Perak, Pahang and Muar. To prevent that, the low ground is first
   opened with a 5-pixel (~460 m) disk, which cuts channels narrower than ~0.9 km. Estuaries wider than that, such
   as the Perak and Johore, remain sea.
2. `flow.py` runs D8 flow routing by Priority-Flood (Barnes et al. 2014), compiled with numba. Every land cell drains
   to the sea with no pits. Accumulation is weighted by cell area, so it is in km². pysheds was tried first. Its
   fill_depressions/resolve_flats left the flattened lower Perak, Bernam and Muar as pits, which cut those rivers
   in two.
3. `rivers.py`:
   1. Takes stream cells with ≥ 100 km² upstream and computes Strahler order.
   2. Traces reaches along main stems, extending each outlet one cell into the sea.
   3. Smooths with one Chaikin pass, simplifies with a 0.0008° (~90 m) tolerance, rounds to 4 decimals, and clips to
      the map bounds.

   Naming works as follows:
   - Each river is matched to the largest outlet within a few km of its known mouth. The match is accepted only if
     the outlet's area is in a plausible range for that basin.
   - The name is carried up the main stem until the first confluence of comparable branches (smaller ≥ 40% of the
     larger; 60% for the Perak, where the Batang Padang/Kinta joins at Telok Anson).
   - Two tributary entries are found from a point on them: the Slim, near Slim River, and the upper Bernam at
     Tanjong Malim, above the Slim confluence.

   The result is in `cache/geodata/work/rivers_names.json`:

   | River | Mouth | DEM area km² | Name carried up to |
   |---|---|---|---|
   | Pahang | 3.53N 103.47E | 29,485 | Kuala Tembeling (Jelai/Tembeling) |
   | Perak | 4.04N 100.85E (head of estuary) | 14,594 | 5.49N 101.34E |
   | Kelantan | 6.22N 102.24E | 13,068 | Kuala Krai (Galas/Lebir) |
   | Muar | 2.05N 102.56E | 5,542 | 2.66N 102.75E |
   | Endau | 2.66N 103.63E | 4,790 | 2.46N 103.63E |
   | Muda | 5.58N 100.34E | 4,748 | 6.14N 100.91E |
   | Terengganu | 5.34N 103.15E | 4,493 | 5.01N 102.86E |
   | Bernam | 3.85N 100.86E | 2,686 | through Tanjong Malim |
   | Batu Pahat | 1.82N 102.89E | 2,219 | the Simpang Kiri/Kanan fork at Batu Pahat |
   | Kedah | 6.11N 100.28E | 2,205 | 6.26N 100.61E |
   | Selangor | 3.34N 101.23E | 2,177 | 3.48N 101.54E |
   | Johore | 1.63N 103.97E (head of estuary) | 1,875 | past Kota Tinggi |
   | Klang | 3.00N 101.37E | 1,677 | 3.15N 101.69E (Kuala Lumpur) |
   | Kuantan | 3.81N 103.34E | 1,631 | 3.96N 103.05E |
   | Slim | joins the Bernam at 3.80N 101.37E | 602 | near Slim River |
   | Mersing | 2.44N 103.84E | 204 | 2.38N 103.81E |

   **Krian is not named.** No outlet ≥ 100 km² lies near its mouth (about 5.15N), because flow over the flat Krian
   padi plain is misrouted to the Kurau mouth (5.00N). **Simpang Kiri is left unnamed**, since it was not certain
   which upper fork it is.
4. `contours.py` smooths `dem90` with a Gaussian (σ 1.5 px), traces with `skimage.measure.find_contours`, and drops
   pieces under 3 km. It then simplifies (0.001°, ~110 m), clips to the map bounds and rounds to 4 decimals.
5. `hillshade.py` works zoom by zoom. It averages `dem90` onto that zoom's EPSG:3857 pixel grid, smooths it (σ 1 px),
   and shades it from the NW (315°/270°/0° blend, 45° altitude) with exaggeration ×14 at z6 down to ×1.6 at z11.
   Shadows go to alpha with a small dead zone so plains stay clear, and empty tiles are skipped. GLO-30 detail at z11
   mostly shows canopy texture (it is a DSM), and it packed 3× larger. `--src30-from 11` switches to it, and
   `--mode grey` adds sunlit highlights at about 2× the size.
6. `landcover.py` takes the plurality WorldCover class in each 30×30 block of 10 m pixels, giving a 1/400° (~280 m)
   grid (`landcover_400.tif`). It folds the classes into the 7 above and renders z6–z8 with mode resampling and z9–z10
   with nearest. The DEM sea mask is applied.
7. `map/pack_tiles.py` packs the tiles: hillshade at `--quality 45 --alpha-quality 35`, land cover with `--lossless`
   (0.39 MB, against 1.3 MB lossy at q80). Both of these flags were added to `pack_tiles.py`, and its defaults are
   unchanged. `tilepack_meta.py` then adds the display metadata.

## Rebuild

```sh
python3 -m venv .venv-geo
.venv-geo/bin/pip install numpy pillow rasterio scipy shapely pyproj scikit-image numba   # + matplotlib for checks
map/geodata/fetch.sh        # ~1.1 GB into cache/geodata/{dem30,worldcover,ne}
map/geodata/build.sh        # ~10 min on 4 cores; all Python runs with -I
```

Tested with numpy 2.5.5, rasterio 1.5.2, scipy 1.18.1, shapely 2.2.0, scikit-image 0.26.0, numba 0.68.1 and
pillow 13.0.0. `cache/geodata/work/` takes about 0.9 GB.

## Caveats

- **Modern DEM, not 1941.** GLO-30 is a surface model from 2011–2015 radar, so it includes canopy and buildings.
  Rubber and oil-palm blocks, clearings and towns show as low steps (a few to 30 m). This is invisible at 100 m
  contour intervals but shows as texture in low-zoom shading. Reservoirs that did not exist in 1941 are flat water
  in the DEM and inland water in the land cover. Examples are Kenyir (Terengganu, 1985), Temenggor and Chenderoh
  (the Perak), and Linggiu (the Johore). Mining-pond landscapes in the Kinta valley are modern too.
- **Rivers are modelled, not mapped.** D8 routing on a 90 m DSM is good in the hills. In the coastal plains (Krian,
  Sungei Manik, the Bernam swamps, Batu Pahat, the lower Muar) the channels it draws can be off by hundreds of metres
  to a few km, and side channels can be misrouted. Modern drains and irrigation canals are invisible to it. Many
  small named rivers are missing below 100 km². Use the HIND sheets as the authority for 1941 courses and bridges.
- **Coast.** The sea mask follows the modern DEM coastline. **Singapore** has gained about 25% in area from land
  reclamation since the 1960s. That includes the Jurong islands, Changi, Tuas, Marina and the east coast, as well as
  Johor's Danga Bay and Forest City reclamations. The 1942 coastline therefore lies inland of the one these layers
  show, often by 1–2 km. The Perak, Johore and Pahang estuaries count as sea up to the point where they narrow below
  ~0.9 km, so rivers start there.
- **Land cover is 2021.** Most of the 1941 rubber is now oil palm or towns, and much of the 1941 jungle is now
  plantation. WorldCover calls all of these "tree cover", and padi is "cropland". The layer is useful for coast,
  mangrove and wetland shape and for modern urban extent, and almost useless for the rubber/jungle/padi distinction
  the game needs. Keep the MODERN label visible.
- **Extent.** The data covers the full box, including the edge of Sumatra and southern Thailand. River basins that
  cross the north edge (8.0N) are truncated.
- **Period vegetation from HIND 1076 is not available.** `map/colour_probe.py` separates the print colours (paper,
  black, red, brown, blue, purple) and makes per-1 km class fractions. It does not classify vegetation, because
  HIND 1076 has no green and no land-use tint. See `docs/design/2026-12-18-map-pilot.md` §3.1. Its blue fraction is a
  usable swamp/water proxy, though swamp hatching only separates from rivers by texture. Its brown fraction is a relief
  proxy (contour density). Rubber, jungle and padi need the one-inch GSGS 4203 sheets, Kirby's colour maps, or
  Prasad's tactical maps.

"""Build map/sheets.csv: inventory of period map sheets for the Malayan campaign.

ANU Open Research is a DSpace 7 repository; its REST API (server/api) is open:
  discover:  /server/api/discover/search/objects?scope=<collection>&query=...&dsoType=ITEM
  item:      /server/api/core/items/<uuid>
  files:     /server/api/core/items/<uuid>/bundles?embed=bitstreams
  download:  /server/api/core/bitstreams/<uuid>/content   (ORIGINAL bundle: 300 dpi TIFF + JPG)
Human pages: https://digitalcollections.anu.edu.au/items/<uuid>/full

Re-run:  .venv-map/bin/python map/inventory.py
"""
import csv, json, os, re, sys, time, pathlib, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inventory_bbox import sheet_bbox

API = "https://openresearch-repository.anu.edu.au/server/api"
MYS07 = "bf8c130d-65a6-4e44-b13c-348c3882dfc7"  # "MYS07 - West - Imperial 1:253 440"
QUERIES = ['"GSGS 4254"', '"GSGS 4255"', '"L509" Songkhla']
OUT = pathlib.Path(__file__).with_name("sheets.csv")
CACHE = pathlib.Path(__file__).resolve().parents[1] / "cache/maps/anu_api"
S = requests.Session()


def get(url, params=None):
    CACHE.mkdir(parents=True, exist_ok=True)
    key = re.sub(r"[^A-Za-z0-9]+", "_", url + json.dumps(params or {}, sort_keys=True))[-180:]
    f = CACHE / (key + ".json")
    if f.exists():
        return json.loads(f.read_text())
    r = S.get(url, params=params, timeout=120)
    r.raise_for_status()
    f.write_text(r.text)
    time.sleep(0.3)
    return r.json()


def search(**params):
    params = {"size": 100, "dsoType": "ITEM", **params}
    d = get(f"{API}/discover/search/objects", params)["_embedded"]["searchResult"]
    return [o["_embedded"]["indexableObject"] for o in d["_embedded"]["objects"]]


def hind_bbox(sheet):
    try:
        return sheet_bbox(sheet)
    except ValueError:
        return None


def imw_bbox(sheet):
    """GSGS 4218 IMW-style: B-47 = 4-8N 96-102E, 1-degree sheets A-X, 6 per row from NW."""
    m = re.fullmatch(r"B-47\s*([A-X])", sheet.strip())
    if not m:
        return None
    r, c = divmod("ABCDEFGHIJKLMNOPQRSTUVWX".index(m[1]), 6)
    return (96 + c, 7 - r, 97 + c, 8 - r)


rows = []
items = {i["uuid"]: i for i in search(scope=MYS07)}
for q in QUERIES:
    for i in search(query=q):
        if "Series" in i["name"]:
            items[i["uuid"]] = i
for uuid, it in items.items():
    md = it["metadata"]
    v = lambda k: "; ".join(x["value"] for x in md.get(k, []))
    title = v("dc.title")
    series = re.sub(r"^Series:\s*", "", v("dc.relation.ispartofseries")) or (
        "INDEX" if "INDEX" in title else "")
    sheet = re.sub(r"^Sheet\s*", "", v("local.identifier.sheetNumber")).strip()
    m = re.search(r"Series: ([^,]+), Sheet\s+([^,]+),", title)
    if m:
        series = series or m[1]
        sheet = sheet or m[2].strip()
    sheet = re.sub(r"\s+", " ", sheet)
    bb = hind_bbox(sheet) if series.startswith(("HIND", "GSGS 4218")) else None
    bb = bb or (imw_bbox(sheet) if series == "GSGS 4218" else None)
    files = {}
    for b in get(f"{API}/core/items/{uuid}/bundles", {"embed": "bitstreams"})["_embedded"]["bundles"]:
        for bs in b["_embedded"]["bitstreams"]["_embedded"]["bitstreams"]:
            ext = bs["name"].rsplit(".", 1)[-1].lower()
            tag = {"ORIGINAL": "jpg" if ext == "pdf" else ext, "BRANDED_PREVIEW": "preview"}.get(b["name"])
            if tag and tag not in files:
                files[tag] = (bs["_links"]["content"]["href"], bs["sizeBytes"])
    place = re.sub(r",? ?Series:.*", "", title).split(",")[-1].strip()
    if re.fullmatch(r"\d{4}", place) or "1:253" in place:
        place = re.sub(r",? ?Series:.*", "", title).replace("Malaysia", "").strip(" ,-")
    rows.append(dict(
        source="ANU", series=series, sheet=sheet, place=place, date=v("dc.date.issued"),
        scale=(re.search(r"1:[\d ]+", title) or [""])[0].strip(),
        bbox_wsen=" ".join(map(str, bb)) if bb else "",
        item_url=f"https://digitalcollections.anu.edu.au/items/{uuid}/full",
        handle=v("dc.identifier.uri"),
        tif_url=files.get("tif", ("", ""))[0], tif_mb=round((files.get("tif", ("", 0))[1] or 0) / 1e6, 1),
        jpg_url=files.get("jpg", ("", ""))[0], jpg_mb=round((files.get("jpg", ("", 0))[1] or 0) / 1e6, 1),
        preview_url=files.get("preview", ("", ""))[0],
        notes="; ".join(filter(None, ["holdings index (PDF)" if "INDEX" in title else "",
                                       v("dc.rights"), v("dc.publisher")]))[:160]))

# UT PCL: GSGS 4253 Pahang (sheet 1 is not at ANU)
for n in range(1, 5):
    rows.append(dict(source="UT PCL", series="GSGS 4253 (AMS reprint)", sheet=str(n), place="Pahang",
                     date="1942", scale="1:253 440", bbox_wsen="",
                     item_url="https://maps.lib.utexas.edu/maps/ams/malaya_253k/",
                     jpg_url=f"https://maps.lib.utexas.edu/maps/ams/malaya_253k/txu-pclmaps-oclc-6539070-pahang-{n}-1942.jpg",
                     notes="US govt reprint, public domain; FMS 1928 base"))
# NLA: behind an Anubis proof-of-work bot wall for scripted clients (checked 2026-12-18)
for obj, t in [("233686880", "[Malaya 1:63,360] / F.M.S. Surveys (GSGS 4203/HIND 1035 set, ~380 items)"),
               ("257425378", "[Malaya 1:63,360] (related record)"),
               ("257424499", "[Malaya 1:63,360] (related record)"),
               ("232842679", "Singapore and Johore, FMS Survey Dept 1942, 1:63,360"),
               ("233357248", "Singapore and Johore Bahru, 1:63,360")]:
    rows.append(dict(source="NLA", series="GSGS 4203 / FMS 1:63,360", sheet="", place=t, date="",
                     scale="1:63 360", item_url=f"https://nla.gov.au/nla.obj-{obj}",
                     notes="NOT LISTED: nla.gov.au serves an Anubis JS challenge to scripts; browse by hand"))

order = lambda r: (r["source"], r["series"], r["sheet"])
rows.sort(key=order)
cols = ["source", "series", "sheet", "place", "date", "scale", "bbox_wsen", "item_url", "handle",
        "tif_url", "tif_mb", "jpg_url", "jpg_mb", "preview_url", "notes"]
with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, cols)
    w.writeheader()
    for r in rows:
        w.writerow({c: r.get(c, "") for c in cols})
print(f"wrote {len(rows)} rows to {OUT}", file=sys.stderr)

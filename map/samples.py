"""Write small sample crops of a sheet scan to map/samples/ (re-runs from cache)."""
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
SRC = "cache/maps/anu/hind1076_3B.tif"
CROPS = {  # name: (x0, y0, x1, y1) in scan pixels (21.5 m/px)
    "3B_slim_river_trolak": (1950, 1050, 3050, 1950),    # trunk road + railway through jungle foothills
    "3B_kuala_selangor_swamp": (950, 3350, 2050, 4250),  # coast, mangrove/fresh swamp, peat, drainage
    "3B_kuala_lumpur": (3350, 4600, 4450, 5500),         # built-up area, road/rail net, mines
}
im = Image.open(SRC)
for k, b in CROPS.items():
    im.crop(b).save(f"map/samples/{k}.jpg", quality=82)
# legend: symbol table (left) + point symbols (right), stacked
a = im.crop((155, 6007, 1650, 6290)); b = im.crop((4342, 5996, 5738, 6470))
o = Image.new("RGB", (max(a.width, b.width), a.height + b.height), "white")
o.paste(a, (0, 0)); o.paste(b, (0, a.height))
o.save("map/samples/3B_legend.jpg", quality=85)

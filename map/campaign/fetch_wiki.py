"""Fetch Wikipedia article coordinates for the `wiki` titles in places_seed.csv -> wiki_cache.json.

usage: python3 map/campaign/fetch_wiki.py          # only titles not already cached; 1 s delay
Reads the wikitext (index.php ?action=raw), follows #REDIRECT, and parses the first {{coord|...}} template
(the REST/action APIs are rate-limited from the shared proxy; raw wikitext is not).
A cache entry is {"lat":..,"lon":..,"title":..} or null (no article or no coordinates).
"""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "wiki_cache.json")


def titles():
    out = []
    for ln in open(os.path.join(HERE, "places_seed.csv"), encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        f = ln.rstrip("\n").split(";", 8)
        if len(f) > 7 and f[7].strip():
            out.append(f[7].strip())
    return sorted(set(out))


def parse_coord(txt):
    for m in re.finditer(r"\{\{\s*coord\s*\|([^}]*)\}\}", txt, re.I):
        args = [a.strip() for a in m.group(1).split("|")]
        nums, lat, lon = [], None, None
        for a in args:
            if a in ("N", "S", "E", "W"):
                v = sum(float(x) / 60 ** i for i, x in enumerate(nums[:3]))
                if a in ("N", "S"):
                    lat = v * (1 if a == "N" else -1)
                else:
                    lon = v * (1 if a == "E" else -1)
                nums = []
            elif re.fullmatch(r"-?\d+(?:\.\d+)?", a):
                nums.append(a)
            elif not nums and "=" in a:
                continue
        if lat is None and lon is None and len(args) >= 2:      # decimal degrees form
            try:
                lat, lon = float(args[0]), float(args[1])
            except ValueError:
                pass
        if lat is not None and lon is not None:
            return lat, lon
    return None


def fetch(title, depth=0):
    url = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(title.replace(" ", "_"), safe=",()") + "?action=raw"
    req = urllib.request.Request(url, headers={"User-Agent": "wargame-gazetteer/0.1"})
    txt = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    m = re.match(r"\s*#REDIRECT\s*\[\[([^\]#|]+)", txt, re.I)
    if m and depth < 3:
        time.sleep(1)
        return fetch(m.group(1).strip(), depth + 1)
    c = parse_coord(txt)
    return {"lat": round(c[0], 5), "lon": round(c[1], 5), "title": title} if c else None


def main():
    cache = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
    todo = [t for t in titles() if t not in cache]
    print(len(todo), "titles to fetch", file=sys.stderr)
    for i, t in enumerate(todo):
        for attempt in range(3):
            try:
                cache[t] = fetch(t)
                break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    cache[t] = None
                    break
                time.sleep(10 * (attempt + 1))
            except Exception:
                time.sleep(5)
        else:
            print("failed", t, file=sys.stderr)
        if i % 10 == 0:
            json.dump(cache, open(CACHE, "w"), indent=0, sort_keys=True)
        time.sleep(1)
    json.dump(cache, open(CACHE, "w"), indent=0, sort_keys=True)


if __name__ == "__main__":
    main()

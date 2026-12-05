"""Builds aerodromes.json (the general-aviation aerodromes loaded on demand by index.html).

Usage:
    python tools/build_aerodromes.py <ourairports-data-dir> index.html aerodromes.json

<ourairports-data-dir> must contain airports.csv and runways.csv from https://ourairports.com/data/ (public domain).

Output: a JSON array of [ident, name, lat, lon, longestRunway/10 m, paved(0/1)].
Airports already present in index.html (airline airports and small airports with an IATA code) are skipped.
"""
import csv, json, re, sys, os

data_dir, html_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
csv.field_size_limit(10**9)

# codes already in the site's built-in airport list
html = open(html_path, encoding="utf-8").read()
m = re.search(r"const AIRPORTS=\[(.*?)\];\r?\n", html, re.S)
have = re.findall(r'\["([^"]*)","([^"]*)","(?:[^"\\]|\\.)*",-?[\d.]+,-?[\d.]+,"[LMS]"', m.group(1))
have_ident = {a for a, b in have if a}
have_iata = {b for a, b in have if b}
print("existing entries:", len(have))

# runways: longest one (any surface) and longest hard-surface one, per aerodrome
HARD = re.compile(r"ASP|CON|BIT|PEM|PAV|TAR|MAC|TARMAC", re.I)
rw = {}
with open(os.path.join(data_dir, "runways.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        if r.get("closed") == "1":
            continue
        try:
            L = float(r.get("length_ft") or 0)
        except ValueError:
            continue
        if L <= 0:
            continue
        a = r["airport_ident"]
        cur = rw.setdefault(a, [0.0, 0.0])
        cur[0] = max(cur[0], L)
        if HARD.search(r.get("surface") or ""):
            cur[1] = max(cur[1], L)

out, stats = [], {}
with open(os.path.join(data_dir, "airports.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        t = r["type"]
        if t not in ("small_airport", "medium_airport", "large_airport"):
            continue
        ident, iata = r["ident"], (r.get("iata_code") or "").strip()
        if ident in have_ident or (iata and iata in have_iata):
            continue
        any_ft, hard_ft = rw.get(ident, [0.0, 0.0])
        try:
            lat, lon = float(r["latitude_deg"]), float(r["longitude_deg"])
        except ValueError:
            continue
        paved = 1 if hard_ft >= 0.6 * any_ft and hard_ft > 0 else 0
        rwy10 = int(round(any_ft * 0.3048 / 10))
        # a hard runway shorter than 1,000 ft is most likely a data-entry error (e.g. LFKP: 270 ft): treated as unknown
        suspect = hard_ft > 0 and any_ft < 1000
        if suspect:
            rwy10, paved = 0, 0
        stats["suspect"] = stats.get("suspect", 0) + (1 if suspect else 0)
        name = (r["name"] or ident).strip()
        out.append([ident, name, round(lat, 3), round(lon, 3), rwy10, paved])
        stats[t] = stats.get(t, 0) + 1

with open(out_path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print("aerodromes written:", len(out), stats, "paved:", sum(e[5] for e in out))
print("size MB:", round(os.path.getsize(out_path) / 1e6, 2))

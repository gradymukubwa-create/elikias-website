#!/usr/bin/env python3
"""
World list of cities, towns and villages for Elikianet's city picker
(owner decision, 8 Dec 2026: GeoNames on Cloudflare, free).

Input (from https://download.geonames.org/export/dump/, CC BY 4.0):
  allCountries.zip (or allCountries.txt, or one country's XX.zip / XX.txt)
  admin1CodesASCII.txt  (province / state names)

Output: places-dist/v1/   (copied to dist/places/v1/ by build.py)
  index.json           which countries exist and how each is split
  XX.json              one country's places, or
  XX-0.json, XX-1.json ...  a big country cut into ranges of search keys
                       (folded names; index.json gives each file's first key)
Each place is [geonameid, name, province, population, [other names]].

Only populated places are kept (GeoNames feature class P: cities, towns,
villages, neighbourhoods), never historical, abandoned or destroyed ones.
Cloudflare's drag-and-drop upload takes at most 1,000 files of 25 MiB each,
so the script stops if the result would not fit.

Usage: python3 tools/build_places.py <allCountries.zip|.txt> <admin1CodesASCII.txt>
"""
import io, json, os, re, shutil, sys, unicodedata, zipfile
from collections import defaultdict

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'places-dist', 'v1')
SKIP_CODES = {'PPLH', 'PPLQ', 'PPLW', 'PPLCH'}   # historical, abandoned, destroyed
SPLIT_ABOVE = 600_000        # bytes: bigger countries are split by first letter
MAX_FILES = 900              # the website itself needs the rest of the 1,000
MAX_FILE = 24 * 1024 * 1024
MAX_ALTS = 3


def fold(s):
    s = unicodedata.normalize('NFKD', s or '')
    s = ''.join(c for c in s if not unicodedata.category(c).startswith('M')).lower()
    return re.sub(r'[^\w]+', ' ', s, flags=re.UNICODE).strip()

def open_lines(path):
    if path.endswith('.zip'):
        z = zipfile.ZipFile(path)
        name = next(n for n in z.namelist() if n.endswith('.txt') and not n.lower().startswith('readme'))
        return io.TextIOWrapper(z.open(name), encoding='utf-8')
    return open(path, encoding='utf-8')

def good_alt(a, name_fold):
    a = a.strip()
    if not a or len(a) > 40 or any(ch.isdigit() for ch in a):
        return False
    if a.startswith('http') or '/' in a:
        return False
    f = fold(a)
    return bool(f) and f != name_fold

def main(src, admin1_path):
    admin1 = {}
    for line in open(admin1_path, encoding='utf-8'):
        parts = line.rstrip('\n').split('\t')
        if len(parts) >= 2:
            admin1[parts[0]] = parts[1]
    by_country = defaultdict(list)
    for line in open_lines(src):
        f = line.rstrip('\n').split('\t')
        if len(f) < 15 or f[6] != 'P' or f[7] in SKIP_CODES:
            continue
        cc = f[8].upper()
        if not re.fullmatch(r'[A-Z]{2}', cc):
            continue
        name = f[1].strip()
        if not name:
            continue
        nf = fold(name)
        alts, seen = [], {nf}
        # The ASCII spelling first (people type "Kananga", not "Kanangá"), then
        # a few other names (French / English / local spellings).
        for a in [f[2]] + f[3].split(','):
            if len(alts) >= MAX_ALTS:
                break
            if good_alt(a, nf) and fold(a) not in seen:
                seen.add(fold(a)); alts.append(a.strip())
        pop = int(f[14]) if f[14].isdigit() else 0
        prov = admin1.get(f'{cc}.{f[10]}', '')
        entry = [int(f[0]), name, prov, pop]
        if alts:
            entry.append(alts)
        by_country[cc].append(entry)

    plan, target = None, SPLIT_ABOVE
    while plan is None or (count_files(plan) > MAX_FILES and target < MAX_FILE):
        if plan is not None:
            target *= 2
        plan = {cc: pack(sorted(rows, key=lambda e: (-e[3], e[1])), target) for cc, rows in by_country.items()}
        print(f'  files of up to {target} bytes: {count_files(plan)} files', file=sys.stderr)
    files = count_files(plan)
    if files > MAX_FILES:
        sys.exit(f'{files} files: more than Cloudflare drag-and-drop allows with the website ({MAX_FILES})')

    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    index = {'v': 1, 'source': 'GeoNames (geonames.org), CC BY 4.0', 'countries': {}}
    for cc in sorted(plan):
        parts = plan[cc]
        if len(parts) == 1:
            open(os.path.join(OUT, f'{cc}.json'), 'w', encoding='utf-8').write(parts[0][1])
            index['countries'][cc] = {'n': len(by_country[cc])}
            continue
        for i, (first, data) in enumerate(parts):
            if len(data.encode()) > MAX_FILE:
                sys.exit(f'{cc}-{i}.json is too big for Cloudflare ({len(data.encode())} bytes)')
            open(os.path.join(OUT, f'{cc}-{i}.json'), 'w', encoding='utf-8').write(data)
        # split[i] = the first search key held by file CC-i.json
        index['countries'][cc] = {'n': len(by_country[cc]), 'split': [first for first, _ in parts]}
    open(os.path.join(OUT, 'index.json'), 'w', encoding='utf-8').write(
        json.dumps(index, ensure_ascii=False, separators=(',', ':')))
    total = sum(len(v) for v in by_country.values())
    print(f'{total} places in {len(by_country)} countries, {files + 1} files of up to {target} bytes in {OUT}')

def skey(s):
    """Search key: the folded name without spaces. Keys are compared by code
    point, here and in the app (src/lib/placeSearch.js)."""
    return fold(s).replace(' ', '')

def dump(rows):
    return json.dumps(rows, ensure_ascii=False, separators=(',', ':'))

def pack(rows, target):
    """One file when small. Otherwise every spelling of every place (name and
    other names) is sorted by key and cut into files of about `target` bytes;
    each file's first key goes in index.json, so the app fetches only the file
    (or two) whose range holds what the member is typing."""
    whole = dump(rows)
    if len(whole.encode()) <= target:
        return [('', whole)]
    sizes = [len(dump([e]).encode()) for e in rows]
    pairs = []
    for i, e in enumerate(rows):
        for k in {skey(e[1])} | {skey(a) for a in (e[4] if len(e) > 4 else [])}:
            if k:
                pairs.append((k, i))
    pairs.sort()
    parts, cur, first, size = [], set(), None, 0
    for k, i in pairs:
        if cur and size + sizes[i] > target:
            parts.append((first, cur))
            cur, first, size = set(), None, 0
        if first is None:
            first = k
        if i not in cur:
            cur.add(i); size += sizes[i]
    if cur:
        parts.append((first, cur))
    out = [(first, dump([rows[i] for i in sorted(idx)])) for first, idx in parts]
    out[0] = ('', out[0][1])   # the first file also takes any key before its own
    return out

def count_files(plan):
    return sum(len(p) for p in plan.values())

if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

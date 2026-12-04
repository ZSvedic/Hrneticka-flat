# One-time file, converts 06-shopping/lamps.md into the lamp and bulb counts of shopping-list.md and checks it against the model, last modified by Fable 5.2 on 2026-12-04 16:35
"""Lamp table -> shopping list counts, plus checks.  Usage (repo root): python3 06-shopping/scripts/lamps.py   (no libraries needed)
1. Reads 06-shopping/lamps.md (one row per light code: product, lamps, bulbs per lamp, render role).
2. Writes the counts per product between <!-- lamp-counts --> and <!-- /lamp-counts --> in 06-shopping/shopping-list.md.
3. Checks, and only prints (changes nothing else):
   a) every light code in the model (04-model/Hrneticka.sh3d, read directly) has a row, and every row is in the model;
   b) each row's role is the role 07-blender/scripts/make_lights.py RULES gives the model's light sources ('-' if there are none),
      and groups.json has lamp data for it;
   c) the Qty cell of each bought product in the shopping list equals the count from the table."""
import os, re, sys, json, zipfile, importlib.util, xml.etree.ElementTree as ET
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TABLE, SHOP = f'{ROOT}/06-shopping/lamps.md', f'{ROOT}/06-shopping/shopping-list.md'
HOME, RULES, GROUPS = f'{ROOT}/04-model/Hrneticka.sh3d', f'{ROOT}/07-blender/scripts/make_lights.py', f'{ROOT}/07-blender/groups.json'
WHAT = 'wall-light|ceiling-light|spot|pendant|picture-light|led-strip|shelf-light|mirror-light|floor-lamp|table-lamp'
warnings = []
def warn(s): warnings.append(s)

def md_rows(text):
    """Markdown tables in text -> list of (header cells, row cells)."""
    out, head = [], None
    for line in text.splitlines():
        if not line.startswith('|'): head = None; continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if head is None: head = cells
        elif not set(line) <= set('|-: '): out.append((head, cells))
    return out

# ---- 1. the lamp table
lamps = {}   # code -> dict(product, n, bulbs [(count, bulb)] or None, role)
for head, c in md_rows(open(TABLE).read()):
    if head[0] != 'Code': continue
    code, product, n, bulbs, role = c[:5]
    if code in lamps: warn(f'lamps.md: {code} has two rows')
    if bulbs in ('–', '-'): bl = []
    elif bulbs == '?': bl = None
    else:
        m = re.fullmatch(r'(\d+)\s*[×x]\s*(.+)', bulbs)
        if not m: warn(f'lamps.md: {code}: bulbs "{bulbs}" is not "2 × name", "–" or "?"'); bl = None
        else: bl = [(int(m.group(1)), m.group(2).strip())]
    lamps[code] = dict(product=product, n=int(n), bulbs=bl, role='–' if role in ('-', '–') else role)

# ---- 2. counts per product
bought = defaultdict(lambda: [0, []])     # product -> [count, codes]
for code, l in lamps.items():
    if not l['product'].startswith('('):
        bought[l['product']][0] += l['n']; bought[l['product']][1].append(code)
    for k, b in l['bulbs'] or []:
        bought[b][0] += k * l['n']; bought[b][1].append(code)
bulbnames = {b for l in lamps.values() for _, b in l['bulbs'] or []}
gu10 = sum(bought[b][0] for b in bulbnames if 'GU10' in b)
unknown = [c for c, l in lamps.items() if l['bulbs'] is None]
notbought = defaultdict(list)            # product in brackets -> codes
for c, l in lamps.items():
    if l['product'].startswith('('): notbought[l['product']].append(c)

def short(codes):
    """kid-wall-light-2, kid-wall-light-3 -> kid-wall-light-2, -3"""
    out, last = [], None
    for c in codes:
        base, num = c.rsplit('-', 1)
        out.append(f'-{num}' if base == last else c); last = base
    return ', '.join(out)

rows = ['| Product | Qty | For |', '|---|---|---|']
for p in sorted(bought, key=lambda p: (p in bulbnames, p)):
    n = bought[p][0]
    unit = f' strip{"s" * (n > 1)} (bought by the roll)' if 'strip' in p else (' bulbs' if p in bulbnames else '')
    rows.append(f'| {p} | {bought[p][0]}{unit} | {short(bought[p][1])} |')
rows.append(f'| **GU10 bulbs in all** | **{gu10}** | |')
block = '\n'.join(rows)
if unknown: block += f'\n\nBulbs not known yet: {short(unknown)}.'
block += '\n\nNot bought here: ' + '; '.join(f'{p}: {short(c)}' for p, c in notbought.items()) + '.'
shop = open(SHOP).read()
if '<!-- lamp-counts -->' not in shop: warn('shopping-list.md has no <!-- lamp-counts --> markers: counts not written')
else:
    new = re.sub(r'(<!-- lamp-counts -->\n).*?(<!-- /lamp-counts -->)', lambda m: m.group(1) + block + '\n' + m.group(2), shop, flags=re.S)
    if new != shop: open(SHOP, 'w').write(new); print('shopping-list.md: lamp counts rewritten (bump its version line)')
    else: print('shopping-list.md: lamp counts unchanged')

# ---- 3a. model codes <-> table
model = defaultdict(list)   # code -> light-source names
for e in ET.fromstring(zipfile.ZipFile(HOME).read('Home.xml')).iter():
    m = re.match(rf'([a-z]+-(?:{WHAT})-\d+)\s*[–:]', e.get('name') or '')
    if m:
        model[m.group(1)]
        if e.tag == 'light': model[m.group(1)].append(e.get('name'))
for c in sorted(set(model) - set(lamps)): warn(f'in the model, not in lamps.md: {c}')
for c in sorted(set(lamps) - set(model)): warn(f'in lamps.md, not in the model: {c}')

# ---- 3b. roles from make_lights.py RULES (imported, not edited)
spec = importlib.util.spec_from_file_location('make_lights', RULES); ml = importlib.util.module_from_spec(spec); spec.loader.exec_module(ml)
for c in sorted(set(model) & set(lamps)):
    roles = set()
    for name in model[c]:
        hit = ml.classify(name)
        role = hit[1] if hit else 'unclassified'
        if role == 'ceiling' and 'IP44' in name.split(':', 1)[-1]: role = 'bath'     # same rule as make_lights.py
        roles.add(role)
    want = ', '.join(sorted(roles)) or '–'
    if lamps[c]['role'] != want: warn(f'role of {c}: lamps.md says {lamps[c]["role"]}, make_lights.py gives {want}')
known = json.load(open(GROUPS))['lamps']
for c, l in lamps.items():
    if l['role'] != '–' and l['role'] not in known: warn(f'role of {c}: "{l["role"]}" has no lamp data in groups.json')

# ---- 3c. Qty cells of the shopping list
for p in sorted(bought):
    hits = [(h, c) for h, c in md_rows(shop) if 'Qty' in h and 'Item' in h
            and p.lower() in re.sub(r'\[([^]]*)\]\([^)]*\)', r'\1', c[h.index('Item')]).lower()]
    if len(hits) != 1: warn(f'shopping list: {len(hits)} Item cells start with or contain "{p}" (need exactly 1)'); continue
    h, c = hits[0]; q = c[h.index('Qty')]
    if re.search(r'\broll|\d\s*m\b', q): print(f'  {p}: bought by length ("{q[:30]}"), {bought[p][0]} strip(s) in lamps.md: not checked'); continue
    m = re.match(r'\s*(\d+)', q)
    if not m or int(m.group(1)) != bought[p][0]:
        warn(f'Qty of "{p}": shopping list says {m.group(1) if m else q!r}, lamps.md gives {bought[p][0]}')

print(f'{len(lamps)} codes, {gu10} GU10 bulbs; {len(warnings)} warning(s)')
for w in warnings: print('WARNING:', w)

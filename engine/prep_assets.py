#!/usr/bin/env python3
"""Prepare images into live/assets.  usage: prep_assets.py <slug> '<json map>'
map: {"out_name.jpg": ["relative/src/path", "hero|card|split|portrait|square|keep"], ...}
Writes stock credits for files from stockcand/ into stock_credits.json."""
import json, os, sys
from PIL import Image, ImageOps
SIZES = {'hero': (1800, 1100), 'card': (1400, 1100), 'split': (1400, 1100), 'portrait': (1200, 1500), 'square': (1200, 1200), 'wide': (1800, 900)}
slug, mp = sys.argv[1], json.loads(sys.argv[2])
base = os.path.join(os.environ.get('SITES_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sites')), slug)
out = os.path.join(base, 'live', 'assets')
os.makedirs(out, exist_ok=True)
cp = os.path.join(base, 'stock_credits.json')
credits = json.load(open(cp)) if os.path.exists(cp) else {}
meta = {}
mf = os.path.join(base, 'stockcand', 'meta.json')
if os.path.exists(mf):
    meta = json.load(open(mf))
for dst, (src, kind) in mp.items():
    im = Image.open(os.path.join(base, src))
    im = ImageOps.exif_transpose(im).convert('RGB')
    if kind != 'keep':
        im = ImageOps.fit(im, SIZES[kind], Image.LANCZOS, centering=(0.5, 0.45))
    elif max(im.size) > 1800:
        im.thumbnail((1800, 1800))
    im.save(os.path.join(out, dst), 'JPEG', quality=80, optimize=True, progressive=True)
    k = os.path.basename(src)
    if src.startswith('stockcand') and k in meta:
        m = meta[k]
        credits[dst] = {x: m.get(x) for x in ('title', 'creator', 'license', 'landing')}
    print(dst, im.size)
json.dump(credits, open(cp, 'w'), indent=1)

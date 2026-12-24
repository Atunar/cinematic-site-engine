#!/usr/bin/env python3
"""Free stock candidates for preview sites (Openverse/Flickr CC, fallback Wikimedia Commons).

usage: stock.py <slug> <tag> "<query>" [n]     -> $SITES_DIR/<slug>/stockcand/<tag>_<k>.jpg + meta.json
       stock.py sheet <slug>                   -> $SITES_DIR/<slug>/stockcand/sheet_<i>.jpg (labelled tiles, 25 per sheet)
"""
import json, os, sys, time, urllib.parse, urllib.request
# Openverse / Wikimedia ask for a descriptive User-Agent with a contact URL: set STOCK_UA.
UA_API = os.environ.get('STOCK_UA', 'CinematicSiteEngine/1.0 (https://github.com/Atunar/cinematic-site-engine)')
SITES = os.environ.get('SITES_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sites'))
UA_BR = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'


def get(url, ua, timeout=30):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': ua}), timeout=timeout).read()


def openverse(q, n):
    u = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode(
        {'q': q, 'page_size': max(n * 2, 10), 'license_type': 'commercial', 'source': 'flickr', 'aspect_ratio': 'wide'})
    d = json.loads(get(u, UA_API))
    return [{'url': r['url'], 'title': r.get('title'), 'creator': r.get('creator'), 'license': f"CC {r.get('license', '').upper()} {r.get('license_version', '')}",
             'landing': r.get('foreign_landing_url'), 'w': r.get('width') or 0} for r in d.get('results', [])]


def commons(q, n):
    u = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(
        {'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': f'filetype:bitmap {q}', 'gsrnamespace': 6,
         'gsrlimit': max(n * 2, 10), 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size', 'iiurlwidth': 1920})
    for wait in (0, 5, 15, 30):
        time.sleep(wait)
        d = json.loads(get(u, UA_API))
        if 'error' not in d:
            break
    out = []
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        ii = (p.get('imageinfo') or [{}])[0]
        md = ii.get('extmetadata', {})
        if ii.get('width', 0) < ii.get('height', 1):
            continue
        out.append({'url': ii.get('thumburl') or ii.get('url'), 'title': p.get('title'), 'creator': (md.get('Artist', {}) or {}).get('value', '')[:120],
                    'license': (md.get('LicenseShortName', {}) or {}).get('value', ''), 'landing': ii.get('descriptionurl'), 'w': ii.get('width', 0)})
    return out


def fetch(slug, tag, q, n=6):
    d = os.path.join(SITES, slug, 'stockcand')
    os.makedirs(d, exist_ok=True)
    mp = os.path.join(d, 'meta.json')
    meta = json.load(open(mp)) if os.path.exists(mp) else {}
    try:
        res = openverse(q, n)
    except Exception as e:
        print('openverse failed', e, '-> commons')
        res = commons(q, n)
    if not res:
        res = commons(q, n)
    k = 0
    for r in res:
        if k >= n:
            break
        fn = f'{tag}_{k}.jpg'
        try:
            data = get(r['url'], UA_BR)
            from PIL import Image
            import io
            im = Image.open(io.BytesIO(data))
            if im.width < 800:
                continue
            im.convert('RGB').save(os.path.join(d, fn), quality=88)
            meta[fn] = {**r, 'query': q, 'size': im.size}
            k += 1
        except Exception as e:
            print('skip', r.get('url'), e)
        time.sleep(1.5)
    json.dump(meta, open(mp, 'w'), indent=1)
    print(tag, q, '->', k)


def sheet(slug):
    from PIL import Image, ImageDraw, ImageFont
    d = os.path.join(SITES, slug, 'stockcand')
    files = sorted(f for f in os.listdir(d) if f.endswith('.jpg') and not f.startswith('sheet'))
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    except Exception:
        font = ImageFont.load_default()
    for i in range(0, len(files), 25):
        chunk = files[i:i + 25]
        S = Image.new('RGB', (5 * 320, ((len(chunk) + 4) // 5) * 230), 'black')
        for j, f in enumerate(chunk):
            im = Image.open(os.path.join(d, f)).convert('RGB')
            im.thumbnail((316, 226))
            x, y = (j % 5) * 320, (j // 5) * 230
            S.paste(im, (x, y))
            dr = ImageDraw.Draw(S)
            lab = f[:-4]
            dr.rectangle([x, y, x + 14 * len(lab) + 10, y + 32], fill='black')
            dr.text((x + 5, y + 3), lab, fill='yellow', font=font)
        out = os.path.join(d, f'sheet_{i // 25}.jpg')
        S.save(out, quality=85)
        print(out, len(chunk))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'sheet':
        sheet(a[1])
    else:
        fetch(a[0], a[1], a[2], int(a[3]) if len(a) > 3 else 6)

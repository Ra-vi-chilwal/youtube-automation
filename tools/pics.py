"""Free, public-domain / openly licensed pictures from 4 sources, with credit files.

  python3 tools/pics.py search "Aurangzeb"            searches Wikimedia Commons, The Met, Cleveland Museum of Art, Art Institute of Chicago
  python3 tools/pics.py get <id> <outdir> <name>      downloads one result to <outdir>/<name>.jpg + <name>.jpg.credit.txt

ids look like:  wiki:File:Some name.jpg   met:12345   cma:67890   aic:13579
Only public domain / CC0 / CC BY / CC BY-SA are accepted. Wikimedia often answers 429 (too many requests) from shared
cloud IPs: this script waits and retries politely, and the museums are the backup."""
import sys, os, re, json, time, urllib.request, urllib.parse
from PIL import Image
UA = 'HindiHistoryDocs/1.0 (https://github.com/Ra-vi-chilwal/youtube-automation; personal documentary research)'
OKLIC = re.compile(r'(public domain|^pd|cc0|cc[- ]by(?![- ]nc)(?![- ]nd))', re.I)

def http(url, tries=5, data=None):
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=45).read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and k < tries - 1: time.sleep(15 * (k + 1)); continue
            raise
        except urllib.error.URLError:
            if k < tries - 1: time.sleep(5); continue
            raise
def js(url, **kw): return json.loads(http(url, **kw))
strip = lambda s: re.sub('<[^>]+>', '', s or '').strip()

# ---------------- search
def s_wiki(q, n=6):
    d = js('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', format='json', generator='search',
          gsrsearch=q + ' filetype:bitmap', gsrnamespace=6, gsrlimit=n, prop='imageinfo', iiprop='extmetadata')), tries=3)
    for p in (d.get('query', {}).get('pages', {}) or {}).values():
        m = p.get('imageinfo', [{}])[0].get('extmetadata', {}); lic = strip(m.get('LicenseShortName', {}).get('value'))
        if OKLIC.search(lic): yield 'wiki:' + p['title'], lic, strip(m.get('Artist', {}).get('value'))[:80], p['title']
def s_met(q, n=6):
    ids = (js('https://collectionapi.metmuseum.org/public/collection/v1/search?' + urllib.parse.urlencode(dict(hasImages='true', q=q))).get('objectIDs') or [])[:n * 3]
    k = 0
    for i in ids:
        o = js(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}')
        if o.get('isPublicDomain') and o.get('primaryImage'):
            yield f'met:{i}', 'CC0 (The Met Open Access)', o.get('artistDisplayName') or 'Unknown artist', f"{o.get('title')} ({o.get('objectDate')})"
            k += 1
            if k >= n: break
def s_cma(q, n=6):
    d = js('https://openaccess-api.clevelandart.org/api/artworks/?' + urllib.parse.urlencode(dict(q=q, has_image=1, cc0=1, limit=n)))
    for o in d.get('data', []):
        yield f"cma:{o['id']}", 'CC0 (Cleveland Museum of Art)', ', '.join(c.get('description', '') for c in o.get('creators', []))[:80] or 'Unknown artist', f"{o.get('title')} ({o.get('creation_date')})"
def s_aic(q, n=6):
    d = js('https://api.artic.edu/api/v1/artworks/search?' + urllib.parse.urlencode({'q': q, 'limit': n * 2,
          'fields': 'id,title,image_id,artist_display,date_display,is_public_domain'}))
    for o in d.get('data', []):
        if o.get('image_id') and o.get('is_public_domain'): yield f"aic:{o['id']}", 'CC0 (Art Institute of Chicago)', (o.get('artist_display') or '')[:80], f"{o.get('title')} ({o.get('date_display')})"

# ---------------- get
def g_url(pid):
    src, _, key = pid.partition(':')
    if src == 'wiki':
        d = js('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(dict(action='query', format='json', prop='imageinfo',
              iiprop='url|extmetadata', iiurlwidth=1280, titles=key)), tries=7)
        ii = next(iter(d['query']['pages'].values()))['imageinfo'][0]; m = ii.get('extmetadata', {})
        return ii.get('thumburl') or ii['url'], f"{strip(m.get('Artist', {}).get('value'))[:120] or 'Unknown artist'} / Wikimedia Commons / {strip(m.get('LicenseShortName', {}).get('value'))}\n{ii.get('descriptionurl')}"
    if src == 'met':
        o = js(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{key}')
        return o.get('primaryImageSmall') or o['primaryImage'], f"{o.get('artistDisplayName') or 'Unknown artist'}, {o.get('title')} ({o.get('objectDate')}) / The Metropolitan Museum of Art / CC0\n{o.get('objectURL')}"
    if src == 'cma':
        o = js(f'https://openaccess-api.clevelandart.org/api/artworks/{key}')['data']
        return o['images']['web']['url'], f"{o.get('title')} ({o.get('creation_date')}) / Cleveland Museum of Art / CC0\n{o.get('url')}"
    if src == 'aic':
        o = js(f'https://api.artic.edu/api/v1/artworks/{key}?fields=id,title,image_id,artist_display,date_display')['data']
        return f"https://www.artic.edu/iiif/2/{o['image_id']}/full/1280,/0/default.jpg", f"{o.get('artist_display')}, {o.get('title')} ({o.get('date_display')}) / Art Institute of Chicago / CC0\nhttps://www.artic.edu/artworks/{key}"
    raise ValueError(pid)

def get(pid, outdir, name):
    os.makedirs(outdir, exist_ok=True); dst = os.path.join(outdir, name + '.jpg')
    url, credit = g_url(pid); open(dst, 'wb').write(http(url, tries=7))
    im = Image.open(dst); im.load()
    if im.mode != 'RGB': im.convert('RGB').save(dst, quality=92)
    open(dst + '.credit.txt', 'w', encoding='utf-8').write(credit + '\n'); print('ok', name, '<-', pid)

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0] == 'search':
        for fn in (s_wiki, s_met, s_cma, s_aic):
            try:
                for pid, lic, art, title in fn(a[1]): print(f'{pid}\n    {lic} | {art} | {title}')
            except Exception as e: print(f'  ({fn.__name__[2:]} unavailable: {str(e)[:70]})')
            time.sleep(1)
    elif a[0] == 'get': get(a[1], a[2], a[3])
    elif a[0] == 'getlist':                       # getlist list.txt outdir   (lines: name|id) — skips files that already exist
        for line in open(a[1], encoding='utf-8'):
            if '|' not in line or line.startswith('#'): continue
            name, pid = [x.strip() for x in line.split('|', 1)]
            if not pid.split(':')[0] in ('wiki', 'met', 'cma', 'aic'): pid = 'wiki:' + pid
            if os.path.exists(os.path.join(a[2], name + '.jpg')): continue
            try: get(pid, a[2], name)
            except Exception as e: print('FAIL', name, str(e)[:80])
            time.sleep(3)

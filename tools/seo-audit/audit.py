import re, json, html, sys, time, urllib.request, urllib.error
from urllib.parse import urljoin, urlparse
from collections import Counter, defaultdict

BASE = (sys.argv[1] if len(sys.argv) > 1 else "https://belgrade-bespoke-site.vercel.app").rstrip("/")
HOST = urlparse(BASE).netloc
BARE = HOST[4:] if HOST.startswith("www.") else HOST
UA = "Mozilla/5.0 (compatible; site-audit)"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k): return None
opener = urllib.request.build_opener(NoRedirect)

def get(url, follow=True):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = (urllib.request.urlopen if follow else opener.open)(req, timeout=20)
        return r.status, r.geturl(), dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        return e.code, url, dict(e.headers), b""
    except Exception as e:
        return 0, url, {}, str(e).encode()

def one(rx, s):
    m = re.search(rx, s, re.S | re.I); return html.unescape(m.group(1).strip()) if m else None

out = []
P = out.append

# 1. host / redirects
P("## 1. Домены и переадресации\n")
for u in ["http://%s/" % HOST, "https://%s/" % BARE, BASE + "/index.html", BASE + "/nonexistent-page-xyz"]:
    st, _, h, _ = get(u, follow=False)
    P(f"- `{u}` → {st} {h.get('Location', h.get('location', ''))}")

# 2. robots / sitemap / llms
P("\n## 2. robots.txt, sitemap.xml, llms.txt\n")
st, _, h, b = get(BASE + "/robots.txt"); P(f"- robots.txt: {st}, {h.get('Content-Type')}")
st, _, h, b = get(BASE + "/sitemap.xml"); sm = b.decode("utf-8", "replace")
locs = re.findall(r"<loc>(.*?)</loc>", sm); P(f"- sitemap.xml: {st}, URL: {len(locs)}, дублей: {len(locs)-len(set(locs))}")
st, _, h, b = get(BASE + "/llms.txt"); P(f"- llms.txt: {st}, {h.get('Content-Type')}")
llms_links = re.findall(r"\]\((https?://[^)]+)\)", b.decode("utf-8", "replace"))

# 3. crawl pages: sitemap + known html pages
extra = []
pages = list(dict.fromkeys(locs + extra))
rows, titles, descs, links = [], defaultdict(list), defaultdict(list), defaultdict(set)
for u in pages:
    t0 = time.time(); st, final, h, b = get(u); ms = int((time.time()-t0)*1000)
    s = b.decode("utf-8", "replace")
    head = s.split("</head>")[0] if "</head>" in s else s
    title = one(r"<title>(.*?)</title>", head)
    desc = one(r'<meta\s+name="description"\s+content="(.*?)"', head)
    canon = re.findall(r'<link\s+rel="canonical"\s+href="(.*?)"', head)
    robots = one(r'<meta\s+name="robots"\s+content="(.*?)"', head)
    h1 = len(re.findall(r"<h1[\s>]", s, re.I))
    ld_ok, ld_n = True, 0
    for blk in re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', s, re.S):
        ld_n += 1
        try: json.loads(blk)
        except Exception: ld_ok = False
    body = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", s, flags=re.S)
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", body))).strip()
    lang = one(r'<html[^>]*lang="(.*?)"', s)
    hreflang = len(re.findall(r'hreflang=', head))
    for a in re.findall(r'<a\s[^>]*href="([^"#]+)"', s):
        full = urljoin(u, html.unescape(a))
        if urlparse(full).netloc.endswith(BARE): links[full.split("#")[0]].add(u)
    rows.append(dict(u=u, st=st, ms=ms, kb=len(b)//1024, title=title, tl=len(title or ""), desc=desc, dl=len(desc or ""),
                     canon=canon, robots=robots, h1=h1, ld_n=ld_n, ld_ok=ld_ok, text=len(text), lang=lang, hreflang=hreflang,
                     insitemap=u in locs))
    if title: titles[title].append(u)
    if desc: descs[desc].append(u)

# 4. internal links status
bad_links = []
for l in sorted(links):
    if l in [r["u"] for r in rows]:
        st = next(r["st"] for r in rows if r["u"] == l)
    else:
        st = get(l)[0]
    if st != 200: bad_links.append((l, st, sorted(links[l])[:3]))
llms_bad = [(l, get(l)[0]) for l in llms_links if l not in [r["u"] for r in rows]]
llms_bad = [x for x in llms_bad if x[1] != 200]

# report
P("\n## 3. Страницы (" + str(len(rows)) + ")\n")
issues = []
for r in rows:
    pr = []
    if r["st"] != 200: pr.append(f"HTTP {r['st']}")
    if not r["title"]: pr.append("нет title")
    elif r["tl"] > 70: pr.append(f"title {r['tl']} симв.")
    if not r["desc"]: pr.append("нет description")
    elif r["dl"] > 160: pr.append(f"description {r['dl']} симв.")
    elif r["dl"] < 70: pr.append(f"description короткий ({r['dl']})")
    if len(r["canon"]) != 1: pr.append(f"canonical: {len(r['canon'])}")
    elif r["canon"][0] != r["u"] and r["u"] not in (BASE+"/index.html",):
        pr.append(f"canonical → {r['canon'][0]}")
    if r["h1"] != 1: pr.append(f"h1: {r['h1']}")
    if not r["ld_ok"]: pr.append("JSON-LD не парсится")
    if r["ld_n"] == 0: pr.append("нет JSON-LD")
    if r["robots"] and "noindex" in r["robots"]: pr.append("noindex")
    if r["text"] < 600: pr.append(f"мало текста без JS ({r['text']} симв.)")
    if not r["insitemap"] and r["u"] not in (BASE+"/index.html",): pr.append("нет в sitemap")
    if pr: issues.append((r["u"].replace(BASE, ""), pr))
P(f"- Без замечаний: {len(rows)-len(issues)} из {len(rows)}")
P(f"- Средний ответ: {sum(r['ms'] for r in rows)//len(rows)} мс; самый тяжёлый HTML: " +
  ", ".join(f"{r['u'].replace(BASE,'')} {r['kb']} КБ" for r in sorted(rows, key=lambda r: -r['kb'])[:3]))
P(f"- hreflang: на {sum(1 for r in rows if r['hreflang'])} страницах; lang: {Counter(r['lang'] for r in rows)}")
P("\n### Замечания по страницам\n")
for u, pr in issues: P(f"- `{u}`: " + "; ".join(pr))

P("\n## 4. Дубли\n")
d = {t: us for t, us in titles.items() if len(us) > 1}
P(f"- Одинаковые title: {len(d)}" + "".join(f"\n  - «{t}»: " + ", ".join(x.replace(BASE,'') for x in us) for t, us in d.items()))
d = {t: us for t, us in descs.items() if len(us) > 1}
P(f"- Одинаковые description: {len(d)}" + "".join(f"\n  - " + ", ".join(x.replace(BASE,'') for x in us) for t, us in d.items()))

P("\n## 5. Внутренние ссылки\n")
P(f"- Уникальных внутренних ссылок: {len(links)}; не 200: {len(bad_links)}")
for l, st, src in bad_links: P(f"  - `{l.replace(BASE,'')}` → {st} (с: {', '.join(x.replace(BASE,'') for x in src)})")
P(f"- Ссылки из llms.txt не 200: {len(llms_bad)}")
orph = [r['u'].replace(BASE,'') for r in rows if r['u'] not in links and r['u'] != BASE + '/']
P(f"- Страниц без входящих внутренних ссылок: {len(orph)}" + (": " + ", ".join(orph) if orph else ""))

print("\n".join(out))

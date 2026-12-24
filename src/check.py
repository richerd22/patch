#!/usr/bin/env python3
"""After a build: serve the site, load every page and check every internal link, row link, JSON file and dash.
   python3 src/check.py          local checks
   python3 src/check.py --urls   also request every source URL
"""
import concurrent.futures as cf, functools, glob, http.server, json, os, re, subprocess, sys, threading, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}"
op = urllib.request.build_opener(urllib.request.ProxyHandler({}))
bad, pages = [], {}


def get(p):
    if p not in pages:
        try:
            r = op.open(base + p, timeout=20)
            pages[p] = r.read().decode("utf-8", "replace") if r.status == 200 else None
        except Exception:
            pages[p] = None
        if pages[p] is None:
            bad.append(f"does not load: {p}")
    return pages[p] or ""


todo = [u.replace("https://patch.cold.fyi", "") for u in re.findall(r"<loc>(.*?)</loc>", open(f"{ROOT}/sitemap.xml").read())] + ["/404.html"]
for p in todo:
    h = get(p)
    if h.count("fbq('init'") != 1 or "thirdpolararch.com/privacy" not in h: bad.append(f"pixel or note: {p}")
    if "/corrections/" not in h: bad.append(f"no corrections link: {p}")
    body = re.sub(r"<(script|style).*?</\1>", "", h, flags=re.S)
    if "\u2014" in body or "\u2013" in body: bad.append(f"dash: {p}")
    ids = re.findall(r'\sid="([^"]+)"', body)
    if len(ids) != len(set(ids)): bad.append(f"repeated id: {p}")
    for a in re.findall(r'href="(/[^"]*|#[^"]*)"', body):
        path, _, frag = a.partition("#")
        t = get(path or p)
        if frag and f'id="{frag}"' not in t: bad.append(f"{p} -> {a}")
rows = json.loads(get("/rows.json"))
for r in rows:
    path, _, frag = r["url"].replace("https://patch.cold.fyi", "").partition("#")
    if f'id="{frag}"' not in get(path): bad.append(f"row link {r['url']}")
    if not r["sources"]: bad.append(f"unsourced {r['id']}")
find = json.loads(re.search(r'id="rows-data">(.*?)</script>', get("/"), re.S).group(1))
btns = set(re.findall(r'data-b="([^"]+)"', get("/")))
for r in rows:
    if "ask" in r: continue
    if r["id"] not in {x["i"] for x in find["r"]}: bad.append(f"not in the finder: {r['id']}")
print(f"{len(todo)} pages, {len(rows)} rows, buttons: {', '.join(sorted(btns))}")
if "--urls" in sys.argv:
    def hit(s):
        c = subprocess.run(["curl", "-sL", "-m", "60", "-A", "Mozilla/5.0 (compatible; source-check)", "-o", os.devnull, "-w", "%{http_code}", s["url"]], capture_output=True, text=True).stdout
        return s, c
    with cf.ThreadPoolExecutor(8) as ex:
        for s, c in ex.map(hit, json.loads(get("/sources.json"))):
            if c != "200": bad.append(f"source {c} {s['url']}")
print("\n".join(bad) or "all good")
sys.exit(1 if bad else 0)

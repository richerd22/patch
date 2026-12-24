#!/usr/bin/env python3
"""Build patch.cold.fyi - The Patch, a symptom-first fix-it guide for clubs.

    python3 src/build.py            # writes the site to the repo root
    STRICT=1 python3 src/build.py   # also fails on bad keys, unsourced rows, dashes, banned phrases

Structure copied from richerd22/merch/src. The difference is the table engine:
[[TABLE:id|Title]] and [[TREE:id|Title]] in a chapter become HTML with a link per row,
a JSON file at the root, and entries in the front-page finder.

content/deep/*.txt puts a tap-to-open section under a fault row. One block per row id:
    @row-id
    why: what is going on {key key}
    also: another cause :: how to tell :: what to do {key}
    fix: another thing to try {key}
    stop: when to stop and who takes over {key}
    see: other-row other-row          (cause and first try are pulled from those rows)
{=} means the same sources as the row. A line with no {} fails the strict build.
"""
import datetime, glob, hashlib, html, json, os, re, sys
import markdown
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import meta_pixel  # noqa: E402

META_PIXEL = "2368576097306858"
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "content")
OUT = os.environ.get("PATCH_OUT", os.path.dirname(HERE))
DOMAIN = "patch.cold.fyi"
SITE = f"https://{DOMAIN}"
NAME = "The Patch"
PUBLISHED = "2026-12-24"
STAMP = datetime.date.fromisoformat(os.environ.get("PATCH_UPDATED", PUBLISHED))
ASOF = STAMP.strftime("%B %Y")
STRICT = os.environ.get("STRICT") == "1"
MAIL = "hello@thirdpolararch.com"
E = lambda s: html.escape(str(s), quote=True)
problems = []


def cap(t):
    """Capital first letter, except for names that are written small."""
    w = re.split(r"[ ,.:]", t)[0]
    return t if w != w.lower() or w in ("rekordbox", "djay", "disguise") else t[:1].upper() + t[1:]


def J(p, default=None):
    p = os.path.join(R, p)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


# ------------------------------------------------------------ lint the content
BANNED = [r"updated regularly", r"keep this (page |guide )?current", r"check back", r"we'?ll (add|update)", r"coming soon", r"stay tuned",
          r"important to note", r"it'?s important to", r"\bdelve\b", r"\bseamless", r"\bin conclusion\b", r"\bBoston\b", r"in my experience"]
for f in sorted(glob.glob(f"{R}/**/*", recursive=True)):
    if not f.endswith((".md", ".json", ".tsv")) or f.endswith("STATE.md"):
        continue
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        if "\u2014" in ln or "\u2013" in ln:
            problems.append(f"{os.path.basename(f)}:{i} em or en dash")
        for b in BANNED:
            if re.search(b, ln, re.I):
                problems.append(f"{os.path.basename(f)}:{i} banned phrase /{b}/")

# ------------------------------------------------------------ sources
src = {}
for f in sorted(glob.glob(f"{R}/frag/*-sources.tsv")):
    for ln in open(f, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) < 5 or not p[0].strip():
            continue
        if p[0] in src and src[p[0]]["url"] != p[2]:
            problems.append(f"source key {p[0]} used for two URLs")
        src.setdefault(p[0], {"title": p[1], "url": p[2], "kind": p[3], "opened": p[4]})
KIND = {"maker": "Maker", "standard": "Standard", "regulator": "Regulator or public body", "health": "First aid or health charity", "third": "Third party", "forum": "Forum", "mirror": "Maker document, hosted elsewhere"}
order, missing = {}, set()


def num(k):
    if k not in src:
        missing.add(k)
        return None
    u = src[k]["url"]
    if u not in order:
        order[u] = (len(order) + 1, k)
    return order[u][0]


def fn(k, refs):
    n = num(k)
    if n is None:
        return ""
    refs.add(n)
    return f'<sup class="fn"><a href="#src-{n}" data-n="{n}">{n}</a></sup>'


def footnotes(md, refs):
    return re.sub(r"\[\^([A-Za-z0-9_.:-]+)\]", lambda m: fn(m.group(1), refs), md)


MDX = markdown.Markdown(extensions=["tables", "sane_lists", "attr_list"])


def mdhtml(s):
    MDX.reset()
    return MDX.convert(s)


def inline(s, refs):
    h = mdhtml(footnotes(s, refs))
    return re.sub(r"^<p>(.*)</p>$", r"\1", h, flags=re.S)


plain = lambda s: re.sub(r"\s+", " ", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", re.sub(r"\[\^[^\]]+\]", "", s)).replace("**", "").replace("`", "")).strip()
snake = lambda s: re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")

# ------------------------------------------------------------ table engine
cfg = J("chapters.json")
CH = {c["slug"]: c for c in cfg["chapters"]}
tables, allrows, seen = [], [], {}
FAULT = ["Symptom", "Likely cause", "First try", "Next try"]


deep, deep_used = {}, set()
for f in sorted(glob.glob(f"{R}/deep/*.txt")):
    cur = None
    for i, ln in enumerate(open(f, encoding="utf-8"), 1):
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        at = f"{os.path.basename(f)}:{i}"
        if ln.startswith("@"):
            cur = ln[1:].strip()
            if cur in deep:
                problems.append(f"{at} deep block {cur} repeated")
            deep[cur] = {"why": [], "also": [], "fix": [], "stop": [], "see": []}
            continue
        m = re.match(r"^(why|also|fix|stop|see):\s*(.+)$", ln)
        if not m or cur is None:
            problems.append(f"{at} cannot read: {ln[:60]}")
            continue
        k, v = m.groups()
        if k == "see":
            deep[cur]["see"] += v.split()
            continue
        g = re.match(r"^(.*?)\s*\{([^}]+)\}$", v)
        if not g:
            problems.append(f"{at} no source: {v[:60]}")
            continue
        parts = [cap(x.strip()) for x in g.group(1).split("::")] if k == "also" else [g.group(1)]
        if k == "also" and len(parts) != 3:
            problems.append(f"{at} also: needs cause :: how to tell :: what to do")
            continue
        deep[cur][k].append((parts, g.group(2).split()))
DEEPH = {"why": "Why it happens", "fix": "More to try", "stop": "When to stop"}


def deep_html(rid, rowkeys, refs):
    """The tap-to-open part of a row, and the same thing as plain data for the JSON."""
    d = deep.get(rid)
    if not d:
        return "", {}
    deep_used.add(rid)
    ks = lambda ky: rowkeys if ky == ["="] else ky
    cite = lambda ky: "".join(fn(k, refs) for k in ks(ky))
    h, o = "", {}
    if d["why"]:
        h += f"<h4>{DEEPH['why']}</h4>" + "".join(f"<p>{inline(p[0], refs)}{cite(ky)}</p>" for p, ky in d["why"])
        o["why"] = [plain(p[0]) for p, _ in d["why"]]
    if d["also"] or d["see"]:
        h += "<h4>What else it could be</h4><ul>" + "".join(f"<li><b>{inline(p[0], refs)}</b><span class=ht><i>How to tell:</i> {inline(p[1], refs)}</span><span class=ht><i>Then:</i> {inline(p[2], refs)}{cite(ky)}</span></li>" for p, ky in d["also"])
        h += "".join(f"%%SEE:{x}%%" for x in d["see"]) + "</ul>"
        if d["also"]:
            o["other_causes"] = [{"cause": plain(p[0]), "how_to_tell": plain(p[1]), "what_to_do": plain(p[2])} for p, _ in d["also"]]
        if d["see"]:
            o["see_rows"] = d["see"]
    for k in ("fix", "stop"):
        if d[k]:
            h += f"<h4>{DEEPH[k]}</h4><ul>" + "".join(f"<li>{inline(p[0], refs)}{cite(ky)}</li>" for p, ky in d[k]) + "</ul>"
            o["more_to_try" if k == "fix" else "when_to_stop"] = [plain(p[0]) for p, _ in d[k]]
    for _, ky in d["why"] + d["also"] + d["fix"] + d["stop"]:
        for k in ks(ky):
            if k in src:
                o.setdefault("more_sources", [])
                if src[k]["url"] not in o["more_sources"]:
                    o["more_sources"].append(src[k]["url"])
    return f'<tr class="deep"><td colspan="6"><details><summary>Why, what else it could be, more to try</summary><div class="dd">{h}</div></details></td></tr>', o


def fill_see(h):
    """Second pass: every row exists now, so pull the other rows' cause and first try in."""
    at = {r["i"]: r for r in allrows}

    def one(m):
        r = at.get(m.group(1))
        if not r:
            problems.append(f"see: no row {m.group(1)}")
            return ""
        return f'<li><b>{E(r["w"])}.</b> {E(r["f"])}. <a href="/{r["c"]}/#{r["i"]}">{E(r["s"])}</a></li>'.replace("..", ".")
    return re.sub(r"%%SEE:([a-z0-9-]+)%%", one, h)


def cells(line):
    return [c.strip().replace("\0", "|") for c in line.strip().replace("\\|", "\0").strip("|").split("|")]


def table(kind, tid, title, lines, slug, refs):
    head = cells(lines[0])
    if head[0].lower() != "id" or head[-1] != "Source":
        sys.exit(f"{slug}/{tid}: first column must be id, last must be Source")
    cols = head[1:-1]
    rows = []
    for ln in lines[2:]:
        c = cells(ln)
        if len(c) != len(head):
            sys.exit(f"{slug}/{tid}: {len(c)} cells, wanted {len(head)}: {ln[:90]}")
        rid = c[0]
        if not re.fullmatch(r"[a-z0-9-]+", rid):
            problems.append(f"{tid}: bad row id '{rid}'")
        if rid in seen:
            problems.append(f"row id {rid} repeated ({seen[rid]}, {tid})")
        seen[rid] = tid
        keys = c[-1].split()
        if not keys:
            problems.append(f"row {rid} has no source")
        rows.append((rid, c[1:-1], keys))
    out, body = [], ""
    for rid, vals, keys in rows:
        for k in keys:
            num(k)
        good = [k for k in keys if k in src]
        soft = sorted({src[k]["kind"] for k in good} & {"third", "forum"}) if all(src[k]["kind"] in ("third", "forum") for k in good) else []
        note = "".join(f'<span class="soft">{"Forum only" if s == "forum" else "Third party, no maker source"}</span>' for s in soft)
        tds = ""
        for i, (h, v) in enumerate(zip(cols, vals)):
            m = re.match(r"^>\s*([a-z0-9-]+)\s*(.*)$", v) if kind == "TREE" else None
            inner = f'<a class="go" href="#{m.group(1)}">{E(m.group(2) or "Next step")}</a>' if m else inline(v, refs)
            if i == 0:
                inner = f'<span class="sym">{inner}</span><a class="rl" href="/{slug}/#{rid}" aria-label="Link to this row">link</a>'
            tds += f'<td data-h="{E(h)}"{" class=nm" if i == 0 else ""}>{inner}</td>'
        if kind != "TREE":  # a bare dash is for wide tables; the phone layout leaves the line out
            tds = re.sub(r'<td data-h="([^"]*)">-</td>', r'<td data-h="\1" class="nil">-</td>', tds)
        tds += f'<td data-h="Source" class="sc">{"".join(fn(k, refs) for k in good)}{note}</td>'
        dh, do = deep_html(rid, keys, refs)
        body += f'<tr id="{rid}"{' class="hasdeep"' if dh else ""}>{tds}</tr>{dh}'
        o = {"id": rid, "url": f"{SITE}/{slug}/#{rid}"}
        o.update({snake(h): plain(re.sub(r"^>\s*([a-z0-9-]+)\s*", r"go to \1: ", v) if kind == "TREE" else v) for h, v in zip(cols, vals)})
        o["sources"] = [{"title": src[k]["title"], "url": src[k]["url"], "kind": src[k]["kind"], "opened": src[k]["opened"]} for k in good]
        o.update(do)
        out.append(o)
        pv = [plain(v) for v in vals]
        fault = cols[:4] == FAULT
        if kind != "TREE":
            allrows.append({"i": rid, "z": [num(k) for k in good], "c": slug, "s": pv[0], "w": pv[1] if len(pv) > 1 else "", "f": pv[2] if len(pv) > 2 else "", "n": " - ".join(pv[3:]), "k": 0 if fault else 1,
                            "h": [] if fault else cols, **({} if fault else {"m": title}), **({"d": " ".join(x["cause"] for x in do["other_causes"])} if "other_causes" in do else {})})
    tables.append({"id": tid, "title": title, "slug": slug, "kind": kind.lower(), "rows": out, "columns": cols})
    cls = "tree" if kind == "TREE" else "rows"
    return (f'<section class="mod" id="{tid}"><div class="mod-head"><h2>{E(title)}</h2><p class="meta">{len(rows)} {"steps" if kind == "TREE" else "rows"} · <a href="/{tid}.json">JSON</a></p></div>'
            f'<div class="tbl"><table class="dc {cls}"><thead><tr>' + "".join(f"<th>{E(h)}</th>" for h in cols + ["Source"]) + f"</tr></thead><tbody>{body}</tbody></table></div></section>")


def render(md, slug, refs):
    """Split a chapter into table blocks and prose, render each, keep the order."""
    lines, out, buf, i = md.split("\n"), [], [], 0

    def flush():
        if "\n".join(buf).strip():
            out.append(mdhtml(footnotes("\n".join(buf), refs)))
        buf.clear()
    while i < len(lines):
        m = re.match(r"^\[\[(TABLE|TREE):([a-z0-9-]+)\|(.+?)\]\]\s*$", lines[i])
        if not m:
            buf.append(lines[i])
            i += 1
            continue
        flush()
        i += 1
        while i < len(lines) and not lines[i].lstrip().startswith("|"):  # a line or two of intro may sit above the table
            buf.append(lines[i])
            i += 1
        flush()
        t = []
        while i < len(lines) and lines[i].lstrip().startswith("|"):
            t.append(lines[i])
            i += 1
        out.append(table(m.group(1), m.group(2), m.group(3), t, slug, refs))
    flush()
    return "\n".join(out)


def heading_ids(h):
    used = set(seen)

    def rep(m):
        base = re.sub(r"[^a-z0-9]+", "-", re.sub(r"<[^>]+>", "", m.group(2)).lower()).strip("-")[:70] or "h"
        sid, n = base, 2
        while sid in used:
            sid, n = f"{base}-{n}", n + 1
        used.add(sid)
        return f'<h{m.group(1)} id="{sid}">{m.group(2)}<a class="anchor" href="#{sid}" aria-label="Link to this">#</a></h{m.group(1)}>'
    return re.sub(r"<h([34])>(.*?)</h\1>", rep, h)


words = lambda h: len(re.sub(r"<[^>]+>", " ", h).split())
sections = []
for p in sorted(glob.glob(f"{R}/parts/*.md")):
    slug = re.sub(r"^\d+-", "", os.path.basename(p)[:-3])
    if slug not in CH and slug not in cfg.get("back", {}):
        sys.exit(f"{p}: slug not in chapters.json")
    md = open(p, encoding="utf-8").read()
    m = re.match(r"\s*##\s+(.+)", md)
    c = CH.get(slug) or {"n": None, "slug": slug, "part": "Back matter", "buttons": [], "desc": cfg["back"][slug]}
    refs = set()
    h = heading_ids(render(md[m.end():].strip(), slug, refs))
    sections.append({**c, "title": m.group(1).strip(), "html": h, "refs": sorted(refs), "words": words(h)})
for s in sections:
    s["html"] = fill_see(s["html"])
    s["words"] = words(s["html"])
for x in sorted(set(deep) - deep_used):
    problems.append(f"deep block for a row that does not exist: {x}")
sections.sort(key=lambda s: s["n"] or 99)
SL = {s["slug"]: s for s in sections}
if missing:
    problems.append("unknown source keys: " + ", ".join(sorted(missing)))
for a in re.findall(r'href="/([a-z0-9-]+)/(?:#([a-z0-9-]+))?"', "".join(s["html"] for s in sections)):
    if a[0] not in SL and a[0] not in ("sources", "corrections", "gaps", "tables"):
        problems.append(f"internal link to missing page /{a[0]}/")
    if a[1] and f'id="{a[1]}"' not in SL.get(a[0], {}).get("html", ""):
        problems.append(f"internal link to missing row /{a[0]}/#{a[1]}")
for t in tables:
    if t["kind"] == "tree":
        ids = {r["id"] for r in t["rows"]}
        for r in t["rows"]:
            for k in ("yes", "no"):
                g = re.match(r"go to ([a-z0-9-]+):", r[k])
                if g and g.group(1) not in ids:
                    problems.append(f"tree {t['id']}: step {g.group(1)} missing")
if problems:
    print("\n".join("PROBLEM " + x for x in problems))
    if STRICT:
        sys.exit(f"STRICT: {len(problems)} problems, nothing written")
nsrc = {n: src[k] for u, (n, k) in order.items()}
unused = sorted(k for k in src if src[k]["url"] not in order)
NROWS = sum(len(t["rows"]) for t in tables)
WORDS = sum(s["words"] for s in sections)
gaps = J("gaps.json", [])
corrections = J("corrections.json", [])
seo = J("seo.json")

# ------------------------------------------------------------ shell
CSS = open(os.path.join(HERE, "style.css"), encoding="utf-8").read()
JS = open(os.path.join(HERE, "app.js"), encoding="utf-8").read()
FONTS = [("Anton", 400, "normal", "anton-latin-400-normal"), ("Source Serif 4", 400, "normal", "source-serif-4-latin-400-normal"), ("Source Serif 4", 400, "italic", "source-serif-4-latin-400-italic"),
         ("Source Serif 4", 600, "normal", "source-serif-4-latin-600-normal"), ("IBM Plex Mono", 400, "normal", "ibm-plex-mono-latin-400-normal"), ("IBM Plex Mono", 600, "normal", "ibm-plex-mono-latin-600-normal")]
FONT_CSS = "".join(f"@font-face{{font-family:'{f}';font-style:{st};font-weight:{w};font-display:swap;src:url(/fonts/{n}.woff2) format('woff2')}}" for f, w, st, n in FONTS)


def js_json(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def head(title, desc, path, ld=None, robots="index, follow, max-image-preview:large"):
    canon = SITE + path
    lds = "".join(f'<script type="application/ld+json">{js_json(x)}</script>' for x in (ld or []))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}"><meta name="robots" content="{robots}">
<meta name="theme-color" content="#101010"><meta property="og:type" content="article"><meta property="og:site_name" content="cold.fyi">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest"><link rel="alternate" type="text/plain" href="/llms.txt" title="llms.txt">
<link rel="preload" href="/fonts/anton-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/fonts/source-serif-4-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<script>try{{var t=localStorage.getItem('patch-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
{lds}<style>{FONT_CSS}{CSS}</style></head><body><a class="skip" href="#main">Skip to the text</a>
<header class="mast"><span><a href="https://cold.fyi">cold.fyi</a><span class="sep">/</span><a href="/" class="nm">{NAME}</a></span><span class="mr"><a href="/#q" class="find">Find</a><button class="theme-btn" id="theme-btn" type="button">House lights</button></span></header>
"""


SISTERS = [("showfile", "The Show File", "how a dance music show is made"), ("stack", "The Stack", "how sound systems work"), ("beam", "The Beam", "how lasers work"), ("fog", "The Fog", "how stage fog and haze work"),
           ("mic", "The Mic", "how microphones work"), ("screen", "The Screen", "how screens and show visuals work"), ("club", "Club", "the club guide"), ("run", "The Run", "how touring works"), ("lastcall", "Last Call", "how nightlife works"),
           ("rider", "The Rider", "what's really in an artist rider"), ("merch", "The Merch", "the band t-shirt economy"), ("deepdive", "Deepdive", "every deep dive in one pool")]


def foot(slug=""):
    sis = "".join(f'<li><a href="https://{h}.cold.fyi/">{E(n)}</a> <span>- {E(d)}</span></li>' for h, n, d in SISTERS)
    return f"""<footer class="foot"><div class="foot-in"><p class="k">Why it works, not how to fix it</p><ul class="sis">{sis}</ul>
<p><a href="https://thirdpolararch.com">Third Polar Arch</a> · Independent. Not affiliated with any maker named here. Product names belong to their owners. General information, used at your own risk. We are not responsible for damage, injury or loss. Not electrical, fire, medical or legal advice. <a href="/use/">Before you use this</a>.
<a href="/booth-sheet/">Booth sheet to print</a> · <a href="/corrections/">Corrections</a> · <a href="/gaps/">Open questions and known gaps</a> · <a href="/tables/">All {len(tables)} tables</a> · <a href="/sources/">All {len(nsrc)} sources</a> · <a href="/llms.txt">llms.txt</a> · <a href="mailto:{MAIL}?subject=patch.cold.fyi%20{E(slug)}">{MAIL}</a></p></div></footer>
<script>{JS}</script></body></html>
"""


def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items, 1)]}


def article_ld(title, desc, path):
    org = {"@type": "Organization", "name": "Third Polar Arch", "url": "https://thirdpolararch.com"}
    return {"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": desc, "url": SITE + path, "inLanguage": "en", "datePublished": PUBLISHED, "dateModified": STAMP.isoformat(),
            "image": SITE + "/og.png", "author": org, "publisher": org, "usageInfo": SITE + "/use/", "isPartOf": {"@type": "CreativeWork", "name": NAME, "url": SITE + "/"}}


WRITTEN = {}


def write(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p) or OUT, exist_ok=True)
    if rel.endswith(".html"):
        text = re.sub(r'</sup>(\s*)<sup class="fn">', r'</sup>\1<sup class="fn"><span class="fc" aria-hidden="true">,</span>', text)
        text = meta_pixel.inject(text, META_PIXEL)[0]
    WRITTEN[rel] = text
    open(p, "w", encoding="utf-8").write(text)


def src_li(n):
    s = nsrc[n]
    return f'<li id="src-{n}" value="{n}"><a href="{E(s["url"])}" rel="noopener" target="_blank">{E(s["title"])}</a> <span class="sk">{KIND[s["kind"]]}. Opened {E(s["opened"])}.</span></li>'


def refs_list(nums, title="Sources for this chapter"):
    return f'<section class="refs"><h2>{E(title)}</h2><ol>{"".join(src_li(n) for n in nums)}</ol></section>' if nums else ""


BACK = [("booth-sheet", "Booth sheet to print"), ("use", "Before you use this"), ("tables", "Every table"), ("gaps", "Open questions and known gaps"), ("sources", "Every source"), ("corrections", "Corrections")]


def tracklist(active=None):
    out, part = "", None
    for s in sections:
        if s["part"] != part:
            part = s["part"]
            out += f'<li class="part"><span>{E(part)}</span></li>'
        out += f'<li><a href="/{s["slug"]}/"{" aria-current=page class=on" if s["slug"] == active else ""}><span class="tn">{(str(s["n"]).zfill(2)) if s["n"] else "-"}</span><span class="tt">{E(s["title"])}</span></a></li>'
    if part != "Back matter":
        out += '<li class="part"><span>Back matter</span></li>'
    out += "".join(f'<li><a href="/{a}/"{" aria-current=page class=on" if a == active else ""}><span class="tn">-</span><span class="tt">{b}</span></a></li>' for a, b in BACK)
    return f'<nav class="tracks" aria-label="Chapters"><p class="sl">Chapters</p><ol>{out}</ol></nav>'


MAINS = "Never open mains gear, a panel or an amp. That is for a qualified electrician or the maker's service."
HEALTH = "This is not medical advice. If somebody is hurt or in danger, call your local emergency number first."
RISK = {"power": MAINS, "speaker-amp-lights": MAINS, "pa-and-amps": MAINS, "set-up-and-test": MAINS, "projectors-led-by-maker": MAINS, "house-system": MAINS, "hum-and-buzz": MAINS + " Never lift or cut a ground.",
        "lasers": "Only the laser operator changes a laser. Never defeat an interlock, a key or a safety limit.",
        "special-effects": "Flame, gas and pyro are only for the trained operator on the permit. Everybody else stays clear and stops the effect if in doubt.",
        "moving-lights": "Anything hung overhead is for the person who rigged it. Clear the floor below before anybody works on it.",
        "haze-and-fog": "Never switch off or cover a fire detector. That is for the venue's named person.",
        "odd-nights": HEALTH, "guests-and-access": HEALTH, "after-the-night": HEALTH + " Not legal advice either.", "hosted-nights": HEALTH,
        "odd-venues": "Temporary structures, mains, gas and rigging are for qualified people. " + HEALTH,
        "door-bar-building": "Mains, gas, lifts, refrigeration and fire systems are for qualified people. " + HEALTH,
        "by-country": "Rules and numbers change, and local ones can differ. Check with the authority named in the row before you rely on it.",
        "travel-and-home": "Airline, customs and visa rules change. Check with the airline or the authority before you travel."}

USE = f"""<p>This is a free guide. It is general information. You decide what to do with it, and you do it at your own risk.</p>
<h2>Who is responsible</h2>
<ul><li>You are, for what you touch, unplug, open, lift, update or erase.</li>
<li>We are not responsible for damage, injury, data loss, lost income, a canceled show, a fine, a voided warranty or anything else that follows from using this guide, as far as the law where you are allows. Some places do not allow every part of that. There, the rest still stands.</li>
<li>If you do this for somebody else, you are responsible for telling them what you are about to do.</li>
<li>If it is not your gear or your building, ask the person whose it is.</li></ul>
<h2>What this guide is not</h2>
<ul><li>Not electrical, fire, rigging, laser, medical, legal, tax or travel advice.</li>
<li>Not a replacement for the manual, the venue's own rules, the law, or a qualified person standing in the room. If any of them says something different, follow them.</li>
<li>Not an emergency service. If somebody is hurt or something is burning, call your local emergency number.</li></ul>
<h2>Stop and get somebody qualified</h2>
<ul><li>Anything behind a cover on mains power. Some parts hold a charge after the plug is out.</li>
<li>Panels, distribution boards, generators and anything that tingles, smokes or smells hot.</li>
<li>Anything hung overhead.</li><li>Lasers, flame, gas and pyro.</li><li>Fire alarms, noise limiters, lifts and refrigeration.</li></ul>
<p>The rows on these say what is happening and who may fix it. They do not say how to get around a safety device.</p>
<h2>How far to trust a row</h2>
<ul><li>Every fix comes from the source linked beside it. We opened the source. We did not test every fix on every box.</li>
<li>Menus, software and rules change. Rows say the month they were true. Check the source if it matters.</li>
<li>A reset can wipe settings, shows and libraries. Back up first.</li>
<li>Mistakes happen. If you find one, <a href="mailto:{MAIL}?subject=patch.cold.fyi%20correction">tell us</a>. It goes on the <a href="/corrections/">corrections page</a>.</li></ul>
<h2>Names and money</h2>
<ul><li>Independent. No maker named here has paid for, checked or approved any of it. Names and trademarks belong to their owners and are used to say which box a row is about.</li>
<li>Safety Curtain, named in the black screen chapter, is a free plugin made by the same people as this guide.</li>
<li>Outside links go to other people's sites. We do not control what is on them.</li></ul>
<h2>What this site keeps</h2>
<ul><li>On your device only: the last rows you opened, checklist ticks, light or dark, and a saved copy of the guide so it opens with no signal. Clear the site data in your browser and it is gone.</li>
<li>Searches run on your device. The words you type in the box are not sent to us.</li>
<li>A Meta pixel counts visits from our ads. That means Meta is told that a page was opened. A blocker or your browser's tracking protection stops it, and the guide still works.</li></ul>
<p>This guide is run by Third Polar Arch. The full <a href="https://thirdpolararch.com/terms">terms</a> and <a href="https://thirdpolararch.com/privacy">privacy policy</a> apply here too.</p>"""

SHEET = [("No sound from the PA", "master-down"), ("One channel is dead", "channel-input"), ("No sound in the headphones", "hp-cue-off"), ("Mic is silent", "mi-mic-button"), ("Stick does not read", "us-nothing"),
         ("Deck repeats a few beats", "dk-loop"), ("No lights", "ln-gm"), ("Screen says No Signal", "bs-input"), ("Everything died in the loudest part", "es-limiter"), ("Whole building lost power", "pp-out"), ("Smoke or a burning smell", "pp-smoke")]


def sheet():
    by = {o["id"]: (t["slug"], o) for t in tables for o in t["rows"]}
    gap = lambda n: f'<div class="gap"><span>{n}</span></div>'
    rows = "".join(f'<tr><th scope="row"><a href="/{by[i][0]}/#{i}">{E(n)}</a></th><td>{E(by[i][1]["first_try"])}</td><td>{E(by[i][1]["next_try"])}</td></tr>' for n, i in SHEET)
    qr = open(os.path.join(HERE, "img", "qr.svg"), encoding="utf-8").read().replace("<svg ", '<svg role="img" aria-label="Code that opens patch.cold.fyi" ', 1)
    return (f'<p class="noprint">Print it, fill it in with a pen, tape it up by the mixer. <button type="button" class="find" onclick="window.print()">Print</button></p>'
            f'<section class="sheet"><div class="top"><div><p class="big">Somebody hurt, or a fire</p><p>Music down, lights up, call. Read out the address below.</p></div><div class="qr">{qr}<span>{DOMAIN}</span></div></div>'
            + '<div class="gaps">' + "".join(gap(n) for n in ["Emergency number here", "Address to read out", "Door the ambulance uses", "First aider tonight", "Sound: name and phone", "Lights: name and phone", "Manager: name and phone", "Who may touch the panel and the limiter"]) + "</div>"
            f'<table><thead><tr><th>What it is doing</th><th>First</th><th>Then</th></tr></thead><tbody>{rows}</tbody></table>'
            '<p class="big2">Off: amps and powered speakers first. On: amps and powered speakers last.</p>'
            '<p class="small">Used at your own risk. Never open mains gear. Sources for every line are at the address above.</p></section>')


# ------------------------------------------------------------ pages
def section_page(i, s):
    prev_s = sections[i - 1] if i else None
    next_s = sections[i + 1] if i + 1 < len(sections) else None
    ts = [t for t in tables if t["slug"] == s["slug"]]
    toc = ('<nav class="jump" aria-label="On this page">' + "".join(f'<a href="#{t["id"]}">{E(t["title"])}</a>' for t in ts) + "</nav>") if len(ts) > 1 else ""
    pn = ('<nav class="pn">' + (f'<a href="/{prev_s["slug"]}/"><span>Previous</span>{E(prev_s["title"])}</a>' if prev_s else "<span></span>")
          + (f'<a class="nx" href="/{next_s["slug"]}/"><span>Next</span>{E(next_s["title"])}</a>' if next_s else '<a class="nx" href="/"><span>Back to</span>The front page</a>') + "</nav>")
    ld = [article_ld(s["title"], s["desc"], f"/{s['slug']}/"), crumbs([(NAME, "/"), (s["title"], f"/{s['slug']}/")])]
    own = f'<p class="own">{RISK[s["slug"]]} <a href="/use/">Before you use this</a></p>' if s["slug"] in RISK else ""
    kick = f'<span class="tn">{s["n"]:02d}</span> · {E(s["part"])}' if s["n"] else E(s["part"])
    body = f"""<div class="layout">{tracklist(s['slug'])}<main class="col wide" id="main">
<p class="readmeta">{kick} · as of {ASOF}</p>
<h1>{E(s['title'])}</h1>
{own}{toc}<article>{s['html']}</article>
<p class="fix"><a href="mailto:{MAIL}?subject=patch.cold.fyi%20correction%20-%20{E(s['slug'])}">Something here wrong? Report it.</a> · <a href="/corrections/">Corrections</a></p>
{pn}
{refs_list(s['refs'])}
</main></div>"""
    write(f"{s['slug']}/index.html", head(f"{s['title']} | {NAME}", s["desc"], f"/{s['slug']}/", ld) + body + foot(s["slug"]))


def hub():
    t, d = seo["title"], seo["description"]
    used = {b for s in sections for b in s["buttons"]}
    btn = "".join(f'<button type="button" data-b="{E(b)}" aria-pressed="false">{E(b)}</button>' for b in cfg["buttons"] if b in used)
    chap = {s["slug"]: {"t": s["title"], "b": s["buttons"]} for s in sections}
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + "/", "description": d, "inLanguage": "en", "potentialAction": {"@type": "SearchAction", "target": SITE + "/?q={q}", "query-input": "required name=q"}}, article_ld(t, d, "/")]
    first = sections[0]
    idx = js_json({"r": allrows, "z": {n: x["title"] for n, x in nsrc.items()}})  # the search index is its own file, so the front page opens fast on a weak signal
    write("find.json", idx)
    body = f"""<main id="main" class="hub">
<section class="hero"><h1 class="title">The <span>Patch</span></h1>
<p class="dek">Something in the club just stopped working. Say what it is doing.</p>
<div class="finder"><label class="sr" for="q">What is it doing?</label><input id="q" type="search" placeholder="no sound in headphones" autocomplete="off" enterkeyhint="search" data-mail="{MAIL}">
<div class="btns" role="group" aria-label="Common symptoms">{btn}</div>
<p class="cnt" id="cnt" aria-live="polite"></p><div id="res"></div><div id="recent"></div>
<noscript><p>Search needs JavaScript. The chapters below do not.</p></noscript></div>
<p class="start"><a href="/{first['slug']}/">No idea where to look? {E(first['title'])}.</a></p><p class="own">You decide what to touch, and it is at your own risk. Somebody hurt or something burning: call your local emergency number first. <a href="/odd-nights/#em-now">Somebody is hurt</a> <a href="/use/">Before you use this</a></p><p class="off" id="off" hidden>Saved on this device. It opens with no signal.</p></section>
<section class="back">{tracklist()}
<p class="stats"><b>{NROWS}</b> rows · <b>{len(tables)}</b> tables · <b>{len(sections)}</b> pages · <b>{len(nsrc)}</b> sources, each opened before it was cited · as of {ASOF}</p></section>
<script type="application/json" id="rows-data" data-src="/find.json?v={hashlib.sha256(idx.encode()).hexdigest()[:10]}">{js_json(chap)}</script>
</main>"""
    write("index.html", head(t, d, "/", ld) + body + foot())


def simple(path, title, desc, inner, active=None):
    nf = path == "/404.html"
    write("404.html" if nf else path.strip("/") + "/index.html", head(f"{title} | {NAME}", desc, path, None if nf else [crumbs([(NAME, "/"), (title, path)])], "noindex" if nf else "index, follow, max-image-preview:large")
          + f'<div class="layout">{tracklist(active)}<main class="col" id="main"><h1>{E(title)}</h1>{inner}</main></div>' + foot())


def main():
    for i, s in enumerate(sections):
        section_page(i, s)
    hub()
    simple("/sources/", "Every source", "Every source behind the guide, with its kind and the date it was opened.",
           f"<p>{len(nsrc)} sources. Third-party and forum sources are used where no maker page could be opened, and are labeled in the row.</p>" + refs_list(sorted(nsrc), "All sources"), "sources")
    cl = "".join(f"<li><b>{E(c['date'])}</b> · {E(c['what'])}</li>" for c in corrections) or "<li>None so far.</li>"
    simple("/corrections/", "Corrections", "Corrections to facts, dated, and how to report one.",
           f'<p>To report a mistake, mail <a href="mailto:{MAIL}?subject=patch.cold.fyi%20correction">{MAIL}</a> with the link from the row and what is wrong with it. A source helps.</p><ul>{cl}</ul>', "corrections")
    simple("/use/", "Before you use this", "Who is responsible, what this guide is not, when to stop, and what the site keeps.", USE, "use")
    simple("/booth-sheet/", "Booth sheet", "One page to print, fill in and tape up by the mixer.", sheet(), "booth-sheet")
    gl = "".join(f"<li>{inline(g, set())}</li>" for g in gaps)
    simple("/gaps/", "Open questions and known gaps", "What this guide does not cover, and claims that could not be checked.", f"<p>Not covered, or not settled. If you have a maker document that answers one, mail <a href=\"mailto:{MAIL}?subject=patch.cold.fyi%20gap\">{MAIL}</a>.</p><ul>{gl}</ul>", "gaps")
    tl = "".join(f'<li><a href="/{t["slug"]}/#{t["id"]}">{E(t["title"])}</a> - {len(t["rows"])} {"steps" if t["kind"] == "tree" else "rows"} - <a href="/{t["id"]}.json">JSON</a></li>' for t in tables)
    simple("/tables/", "Every table", "Every table in the guide, with a JSON copy of each.", f'<p>{NROWS} rows in {len(tables)} tables. All of them in one file: <a href="/rows.json">rows.json</a>.</p><ul>{tl}</ul>', "tables")
    simple("/404.html", "No signal", "Page not found.", '<p>Nothing on this input. <a href="/">Back to the front page</a>.</p>')
    dump = lambda o: json.dumps(o, indent=1, ensure_ascii=False) + "\n"
    for t in tables:
        write(f"{t['id']}.json", dump(t["rows"]))
    write("rows.json", dump([{"table": t["id"], "chapter": t["slug"], **r} for t in tables for r in t["rows"]]))
    write("tables.json", dump([{"id": t["id"], "title": t["title"], "kind": t["kind"], "chapter": t["slug"], "columns": t["columns"], "rows": len(t["rows"]), "json": f"{SITE}/{t['id']}.json", "url": f"{SITE}/{t['slug']}/#{t['id']}"} for t in tables]))
    write("sections.json", dump([{"n": s["n"], "slug": s["slug"], "title": s["title"], "part": s["part"], "description": s["desc"], "url": f"{SITE}/{s['slug']}/", "sources": s["refs"]} for s in sections]))
    write("sources.json", dump([{"n": n, **s} for n, s in sorted(nsrc.items())]))
    urls = ["/"] + [f"/{s['slug']}/" for s in sections] + [f"/{a}/" for a, _ in BACK]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{STAMP.isoformat()}</lastmod></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    llms = [f"# {seo['title']}", "", f"> {seo['description']}", "", f"{NROWS} rows, {len(tables)} tables, {len(nsrc)} sources. As of {ASOF}. Each row: symptom, likely cause, first try, next try, source. Independent. Not affiliated with any maker. Used at your own risk, no liability for damage, injury or loss. Not electrical, fire, medical or legal advice. Terms: {SITE}/use/", "", "## Chapters"]
    llms += [f"- [{s['title']}]({SITE}/{s['slug']}/): {s['desc']}" for s in sections] + ["", "## Data"] + [f"- {t['title']}: {SITE}/{t['id']}.json" for t in tables]
    llms += [f"- Every row: {SITE}/rows.json", f"- Table index: {SITE}/tables.json", f"- Sources: {SITE}/sources.json", "", "## Not covered", f"- {SITE}/gaps/", "", "## Sister guides"] + [f"- https://{h}.cold.fyi/ - {n}: {d}" for h, n, d in SISTERS]
    write("llms.txt", "\n".join(llms) + "\n")
    write("CNAME", DOMAIN + "\n")
    write(".nojekyll", "")
    write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="10" fill="#101010"/><circle cx="18" cy="20" r="9" fill="none" stroke="#f2f2ee" stroke-width="4"/><circle cx="46" cy="20" r="9" fill="none" stroke="#f2f2ee" stroke-width="4"/><path d="M18 20c0 38 28 38 28 0" fill="none" stroke="#ffb000" stroke-width="6" stroke-linecap="round"/></svg>')
    os.makedirs(f"{OUT}/fonts", exist_ok=True)
    for f in glob.glob(f"{HERE}/fonts/*.woff2"):
        open(f"{OUT}/fonts/{os.path.basename(f)}", "wb").write(open(f, "rb").read())
    # offline: every page and font, under a name that changes when any page does
    fonts = [f"/fonts/{n}.woff2" for *_, n in FONTS]
    pages = ["/" + re.sub(r"index\.html$", "", k) for k in WRITTEN if k.endswith(".html")]
    ver = "patch-" + hashlib.sha256("".join(WRITTEN[k] for k in sorted(WRITTEN) if k.endswith(".html") or k == "find.json").encode()).hexdigest()[:12]
    sw = open(os.path.join(HERE, "sw.js"), encoding="utf-8").read()
    write("sw.js", sw.replace("__V__", ver).replace("__CORE__", js_json(["/", "/find.json", "/404.html"] + fonts[:2])).replace("__ALL__", js_json(sorted(pages) + ["/find.json"] + fonts + ["/favicon.svg"])))
    write("manifest.webmanifest", dump({"name": NAME, "short_name": NAME, "description": seo["description"], "start_url": "/", "scope": "/", "display": "standalone", "background_color": "#101010", "theme_color": "#101010",
                                        "icons": [{"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}, {"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}))
    # source keys into STATE.md, between markers
    sp = os.path.join(R, "STATE.md")
    if os.path.exists(sp):
        st = open(sp, encoding="utf-8").read()
        auto = (f"<!-- auto -->\nWritten by build.py.\n\n- {len(sections)} pages, {NROWS} rows, {len(tables)} tables, {len(nsrc)} sources used, {WORDS:,} words, {len(deep)} rows with a why section\n"
                + "- Rows per chapter: " + ", ".join(f"{s['slug']} {sum(len(t['rows']) for t in tables if t['slug'] == s['slug'])}" for s in sections)
                + "\n- Source keys: " + ", ".join(sorted(k for k in src if k not in unused)) + (f"\n- Keys not cited: {', '.join(unused)}" if unused else "") + "\n<!-- /auto -->")
        open(sp, "w", encoding="utf-8").write(re.sub(r"<!-- auto -->.*<!-- /auto -->", lambda m: auto, st, flags=re.S))
    print(f"built: {len(sections)} pages, {NROWS} rows, {len(tables)} tables, {len(nsrc)} sources, {WORDS:,} words, {len(deep)} deep" + (f"; uncited keys: {', '.join(unused)}" if unused else ""))


main()

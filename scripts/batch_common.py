import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words, load_existing_routes

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_30_mixed_3cat.json"), encoding="utf-8") as fp:
    PLANNED_ROUTES = json.load(fp)

HOWTO = {"name": "How-To", "slug": "how-to"}
APPS = {"name": "Apps", "slug": "apps"}
TECH = {"name": "Tech", "slug": "tech"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}
SIMNAN = {"name": "Simnan Ali", "slug": "simnan-ali"}


def ts(k):
    m = 10 + 10 * k
    return f"2026-12-16T{m // 60:02d}:{m % 60:02d}:00.000Z"


def resolve_links(html):
    """href="@cat:prefix" -> full route via unique prefix match."""
    routes = sorted(load_existing_routes() | set(PLANNED_ROUTES))
    def rep(m):
        cat, pre = m.group(1), m.group(2)
        cands = [r for r in routes if r.startswith(f"/{cat}/{pre}")]
        if len(cands) != 1:
            raise ValueError(f"Link token @{cat}:{pre} matched {len(cands)}: {cands[:4]}")
        return f'href="{cands[0]}"'
    return re.sub(r'href="@([a-z-]+):([^"]+)"', rep, html)


def check_svg_limits(posts):
    errs = []
    for p in posts:
        pid = p["id"]
        def lim(name, v, n):
            if len(v) > n: errs.append(f"{pid} {name} '{v}': {len(v)}>{n}")
        lim("svg_badge", p["svg_badge"], 22)
        lim("svg_title_1", p["svg_title_1"], 38); lim("svg_title_2", p["svg_title_2"], 38)
        lim("svg_sub_1", p["svg_sub_1"], 78); lim("svg_sub_2", p["svg_sub_2"], 78)
        assert len(p["svg_cards"]) == 3
        for i, c in enumerate(p["svg_cards"]):
            lim(f"card{i}.title", c["title"], 18); lim(f"card{i}.sub", c["sub"], 24)
            for bk in ("b1", "b2", "b3"): lim(f"card{i}.{bk}", c[bk], 32)
        lim("diagram_title", p["diagram_title"], 65)
        lim("diagram_subtitle", p["diagram_subtitle"], 95); lim("diagram_takeaway", p["diagram_takeaway"], 95)
        assert len(p["diagram_steps"]) == 4
        for i, s in enumerate(p["diagram_steps"]):
            lim(f"step{i}.title", s["title"], 20); lim(f"step{i}.line1", s["line1"], 29)
            lim(f"step{i}.line2", s["line2"], 29); lim(f"step{i}.metric", s["metric"], 25)
    return errs


def check_meta(posts):
    errs = []
    for p in posts:
        pid = p["id"]
        for f in ("title", "metaTitle", "metaDescription"):
            if '"' in p[f]: errs.append(f"{pid} {f} has quote")
        if "<aside" in p["html"].lower(): errs.append(f"{pid} aside")
        if not (50 <= len(p["metaTitle"]) <= 68): errs.append(f"{pid} metaTitle {len(p['metaTitle'])}")
        if not (145 <= len(p["metaDescription"]) <= 160): errs.append(f"{pid} metaDesc {len(p['metaDescription'])}")
        dw = len(strip_tags(p["description"]).split()); ew = len(strip_tags(p["excerpt"]).split())
        m = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        fw = len(strip_tags(m.group(1)).split()) if m else 0
        tw = count_words(p["html"]); links = re.findall(r'href="(/[^"#?]+)', p["html"])
        n = len(p["faq"])
        print(f"#{pid}: desc={dw} exc={ew} lead={fw} total={tw} mt={len(p['metaTitle'])} md={len(p['metaDescription'])} links={len(links)} faq={n}")
        if not 90 <= dw <= 105: errs.append(f"{pid} desc {dw}")
        if not 90 <= ew <= 105: errs.append(f"{pid} excerpt {ew}")
        if not 90 <= fw <= 115: errs.append(f"{pid} lead {fw}")
        if tw < 1660: errs.append(f"{pid} total {tw}")
        if not 4 <= len(links) <= 8: errs.append(f"{pid} links {len(links)}")
        if not 4 <= n <= 6: errs.append(f"{pid} faq {n}")
        if 'class="lead"' not in p["html"]: errs.append(f"{pid} no lead class")
    return errs


def fig(slug, alt, cap):
    return (f'<figure class="diagram-figure my-6">\n  <img src="/posts/{slug}-diagram.svg" alt="{alt}" width="1200" height="460" />\n'
            f'  <figcaption>{cap}</figcaption>\n</figure>')


def run(posts):
    for p in posts:
        p["html"] = resolve_links(p["html"])
    e = check_svg_limits(posts) + check_meta(posts)
    if e:
        print("ERRORS:\n" + "\n".join(e)); sys.exit(1)
    save_batch(posts, PLANNED_ROUTES)
    print("SAVED", len(posts))


def card(t, s, b1, b2, b3):
    return {"title": t, "sub": s, "b1": b1, "b2": b2, "b3": b3}


def step(t, l1, l2, m):
    return {"title": t, "line1": l1, "line2": l2, "metric": m}


def mk(id, k, cat, author, slug, title, mt, md, kw, desc, exc, tags, alt, badge, t1, t2, s1, s2, cards,
       dt, dsub, steps, take, html, faq):
    return {
        "id": id, "slug": slug, "title": title, "metaTitle": mt, "metaDescription": md, "metaKeywords": kw,
        "description": desc, "excerpt": exc, "publishedAt": ts(k), "updatedAt": ts(k), "category": cat,
        "tags": tags, "author": author, "altImage": alt, "svg_badge": badge, "svg_title_1": t1, "svg_title_2": t2,
        "svg_sub_1": s1, "svg_sub_2": s2, "svg_cards": cards, "diagram_title": dt, "diagram_subtitle": dsub,
        "diagram_steps": steps, "diagram_takeaway": take, "html": html,
        "faq": [{"title": q, "description": a} for q, a in faq],
    }

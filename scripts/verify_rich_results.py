import os
import json
import glob
import re
from datetime import datetime, timezone, timedelta

IST = timezone(timedelta(hours=5, minutes=30))


def ist_day(iso):
    dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return dt.astimezone(IST).strftime("%Y-%m-%d")


posts_dir = r"c:\wamp64\www\trendswheel-next\content\posts"
out_dir = r"c:\wamp64\www\trendswheel-next\out"
posts = [json.load(open(f, encoding="utf-8")) for f in glob.glob(os.path.join(posts_dir, "*.json"))]

json_ld_err = date_err = meta_err = content_err = json_mod = og_mod = 0
seen_slugs = set()
seen_titles = set()

def strip_html(s):
    return re.sub(r"<[^>]*>", " ", s or "")

for p in posts:
    slug = p["slug"]
    title_norm = p["title"].strip().lower()
    if slug in seen_slugs or title_norm in seen_titles:
        print("Duplicate slug/title:", slug)
        content_err += 1
    seen_slugs.add(slug)
    seen_titles.add(title_norm)

    html = open(os.path.join(out_dir, p["category"]["slug"], p["slug"] + ".html"), encoding="utf-8").read()
    is_diff = ist_day(p["publishedAt"]) != ist_day(p["updatedAt"])
    scripts = re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', html)
    found_art = found_bread = found_faq = False
    for s in scripts:
        obj = json.loads(s)
        for n in obj.get("@graph", [obj]):
            t = n.get("@type")
            if t == "BlogPosting":
                found_art = True
                if not all(k in n for k in ("datePublished", "headline", "image", "author", "publisher")):
                    json_ld_err += 1
                has_mod = "dateModified" in n
                if has_mod:
                    json_mod += 1
                if has_mod != is_diff:
                    print("dateModified mismatch:", p["slug"], is_diff, has_mod)
                    date_err += 1
            elif t == "BreadcrumbList":
                found_bread = True
            elif t == "FAQPage":
                found_faq = True
    if not (found_art and found_bread):
        json_ld_err += 1
    if p.get("faq") and not found_faq:
        json_ld_err += 1

    has_og_mod = "article:modified_time" in html
    if has_og_mod:
        og_mod += 1
    if has_og_mod != is_diff:
        print("OG modified_time mismatch:", p["slug"])
        meta_err += 1

    has_vis_upd = bool(re.search(r"<span>Updated</span>\s*<time", html))
    if has_vis_upd != is_diff:
        print("Visible Updated mismatch:", p["slug"], is_diff, has_vis_upd)
        date_err += 1

    if p["id"] >= 532:
        wc = len(strip_html(p["html"]).split())
        dc = len(strip_html(p.get("description", "")).split())
        m_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        fc = len(strip_html(m_p.group(1)).split()) if m_p else 0
        links = re.findall(r'href="(/[^"#?]+)', p["html"])
        diag_path = os.path.join(out_dir, "posts", f"{slug}-diagram.svg")
        feat_path = os.path.join(out_dir, "posts", f"{slug}-featured.svg")
        if wc < 1500 or dc < 80 or fc < 80 or len(links) < 3 or not os.path.exists(diag_path) or not os.path.exists(feat_path):
            print("Quality gate failed:", slug, wc, dc, fc, len(links), os.path.exists(diag_path), os.path.exists(feat_path))
            content_err += 1

home = open(os.path.join(out_dir, "index.html"), encoding="utf-8").read()
arch = open(os.path.join(out_dir, "archive.html"), encoding="utf-8").read()
howto = open(os.path.join(out_dir, "how-to.html"), encoding="utf-8").read()
apps = open(os.path.join(out_dir, "apps.html"), encoding="utf-8").read()
tech = open(os.path.join(out_dir, "tech.html"), encoding="utf-8").read()

total_str = str(len(posts))
print("Checked posts:", len(posts))
print("Posts with dateModified:", json_mod, "| og:modified_time:", og_mod)
print("JSON-LD errors:", json_ld_err, "| Date errors:", date_err, "| Meta errors:", meta_err, "| Content errors:", content_err)
print(f"Home has {total_str}:", total_str in home, "| Home has stale 248:", "248 guides" in home or "248+ Verified" in home)
print(f"Archive has {total_str}:", total_str in arch, "| Category ItemList (how-to/apps/tech):", '"@type":"ItemList"' in howto and '"@type":"ItemList"' in apps and '"@type":"ItemList"' in tech)
assert json_ld_err == 0 and date_err == 0 and meta_err == 0 and content_err == 0
print("ALL RICH RESULTS & DATE CHECKS PASSED!")

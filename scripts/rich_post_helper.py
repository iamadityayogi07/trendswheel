import os
import json
import re
import glob
import xml.etree.ElementTree as ET

ROOT = r"c:\wamp64\www\trendswheel-next"
POSTS_DIR = os.path.join(ROOT, "content", "posts")
PUBLIC_DIR = os.path.join(ROOT, "public", "posts")

THEMES = {
    "how-to": [
        {"bg1": "#0f172a", "bg2": "#064e3b", "bg3": "#020617", "accent": "#34d399", "glow": "#10b981", "badge_color": "#a7f3d0"},
        {"bg1": "#1e1b4b", "bg2": "#0f766e", "bg3": "#020617", "accent": "#2dd4bf", "glow": "#14b8a6", "badge_color": "#ccfbf1"},
        {"bg1": "#111827", "bg2": "#1e3a8a", "bg3": "#020617", "accent": "#60a5fa", "glow": "#3b82f6", "badge_color": "#dbeafe"},
        {"bg1": "#18181b", "bg2": "#7c2d12", "bg3": "#09090b", "accent": "#fb923c", "glow": "#f97316", "badge_color": "#ffedd5"},
    ],
    "apps": [
        {"bg1": "#1e1b4b", "bg2": "#312e81", "bg3": "#020617", "accent": "#818cf8", "glow": "#6366f1", "badge_color": "#e0e7ff"},
        {"bg1": "#0f172a", "bg2": "#4c1d95", "bg3": "#020617", "accent": "#c084fc", "glow": "#a855f7", "badge_color": "#f3e8ff"},
        {"bg1": "#082f49", "bg2": "#1e3a8a", "bg3": "#020617", "accent": "#38bdf8", "glow": "#0ea5e9", "badge_color": "#e0f2fe"},
        {"bg1": "#172554", "bg2": "#3730a3", "bg3": "#020617", "accent": "#a5b4fc", "glow": "#6366f1", "badge_color": "#eef2ff"},
    ],
    "tech": [
        {"bg1": "#0c4a6e", "bg2": "#0f172a", "bg3": "#020617", "accent": "#38bdf8", "glow": "#06b6d4", "badge_color": "#cffafe"},
        {"bg1": "#064e3b", "bg2": "#0f172a", "bg3": "#020617", "accent": "#2dd4bf", "glow": "#0d9488", "badge_color": "#ccfbf1"},
        {"bg1": "#1e293b", "bg2": "#0369a1", "bg3": "#020617", "accent": "#7dd3fc", "glow": "#0284c7", "badge_color": "#e0f2fe"},
        {"bg1": "#171717", "bg2": "#164e63", "bg3": "#09090b", "accent": "#22d3ee", "glow": "#0891b2", "badge_color": "#ecfeff"},
    ],
    "social": [
        {"bg1": "#4c0519", "bg2": "#1e1b4b", "bg3": "#09090b", "accent": "#fb7185", "glow": "#f43f5e", "badge_color": "#ffe4e6"},
        {"bg1": "#500724", "bg2": "#3b0764", "bg3": "#09090b", "accent": "#f472b6", "glow": "#ec4899", "badge_color": "#fce7f3"},
        {"bg1": "#3b0764", "bg2": "#1e293b", "bg3": "#020617", "accent": "#e879f9", "glow": "#c026d3", "badge_color": "#fae8ff"},
        {"bg1": "#450a0a", "bg2": "#1f2937", "bg3": "#030712", "accent": "#f87171", "glow": "#ef4444", "badge_color": "#fee2e2"},
    ],
}


def clean_xml(text):
    if not isinstance(text, str):
        return ""
    t = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"&amp;(amp|lt|gt|quot|apos|#x[0-9a-fA-F]+|#[0-9]+);", r"&\1;", t)
    return t


def strip_tags(html):
    return re.sub(r"<[^>]*>", " ", html)


def count_words(html):
    return len(strip_tags(html).split())


def build_featured_svg(post):
    cat = post["category"]["slug"]
    theme_list = THEMES.get(cat, THEMES["tech"])
    theme = post.get("svg_theme") or theme_list[post["id"] % len(theme_list)]

    badge = clean_xml(post["svg_badge"][:24])
    t1 = clean_xml(post["svg_title_1"])
    t2 = clean_xml(post["svg_title_2"])
    sub1 = clean_xml(post["svg_sub_1"])
    sub2 = clean_xml(post["svg_sub_2"])
    cards = post["svg_cards"]

    cards_svg = []
    xs = [110, 460, 810]
    for idx, c in enumerate(cards[:3]):
        x = xs[idx]
        stroke = "#10b981" if idx == 2 else "#334155"
        circle_col = "#10b981" if idx == 2 else (theme["accent"] if idx == 0 else theme["glow"])
        num_txt = "&#x2713;" if idx == 2 else str(idx + 1)
        sub_col = "#6ee7b7" if idx == 2 else "#94a3b8"
        cards_svg.append(f"""  <g transform="translate({x}, 365)">
    <rect width="280" height="190" rx="16" fill="#1e293b" fill-opacity="0.82" stroke="{stroke}" stroke-width="1.5" />
    <circle cx="44" cy="46" r="22" fill="{circle_col}" fill-opacity="0.2" />
    <text x="44" y="53" fill="{circle_col}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="19" font-weight="800" text-anchor="middle">{num_txt}</text>
    <text x="80" y="42" fill="#f8fafc" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="16" font-weight="700">{clean_xml(c['title'])}</text>
    <text x="80" y="62" fill="{sub_col}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13">{clean_xml(c['sub'])}</text>
    <text x="22" y="104" fill="#e2e8f0" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="500">&#x2022; {clean_xml(c['b1'])}</text>
    <text x="22" y="132" fill="#e2e8f0" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="500">&#x2022; {clean_xml(c['b2'])}</text>
    <text x="22" y="160" fill="#e2e8f0" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="500">&#x2022; {clean_xml(c['b3'])}</text>
  </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{theme['bg1']}" />
      <stop offset="50%" stop-color="{theme['bg2']}" />
      <stop offset="100%" stop-color="{theme['bg3']}" />
    </linearGradient>
    <linearGradient id="titleGlow" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{theme['accent']}" />
      <stop offset="100%" stop-color="{theme['glow']}" />
    </linearGradient>
  </defs>
  <rect width="1200" height="630" fill="url(#bg)" />
  <circle cx="190" cy="140" r="170" fill="{theme['glow']}" opacity="0.12" />
  <circle cx="1040" cy="490" r="200" fill="{theme['accent']}" opacity="0.1" />
  <rect x="110" y="64" width="230" height="34" rx="17" fill="{theme['glow']}" fill-opacity="0.2" stroke="{theme['glow']}" stroke-width="1.5" />
  <text x="225" y="86" fill="{theme['badge_color']}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="700" text-anchor="middle" letter-spacing="1.2">{badge}</text>
  <text x="110" y="160" fill="#ffffff" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="42" font-weight="800">
    <tspan x="110" dy="0">{t1}</tspan>
    <tspan x="110" dy="54" fill="url(#titleGlow)">{t2}</tspan>
  </text>
  <text x="110" y="272" fill="#cbd5e1" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="20" font-weight="400">
    <tspan x="110" dy="0">{sub1}</tspan>
    <tspan x="110" dy="30">{sub2}</tspan>
  </text>
{chr(10).join(cards_svg)}
  <text x="110" y="596" fill="#64748b" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13" font-weight="600">TRENDSWHEEL LAB ARCHITECTURE • FIELD VERIFIED</text>
</svg>"""


def build_diagram_svg(post):
    cat = post["category"]["slug"]
    theme_list = THEMES.get(cat, THEMES["tech"])
    theme = post.get("svg_theme") or theme_list[post["id"] % len(theme_list)]

    heading = clean_xml(post["diagram_title"])
    subtitle = clean_xml(post["diagram_subtitle"])
    steps = post["diagram_steps"]
    takeaway = clean_xml(post["diagram_takeaway"])

    nodes = []
    arrows = []
    start_x = 55
    box_w = 248
    gap = 32
    y = 140
    h = 205

    for idx, s in enumerate(steps[:4]):
        x = start_x + idx * (box_w + gap)
        is_last = idx == 3
        border = "#10b981" if is_last else theme["accent"]
        pill_bg = "#065f46" if is_last else "#1e293b"
        pill_txt = "#6ee7b7" if is_last else theme["accent"]
        nodes.append(f"""  <g transform="translate({x}, {y})">
    <rect width="{box_w}" height="{h}" rx="14" fill="#0f172a" stroke="{border}" stroke-width="2" />
    <rect x="16" y="16" width="84" height="24" rx="12" fill="{pill_bg}" />
    <text x="58" y="32" fill="{pill_txt}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="11" font-weight="800" text-anchor="middle">STAGE 0{idx + 1}</text>
    <text x="16" y="68" fill="#f8fafc" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="16" font-weight="700">{clean_xml(s['title'])}</text>
    <line x1="16" y1="84" x2="{box_w - 16}" y2="84" stroke="#334155" stroke-width="1" />
    <text x="16" y="108" fill="#cbd5e1" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13">{clean_xml(s['line1'])}</text>
    <text x="16" y="132" fill="#cbd5e1" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="13">{clean_xml(s['line2'])}</text>
    <rect x="16" y="156" width="{box_w - 32}" height="32" rx="8" fill="#1e293b" />
    <text x="{box_w // 2}" y="177" fill="{pill_txt}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="12" font-weight="700" text-anchor="middle">{clean_xml(s['metric'])}</text>
  </g>""")
        if idx < 3:
            ax1 = x + box_w + 4
            ax2 = x + box_w + gap - 6
            ay = y + h // 2
            arrows.append(f"""  <line x1="{ax1}" y1="{ay}" x2="{ax2}" y2="{ay}" stroke="{theme['glow']}" stroke-width="3" />
  <polygon points="{ax2 + 2},{ay} {ax2 - 8},{ay - 6} {ax2 - 8},{ay + 6}" fill="{theme['glow']}" />""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 460" width="1200" height="460">
  <defs>
    <linearGradient id="diagBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1120" />
      <stop offset="100%" stop-color="#111827" />
    </linearGradient>
  </defs>
  <rect width="1200" height="460" rx="18" fill="url(#diagBg)" />
  <text x="55" y="56" fill="#ffffff" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="25" font-weight="800">{heading}</text>
  <text x="55" y="88" fill="#94a3b8" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="15">{subtitle}</text>
  <line x1="55" y1="108" x2="1145" y2="108" stroke="#1e293b" stroke-width="1.5" />
{chr(10).join(nodes)}
{chr(10).join(arrows)}
  <rect x="55" y="376" width="1090" height="54" rx="12" fill="#1e293b" stroke="#334155" stroke-width="1.5" />
  <text x="80" y="408" fill="#e2e8f0" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" font-size="14" font-weight="600">KEY ARCHITECTURE INSIGHT: {takeaway}</text>
</svg>"""


def load_existing_routes():
    routes = {"/", "/archive", "/about-us", "/contact-us", "/privacy-policy", "/terms-conditions", "/how-to", "/apps", "/tech", "/social"}
    for f in glob.glob(os.path.join(POSTS_DIR, "*.json")):
        with open(f, encoding="utf-8") as fp:
            p = json.load(fp)
            routes.add(f"/{p['category']['slug']}/{p['slug']}")
    return routes


def save_batch(posts, valid_new_routes=None):
    existing_routes = load_existing_routes()
    if valid_new_routes:
        existing_routes.update(valid_new_routes)
    for p in posts:
        existing_routes.add(f"/{p['category']['slug']}/{p['slug']}")

    for p in posts:
        slug = p["slug"]
        cat_slug = p["category"]["slug"]
        featured_svg_name = f"{slug}-featured.svg"
        diagram_svg_name = f"{slug}-diagram.svg"

        # 1. Generate & validate both SVGs
        f_svg = build_featured_svg(p)
        f_path = os.path.join(PUBLIC_DIR, featured_svg_name)
        with open(f_path, "w", encoding="utf-8") as fp:
            fp.write(f_svg)
        ET.parse(f_path)

        d_svg = build_diagram_svg(p)
        d_path = os.path.join(PUBLIC_DIR, diagram_svg_name)
        with open(d_path, "w", encoding="utf-8") as fp:
            fp.write(d_svg)
        ET.parse(d_path)

        # 2. Check internal links inside HTML
        links = re.findall(r'href="(/[^"#?]+)', p["html"])
        for lnk in links:
            if lnk not in existing_routes:
                raise ValueError(f"Broken internal link in post {p['id']} ({slug}): {lnk}")
        if len(links) < 3:
            raise ValueError(f"Post {p['id']} ({slug}) has only {len(links)} internal links (need >= 3)")

        # 3. Check diagram is embedded
        if diagram_svg_name not in p["html"]:
            raise ValueError(f"Post {p['id']} ({slug}) does not embed its explanatory diagram {diagram_svg_name}")

        # 4. Check word count >= 1550
        words = count_words(p["html"])
        if words < 1550:
            raise ValueError(f"Post {p['id']} ({slug}) has only {words} words (need >= 1550)")

        # 4b. Check 100-word keyword-rich lead description & first paragraph when >= 532
        if p["id"] >= 532:
            desc_words = len(strip_tags(p["description"]).split())
            if desc_words < 80 or desc_words > 140:
                raise ValueError(f"Post {p['id']} ({slug}) description has {desc_words} words (target ~100 words, 80-140)")
            m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
            first_p_words = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
            if first_p_words < 80 or first_p_words > 145:
                raise ValueError(f"Post {p['id']} ({slug}) first <p> has {first_p_words} words (target ~100 words, 80-145)")
            if "<aside" in p["html"].lower():
                raise ValueError(f"Post {p['id']} ({slug}) contains <aside> tag inside html (use <div class=\"callout\"> instead)")
            if '"' in p["title"]:
                raise ValueError(f"Post {p['id']} ({slug}) title contains double quote character")
            if '"' in p["metaDescription"]:
                raise ValueError(f"Post {p['id']} ({slug}) metaDescription contains double quote character")

        # 5. Check identical dates (published only)
        assert p["publishedAt"] == p["updatedAt"], f"Dates differ on new post {p['id']}"

        post_json = {
            "id": p["id"],
            "slug": slug,
            "title": p["title"],
            "metaTitle": p["metaTitle"],
            "metaDescription": p["metaDescription"],
            "metaKeywords": p["metaKeywords"],
            "excerpt": p["excerpt"],
            "description": p["description"],
            "publishedAt": p["publishedAt"],
            "updatedAt": p["updatedAt"],
            "category": p["category"],
            "tags": p["tags"],
            "author": p["author"],
            "featuredImage": f"/posts/{featured_svg_name}",
            "thumbnailImage": f"/posts/{featured_svg_name}",
            "altImage": p["altImage"],
            "oldPath": f"/{cat_slug}/{slug}",
            "impressions": 0,
            "faq": p["faq"],
            "html": p["html"],
        }

        out_path = os.path.join(POSTS_DIR, f"{slug}.json")
        with open(out_path, "w", encoding="utf-8") as fp:
            json.dump(post_json, fp, indent=2, ensure_ascii=False)
            fp.write("\n")

        print(f"OK [{cat_slug}] #{p['id']} {slug} ({words} words, {len(links)} internal links)")

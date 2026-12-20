"""Build posts from a compact text format: python -u scripts/md_batch.py scripts/batches/<name>.txt

Block format (one per post):
  === category/slug
  key: value            (title mt md kw tags alt badge t1 t2 s1 s2 dt dsub take desc exc)
  card: title|sub|b1|b2|b3      (x3)
  step: title|line1|line2|metric (x4)
  ---
  body   (first paragraph = lead; ## ### headings; - and 1. lists; | tables; ``` code; > callout;
          !fig caption; [[category:slug-prefix|anchor]] links; **bold**; `code`)
  ???
  question :: answer    (4-6)

Optional <name>.add.txt: '=== category/slug' then desc+: exc+: lead+: md: mt: lines and/or extra body.
"""
import html as H
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, load_existing_routes
from batch_common import HOWTO, APPS, TECH, ADITYA, DEEPAK, SIMNAN, check_svg_limits, check_meta, card, step

SOCIAL = {"name": "Social", "slug": "social"}
CATS = {"how-to": HOWTO, "apps": APPS, "tech": TECH, "social": SOCIAL}
AUTHORS = [ADITYA, DEEPAK, SIMNAN]
FIRST_ID = 822


def clip(text, n):
    """Shorten an SVG label at a word boundary so it fits its box."""
    if len(text) <= n:
        return text
    out = text[: n + 1].rsplit(" ", 1)[0].rstrip(" ,;:&-")
    print(f"  clipped SVG text: {text!r} -> {out!r}")
    return out[:n]


def inline(text, routes):
    codes = []

    def keep(m):
        codes.append(f"<code>{H.escape(m.group(1), quote=False)}</code>")
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep, text)
    text = H.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)

    def link(m):
        cat, pre, anchor = m.group(1), m.group(2), m.group(3)
        c = sorted(r for r in routes if r.startswith(f"/{cat}/{pre}"))
        exact = [r for r in c if r == f"/{cat}/{pre}"]
        c = exact or c
        if not c:
            # fall back to a unique slug containing every word of the prefix
            words = [w for w in pre.split("-") if w not in ("best", "free", "open", "source")]
            c = sorted(r for r in routes if r.startswith(f"/{cat}/") and all(w in r for w in words))
            if len(c) == 1:
                print(f"  link {cat}:{pre} -> {c[0]}")
        if len(c) != 1:
            raise ValueError(f"link {cat}:{pre} matched {len(c)}: {c[:5]}")
        return f'<a href="{c[0]}">{anchor}</a>'

    text = re.sub(r"\[\[([a-z-]+):([^|\]]+)\|([^\]]+)\]\]", link, text)
    return re.sub("\x00(\\d+)\x00", lambda m: codes[int(m.group(1))], text)


def body_to_html(lines, slug, alt, routes):
    out, i, first = [], 0, True
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
        elif s.startswith("```"):
            i += 1
            block = []
            while i < n and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + H.escape("\n".join(block), quote=False) + "</code></pre>")
        elif s.startswith("### "):
            out.append(f"<h3>{inline(s[4:], routes)}</h3>")
            i += 1
        elif s.startswith("## "):
            out.append(f"<h2>{inline(s[3:], routes)}</h2>")
            i += 1
        elif s.startswith("!fig "):
            cap = H.escape(s[5:])
            out.append(f'<figure class="diagram-figure my-6">\n  <img src="/posts/{slug}-diagram.svg" alt="{H.escape(alt)}" width="1200" height="460" />\n  <figcaption>{cap}</figcaption>\n</figure>')
            i += 1
        elif s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head = "".join(f"<th>{inline(c, routes)}</th>" for c in rows[0])
            rest = "".join("<tr>" + "".join(f"<td>{inline(c, routes)}</td>" for c in r) + "</tr>\n" for r in rows[1:])
            out.append(f"<table>\n<thead><tr>{head}</tr></thead>\n<tbody>\n{rest}</tbody>\n</table>")
        elif s.startswith("> "):
            out.append(f'<div class="callout">{inline(s[2:], routes)}</div>')
            i += 1
        elif s.startswith("- ") or re.match(r"\d+\. ", s):
            tag = "ul" if s.startswith("- ") else "ol"
            pat = r"- " if tag == "ul" else r"\d+\. "
            items = []
            while i < n and re.match(pat, lines[i].strip()):
                items.append("<li>" + inline(re.sub("^" + pat, "", lines[i].strip()), routes) + "</li>")
                i += 1
            out.append(f"<{tag}>\n" + "\n".join(items) + f"\n</{tag}>")
        else:
            cls = ' class="lead"' if first else ""
            out.append(f"<p{cls}>{inline(s, routes)}</p>")
            first = False
            i += 1
    return "\n".join(out)


def split_blocks(text):
    parts = re.split(r"(?m)^=== +", text)[1:]
    return [(p.split("\n", 1)[0].strip(), p.split("\n", 1)[1]) for p in parts]


def load(path):
    text = open(path, encoding="utf-8").read()
    adds = {}
    add_path = path[:-4] + ".add.txt"
    if os.path.exists(add_path):
        for key, rest in split_blocks(open(add_path, encoding="utf-8").read()):
            a = adds.setdefault(key, {"body": []})
            for line in rest.split("\n"):
                m = re.match(r"(desc\+|exc\+|lead\+|md|mt): (.*)", line)
                if m:
                    k = m.group(1)
                    a[k] = (a.get(k, "") + " " + m.group(2).strip()).strip() if k.endswith("+") else m.group(2).strip()
                else:
                    a["body"].append(line)

    existing = load_existing_routes()
    blocks = split_blocks(text)
    routes = existing | {"/" + k for k, _ in blocks}
    have = {}
    import glob, json
    for f in glob.glob(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content", "posts", "*.json")):
        with open(f, encoding="utf-8") as fp:
            p = json.load(fp)
        have[p["slug"]] = p["id"]
    next_id = max(have.values()) + 1

    posts = []
    for key, rest in blocks:
        cat, slug = key.split("/")
        head, _, tail = rest.partition("\n---\n")
        body, _, faq_text = tail.partition("\n???\n")
        f, cards, steps = {}, [], []
        for line in head.split("\n"):
            if not line.strip():
                continue
            k, v = line.split(":", 1)
            v = v.strip()
            if k == "card":
                t, sub, b1, b2, b3 = [x.strip() for x in v.split("|")]
                cards.append(card(clip(t, 18), clip(sub, 24), clip(b1, 32), clip(b2, 32), clip(b3, 32)))
            elif k == "step":
                t, l1, l2, m = [x.strip() for x in v.split("|")]
                steps.append(step(clip(t, 20), clip(l1, 29), clip(l2, 29), clip(m, 25)))
            else:
                f[k] = v
        a = adds.get(key, {"body": []})
        lines = body.split("\n")
        cut = next((i for i, l in enumerate(lines) if l.strip() == "## Related Guides"), len(lines))
        lines = lines[:cut] + a["body"] + lines[cut:]
        html = body_to_html(lines, slug, f["alt"], routes)
        if a.get("lead+"):
            html = html.replace("</p>", " " + inline(a["lead+"], routes) + "</p>", 1)
        if slug in have:
            pid = have[slug]
        else:
            pid = next_id
            next_id += 1
        mins = 360 + (pid - 1142) * 4
        when = f"2026-12-20T{mins // 60:02d}:{mins % 60:02d}:00.000Z"
        faq = [{"title": q.strip(), "description": an.strip()}
               for q, an in (l.split(" :: ", 1) for l in faq_text.split("\n") if " :: " in l)]
        posts.append({
            "id": pid, "slug": slug, "title": f["title"],
            "metaTitle": a.get("mt", f["mt"]), "metaDescription": a.get("md", f["md"]), "metaKeywords": f["kw"],
            "description": (f["desc"] + " " + a.get("desc+", "")).strip(),
            "excerpt": (f["exc"] + " " + a.get("exc+", "")).strip(),
            "publishedAt": when, "updatedAt": when, "category": CATS[cat],
            "tags": [t.strip() for t in f["tags"].split(";")], "author": AUTHORS[pid % 3], "altImage": f["alt"],
            "svg_badge": clip(f["badge"], 22), "svg_title_1": clip(f["t1"], 34), "svg_title_2": clip(f["t2"], 34),
            "svg_sub_1": clip(f["s1"], 78), "svg_sub_2": clip(f["s2"], 78), "svg_cards": cards,
            "diagram_title": clip(f["dt"], 65), "diagram_subtitle": clip(f["dsub"], 95),
            "diagram_steps": steps, "diagram_takeaway": clip(f["take"], 95), "html": html, "faq": faq,
        })
    return posts


if __name__ == "__main__":
    posts = load(sys.argv[1])
    errs = check_svg_limits(posts) + check_meta(posts)
    if errs:
        print("ERRORS:\n" + "\n".join(errs))
        sys.exit(1)
    save_batch(posts)
    print("SAVED", len(posts))

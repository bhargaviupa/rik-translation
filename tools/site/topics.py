#!/usr/bin/env python3
"""Special topics: parse tools/site/topics.md, make topics.html (index) and topics/<slug>.html.

A topic is text with an optional list of Ṛk links; it needs no link at all. Links are resolved through the
sūkta map of the build, so they point to the exact volume page and Ṛk. Used by build_site_db.py.
"""
import html, re
from pathlib import Path
from markdown_it import MarkdownIt

SRC = Path(__file__).with_name("topics.md")
PLATES = {"yajna": "plate_yajna", "soma": "plate_soma", "usas": "plate_usas", "guru": "plate_guru"}
GROUP_ORDER = ["The gods", "The rite", "The world of the hymns", "Life and society", "Thought and cosmos", "Text and tradition"]
TOPIC_CSS = """
.tgroup{margin:2.2rem 0 .6rem;font:400 1.5rem var(--f-disp)}
.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(16rem,1fr));gap:.9rem;padding:0;margin:0;list-style:none}
.tgrid a{display:block;height:100%;text-decoration:none;color:var(--fg);background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:.9rem 1.1rem}
.tgrid a:hover{border-color:var(--acc)}
.tgrid b{display:block;font:400 1.1rem/1.3 var(--f-disp);color:var(--acc);margin-bottom:.25rem}
.tgrid span{font:400 .93rem/1.5 var(--f-body);color:var(--mut)}
.tfind{margin:1rem 0 0;max-width:24rem}
.rel{margin-top:2rem}
.rel a{display:inline-block;margin:.2rem .4rem .2rem 0;font:500 13px var(--f-ui);padding:.35rem .7rem;border:1px solid var(--line);border-radius:6px;text-decoration:none;color:var(--fg);background:var(--surface)}
.tgroupnote{color:var(--mut);font:italic 400 .9rem var(--f-body)}
"""
_md = MarkdownIt("commonmark")


def parse():
    text = re.sub(r"<!--.*?-->", "", SRC.read_text(encoding="utf-8"), flags=re.S)
    topics = []
    for blk in re.split(r"^@@ ", text, flags=re.M)[1:]:
        head, _, body = blk.partition("\n\n")
        lines = head.split("\n")
        t = {"slug": lines[0].strip(), "body": body.strip()}
        for ln in lines[1:]:
            if ":" in ln:
                k, v = ln.split(":", 1)
                t[k.strip()] = v.strip()
        t["read"] = [x.strip() for x in t.get("read", "").split(";") if x.strip()]
        t["related"] = [x.strip() for x in t.get("related", "").split(",") if x.strip()]
        topics.append(t)
    return topics


def link(smap, addr, base):
    """'1.1.1' or '1.1' → relative URL into the volume page, or None if the sūkta is not in the build."""
    parts = addr.split(".")
    m, s = int(parts[0]), int(parts[1])
    h = smap.get(m, {}).get(s)
    if not h:
        return None
    return f"{base}v{h[0]}/index.html#s{h[1]}" + (f"r{parts[2]}" if len(parts) > 2 else "")


def check(topics):
    slugs = {t["slug"] for t in topics}
    bad = [(t["slug"], r) for t in topics for r in t["related"] if r not in slugs]
    for t in topics:
        for g in [t.get("group")]:
            if g not in GROUP_ORDER:
                bad.append((t["slug"], "group " + str(g)))
    return bad


def topic_page(t, topics, smap, P, B):
    by = {x["slug"]: x for x in topics}
    pic = ""
    if t.get("plate") in PLATES:
        pic = '<div class="plate">' + getattr(P, PLATES[t["plate"]])("t" + t["slug"][:3]) + "</div>"
    reads = ""
    for r in t["read"]:
        label, _, addr = r.rpartition("=")
        u = link(smap, addr, "../")
        if u:
            reads += f'<a href="{u}">{html.escape(label)} (RV {addr})</a>'
    reads = f'<h2>Read in the volumes</h2><div class="read">{reads}</div>' if reads else ""
    rel = "".join(f'<a href="{x}.html">{html.escape(by[x]["title"])}</a>' for x in t["related"])
    rel = f'<div class="rel"><h2>Related topics</h2>{rel}</div>' if rel else ""
    body = (B.topbar("../") + '<div class="wrap"><main class="prose" style="margin:0;padding-top:1.6rem">'
            f'<p class="mut" style="font:600 12px var(--f-ui);letter-spacing:.1em;text-transform:uppercase;margin:0"><a href="../topics.html" style="color:inherit">Topics</a> · {html.escape(t["group"])}</p>'
            f'<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0 .4rem">{html.escape(t["title"])}</h1>'
            f'<p class="mut" style="font-size:1.1rem">{html.escape(t["summary"])}</p>{pic}'
            + _md.render(t["body"]) + reads + rel + "</main></div>")
    return B.doc(f'{t["title"]} · Ṛgveda Saṃhitā', body, "", "../", f"<style>{TOPIC_CSS}</style>")


def index_page(topics, B):
    out = ""
    for g in GROUP_ORDER:
        ts = [t for t in topics if t["group"] == g]
        if ts:
            out += f'<h2 class="tgroup">{html.escape(g)}</h2><ul class="tgrid">' + "".join(
                f'<li data-k="{html.escape((t["title"] + " " + t["summary"]).lower())}"><a href="topics/{t["slug"]}.html"><b>{html.escape(t["title"])}</b><span>{html.escape(t["summary"])}</span></a></li>'
                for t in ts) + "</ul>"
    js = ("document.getElementById('tf').oninput=e=>{const q=e.target.value.toLowerCase().trim();"
          "document.querySelectorAll('.tgrid li').forEach(li=>li.hidden=q&&!li.dataset.k.includes(q))};")
    body = (B.topbar("") + '<div class="wrap"><main class="prose" style="margin:0;max-width:70rem;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.6rem) var(--f-disp);margin:.2rem 0">Topics</h1>'
            '<p class="mut" style="font-size:1.1rem;max-width:44rem">Short notes on the gods, the rites, the world of the hymns and the way the Saṃhitā is handed down. Each topic links to the hymns it speaks of; some have no hymn at all.</p>'
            '<input id="tf" class="field tfind" type="search" placeholder="Filter topics" aria-label="Filter topics">'
            + out + "</main></div>")
    return B.doc("Topics · Ṛgveda Saṃhitā", body, js, "", f"<style>{TOPIC_CSS}</style>")


def write_all(out, smap, P, B):
    topics = parse()
    bad = check(topics)
    if bad:
        raise SystemExit(f"topics.md: unknown references {bad}")
    (out / "topics").mkdir(exist_ok=True)
    (out / "topics.html").write_text(index_page(topics, B), encoding="utf-8")
    missing = 0
    for t in topics:
        (out / "topics" / f"{t['slug']}.html").write_text(topic_page(t, topics, smap, P, B), encoding="utf-8")
        missing += sum(1 for r in t["read"] if not link(smap, r.rpartition("=")[2], ""))
    print(f"topics: {len(topics)} pages, {missing} unresolved links")
    return topics

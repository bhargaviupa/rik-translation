#!/usr/bin/env python3
"""Topics, made from the dataset and not written by hand.

The dataset's `topics` table tags each passage of the volumes (unit_id, tag, category, hits). A topic page is one
tag: it lists, with a short opening of each passage, where the volumes discuss it, each linked to the exact
place (volume, Ṛk or section). The "Introductions" page is the outline of Vol 1 (Pūrva-pīṭhikā) and the front
matter of Vols 2–30, from the sections of the volume pages. Nothing here is composed text except labels.
Used by build_site_db.py after the volumes are built (it needs their unit→anchor map).
"""
import html, re
from collections import defaultdict

CATS = [("deity", "Deities"), ("theme", "Themes"), ("seer", "Seers"), ("method", "Methods of explanation"), ("work", "Works"), ("scholarship", "Scholarship")]
INTRO_KINDS = ("intro", "preface", "prose", "mandala", "table", "quote")
CSS = """
.tgroup{margin:2.2rem 0 .6rem;font:400 1.5rem var(--f-disp)}
.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:.8rem;padding:0;margin:0;list-style:none}
.tgrid a{display:block;height:100%;text-decoration:none;color:var(--fg);background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:.8rem 1rem}
.tgrid a:hover{border-color:var(--acc)}
.tgrid b{display:block;font:400 1.1rem/1.3 var(--f-disp);color:var(--acc)}
.tgrid span{font:400 .88rem/1.5 var(--f-ui);color:var(--mut)}
.tfind{margin:1rem 0 0;max-width:24rem}
.pl{list-style:none;padding:0;margin:.6rem 0}
.pl li{padding:.55rem 0;border-top:1px solid var(--line)}
.pl a.t{font:600 14px var(--f-ui);text-decoration:none;color:var(--acc)}
.pl .h{font:400 12px var(--f-ui);color:var(--mut);margin-left:.5rem}
.pl p{margin:.2rem 0 0;font-size:.95rem;color:var(--mut)}
.vh2{font:400 1.3rem var(--f-disp);margin:1.8rem 0 .2rem}
.otl ul{list-style:none;padding-left:1.2rem;margin:.2rem 0}
.otl>ul{padding-left:0}
.otl li{margin:.25rem 0}
.otl a{text-decoration:none;color:var(--fg)}
.otl a:hover{color:var(--acc)}
.otl .c{font:600 1rem var(--f-ui);color:var(--acc)}
"""


def clean(t, n=210):
    t = re.sub(r"[*_`⟦⟧>#]|\(Page header[^)]*\)", "", t or "")
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def slug(tag):
    s = re.sub(r"[^a-z0-9]+", "-", re.sub(r"[^\x00-\x7f]", lambda m: __import__("unicodedata").normalize("NFD", m.group())[:1], tag).lower()).strip("-")
    return s


def head_extra():
    return f"<style>{CSS}</style>"


def tag_page(tag, cat, rows, B, nvol):
    intro = [r for r in rows if r["kind"] in INTRO_KINDS]
    notes = [r for r in rows if r["kind"] == "vishesha"]

    def li(r):
        where = f'<span class="h">Vol {r["vol"]} · {r["hits"]} mention{"s" if r["hits"] != 1 else ""}</span>'
        return f'<li><a class="t" href="../v{r["vol"]}/index.html#{r["anchor"]}">{html.escape(r["label"])}</a>{where}<p>{html.escape(r["snip"])}</p></li>'
    top = sorted(notes, key=lambda r: -r["hits"])[:25]
    body = (B.topbar("../") + '<div class="wrap"><main class="prose" style="margin:0;max-width:52rem;padding-top:1.6rem">'
            f'<p class="mut" style="font:600 12px var(--f-ui);letter-spacing:.1em;text-transform:uppercase;margin:0"><a href="../topics.html" style="color:inherit">Topics</a> · {html.escape(dict(CATS)[cat])}</p>'
            f'<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0 .4rem">{html.escape(tag)}</h1>'
            f'<p class="mut" style="font-size:1.05rem">{len(rows):,} passages in {len({r["vol"] for r in rows})} volumes mention this topic: '
            f'{len(intro)} in introductions and prefaces, {len(notes):,} in the special notes after the Ṛks. Each line opens the passage in its volume.</p>')
    if intro:
        body += '<h2 class="vh2">In the introductions and prefaces</h2><ul class="pl">' + "".join(li(r) for r in sorted(intro, key=lambda r: (r["vol"], r["seq"]))) + "</ul>"
    if top:
        body += '<h2 class="vh2">Most discussed in the special notes</h2><ul class="pl">' + "".join(li(r) for r in top) + "</ul>"
    if len(notes) > len(top):
        body += f'<h2 class="vh2">All {len(notes):,} special notes, in order</h2>'
        by = defaultdict(list)
        for r in sorted(notes, key=lambda r: r["seq"]):
            by[r["vol"]].append(r)
        for v in sorted(by):
            body += f'<details><summary style="cursor:pointer;font:600 14px var(--f-ui);padding:.4rem 0">Volume {v} · {len(by[v])} notes</summary><ul class="pl">' + "".join(li(r) for r in by[v]) + "</ul></details>"
    body += "</main></div>"
    return B.doc(f"{tag} · Topics · Ṛgveda Saṃhitā", body, "", "../", head_extra())


def write_all(out, db, uloc, utitle, secs, B):
    (out / "topics").mkdir(exist_ok=True)
    rows = db.execute("select t.unit_id,t.tag,t.category,t.hits,u.vol,u.kind,u.seq,u.label,u.gtitle,u.en from topics t join units u on u.id=t.unit_id").fetchall()
    tags = defaultdict(list)
    for uid, tag, cat, hits, vol, kind, seq, label, gtitle, en in rows:
        loc = uloc.get(uid)
        if not loc:
            continue
        lab = label if kind == "vishesha" and label else utitle.get((vol, loc[1].split("r")[0]), gtitle or label or f"Volume {vol}")
        tags[(cat, tag)].append({"vol": loc[0], "anchor": loc[1], "kind": kind, "seq": seq, "hits": hits, "label": lab, "snip": clean(en)})
    idx = ""
    for cat, name in CATS:
        items = sorted(((t, r) for (c, t), r in tags.items() if c == cat), key=lambda x: -len(x[1]))
        if not items:
            continue
        idx += f'<h2 class="tgroup">{html.escape(name)}</h2><ul class="tgrid">'
        for t, r in items:
            fn = slug(t)
            (out / "topics" / f"{fn}.html").write_text(tag_page(t, cat, r, B, 30), encoding="utf-8")
            idx += f'<li data-k="{html.escape(t.lower())}"><a href="topics/{fn}.html"><b>{html.escape(t)}</b><span>{len(r):,} passages</span></a></li>'
        idx += "</ul>"
    js = ("document.getElementById('tf').oninput=e=>{const q=e.target.value.toLowerCase().trim();"
          "document.querySelectorAll('.tgrid li').forEach(li=>li.hidden=q&&!li.dataset.k.includes(q))};")
    body = (B.topbar("") + '<div class="wrap"><main class="prose" style="margin:0;max-width:70rem;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.6rem) var(--f-disp);margin:.2rem 0">Topics</h1>'
            '<p class="mut" style="font-size:1.1rem;max-width:46rem">Every passage of the volumes that discusses a deity, a theme or a method of explanation, gathered by topic. '
            'Nothing is rewritten: each topic lists the passages themselves, with the place in the volume.</p>'
            '<p><a href="introductions.html">The introductions of the volumes: the outline of Volume 1 and the front matter of each later volume →</a></p>'
            '<input id="tf" class="field tfind" type="search" placeholder="Filter topics" aria-label="Filter topics">' + idx + "</main></div>")
    (out / "topics.html").write_text(B.doc("Topics · Ṛgveda Saṃhitā", body, js, "", head_extra()), encoding="utf-8")
    # introductions: outline of Vol 1 and the front matter of the others
    o = ""
    if 1 in secs:
        o += '<h2 class="vh2">Volume 1: the introduction (Pūrva-pīṭhikā)</h2><div class="otl">'
        chapters = []
        for sid, title, gt in secs[1]:
            parts = [p.strip() for p in (gt or title).split("›")]
            if not parts[0].startswith(("Preface", "Introduction", "Chapter")):
                continue
            if not chapters or chapters[-1][0] != parts[0]:
                chapters.append([parts[0], sid, []])
            if len(parts) > 1:
                chapters[-1][2].append((sid, " › ".join(parts[1:])))
        for name, sid, subs in chapters:
            link = f'<a class="c" href="v1/index.html#{sid}">{html.escape(name)}</a>'
            if subs:
                o += f'<details><summary style="cursor:pointer;padding:.3rem 0">{link} <span class="mut" style="font:400 12px var(--f-ui)">· {len(subs)} section{"s" if len(subs) != 1 else ""}</span></summary><ul>' + "".join(f'<li><a href="v1/index.html#{x}">{html.escape(t)}</a></li>' for x, t in subs) + "</ul></details>"
            else:
                o += f'<div style="padding:.3rem 0">{link}</div>'
        o += "</div>"
    o += '<h2 class="vh2">Volumes 2–30: the front matter of each volume</h2><ul class="pl">'
    for v in range(2, 31):
        for sid, title, gt in secs.get(v, [])[:1]:
            o += f'<li><a class="t" href="v{v}/index.html#{sid}">Volume {v} · {html.escape(title)}</a></li>'
    o += "</ul>"
    body = (B.topbar("") + '<div class="wrap"><main class="prose" style="margin:0;max-width:60rem;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0">Introductions</h1>'
            '<p class="mut" style="font-size:1.1rem;max-width:46rem">Volume 1 is the general introduction to the Veda: what the Veda is, its divisions, the Vedāṅgas, the śākhās, the ṛṣis, the deities, the metres and the commentators. Each later volume opens with its own preface.</p>' + o + "</main></div>")
    (out / "introductions.html").write_text(B.doc("Introductions · Ṛgveda Saṃhitā", body, "", "", head_extra()), encoding="utf-8")
    print(f"topics: {len(tags)} topic pages, {sum(len(r) for r in tags.values()):,} passage links")

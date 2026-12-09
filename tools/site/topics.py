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
    n_major, n_minor = special_page(out, db, uloc, B)
    intro_n = intro_page(out, db, uloc, secs, B)
    js = ("document.getElementById('tf').oninput=e=>{const q=e.target.value.toLowerCase().trim();"
          "document.querySelectorAll('.tgrid.tags li').forEach(li=>li.hidden=q&&!li.dataset.k.includes(q))};")
    idx = idx.replace('<ul class="tgrid">', '<ul class="tgrid tags">')
    doors = ('<ul class="tgrid" style="margin-top:1.4rem">'
             f'<li><a href="introductions.html"><b>The general introduction</b><span>{intro_n} topics from Volume 1, and the front matter of each later volume</span></a></li>'
             f'<li><a href="special-topics.html"><b>Special topics after the Ṛks</b><span>{n_major} major notes, {n_minor:,} shorter ones</span></a></li></ul>')
    body = (B.topbar("") + '<div class="wrap"><main class="prose" style="margin:0;max-width:70rem;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.6rem) var(--f-disp);margin:.2rem 0">Topics</h1>'
            '<p class="mut" style="font-size:1.1rem;max-width:46rem">The volumes discuss far more than the verses. Nothing here is rewritten: every entry is a passage of the volumes, listed with its place, and opens there.</p>'
            + doors + '<h2 class="tgroup" style="margin-top:2.6rem">By deity, theme or method</h2><p class="mut" style="max-width:46rem">Every passage that speaks of a deity, a theme or a method of explanation.</p>'
            '<input id="tf" class="field tfind" type="search" placeholder="Filter these topics" aria-label="Filter topics">' + idx + "</main></div>")
    (out / "topics.html").write_text(B.doc("Topics · Ṛgveda Saṃhitā", body, js, "", head_extra()), encoding="utf-8")
    print(f"topics: {len(tags)} tag pages, {sum(len(r) for r in tags.values()):,} passage links; {intro_n} introduction topics; {n_major} major + {n_minor} shorter special notes")


def first_sentence(t, n=110):
    t = clean(t, 400)
    m = re.match(r"(.{25,%d}?[.।?!:])(\s|$)" % n, t)
    if m:
        return m.group(1).rstrip(":")
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


FILTER_JS = """
const q=document.getElementById('tf'),mn=document.getElementById('minor');
function f(){const v=q.value.toLowerCase().trim(),all=mn?mn.checked:true;let shown=0;
 document.querySelectorAll('[data-k]').forEach(li=>{const ok=(all||li.dataset.m!=='1')&&(!v||li.dataset.k.includes(v));li.hidden=!ok;if(ok)shown++});
 document.querySelectorAll('details.grp').forEach(d=>{const n=[...d.querySelectorAll('[data-k]')].filter(x=>!x.hidden).length;d.hidden=!n;const g=d.querySelector('.gc');if(g)g.textContent='· '+n+' note'+(n==1?'':'s');if(v&&n)d.open=true});
 document.getElementById('cnt').textContent=shown.toLocaleString()+' shown'}
q.oninput=f;if(mn)mn.onchange=f;f();
"""


def special_page(out, db, uloc, B):
    rows = db.execute("select id,vol,mandala,sukta,rk,seq,label,title,en from units where kind='vishesha' and length(en)>=300 order by seq").fetchall()
    by = defaultdict(list)
    major = minor = 0
    for uid, vol, m, su, rk, seq, label, title, en in rows:
        loc = uloc.get(uid)
        if not loc:
            continue
        big = len(en) >= 3000
        major += big
        minor += not big
        t = clean(title, 120) if title else first_sentence(en)
        c = clean(en, 4000)
        sn = clean(c[len(t):].lstrip(" .।:—-") , 230) if (not title and c.startswith(t.rstrip("…"))) else clean(en, 230)
        by[m].append((su or 0, rk or 0, seq, vol, loc, label or "", t, sn, len(en), big))
    body = ""
    for m in sorted(by, key=lambda x: (x is None, x)):
        items = [x[3:] for x in sorted(by[m], key=lambda x: x[:3])]
        name = f"Maṇḍala {m}" if m else "Other"
        lis = "".join(
            f'<li data-m="{0 if big else 1}" data-k="{html.escape((lab + " " + t + " " + sn).lower())}"><a class="t" href="v{vol}/index.html#{loc[1]}">{html.escape(lab)}</a>'
            f'<span class="h">Vol {vol} · about {n // 6:,} words{"" if big else " · shorter note"}</span><p><b>{html.escape(t)}</b></p><p>{html.escape(sn)}</p></li>'
            for vol, loc, lab, t, sn, n, big in items)
        body += f'<details class="grp"><summary style="cursor:pointer;font:400 1.25rem var(--f-disp);padding:.5rem 0">{name} <span class="mut gc" style="font:400 13px var(--f-ui)">· {len(items)} notes</span></summary><ul class="pl">{lis}</ul></details>'
    page = (B.topbar("") + '<div class="wrap"><main class="prose" style="margin:0;max-width:60rem;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0">Special topics after the Ṛks</h1>'
            f'<p class="mut" style="font-size:1.1rem;max-width:46rem">After many Ṛks the edition gives a long note on a point the verse raises. These {major} are the major notes, listed in order with the Ṛk each follows; '
            'each line opens the note in its volume. Tick the box to add the shorter notes as well.</p>'
            '<div style="display:flex;gap:1rem;flex-wrap:wrap;align-items:center;margin:1rem 0"><input id="tf" class="field" type="search" placeholder="Filter by word or address (e.g. soma, 3.62)" style="min-width:18rem" aria-label="Filter">'
            f'<label style="font:400 14px var(--f-ui)"><input type="checkbox" id="minor"> Include {minor:,} shorter notes</label><span id="cnt" class="mut" style="font:400 13px var(--f-ui)"></span></div>'
            + body + "</main></div>")
    (out / "special-topics.html").write_text(B.doc("Special topics · Ṛgveda Saṃhitā", page, FILTER_JS, "", head_extra()), encoding="utf-8")
    return major, minor


def intro_page(out, db, uloc, secs, B):
    info = {}
    for gt, n, en in db.execute("select gtitle,sum(length(en)),group_concat(substr(en,1,400),' ') from units where vol=1 and kind='prose' group by gtitle"):
        info[gt] = (n, clean(en, 230))
    o = '<h2 class="vh2">Volume 1: the introduction (Pūrva-pīṭhikā)</h2><div class="otl">'
    chapters = []
    for sid, title, gt in secs.get(1, []):
        parts = [p.strip() for p in (gt or title).split("›")]
        if not parts[0].startswith(("Preface", "Introduction", "Chapter")):
            continue
        if not chapters or chapters[-1][0] != parts[0]:
            chapters.append([parts[0], sid, []])
        if len(parts) > 1 and info.get(gt, (0, ""))[0] >= 100:
            chapters[-1][2].append((sid, " › ".join(parts[1:]), info[gt][1]))
    total = 0
    for name, sid, subs in chapters:
        total += len(subs)
        link = f'<a class="c" href="v1/index.html#{sid}">{html.escape(name)}</a>'
        if subs:
            lis = "".join(f'<li data-k="{html.escape((name + " " + t + " " + sn).lower())}"><a href="v1/index.html#{x}">{html.escape(t)}</a><span class="mut" style="display:block;font-size:.88rem">{html.escape(sn)}</span></li>' for x, t, sn in subs)
            o += f'<details class="grp"><summary style="cursor:pointer;padding:.3rem 0">{link} <span class="mut" style="font:400 12px var(--f-ui)">· {len(subs)} topic{"s" if len(subs) != 1 else ""}</span></summary><ul>{lis}</ul></details>'
        else:
            o += f'<div style="padding:.3rem 0" data-k="{html.escape(name.lower())}">{link}</div>'
    o += "</div>"
    o += '<h2 class="vh2">Volumes 2–30: the front matter of each volume</h2><ul class="pl">'
    for v in range(2, 31):
        for sid, title, gt in secs.get(v, [])[:1]:
            o += f'<li data-k="volume {v} {html.escape(title.lower())}"><a class="t" href="v{v}/index.html#{sid}">Volume {v} · {html.escape(title)}</a></li>'
    o += "</ul>"
    body = (B.topbar("") + '<div class="wrap"><main class="prose" style="margin:0;max-width:60rem;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0">Introductions</h1>'
            f'<p class="mut" style="font-size:1.1rem;max-width:46rem">Volume 1 is the general introduction to the Veda: {total} topics across its chapters, from the meaning of the word Veda to the commentators and the modern study of the text. Each later volume opens with its own preface.</p>'
            '<div style="display:flex;gap:1rem;flex-wrap:wrap;align-items:center;margin:1rem 0"><input id="tf" class="field" type="search" placeholder="Filter the topics" style="min-width:18rem" aria-label="Filter"><span id="cnt" class="mut" style="font:400 13px var(--f-ui)"></span></div>'
            + o + "</main></div>")
    (out / "introductions.html").write_text(B.doc("Introductions · Ṛgveda Saṃhitā", body, FILTER_JS, "", head_extra()), encoding="utf-8")
    return total

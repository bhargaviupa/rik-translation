#!/usr/bin/env python3
"""Private review site built from the dataset (dataset/out/rigveda.sqlite), English only.

    python3 -m rv dataset 17 19 ... 1          # makes the database (see docs/DATASET.md)
    python3 tools/site/build_site_db.py [--db dataset/out/rigveda.sqlite] [--out site/review] [N ...]

Same pages and look as build_site.py (which reads the .md files), but the data is the
dataset's units: every Ṛk has its exact address (RV m.s.r), its parts in a fixed order,
and search runs over Ṛks. Kannada is not used. Nothing is written outside --out.
"""
import argparse, html, json, re, sqlite3, sys, time, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site as B
import pages as P
import topics as T
import extract_page as X

ROOT = B.ROOT
LABELS = {  # kind -> (label, dev/iast block?)
    "samhita": "॥ संहितापाठः ॥ (Saṃhitā-pāṭha)", "pada": "॥ पदपाठः ॥ (Pada-pāṭha)",
    "bhashya": "॥ सायणभाष्यम् ॥ (Sāyaṇa-bhāṣya)", "summary": "Gist of the bhāṣya",
    "pratipada": "Word meanings (Pratipadārtha)", "bhavartha": "Meaning (Bhāvārtha)",
    "english": "The edition’s English translation", "vishesha": "Special topics (Viśeṣa-viṣaya)",
    "grammar": "Grammar", "intro": "Introduction",
}
RK_ORDER = ["intro", "samhita", "pada", "bhashya", "summary", "pratipada", "bhavartha", "english", "vishesha", "grammar"]
NASAL = {"kg": "ṅ", "cj": "ñ", "ṭḍ": "ṇ", "td": "n", "pb": "m"}


def nasal(t):
    """iṃdra -> indra (anusvāra before a stop = the class nasal), so a plain query finds the edition's spelling."""
    def f(m):
        c = m.group(1)
        for k, v in NASAL.items():
            if c in k:
                return v + c
        return m.group(0)
    return re.sub(r"[ṃṁ]([kgcjṭḍtdpb])", f, t)


ACC_VIS = re.compile("([॑-॔᳐-᳹]+)ः")


def lines_html(s):
    # Display only: the reference writes the accent mark before the visarga; fonts draw that with a dotted
    # circle, so the two marks are shown in the other order. The database is not changed.
    s = ACC_VIS.sub("ः\\1", s)
    return "<br>".join(html.escape(x) for x in s.split("\n"))


def render_md(text):
    h, _, txt = B.render_section(text.split("\n"), "u")
    return h, txt


def sec_title(rows, contents):
    r0 = rows[0]
    if r0["sukta"] is not None and r0["mandala"] is not None and not str(r0["id"]).count("unplaced"):
        base = f'Sūkta {r0["sukta"]} (Maṇḍala {r0["mandala"]})'
        t = contents.get((r0["vol"], r0["sukta"]))
        return f"{base} — {t}" if t else base
    g = r0["gtitle"] or r0["label"] or "Front matter"
    g = re.sub(r"\s*·?\s*END OF THE USER'S REQUESTED RANGE.*$", "", g)
    g = re.sub(r"^Maṇḍala \d+ · Sūkta \d+ · ", "", g)
    return g.strip() or "Front matter"


def group_sections(units):
    secs, cur, key = [], None, None
    for u in units:
        if u["sukta"] is not None and u["kind"] not in ("mandala", "preface") and "unplaced" not in u["id"]:
            k = ("s", u["mandala"], u["sukta"])
        else:
            k = ("g", u["gtitle"] or u["label"] or "")
        if k != key:
            cur = []; secs.append(cur); key = k
        cur.append(u)
    return secs


def unit_html(u, words_by_unit):
    k = u["kind"]
    en, sa, ia = u["en"] or "", u["sa"] or "", u["sa_iast"] or ""
    out, txt = "", ""
    lab = LABELS.get(k)
    if k in ("samhita", "pada"):
        out = f'<h5>{html.escape(lab)}</h5><blockquote class="bq dev {k}" lang="sa"><p>{lines_html(sa)}</p></blockquote>'
        if ia:
            out += f'<blockquote class="bq iast"><p>{lines_html(ia)}</p></blockquote>'
            txt = ia
    elif k == "bhashya":
        out = f'<h5>{html.escape(lab)}</h5><blockquote class="bq dev bhashya" lang="sa"><p>{lines_html(sa)}</p></blockquote>'
    elif k == "quote":
        if sa:
            out += f'<blockquote class="bq dev verse" lang="sa"><p>{lines_html(sa)}</p></blockquote>'
        if ia:
            out += f'<blockquote class="bq iast"><p>{lines_html(ia)}</p></blockquote>'
        if en:
            h, t = render_md(en); out += h; txt = t
    elif en:
        h, t = render_md(en)
        out = (f"<h5>{html.escape(lab)}</h5>" if lab and k != "intro" else "") + h
        txt = t
    elif sa:
        out = f'<blockquote class="bq dev verse" lang="sa"><p>{lines_html(sa)}</p></blockquote>'
    if (u["open_notes"] or 0) > 0:
        n = u["open_notes"]
        out += f'<p class="remark"><mark class="note">NOTE</mark> {n} open question{"s" if n > 1 else ""} for the editor on this part.</p>'
    return out, txt


ULOC, UTITLE, SECS = {}, {}, {}  # unit id → (vol, anchor); (vol, section id) → title; vol → [(sid, title, gtitle)]


def build_vol(n, db, out, smap, contents):
    cols = ["id", "vol", "mandala", "sukta", "rk", "rk_to", "kind", "seq", "page", "title", "en", "sa", "sa_iast", "state", "open_notes", "grp", "label", "gtitle"]
    cur = db.execute(f"select {','.join(cols)} from units where vol=? order by seq", (n,))
    units = [dict(zip(cols, r)) for r in cur.fetchall()]
    if not units:
        return None
    secs = group_sections(units)
    d = out / f"v{n}"
    d.mkdir(parents=True, exist_ok=True)
    arts, titles, entries_t, entries_x, entries_u, nav = [], [], [], [], [], []
    first = 0
    for i, rows in enumerate(secs):
        sid = f"s{i}"
        title = sec_title(rows, contents)
        titles.append(title)
        r0 = rows[0]
        UTITLE[(n, sid)] = title
        SECS.setdefault(n, []).append((sid, title, r0['gtitle']))
        if r0["sukta"] is not None and r0["mandala"] is not None and "unplaced" not in r0["id"] and r0["kind"] not in ("mandala", "preface"):
            smap.setdefault(r0["mandala"], {}).setdefault(r0["sukta"], [n, i])
            if not first:
                first = i
        # group the section's units by Ṛk
        blocks, cur_b, key = [], None, None
        for u in rows:
            kk = (u["rk"], u["rk_to"]) if u["rk"] is not None and u["kind"] != "intro" else ("x", u["id"] if u["kind"] != "intro" else "intro")
            if kk != key:
                cur_b = {"key": kk, "units": []}; blocks.append(cur_b); key = kk
            cur_b["units"].append(u)
        body, rks = "", []
        sec_txt = []
        for b in blocks:
            parts, txts = "", []
            us = sorted(b["units"], key=lambda u: (RK_ORDER.index(u["kind"]) if u["kind"] in RK_ORDER else 99, u["seq"]))
            for u in us:
                h, t = unit_html(u, None)
                parts += f'<div class="part" data-p="{u["kind"]}">{h}</div>' if h else ""
                if t:
                    txts.append(t)
            rk, rk_to = b["key"] if b["key"][0] != "x" else (None, None)
            for u in b["units"]:
                ULOC[u["id"]] = (n, f"{sid}r{rk}" if rk is not None else sid)
            if rk is not None:
                lab = f"Ṛk {rk}" + (f"–{rk_to}" if rk_to and rk_to != rk else "")
                rid = f"{sid}r{rk}"
                addr = f'RV {r0["mandala"]}.{r0["sukta"]}.{rk}'
                body += (f'<h4 id="{rid}">{lab} <span class="mut" style="font:400 .7em var(--f-ui)">· {addr} · '
                         f'<a href="../extract.html?a={r0["mandala"]}.{r0["sukta"]}.{rk}">Extract parts</a></span></h4>{parts}')
                rks.append((rid, lab))
                entries_t.append(f"{addr} · Sūkta {r0['sukta']}"); entries_u.append(rid)
                entries_x.append(B.unicodedata.normalize("NFD", nasal("\n".join(txts))))
            else:
                body += parts
                sec_txt += txts
        if sec_txt:
            entries_t.append(title); entries_u.append(sid)
            entries_x.append(unicodedata.normalize("NFD", nasal("\n".join(sec_txt))))
        chips = ('<div class="rks">' + "".join(f'<a href="#{a}">{b2}</a>' for a, b2 in rks) + "</div>") if len(rks) > 1 else ""
        body = body.replace("�", "&#xFFFD;")
        arts.append(f'<article class="sec" id="{sid}" hidden><h2>{html.escape(title)}</h2>{chips}{body}</article>')
        nav.append(f'<a href="#{sid}">{html.escape(title[:80])}</a>')
    prog = ""
    crows = db.execute("select sukta,kind,title,page from contents where vol=? order by rowid", (n,)).fetchall()
    if crows:  # the edition's own contents, as the last section
        li, cur_ul = "", False
        for sk, kd, tt, pg in crows:
            pgs = f' <span class="mut">— p. {html.escape(str(pg))}</span>' if pg else ""
            if kd == "heading":
                li += ("</ul>" if cur_ul else "") + f"<h3>{html.escape(tt)}</h3><ul>"; cur_ul = True
            else:
                li += ("<li><b>" if kd == "sukta" else "<li>") + html.escape(tt) + ("</b>" if kd == "sukta" else "") + pgs + "</li>"
                cur_ul = True if "<ul>" in li else cur_ul
        if not cur_ul or "<ul>" not in li:
            li = "<ul>" + li
        li += "</ul>"
        ci = len(arts)
        arts.append(f'<article class="sec" id="s{ci}" hidden><h2>Contents of the volume (as printed)</h2>{li}</article>')
        titles.append("Contents of the volume (as printed)")
        nav.append(f'<a href="#s{ci}">Contents of the volume (as printed)</a>')
    body = (B.topbar("../") + '<div class="wrap layout"><aside class="side" id="side"><p class="crumbs"><a href="../index.html">All volumes</a></p>'
            f'<details id="tocd" open><summary class="vh">Volume {n} · {len(secs)} sections</summary><nav id="toc" aria-label="Sections">{"".join(nav)}</nav></details></aside>'
            f'<main><div class="crumbs">Volume {n}</div>{"".join(arts)}'
            '<nav class="pn"><a id="prev" href="#"><small>← Previous</small><b></b></a><a id="next" href="#" style="text-align:right"><small>Next →</small><b></b></a></nav></main></div>')
    js = f"const VOL={n},FIRST={first},TITLES={json.dumps(titles, ensure_ascii=False)};" + B.VOL_JS
    body = body.replace("\ufffd", "&#xFFFD;")  # kept as in the source, written so the host accepts the file
    js = js.replace("\ufffd", "\\ufffd")
    (d / "index.html").write_text(B.doc(f"Volume {n} · Ṛgveda Saṃhitā", body, js, "../"), encoding="utf-8")
    (d / "text.json").write_text(json.dumps({"t": entries_t, "x": entries_x, "u": entries_u}, ensure_ascii=False, separators=(",", ":")).replace("�", "\\ufffd"), encoding="utf-8")
    return {"n": n, "sections": len(secs), "prog": prog, "mand": sorted({m for m in smap if any(v[0] == n for v in smap[m].values())}),
            "rks": sum(1 for x in entries_u if "r" in x)}


LANDING_CSS = """
body{overflow-x:clip}
.land .hero{max-width:none;padding:2.6rem 0 2.2rem;position:relative}
.land .hero::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(60rem 22rem at 78% 0%,var(--dawn) 0%,transparent 70%),linear-gradient(var(--bg),var(--bg))}
.land .dv{font:400 clamp(2.8rem,10vw,5.6rem)/1.1 var(--f-dev);color:var(--gold);margin:0;letter-spacing:.01em}
.land h1{font:400 clamp(1.7rem,5vw,2.6rem)/1.2 var(--f-disp);margin:.4rem 0 1rem;max-width:22ch}
.land .lede{font-size:1.12rem;max-width:40rem;color:var(--fg)}
.land .cta{display:flex;flex-wrap:wrap;gap:.6rem;margin:1.4rem 0 .4rem}
.land .btn1{background:var(--acc);color:var(--bg);border-color:var(--acc);font-size:14px;padding:.6rem 1.1rem;text-decoration:none;border-radius:6px;font-weight:600}
.land .btn2{font-size:14px;padding:.6rem 1.1rem;text-decoration:none;border-radius:6px;border:1px solid var(--line);color:var(--fg);background:var(--surface);font-family:var(--f-ui);font-weight:500}
.land .btn1:hover,.land .btn2:hover{filter:brightness(1.08)}
.land .find{display:flex;flex-wrap:wrap;gap:1rem 2rem;margin-top:1.6rem;font:400 14px var(--f-ui)}
.land .find form{display:flex;gap:.4rem;align-items:center;flex-wrap:wrap}
.land .find label{color:var(--mut);font-weight:500}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(9rem,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:8px;overflow:hidden;margin:1rem 0 0}
.stats div{background:var(--surface);padding:.9rem 1rem}
.stats b{display:block;font:400 1.7rem var(--f-disp);color:var(--acc);font-variant-numeric:tabular-nums}
.stats span{font:400 12.5px/1.3 var(--f-ui);color:var(--mut)}
.land .sect h2{font:400 1.55rem var(--f-disp);margin:0 0 .4rem}
.land .sub{color:var(--mut);max-width:42rem;margin:.2rem 0 1.2rem}
.land .hero .stats{margin-top:2rem}
.herogrid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:2.5rem;align-items:start}
.sample{background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:1.2rem 1.4rem;min-width:0}
.sample .addr{font:600 12px var(--f-ui);letter-spacing:.08em;color:var(--gold);text-transform:uppercase;margin:0 0 .6rem}
.sample .lay{font:600 .68rem var(--f-ui);letter-spacing:.09em;text-transform:uppercase;color:var(--mut);margin:1.1rem 0 .3rem}
.sample .lay:first-of-type{margin-top:0}
.sample .v{font:400 1.35rem/1.9 var(--f-dev);margin:0}
.sample .i{font-style:italic;color:var(--mut);margin:.2rem 0 0;font-size:.95rem}
.sample ul{margin:.2rem 0;padding-left:1.1rem;font-size:.92rem;line-height:1.55}
.sample p.g{margin:.2rem 0 0;font-size:1rem}
.layers{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1.2rem}
.layers li{padding-left:1rem;border-left:2px solid var(--gold)}
.layers b{font:600 14px var(--f-ui);display:block}
.layers span{font-size:.95rem;color:var(--mut)}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(11.5rem,1fr));gap:.7rem;padding:0;margin:0;list-style:none}
.tiles a{display:block;padding:.9rem 1rem;background:var(--surface);border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--fg);height:100%}
.tiles a:hover{border-color:var(--acc)}
.tiles b{font:400 1.15rem var(--f-disp);display:block;color:var(--acc)}
.tiles span{font:400 12.5px/1.4 var(--f-ui);color:var(--mut)}
.land footer{margin-top:3.5rem;padding-top:1.2rem;border-top:1px solid var(--line);font:400 13px/1.6 var(--f-ui);color:var(--mut);max-width:44rem}
@media(max-width:900px){.herogrid{display:block}.sample{margin-top:1.8rem}}
"""
DAWN = ":root{--dawn:rgba(224,176,76,.22)}@media(prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){--dawn:rgba(224,176,76,.12)}}:root[data-theme=\"dark\"]{--dawn:rgba(224,176,76,.12)}"


def sample_verse(db):
    g = lambda kind: db.execute("select sa,sa_iast,en from units where mandala=3 and sukta=62 and rk=10 and kind=? order by seq limit 1", (kind,)).fetchone()
    sam, pad, pra, bha = g("samhita"), g("pada"), g("pratipada"), g("bhavartha")
    if not (sam and pra and bha):
        return ""
    words = [w for w in (pra[2] or "").split("\n") if w.startswith("- ")][:6]
    wl = "".join(f"<li>{html.escape(w[2:].replace(chr(42), ''))}</li>" for w in words)
    return (f'<div class="sample"><p class="addr">RV 3.62.10 · the Sāvitrī verse</p>'
            f'<p class="lay">Verse (Saṃhitā)</p><p class="v" lang="sa">{lines_html(sam[0])}</p>'
            f'<p class="lay">Transliteration</p><p class="i">{lines_html(sam[1])}</p>'
            f'<p class="lay">Word by word</p><ul>{wl}<li>…</li></ul>'
            f'<p class="lay">Meaning</p><p class="g">{html.escape((bha[2] or "").strip())}</p></div>')


def landing_body(infos, smap, stats, sample, tot):
    mn = {1: "First", 2: "Second", 3: "Third", 4: "Fourth", 5: "Fifth", 6: "Sixth", 7: "Seventh", 8: "Eighth", 9: "Ninth", 10: "Tenth"}
    tiles = "".join(
        f'<li><a href="#m{m}"><b>Maṇḍala {m}</b><span>{stats[m][0]} sūktas · {stats[m][1]:,} Ṛks<br>Volumes {stats[m][2]}</span></a></li>'
        for m in range(1, 11) if m in stats)
    man = ""
    for m in range(1, 11):
        chips = ""
        for k in range(1, B.EXPECTED[m] + 1):
            h = smap.get(m, {}).get(k)
            chips += f'<a href="v{h[0]}/index.html#s{h[1]}">{k}</a>' if h else f"<span>{k}</span>"
        man += (f'<details class="man" id="m{m}"><summary>Maṇḍala {m} <span class="mut" style="font:400 13px var(--f-ui)">'
                f'· {len(smap.get(m, {}))} of {B.EXPECTED[m]} sūktas</span></summary><div class="chips">{chips}</div></details>')
    cards = ""
    for i in infos:
        rng = []
        for m in i["mand"]:
            ks = [k for k, v in smap.get(m, {}).items() if v[0] == i["n"]]
            if ks:
                rng.append(f"Maṇḍala {m}, sūktas {min(ks)}–{max(ks)}")
        cards += (f'<li><a href="v{i["n"]}/index.html"><b>Volume {i["n"]}</b><span>{html.escape(" · ".join(rng)) or "Preface and introductions"}</span></a></li>')
    mselect = "".join(f'<option value="{m}">Maṇḍala {m}</option>' for m in range(1, 11))
    first = smap.get(1, {}).get(1, [1, 0])
    gay = smap.get(3, {}).get(62, [17, 0])
    return (B.topbar("") + '<div class="banner" aria-hidden="true">' + P.plate_yajna("hb") + '</div>'
        '<div class="wrap land"><section class="hero"><div class="herogrid"><div>'
        '<p class="dv" lang="sa">ऋग्वेदसंहिता</p><h1>The Ṛgveda, read verse by verse in English</h1>'
        '<p class="lede">All ten maṇḍalas of the Ṛgveda-saṃhitā with Sāyaṇa’s commentary. Every verse is set in Devanagari and transliteration, '
        'with the word meanings, the gist of the commentary and the English translation beside it.</p>'
        f'<div class="cta"><a class="btn1" href="v{first[0]}/index.html#s{first[1]}">Begin at RV 1.1</a>'
        f'<a class="btn2" href="v{gay[0]}/index.html#s{gay[1]}r10">Read the Sāvitrī verse, RV 3.62.10</a>'
        '<a class="btn2" href="#browse">Browse all sūktas</a></div>'
        '<div class="find"><form id="jf"><label for="js">Go to</label><select id="jm" class="field" aria-label="Maṇḍala">' + mselect + '</select>'
        '<input id="js" class="field" type="number" min="1" max="191" placeholder="sūkta" style="width:6rem" required aria-label="Sūkta number">'
        '<button type="submit">Open</button><span id="jmsg" class="mut"></span></form>'
        '<form id="sf2" role="search"><label for="q2">Search</label><input id="q2" class="field" type="search" placeholder="a word or a phrase" style="width:13rem">'
        '<button type="submit">Search</button></form></div>'
        '<p id="cont" class="card" hidden style="margin-top:1rem;max-width:36rem">Continue reading: <a href="#"></a></p>'
        '</div>' + sample + '</div>'
        f'<div class="stats"><div><b>30</b><span>volumes</span></div><div><b>10</b><span>maṇḍalas</span></div>'
        f'<div><b>{tot["suktas"]:,}</b><span>sūktas</span></div><div><b>{tot["rks"]:,}</b><span>Ṛks, each with its address</span></div>'
        f'<div><b>{tot["words"]:,}</b><span>word meanings</span></div></div></section>'
        '<section class="sect"><div><h2>What you find under every verse</h2>'
        '<p class="sub">Each Ṛk is laid out the same way, so you can read only the layer you want and switch the others off under Reading options.</p>'
        '<ul class="layers"><li><b>The verse and its word-separated form</b><span>Saṃhitā and Pada texts in Devanagari with accents, and in transliteration.</span></li>'
        '<li><b>Sāyaṇa’s commentary</b><span>The Sanskrit of the bhāṣya, collapsed until you open it, followed by an English gist.</span></li>'
        '<li><b>Word by word</b><span>The meaning of each word in the verse.</span></li>'
        '<li><b>The sense of the verse</b><span>The meaning in plain English, then the edition’s English translation and the special notes on the Ṛk.</span></li></ul></div></section>'
        '<section class="sect"><h2>Topics in the volumes</h2><p class="sub">The volumes discuss far more than the verses. Three ways in:</p>'
        '<ul class="cards3">'
        '<li><a href="introductions.html"><div class="tx"><b>The general introduction</b><span>Volume 1: the Veda, its divisions, the Vedāṅgas, śākhās, ṛṣis, deities, metres and commentators, and the prefaces of the later volumes.</span></div></a></li>'
        '<li><a href="special-topics.html"><div class="tx"><b>Special topics after the Ṛks</b><span>The long notes that follow a Ṛk, listed in order with the Ṛk each belongs to.</span></div></a></li>'
        '<li><a href="topics.html"><div class="tx"><b>By deity, theme or method</b><span>Every passage that speaks of Indra, Agni, Soma, metre, ritual, etymology and more.</span></div></a></li>'
        '</ul></section>'
        '<section class="sect" id="browse"><h2>Ten maṇḍalas</h2><p class="sub">Open a maṇḍala to see every sūkta number; each opens at its first Ṛk.</p>'
        f'<ul class="tiles">{tiles}</ul><div style="margin-top:1rem">{man}</div></section>'
        '<section class="sect" id="volumes"><h2>The thirty volumes</h2><p class="sub">The print edition is in thirty volumes. Each volume is one long page you move through one sūkta at a time.</p>'
        f'<ul class="vols">{cards}</ul></section>'
        '<section class="sect" style="max-width:44rem"><h2>About this edition</h2>'
        '<p>The translation is made from the 1949–52 Kannada edition of the Ṛgveda-saṃhitā, which gives Sāyaṇa’s Sanskrit commentary together with H. P. Venkata Rao’s Kannada commentary. '
        'The Sanskrit is taken from the source texts by script; the English is the translation.</p>'
        '<p>This site is a working draft. Places that still need a decision from the editor are marked <mark class="note">NOTE</mark>, and some older volumes carry the translator’s remarks; both can be hidden under Reading options.</p></section>'
        '<footer>Ṛgveda Saṃhitā in English · working draft for review · not yet published · <a href="gurukula.html">The Gurukula</a></footer></div>')


def landing_page(infos, smap, stats, sample, tot):
    js = B.HOME_JS.replace("__MAP__", json.dumps({str(m): {str(k): v[:2] for k, v in d.items()} for m, d in smap.items()}, separators=(",", ":")))
    js += ("document.getElementById('sf2').onsubmit=e=>{e.preventDefault();const q=document.getElementById('q2').value.trim();if(!q)return;"
           "try{sessionStorage.setItem('rv-q',q)}catch(x){}location.href='search.html?q='+encodeURIComponent(q)};"
           "function om(){const h=location.hash.slice(1);const d=h&&document.getElementById(h);if(d&&d.tagName==='DETAILS'){d.open=true;d.scrollIntoView()}}"
           "addEventListener('hashchange',om);om();")
    extra = '<link rel="artifact-thumbnail" href="thumb.png">'
    extra_css = f"<style>{DAWN}{LANDING_CSS}</style>"
    d = B.doc("Ṛgveda Saṃhitā in English", landing_body(infos, smap, stats, sample, tot), js, "", extra)
    return d.replace("</head>", extra_css + "</head>", 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vols", nargs="*", type=int)
    ap.add_argument("--db", default=str(ROOT / "dataset" / "out" / "rigveda.sqlite"))
    ap.add_argument("--out", default=str(ROOT / "site" / "review"))
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    contents = {}
    for v, s, t in db.execute("select vol,sukta,title from contents where kind='sukta' and sukta is not null"):
        contents.setdefault((v, s), t)
    smap, infos = {}, []
    for n in a.vols or range(1, 31):
        t0 = time.time()
        r = build_vol(n, db, out, smap, contents)
        if r:
            infos.append(r)
            print(f"vol{n}: {r['sections']} sections, {r['rks']} Ṛk entries, page {(out/f'v{n}'/'index.html').stat().st_size/1e6:.1f} MB, {time.time()-t0:.0f}s", flush=True)
    stats = {m: (su, rk, ", ".join(str(v) for v in sorted(map(int, vs.split(",")))))
             for m, su, rk, vs in db.execute("select mandala,count(distinct sukta),count(distinct sukta||'.'||rk),group_concat(distinct vol) from units where sukta is not null and mandala between 1 and 10 group by mandala")}
    tot = {"suktas": sum(v[0] for v in stats.values()), "rks": db.execute("select count(distinct mandala||'.'||sukta||'.'||rk) from units where rk is not null").fetchone()[0],
           "words": db.execute("select count(*) from words").fetchone()[0]}
    (out / "index.html").write_text(B.to_fragment(landing_page(infos, smap, stats, sample_verse(db), tot)), encoding="utf-8")
    (out / "search.html").write_text(B.search_page(), encoding="utf-8")
    for fn, title, fnp in (("guide.html", "How to read", P.guide),
                           ("about.html", "About the translation", P.about), ("gurukula.html", "The Gurukula", P.gurukula)):
        body = B.topbar("") + fnp() + '<footer class="wrap">Ṛgveda Saṃhitā in English · working draft for review</footer>'
        (out / fn).write_text(B.doc(f"{title} · Ṛgveda Saṃhitā", body, "", ""), encoding="utf-8")
    (out / "extract.html").write_text(X.page(smap, B), encoding="utf-8")
    T.write_all(out, db, ULOC, UTITLE, SECS, B)
    print("sūktas mapped per maṇḍala:", {m: len(smap.get(m, {})) for m in range(1, 11)})


if __name__ == "__main__":
    main()

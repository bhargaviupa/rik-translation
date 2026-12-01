#!/usr/bin/env python3
"""Static website for the English translation of all volumes.

    python3 tools/site/build_site.py [--out site/dist] [--with-content] [N ...]

Default = shell only (home + about, volumes "coming soon", NO translation text).
--with-content builds the full reading site.

Reads volN/Rigveda_Samhita_VolN_English_Translation.md, splits it at every
'## ' heading (preface, contents, sūkta ...), writes one HTML page per
section, a contents page per volume, a home page and a title search index.
Nothing is written into the volumes; the output folder is not committed.
"""
import argparse, html, json, re, shutil, sys, time
from pathlib import Path
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[2]
md = MarkdownIt("commonmark", {"html": False}).enable("table")

CSS = """
:root{--bg:#fbf8f2;--fg:#231f1a;--mut:#7a6f62;--acc:#9a3b12;--line:#e4dccd;--card:#fff;--note:#fff3d6}
@media(prefers-color-scheme:dark){:root{--bg:#171512;--fg:#e9e2d6;--mut:#a39888;--acc:#e8935c;--line:#35302a;--card:#1f1c18;--note:#3a3220}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:18px/1.7 Georgia,'Noto Serif','Times New Roman',serif}
a{color:var(--acc)}
header.top{border-bottom:1px solid var(--line);padding:.7rem 16px;display:flex;gap:1rem;align-items:center;flex-wrap:wrap}
header.top a.brand{font-weight:bold;text-decoration:none;color:var(--fg)}
header.top input{margin-left:auto;font:inherit;font-size:15px;padding:.3rem .6rem;border:1px solid var(--line);border-radius:6px;background:var(--card);color:var(--fg);width:min(100%,18rem)}
main{max-width:46rem;margin:0 auto;padding:1.2rem 16px 4rem}
h1,h2,h3,h4{line-height:1.25}
h1{font-size:1.7rem}
.crumbs,.mut{color:var(--mut);font-size:.9rem}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:12px;padding:0;list-style:none}
.grid li a{display:block;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:.7rem .9rem;text-decoration:none;color:var(--fg);height:100%}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:.7rem .9rem;height:100%}
.grid li a:hover{border-color:var(--acc)}
.grid b{display:block;color:var(--acc)}
ul.toc{padding-left:1.1rem}
ul.toc li{margin:.15rem 0}
nav.pn{display:flex;justify-content:space-between;gap:1rem;border-top:1px solid var(--line);margin-top:2.5rem;padding-top:1rem;font-size:.95rem}
table{border-collapse:collapse;display:block;overflow-x:auto;font-size:.95rem}
td,th{border:1px solid var(--line);padding:.25rem .5rem}
blockquote{margin-left:0;padding-left:1rem;border-left:3px solid var(--line);color:var(--mut)}
hr{border:0;border-top:1px solid var(--line)}
#res{list-style:none;padding:0}
#res li{padding:.25rem 0;border-bottom:1px solid var(--line)}
@media(max-width:600px){body{font-size:17px}}
"""

SEARCH_JS = """
const box=document.getElementById('q');
if(box){box.addEventListener('keydown',e=>{if(e.key==='Enter'&&box.value.trim())
 location.href=BASE+'search.html?q='+encodeURIComponent(box.value.trim());});}
"""

def page(title, body, base, crumbs=""):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><style>{CSS}</style></head>
<body><header class="top"><a class="brand" href="{base}index.html">Ṛgveda Saṃhitā · English translation</a>
<input id="q" type="search" placeholder="Search titles, press Enter" aria-label="Search"></header>
<main>{crumbs}{body}</main>
<script>const BASE="{base}";{SEARCH_JS}</script></body></html>"""

def clean_title(h):
    t = re.sub(r"[*_`]", "", h).strip()
    t = re.sub(r"\s+", " ", t)
    return t

def split_sections(text):
    lines = text.split("\n")
    secs, cur = [], {"title": "Volume title page", "lines": []}
    in_code = False
    for ln in lines:
        if ln.startswith("```"):
            in_code = not in_code
        if not in_code and ln.startswith("## "):
            secs.append(cur)
            cur = {"title": clean_title(ln[3:]), "lines": []}
        else:
            cur["lines"].append(ln)
    secs.append(cur)
    return secs

def vol_info(n, text):
    m = re.findall(r"Done through printed p\. (\d+)", text)
    prog = f"translated through printed p. {m[-1]}" if m else "English text available (no progress mark)"
    if "is COMPLETE" in text[-3000:]:
        prog = "complete"
    sk = re.findall(r"^## .*?S[ūu]kta (\d+)(?: \(Ma[ṇn][ḍd]ala (\d+)\))?", text, re.M | re.I)
    span = ""
    if sk:
        span = f"Sūktas {sk[0][0]}–{sk[-1][0]}"
        mand = sorted({x[1] for x in sk if x[1]}, key=int)
        if mand:
            span += f" · Maṇḍala {mand[0]}" + (f"–{mand[-1]}" if mand[-1] != mand[0] else "")
    return prog, span

def build_vol(n, out):
    f = ROOT / f"vol{n}" / f"Rigveda_Samhita_Vol{n}_English_Translation.md"
    if not f.exists():
        return None
    text = f.read_text(encoding="utf-8")
    prog, span = vol_info(n, text)
    secs = [s for s in split_sections(text) if "".join(s["lines"]).strip()]
    d = out / f"v{n}"
    d.mkdir(parents=True, exist_ok=True)
    index = []
    for i, s in enumerate(secs):
        s["file"] = f"s{i:03d}.html"
    for i, s in enumerate(secs):
        body = md.render("\n".join(s["lines"]))
        crumbs = (f'<p class="crumbs"><a href="../index.html">Home</a> › '
                  f'<a href="index.html">Volume {n}</a></p>')
        prev = (f'<a href="{secs[i-1]["file"]}">← {html.escape(secs[i-1]["title"][:60])}</a>'
                if i else "<span></span>")
        nxt = (f'<a href="{secs[i+1]["file"]}">{html.escape(secs[i+1]["title"][:60])} →</a>'
               if i + 1 < len(secs) else "<span></span>")
        nav = f'<nav class="pn">{prev}{nxt}</nav>'
        (d / s["file"]).write_text(
            page(f'{s["title"]} · Vol {n}', f'<h1>{html.escape(s["title"])}</h1>{body}{nav}', "../", crumbs),
            encoding="utf-8")
        index.append({"v": n, "t": s["title"], "u": f"v{n}/{s['file']}"})
    toc = "".join(f'<li><a href="{s["file"]}">{html.escape(s["title"])}</a></li>' for s in secs)
    head = (f'<h1>Volume {n}</h1><p class="mut">{html.escape(span)}'
            f'{" · " if span else ""}{html.escape(prog)} · {len(secs)} sections</p>')
    (d / "index.html").write_text(
        page(f"Volume {n}", head + f'<ul class="toc">{toc}</ul>', "../",
             '<p class="crumbs"><a href="../index.html">Home</a></p>'), encoding="utf-8")
    return {"n": n, "span": span, "prog": prog, "sections": len(secs), "idx": index}

def build_shell(out):
    """Site frame only: no translation text, no section titles, no search."""
    cards = []
    for n in range(1, 31):
        f = ROOT / f"vol{n}" / f"Rigveda_Samhita_Vol{n}_English_Translation.md"
        if not f.exists():
            continue
        with f.open(encoding="utf-8") as fh:
            head = "".join(l for l in fh if l.startswith("## "))
        sk = re.findall(r"S[ūu]kta (\d+)(?: \(Ma[ṇn][ḍd]ala (\d+)\))?", head, re.I)
        span = f"Sūktas {sk[0][0]}–{sk[-1][0]}" if sk else ""
        cards.append(f'<li><div class="card"><b>Volume {n}</b><span class="mut">{html.escape(span)}'
                     f'{"<br>" if span else ""}Coming soon</span></div></li>')
    home = ("<h1>Ṛgveda Saṃhitā — English translation</h1>"
            "<p>An English translation of the Ṛgveda-saṃhitā, made from the 1949–52 Kannada edition "
            "(Sāyaṇa’s bhāṣya with H. P. Venkata Rao’s Kannada commentary), in 30 volumes.</p>"
            "<p>The translation is not yet published. This site will carry it volume by volume.</p>"
            f'<ul class="grid">{"".join(cards)}</ul>'
            '<p><a href="about.html">About the project</a></p>')
    about = ("<h1>About the project</h1>"
             "<p>The work translates the Ṛgveda-saṃhitā together with Sāyaṇa’s commentary and the Kannada "
             "commentary of H. P. Venkata Rao. Every Sanskrit citation is given in Devanagari, transliteration "
             "and English.</p><p>Publication details, rights and the release schedule will be added here.</p>")
    (out / "index.html").write_text(page("Ṛgveda Saṃhitā — English translation", home, "").replace(
        '<input id="q" type="search" placeholder="Search titles, press Enter" aria-label="Search">', ""), encoding="utf-8")
    (out / "about.html").write_text(page("About", about, "").replace(
        '<input id="q" type="search" placeholder="Search titles, press Enter" aria-label="Search">', ""), encoding="utf-8")
    print("shell built (no translation text):", out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vols", nargs="*", type=int)
    ap.add_argument("--with-content", action="store_true", help="include the translation text (default: shell only)")
    ap.add_argument("--out", default=str(ROOT / "site" / "dist"))
    a = ap.parse_args()
    out = Path(a.out)
    if not a.with_content:
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        build_shell(out)
        return
    vols = a.vols or list(range(1, 31))
    if not a.vols and out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True, exist_ok=True)
    infos, allidx = [], []
    for n in vols:
        t = time.time()
        r = build_vol(n, out)
        if r:
            infos.append(r); allidx += r["idx"]
            print(f"vol{n}: {r['sections']} sections, {r['prog']} ({time.time()-t:.0f}s)", flush=True)
    cards = "".join(
        f'<li><a href="v{i["n"]}/index.html"><b>Volume {i["n"]}</b>'
        f'<span class="mut">{html.escape(i["span"] or "")}<br>{html.escape(i["prog"])}</span></a></li>'
        for i in infos)
    home = ("<h1>Ṛgveda Saṃhitā — English translation</h1>"
            "<p>An English translation, made from the 1949–52 Kannada edition of the Ṛgveda-saṃhitā "
            "(Sāyaṇa’s bhāṣya with H. P. Venkata Rao’s Kannada commentary). "
            "Each citation of Sanskrit appears in Devanagari, transliteration and English.</p>"
            "<p class=\"mut\">Working draft: places that need the editor’s decision are marked <b>NOTE</b>.</p>"
            f'<ul class="grid">{cards}</ul>')
    (out / "index.html").write_text(page("Ṛgveda Saṃhitā — English translation", home, ""), encoding="utf-8")
    (out / "search.json").write_text(json.dumps(allidx, ensure_ascii=False), encoding="utf-8")
    sp = ('<h1>Search</h1><p class="mut">Searches section titles (preface, sūkta, ṛk headings) across all volumes.</p>'
          '<ul id="res"></ul><script>'
          'const nz=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();const q0=new URLSearchParams(location.search).get("q")||"";const q=nz(q0);'
          'document.getElementById("q").value=q0;'
          'fetch("search.json").then(r=>r.json()).then(d=>{const w=q.split(/\\s+/).filter(Boolean);'
          'const hit=d.filter(x=>w.every(k=>nz(x.t+" vol "+x.v).includes(k))).slice(0,300);'
          'document.getElementById("res").innerHTML=hit.length?hit.map(x=>`<li><a href="${x.u}">${x.t.replace(/</g,"&lt;")}</a> <span class=mut>Vol ${x.v}</span></li>`).join(""):"<li>No match.</li>";});'
          '</script>')
    (out / "search.html").write_text(page("Search", sp, ""), encoding="utf-8")
    print("done:", out)

if __name__ == "__main__":
    main()

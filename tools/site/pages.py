#!/usr/bin/env python3
"""Illustrated plates (inline SVG), the main menu and the static pages of the site.

Used by build_site_db.py. The plates are drawn here, not taken from anywhere: a yajña at dawn,
the pressing of Soma, Uṣas and the cows, a gurukula under a banyan. Colours come from tokens, so
each plate has a daylight and a night version that follow the page theme.
Nothing here is read from the volumes except the links (which need the sūkta map).
"""
import html

# ───────────────────────── gurukula text ─────────────────────────
# Taken from the Trust's own website (https://asn-vrt.in, read Dec 3 2026), in close paraphrase.
# Left empty where the site says nothing; the page then shows "to be added by the Trust".
# Not used on purpose: the phone number on the site (+91 98765 43210) looks like a placeholder, and
# the address is only "Vedic Heritage Village, India". The site does not mention this translation;
# that link rests on the editor's word.
TRUST_NAME = "Ananta Shiva Narayana Veda Research Trust"
TRUST_SHORT = "ASN VRT"
SCHOOL = "Ananta Vidyadayini Veda Shastra Patha Shala"
GURUKULA = {
    "about": ("The Patha Shala was founded over a century ago as a humble traditional gurukulam, dedicated to preserving the purest forms of Vedic chanting, Sanskrit literature and spiritual philosophy. "
              "It is now nurtured and managed by the " + TRUST_NAME + ".\n\n"
              "Generations of acharyas have kept an unbroken lineage of oral transmission here (the guru-śiṣya paramparā), with strict adherence to classical pronunciation (swara). "
              "The Trust is now bringing the same teaching to students around the world through live online classes."),
    "teaching": ("Veda Parayanam: the intonation, rhythm and phonetics (śikṣā) of the Vedas, taught by certified ghanapāṭhīs.\n\n"
                 "Sanskrit and Shastras: grammar (vyākaraṇa) and the reading of classical texts, poetry and the śāstras.\n\n"
                 "Upanishad Studies: guided, verse-by-verse study of the major Upaniṣads.\n\n"
                 "Nityakarma: daily duties for householders, including sandhyāvandanam, agnihotra and personal pūjā."),
    "visit": "Admissions: admissions@asn-vrt.in. Interested students can also register on the website, and the administration will reply with course schedules and admission details.",
    "support": "",
    "website": "https://asn-vrt.in",
}

NAV = [("Home", "index.html"), ("Read the volumes", "index.html#volumes"), ("Browse sūktas", "index.html#browse"),
       ("Topics", "topics.html"), ("Introductions", "introductions.html"), ("The Vedic world", "vedic-world.html"), ("How to read", "guide.html"),
       ("About the translation", "about.html"), ("The Gurukula", "gurukula.html")]

ART_CSS = """
:root{--sk1:#cdd9e8;--sk2:#f2dcb8;--sk3:#f6b968;--hill1:#a89aa6;--hill2:#7a6d7c;--sil:#34293a;--fire1:#ffe08a;--fire2:#ff9a2e;--fire3:#e2461c;
--sun:#fff3c8;--star:rgba(255,255,255,0);--soma:#7da24c;--soma2:#f0c14a;--cloth:#e9e1d0;--veil:rgba(243,244,241,.88)}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--sk1:#0a0e1c;--sk2:#2a2142;--sk3:#8a4430;--hill1:#1f1b33;--hill2:#14102a;--sil:#06070e;--sun:#f4be66;--star:rgba(255,255,255,.85);--soma:#5f8c3f;--soma2:#e0ad3a;--cloth:#c9c0ac;--veil:rgba(16,20,31,.85)}}
:root[data-theme="dark"]{--sk1:#0a0e1c;--sk2:#2a2142;--sk3:#8a4430;--hill1:#1f1b33;--hill2:#14102a;--sil:#06070e;--sun:#f4be66;--star:rgba(255,255,255,.85);--soma:#5f8c3f;--soma2:#e0ad3a;--cloth:#c9c0ac;--veil:rgba(16,20,31,.85)}
.art{display:block;width:100%;height:100%}
.s{fill:var(--sil)}
.sl{stroke:var(--sil);fill:none;stroke-linecap:round}
.banner{position:relative;width:100vw;margin-left:calc(50% - 50vw);height:clamp(250px,36vw,420px);overflow:hidden;border-bottom:1px solid var(--line)}
.banner .art{position:absolute;inset:0}
.banner::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--veil) 0%,var(--veil) 18%,transparent 58%);pointer-events:none}
.banner .bt{position:absolute;z-index:2;left:max(16px,calc(50vw - 37rem));bottom:clamp(1rem,4vw,2.4rem);right:16px}
.banner .bt .dv{text-shadow:0 1px 0 var(--bg)}
.plate{position:relative;height:clamp(200px,28vw,340px);overflow:hidden;border-radius:10px;border:1px solid var(--line);margin:1.2rem 0}
.cards3{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:1rem;padding:0;margin:0;list-style:none}
.cards3 a{display:block;text-decoration:none;color:var(--fg);background:var(--surface);border:1px solid var(--line);border-radius:10px;overflow:hidden;height:100%}
.cards3 a:hover{border-color:var(--acc)}
.cards3 .pic{height:11rem;overflow:hidden;border-bottom:1px solid var(--line)}
.cards3 .tx{padding:.9rem 1.1rem 1.1rem}
.cards3 b{font:400 1.2rem var(--f-disp);color:var(--acc);display:block;margin-bottom:.2rem}
.cards3 span{font:400 .95rem/1.5 var(--f-body);color:var(--mut)}
.menu{position:relative;font-family:var(--f-ui)}
.menu>summary{list-style:none;cursor:pointer;font:500 13px var(--f-ui);padding:.38rem .8rem;border:1px solid var(--line);border-radius:6px;background:var(--surface)}
.menu>summary::-webkit-details-marker{display:none}
.menu[open]>summary,.menu>summary:hover{border-color:var(--acc)}
.menu nav{position:absolute;right:0;top:100%;margin-top:.4rem;min-width:15rem;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:.4rem;box-shadow:0 8px 24px rgba(0,0,0,.18);z-index:20}
@media(max-width:700px){.menu{position:static}.bar{position:relative}.menu nav{left:16px;right:16px;top:auto;margin-top:.2rem}}
.menu nav a{display:block;padding:.5rem .7rem;border-radius:5px;text-decoration:none;color:var(--fg);font-size:14px}
.menu nav a:hover{background:var(--verse)}
.menu nav a.here{color:var(--acc);font-weight:600}
.inav{display:none;gap:.2rem;flex-wrap:wrap;font:500 13.5px var(--f-ui)}
.inav a{padding:.35rem .6rem;border-radius:5px;text-decoration:none;color:var(--fg)}
.inav a:hover{background:var(--verse)}
.inav a.here{color:var(--acc)}
@media(min-width:1060px){.inav{display:flex;margin-left:.6rem}.hasinav .menu{display:none}}
.prose{max-width:44rem}
.prose h2{font:400 1.6rem var(--f-disp);margin:2.4rem 0 .5rem}
.prose h3{font:400 1.2rem var(--f-disp);margin:1.6rem 0 .3rem;color:var(--acc)}
.gl{display:grid;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr));gap:.6rem 1.5rem;margin:1rem 0;padding:0;list-style:none;font-size:.95rem}
.gl li{border-left:2px solid var(--gold);padding-left:.8rem}
.gl b{font-family:var(--f-ui);font-size:13.5px}
.read{display:flex;flex-wrap:wrap;gap:.5rem;margin:.8rem 0 0}
.read a{font:500 13px var(--f-ui);padding:.4rem .8rem;border:1px solid var(--line);border-radius:6px;text-decoration:none;color:var(--fg);background:var(--surface)}
.read a:hover{border-color:var(--acc);color:var(--acc)}
.slot{border:1.5px dashed var(--line);border-radius:10px;padding:1rem 1.2rem;margin:1rem 0;background:var(--surface)}
.slot h3{margin:.1rem 0 .3rem}
.slot .todo{color:var(--mut);font:italic 400 .95rem var(--f-body)}
.chap{padding-top:.5rem}
.sizes p{margin:.5rem 0}
"""


def _defs(u):
    return (f'<defs><linearGradient id="sk{u}" x1="0" y1="0" x2="0" y2="1">'
            '<stop offset="0" style="stop-color:var(--sk1)"/><stop offset=".62" style="stop-color:var(--sk2)"/><stop offset="1" style="stop-color:var(--sk3)"/></linearGradient>'
            f'<radialGradient id="sn{u}"><stop offset="0" style="stop-color:var(--sun);stop-opacity:.9"/><stop offset="1" style="stop-color:var(--sun);stop-opacity:0"/></radialGradient>'
            f'<radialGradient id="fl{u}" cx=".5" cy=".75" r=".65"><stop offset="0" style="stop-color:var(--fire1)"/><stop offset=".55" style="stop-color:var(--fire2)"/><stop offset="1" style="stop-color:var(--fire3)"/></radialGradient>'
            f'<radialGradient id="gl{u}"><stop offset="0" style="stop-color:var(--fire2);stop-opacity:.6"/><stop offset="1" style="stop-color:var(--fire2);stop-opacity:0"/></radialGradient></defs>')


def _open(u, label):
    return (f'<svg class="art" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMax slice" role="img" aria-label="{html.escape(label)}" xmlns="http://www.w3.org/2000/svg">'
            + _defs(u) + f'<rect width="1200" height="420" fill="url(#sk{u})"/>')


def _stars():
    pts = [(80, 40), (170, 90), (260, 30), (330, 70), (420, 28), (510, 76), (600, 36), (690, 84), (760, 26), (850, 60), (940, 34), (1030, 82), (1110, 30), (1160, 70), (220, 140), (470, 130), (980, 120)]
    return '<g style="fill:var(--star)">' + "".join(f'<circle cx="{x}" cy="{y}" r="{1.3 if i % 3 else 2}"/>' for i, (x, y) in enumerate(pts)) + "</g>"


def seat(x, y, k=1.0, flip=1, arm=None):
    """Seated figure in silhouette; arm='up' raises the right arm."""
    arms = ('<path class="sl" stroke-width="5" d="M7 -38 L30 -66"/>' if arm == "up" else
            '<path class="sl" stroke-width="5" d="M-7 -37 Q-19 -22 -6 -11 M7 -37 Q19 -22 6 -11"/>')
    return (f'<g class="s" transform="translate({x} {y}) scale({k * flip} {k})"><circle cx="0" cy="-53" r="9"/><circle cx="-2" cy="-63" r="4.5"/>'
            '<path d="M-12 0 C-13 -22 -10 -38 -5 -44 H5 C10 -38 13 -22 12 0Z"/><ellipse cx="0" cy="2" rx="25" ry="7"/>' + arms + '</g>')


def stand(x, y, k=1.0, flip=1, arm=None):
    a = '<path class="sl" stroke-width="5" d="M6 -64 L44 -52"/>' if arm == "pour" else '<path class="sl" stroke-width="5" d="M-6 -62 Q-14 -40 -3 -30 M6 -62 Q14 -40 3 -30"/>'
    return (f'<g class="s" transform="translate({x} {y}) scale({k * flip} {k})"><circle cx="0" cy="-86" r="9"/><circle cx="-2" cy="-96" r="4.5"/>'
            '<path d="M-11 0 L-9 -68 Q0 -76 9 -68 L11 0Z"/>' + a + '</g>')


def cow(x, y, k=1.0, flip=1):
    return (f'<g class="s" transform="translate({x} {y}) scale({k * flip} {k})"><ellipse cx="0" cy="-26" rx="30" ry="14"/><ellipse cx="-14" cy="-38" rx="11" ry="8"/>'
            '<rect x="-27" y="-18" width="5" height="18"/><rect x="-14" y="-18" width="5" height="18"/><rect x="9" y="-18" width="5" height="18"/><rect x="22" y="-18" width="5" height="18"/>'
            '<path d="M26 -30 Q40 -26 38 -8" fill="none" stroke-width="3" style="stroke:var(--sil)"/>'
            '<rect x="-48" y="-40" width="26" height="12" rx="6" transform="rotate(18 -35 -34)"/><path class="sl" stroke-width="3" d="M-47 -42 q-5 -8 0 -12 M-41 -45 q0 -9 6 -10"/></g>')


def flame(x, y, k=1.0, u=""):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M0 0 C-17 -8 -15 -30 -2 -56 C2 -38 18 -30 14 -10 C12 -3 5 0 0 0Z" fill="url(#fl{u})"/>'
            '<path d="M0 0 C-8 -4 -7 -16 0 -28 C3 -18 9 -14 7 -6 C5 -2 2 0 0 0Z" style="fill:var(--fire1)"/></g>')


def tree(x, y, k=1.0):
    return (f'<g class="s" transform="translate({x} {y}) scale({k})"><rect x="-5" y="-70" width="10" height="70"/>'
            '<ellipse cx="0" cy="-110" rx="48" ry="40"/><ellipse cx="-34" cy="-86" rx="30" ry="24"/><ellipse cx="34" cy="-88" rx="32" ry="26"/></g>')


# ───────────────────────── the plates ─────────────────────────
def plate_yajna(u="y"):
    cx = 790
    s = _open(u, "A yajña at dawn: priests around the sacrificial fire on the vedi")
    s += _stars()
    s += f'<circle cx="330" cy="316" r="190" fill="url(#sn{u})"/><circle cx="330" cy="318" r="46" style="fill:var(--sun)"/>'
    s += '<path d="M0 330 C150 272 280 304 420 290 S680 252 820 292 S1060 300 1200 268 V420 H0Z" style="fill:var(--hill1)"/>'
    s += '<path d="M0 362 C200 326 380 348 560 334 S900 316 1200 344 V420 H0Z" style="fill:var(--hill2)"/>'
    s += '<path class="s" d="M0 376 H1200 V420 H0Z"/>' + tree(90, 378, 1.1) + tree(1120, 378, 1.25)
    s += f'<circle cx="{cx}" cy="338" r="170" fill="url(#gl{u})"/>'
    s += f'<path d="M{cx - 20} 270 C{cx - 52} 232 {cx + 28} 210 {cx - 14} 160 S{cx + 26} 90 {cx - 16} 30" class="sl" stroke-width="9" style="opacity:.2"/>'
    s += f'<path class="s" d="M{cx - 150} 376 L{cx - 112} 352 H{cx + 112} L{cx + 150} 376Z"/><rect class="s" x="{cx - 34}" y="338" width="68" height="16"/>'
    s += flame(cx, 342, 1.15, u) + flame(cx - 18, 342, .72, u) + flame(cx + 19, 342, .8, u)
    s += f'<rect class="s" x="{cx + 238}" y="258" width="7" height="120"/><path class="s" d="M{cx + 232} 258 h19 l-9.5 -14z"/>'
    s += seat(cx - 98, 366, .95) + seat(cx - 64, 368, .85) + seat(cx + 74, 368, .9, -1) + seat(cx + 112, 366, .98, -1)
    s += stand(cx - 176, 378, 1.0, 1, "pour")
    s += f'<path d="M{cx - 128} 332 Q{cx - 100} 330 {cx - 52} 340" style="stroke:var(--fire1)" fill="none" stroke-width="2.5"/>'
    s += "".join(f'<path class="sl" stroke-width="2" d="M{x} 380 l-3 -12 M{x + 4} 380 l1 -14 M{x + 8} 380 l4 -11"/>' for x in range(cx - 140, cx + 150, 30))
    return s + "</svg>"


def plate_soma(u="m"):
    s = _open(u, "Soma pressed with stones on a board, the juice strained through a woollen filter into a wooden vat")
    s += _stars()
    s += f'<circle cx="250" cy="150" r="150" fill="url(#sn{u})"/><circle cx="250" cy="150" r="40" style="fill:var(--sun)"/>'
    s += '<path d="M0 310 L110 196 L178 252 L292 140 L410 268 L510 206 L632 282 L756 172 L900 270 L1020 204 L1200 292 V420 H0Z" style="fill:var(--hill1)"/>'
    s += '<path d="M0 346 L130 276 L250 330 L400 262 L560 336 L720 286 L900 338 L1060 282 L1200 336 V420 H0Z" style="fill:var(--hill2)"/>'
    s += '<path class="s" d="M0 374 H1200 V420 H0Z"/>'
    # cart with stalks, left
    s += ('<g class="s"><rect x="90" y="330" width="130" height="10" rx="3"/><circle cx="118" cy="352" r="22"/><circle cx="196" cy="352" r="22"/><rect x="220" y="338" width="70" height="4"/></g>'
          '<g style="fill:var(--bg)"><circle cx="118" cy="352" r="16"/><circle cx="196" cy="352" r="16"/></g><g class="s"><circle cx="118" cy="352" r="4"/><circle cx="196" cy="352" r="4"/></g>'
          '<g style="stroke:var(--soma)" stroke-width="5" stroke-linecap="round"><path d="M100 330 l30 -34 M116 330 l30 -38 M134 330 l24 -32 M152 330 l30 -36 M170 330 l22 -30 M186 330 l30 -34"/></g>')
    # pressing board with stalks and priests
    s += '<rect class="s" x="470" y="352" width="260" height="14" rx="3"/><rect class="s" x="490" y="366" width="14" height="12"/><rect class="s" x="696" y="366" width="14" height="12"/>'
    s += '<g style="stroke:var(--soma)" stroke-width="5" stroke-linecap="round"><path d="M520 350 l40 -2 M530 344 l44 2 M600 350 l38 -3 M610 345 l40 2"/></g>'
    s += seat(440, 372, 1.0, 1, "up") + seat(760, 372, 1.0, -1, "up")
    s += '<g class="s"><circle cx="470" cy="304" r="9"/><circle cx="730" cy="304" r="9"/></g>'
    # filter over the vat
    s += ('<path d="M720 352 Q770 356 800 326" fill="none" stroke-width="6" stroke-linecap="round" style="stroke:var(--cloth)"/>'
          '<path class="s" d="M780 378 V334 Q780 324 792 324 H880 Q892 324 892 334 V378Z"/>'
          '<path d="M800 326 V356" stroke-width="3.5" style="stroke:var(--soma2)"/><path d="M820 326 V356" stroke-width="2.5" style="stroke:var(--soma2)"/>'
          '<ellipse cx="836" cy="324" rx="48" ry="6" style="fill:var(--soma2);opacity:.8"/>')
    # cups
    s += "".join(f'<path class="s" d="M{x} 378 l4 -14 h16 l4 14z"/>' for x in (930, 962, 994, 1026, 1058))
    s += tree(1140, 380, 1.1)
    return s + "</svg>"


def plate_usas(u="u"):
    s = _open(u, "Dawn over the hills, a herd of cows crossing in the first light")
    s += _stars()
    s += "".join(f'<path d="M600 322 L{600 + 760 * __import__("math").cos(a)} {322 - 760 * __import__("math").sin(a)}" stroke-width="22" style="stroke:var(--sun);opacity:.07"/>' for a in [i * .2 + .1 for i in range(15)])
    s += f'<circle cx="600" cy="322" r="230" fill="url(#sn{u})"/><circle cx="600" cy="326" r="66" style="fill:var(--sun)"/>'
    s += '<path d="M0 312 C150 276 290 298 430 288 S760 270 900 296 S1100 286 1200 276 V420 H0Z" style="fill:var(--hill1)"/>'
    s += '<path d="M0 352 C200 322 420 346 620 336 S980 322 1200 344 V420 H0Z" style="fill:var(--hill2)"/>'
    s += '<path class="s" d="M0 372 C240 358 480 380 700 368 S1020 360 1200 372 V420 H0Z"/>'
    for i, (x, y, k) in enumerate([(130, 372, 1.1), (230, 374, 1.0), (330, 372, 1.15), (440, 376, .95), (900, 372, 1.05), (1000, 374, 1.15), (1090, 372, 1.0)]):
        s += cow(x, y, k, -1 if x > 600 else 1)
    s += stand(560, 378, .9, 1) + '<path class="sl" stroke-width="3" d="M600 318 V380"/>'
    s += tree(60, 380, 1.0) + tree(1150, 380, 1.15)
    return s + "</svg>"


def plate_guru(u="g"):
    s = _open(u, "A gurukula: a teacher and students seated under a banyan tree beside a thatched hut")
    s += f'<circle cx="260" cy="300" r="170" fill="url(#sn{u})"/><circle cx="260" cy="304" r="42" style="fill:var(--sun)"/>' + _stars()
    s += '<path d="M0 330 C150 280 300 306 460 290 S760 262 920 296 S1100 292 1200 270 V420 H0Z" style="fill:var(--hill1)"/>'
    s += '<path d="M0 360 C240 330 460 352 700 340 S1000 332 1200 348 V420 H0Z" style="fill:var(--hill2)"/>'
    s += '<path class="s" d="M0 378 H1200 V420 H0Z"/>'
    # banyan
    s += ('<g class="s"><rect x="772" y="190" width="26" height="190"/><ellipse cx="785" cy="150" rx="200" ry="82"/><ellipse cx="640" cy="196" rx="110" ry="50"/><ellipse cx="940" cy="196" rx="116" ry="52"/></g>'
          '<g class="sl" stroke-width="4"><path d="M650 220 V378 M690 236 V378 M880 238 V378 M930 224 V378"/></g>')
    # hut
    s += ('<g class="s"><rect x="150" y="320" width="120" height="58"/><path d="M130 322 L210 252 L290 322Z"/></g>'
          '<rect x="190" y="340" width="40" height="38" style="fill:var(--fire2);opacity:.85"/>')
    # circle of teaching under the tree
    s += f'<ellipse cx="790" cy="378" rx="190" ry="14" style="fill:var(--sil);opacity:.35"/>'
    s += seat(790, 376, 1.12)
    for x, fl in [(690, 1), (726, 1), (858, -1), (894, -1)]:
        s += seat(x, 380, .9, fl)
    s += '<circle cx="790" cy="372" r="70" fill="url(#gl%s)"/>' % u + flame(790, 376, .35, u)
    s += cow(450, 378, .9, 1) + tree(1130, 380, 1.1)
    return s + "</svg>"


def art_box(fn, cls="pic", u="x"):
    return f'<div class="{cls}">{fn(u)}</div>'


# ───────────────────────── menu ─────────────────────────
def nav_html(base, here=""):
    links = "".join(f'<a href="{base}{u}"{" class=\"here\"" if u == here else ""}>{html.escape(t)}</a>' for t, u in NAV)
    return links


# ───────────────────────── static pages ─────────────────────────
def _hymn(smap, m, s, rk=None):
    h = smap.get(m, {}).get(s)
    if not h:
        return None
    return f'v{h[0]}/index.html#s{h[1]}' + (f"r{rk}" if rk else "")


def _links(smap, items):
    out = ""
    for label, m, s, rk in items:
        u = _hymn(smap, m, s, rk)
        if u:
            out += f'<a href="{u}">{html.escape(label)}</a>'
    return f'<div class="read">{out}</div>' if out else ""


def vedic_world(smap):
    return (
        '<div class="banner" style="height:clamp(220px,30vw,360px)">' + plate_yajna("vw") + '</div>'
        '<div class="wrap"><main class="prose" style="max-width:46rem;margin:0;padding-top:1.6rem">'
        '<h1 style="font:400 clamp(1.8rem,5vw,2.6rem) var(--f-disp);margin:.2rem 0">The Vedic world behind the verses</h1>'
        '<p class="mut" style="font-size:1.1rem">The hymns of the Ṛgveda were made to be recited at the sacrifice. Three scenes help to read them: the fire, the pressing of Soma, and the dawn that begins the day.</p>'
        '<section class="chap" id="yajna"><h2>Yajña: the offering made together</h2>'
        '<div class="plate">' + plate_yajna("a") + '</div>'
        '<p>A <i>yajña</i> is an offering made as a shared act. In the Ṛgveda the offering goes through <b>Agni</b>, the fire, who carries it to the gods and brings the gods to the place of sacrifice. '
        'The ground is prepared as a <i>vedi</i>, strewn with <i>barhis</i> grass where the gods are invited to sit, with the fire at its centre. Butter (<i>ghṛta</i>) is poured into the flames from a ladle (<i>sruc</i>).</p>'
        '<p>Several priests share the work. The <i>hotṛ</i> invokes the gods with the verses of this Saṃhitā. The <i>adhvaryu</i> performs the actions and handles the vessels. The <i>udgātṛ</i> sings. The <i>brahman</i> watches over the whole rite. '
        'A verse in Maṇḍala 10 names these four.</p>'
        '<p>The very first verse of the Saṃhitā praises Agni as the <i>purohita</i>, the priest placed in front of the sacrifice, and as its <i>hotṛ</i>. '
        'In this edition, Sāyaṇa’s commentary states for each sūkta how it was applied in the ritual, which is called its <i>viniyoga</i>.</p>'
        + _links(smap, [("Agni, the first sūkta (RV 1.1)", 1, 1, 1), ("The four priests (RV 10.71)", 10, 71, 11), ("The sacrifice as the origin of the world (RV 10.90)", 10, 90, None)]) + '</section>'
        '<section class="chap" id="soma"><h2>Soma: pressing, straining, offering</h2>'
        '<div class="plate">' + plate_soma("b") + '</div>'
        '<p>Soma is both a plant and a god. The stalks were pressed with stones (<i>grāvan</i>, <i>adri</i>) on a board or hide. The juice was passed through a filter of sheep’s wool (<i>pavitra</i>) into wooden vats (<i>droṇa</i>), mixed with water and milk, '
        'and offered in cups (<i>camasa</i>) to Indra and other gods. Which plant it was is still debated; scholars have not agreed on an identification.</p>'
        '<p>Maṇḍala 9 is made up entirely of hymns to <b>Soma Pavamāna</b>, “Soma who is being purified”. They follow the juice from the stones, through the strainer, to the vat, and turn each step into praise.</p>'
        + _links(smap, [("Soma Pavamāna, the first sūkta of Maṇḍala 9 (RV 9.1)", 9, 1, None), ("Indra and Soma (RV 6.44)", 6, 44, None)]) + '</section>'
        '<section class="chap" id="usas"><h2>Uṣas and the sacrificial day</h2>'
        '<div class="plate">' + plate_usas("c") + '</div>'
        '<p>The sacrificial day begins before sunrise. <b>Uṣas</b>, the dawn, is among the most praised goddesses of the Ṛgveda. Her hymns greet her coming with light, with bright ruddy cows as a picture of her rays, '
        'and with the waking of the people and of the priests who must kindle the fire.</p>'
        '<p>Soma was pressed three times in the day: at dawn (<i>prātaḥsavana</i>), at midday (<i>mādhyandina savana</i>) and in the evening (<i>tṛtīya savana</i>). Different gods and metres belong to each pressing, '
        'and the commentary often says at which of them a sūkta was used.</p>'
        + _links(smap, [("Uṣas, the dawn (RV 1.113)", 1, 113, None), ("The Sāvitrī verse (RV 3.62.10)", 3, 62, 10)]) + '</section>'
        '<section class="chap"><h2>Words to know</h2><ul class="gl">'
        '<li><b>yajña</b><br>an offering made as a shared rite</li><li><b>vedi</b><br>the prepared altar ground</li><li><b>barhis</b><br>sacred grass strewn for the gods</li>'
        '<li><b>sruc</b><br>the ladle that pours butter into the fire</li><li><b>hotṛ, adhvaryu, udgātṛ, brahman</b><br>the four chief priests</li><li><b>grāvan, adri</b><br>the pressing stones</li>'
        '<li><b>pavitra</b><br>the woollen filter for the juice</li><li><b>camasa</b><br>the cup from which Soma is offered</li><li><b>viniyoga</b><br>the application of a hymn in the ritual</li></ul></section>'
        '<p class="mut" style="font-size:.9rem;margin-top:2rem">The pictures on these pages are drawn for this site as simple scenes. They are not copies of any ancient image.</p>'
        '</main></div>')


def guide():
    return ('<div class="wrap"><main class="prose" style="margin:0;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0">How to read this edition</h1>'
            '<h2>Finding your place</h2><p>The thirty volumes follow the print edition. Each volume is one page that shows one sūkta at a time. Use the list on the left (or the list at the top on a phone) to choose a sūkta. '
            'The <b>Previous</b> and <b>Next</b> buttons at the foot of the page, and the left and right arrow keys, move to the neighbouring sūkta. Every Ṛk has an address such as RV 3.62.10, and a chip under the sūkta’s title jumps to it. '
            'On the home page, “Go to” opens any sūkta by its maṇḍala and number.</p>'
            '<h2>What is under each Ṛk</h2><p>Each Ṛk is laid out in the same order: the verse (Saṃhitā) and the word-separated text (Pada) in Devanagari with transliteration; the Sanskrit commentary of Sāyaṇa, closed until you click it, with an English gist; '
            'the meaning of each word; the sense of the verse in plain English; the English translation printed in the edition; and special notes where the edition gives them.</p>'
            '<h2>Reading options</h2><p>The <b>Reading options</b> button changes the text size and the theme, and can hide the Devanagari verses, the transliteration or the Sāyaṇa blocks. Your choices are remembered on this device.</p>'
            '<h2>Search</h2><p>Search finds every Ṛk or section that contains all the words you type, ignoring capitals and accents. Put a phrase in quotes to find it as a phrase. Searching for <i>indra</i> also finds the edition’s spelling <i>iṃdra</i>. When you open a result, the words you searched for are highlighted.</p>'
            '<h2>Marks you may meet</h2><p><mark class="note">NOTE</mark> marks a part where the editor still has a question. Older volumes also carry the translator’s remarks in brackets; these are hidden unless you turn them on under Reading options.</p>'
            '</main></div>')


def about():
    return ('<div class="wrap"><main class="prose" style="margin:0;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0">About the translation</h1>'
            '<p>This is an English translation of the Ṛgveda-saṃhitā, made from the Kannada edition published in 1949–52. That edition gives the text of every sūkta with Sāyaṇa’s Sanskrit commentary and the Kannada commentary of H. P. Venkata Rao. '
            'The English follows the edition’s plan: for each Ṛk, the verse, the commentary, the meaning of the words and the sense of the verse.</p>'
            '<h2>How it is made</h2><p>The work is done volume by volume. The Sanskrit verses and commentary are carried over from the source texts by script, so that no Sanskrit is retyped. The English is the translation. '
            'Checks run after every stretch of pages, and each correction to earlier text is logged.</p>'
            '<h2>The thirty volumes</h2><p>The print edition has thirty volumes covering the ten maṇḍalas: Volumes 1 to 14 for Maṇḍala 1 and the start of Maṇḍala 2, then Volumes 14 to 30 for the rest. The home page lists each volume with the sūktas it contains.</p>'
            '<h2>Status</h2><p>This site is a working draft for review. Places that need the editor’s decision are marked, and some older volumes still carry the translator’s remarks. Publication details, rights and release dates will be added here when they are settled.</p>'
            '<h2>The Gurukula</h2><p>The work is carried out under the care of the gurukula run by the ' + html.escape(TRUST_NAME) + '. <a href="gurukula.html">Read about the Gurukula</a>.</p>'
            '</main></div>')


def gurukula():
    def slot(title, key, hint):
        t = (GURUKULA.get(key) or "").strip()
        body = "".join(f"<p>{html.escape(p)}</p>" for p in t.split("\n\n")) if t else f'<p class="todo">To be added by the Trust: {html.escape(hint)}</p>'
        return f'<div class="slot"><h3>{html.escape(title)}</h3>{body}</div>'
    web = GURUKULA.get("website", "").strip()
    link = f'<p><a class="btn1" style="display:inline-block;text-decoration:none;padding:.55rem 1rem;border-radius:6px;background:var(--acc);color:var(--bg);font:600 14px var(--f-ui)" href="{html.escape(web)}">Visit the Trust’s website</a></p>' if web else ""
    return ('<div class="banner" style="height:clamp(220px,30vw,360px)">' + plate_guru("gk") + '</div>'
            '<div class="wrap"><main class="prose" style="margin:0;padding-top:1.6rem">'
            '<p class="mut" style="font:600 12px var(--f-ui);letter-spacing:.1em;text-transform:uppercase;margin:0">The gurukula behind this translation</p>'
            f'<h1 style="font:400 clamp(1.8rem,5vw,2.6rem) var(--f-disp);margin:.2rem 0 .6rem">{html.escape(TRUST_NAME)} ({html.escape(TRUST_SHORT)})</h1>'
            f'<p style="font-size:1.1rem">This translation of the Ṛgveda-saṃhitā is the work of the gurukula run by the {html.escape(TRUST_NAME)}: the {html.escape(SCHOOL)}. '
            'In the gurukula tradition the Veda is learnt by living and studying with a teacher; this edition is part of the same effort to keep the text alive and readable.</p>'
            + link
            + slot("About the gurukula", "about", "who the Trust and its teachers are, how the gurukula began, and its aim.")
            + slot("Teaching and students", "teaching", "what is taught, and who studies here.")
            + slot("Visit and contact", "visit", "the place, how to visit, and how to reach the Trust.")
            + slot("Support the work", "support", "how readers can support the gurukula and the translation.")
            + '</main></div>')

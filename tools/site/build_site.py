#!/usr/bin/env python3
"""Website for the English translation of all volumes (private review build).

    python3 tools/site/build_site.py [--out site/review] [N ...]
    python3 tools/site/build_site.py --shell [--out site/shell]     # no translation text

Reads volN/Rigveda_Samhita_VolN_English_Translation.md (never writes into it) and
writes, per volume, one reading page (v N/index.html: one sūkta shown at a time,
hash routing #sNN / #sNNrK) and a plain-text file for search (vN/text.json),
plus index.html (home, browse by maṇḍala/sūkta), search.html and thumb.png source
(cover.html). Limits of the host (artifact): <=511 files, <=16 MB per page.
"""
import argparse, html, json, re, time, unicodedata
from pathlib import Path
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[2]
md = MarkdownIt("commonmark", {"html": False}).enable("table")

DEV = re.compile(r"[ऀ-ॿ]")
KAN = re.compile(r"[ಀ-೿]")
SK_RE = re.compile(r"S[ūu]kta\s+(\d+)", re.I)
MAN_RE = re.compile(r"Ma[ṇn][ḍd]ala\s+(\d+)", re.I)
PP_RE = re.compile(r"^(printed\s+)?(pp?\.|pages?)\s", re.I)
RK_RE = re.compile(r"^(?:Ṛk|Rik|Ṛc|Rk)\s+(\d+)", re.I)
EXPECTED = {1: 191, 2: 43, 3: 62, 4: 58, 5: 87, 6: 75, 7: 104, 8: 103, 9: 114, 10: 191}

FONTS = ("https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Literata:ital,opsz,wght@"
         "0,7..72,400..700;1,7..72,400..600&family=Marcellus&family=Noto+Serif+Devanagari:wght@400;600"
         "&family=Noto+Serif+Kannada:wght@400;600&display=swap")

# ───────────────────────── style ─────────────────────────
CSS = r"""
/* Layout: slim top bar, left sūkta list, one centred reading column; verse blocks set apart as panels. */
:root{--bg:#f3f4f1;--surface:#fbfbf9;--fg:#1b2133;--mut:#5d6475;--acc:#0e6a73;--gold:#a06d14;--line:#d8dbd6;
--verse:#ecefe8;--note-bg:#fde9b8;--note-fg:#5a3b00;--q:#b4400b;--hl:#ffe08a;--size:19px;
--f-disp:'Marcellus','Literata',Georgia,serif;--f-body:'Literata','Noto Serif Devanagari','Noto Serif Kannada',Georgia,serif;
--f-dev:'Noto Serif Devanagari','Literata','Noto Serif Kannada',serif;--f-ui:'Inter',system-ui,-apple-system,'Segoe UI',sans-serif}
@media(prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#10141f;--surface:#171c2b;--fg:#e4e6ee;--mut:#9aa1b5;--acc:#62c6ce;--gold:#e0b04c;--line:#2a3146;--verse:#1a2033;--note-bg:#4a3a14;--note-fg:#ffe3a0;--q:#fb9b6a;--hl:#6b5a14;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#10141f;--surface:#171c2b;--fg:#e4e6ee;--mut:#9aa1b5;--acc:#62c6ce;--gold:#e0b04c;--line:#2a3146;--verse:#1a2033;--note-bg:#4a3a14;--note-fg:#ffe3a0;--q:#fb9b6a;--hl:#6b5a14;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:400 var(--size)/1.72 var(--f-body);
padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
a{color:var(--acc)}
.bar{display:flex;align-items:center;gap:.8rem;flex-wrap:wrap;padding-block:.65rem;border-bottom:1px solid var(--line);font-family:var(--f-ui);font-size:14px;
position:sticky;top:env(safe-area-inset-top,0px);background:var(--bg);z-index:5}
.brand{font:400 1.15rem var(--f-disp);color:var(--fg);text-decoration:none;letter-spacing:.01em}
.brand small{font:400 .75rem var(--f-ui);color:var(--mut);margin-left:.5rem;letter-spacing:.04em}
.bar form{margin-left:auto;display:flex;gap:.4rem;min-width:0}
.bar input,.field{font:inherit;font-family:var(--f-ui);font-size:14px;padding:.35rem .6rem;border:1px solid var(--line);border-radius:6px;background:var(--surface);color:var(--fg);min-width:0}
.bar input[type=search]{width:min(60vw,15rem)}
button,.btn{font:500 13px var(--f-ui);padding:.38rem .7rem;border:1px solid var(--line);border-radius:6px;background:var(--surface);color:var(--fg);cursor:pointer}
button:hover,.btn:hover{border-color:var(--acc)}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
#opts{position:absolute;right:0;top:100%;margin-top:.4rem;background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:.8rem 1rem;width:17rem;font-size:13px;box-shadow:0 8px 24px rgba(0,0,0,.18)}
#opts label{display:flex;gap:.5rem;align-items:center;padding:.18rem 0}
#opts .row{display:flex;gap:.4rem;align-items:center;padding:.25rem 0}
.optw{position:relative}
.wrap{max-width:74rem;margin:0 auto}
.layout{display:grid;grid-template-columns:18rem minmax(0,1fr);gap:2.2rem;align-items:start}
aside.side{position:sticky;top:3.6rem;max-height:calc(100vh - 4rem);overflow:auto;padding:1rem 0 2rem;font:400 13.5px/1.35 var(--f-ui)}
aside.side a{display:block;padding:.28rem .5rem;border-radius:5px;text-decoration:none;color:var(--fg)}
aside.side a:hover{background:var(--verse)}
aside.side a.cur{background:var(--verse);color:var(--acc);font-weight:600}
aside.side .vh{font:400 1.05rem var(--f-disp);margin:0 0 .5rem}
aside.side summary{cursor:pointer;font-weight:600;padding:.3rem 0}
main{min-width:0;max-width:44rem;padding-block:1.4rem 4rem;overflow-wrap:anywhere}
h1,h2,h3,h4,h5{font-family:var(--f-disp);font-weight:400;line-height:1.25;text-wrap:balance}
.sec,.sec h4[id]{scroll-margin-top:4.6rem}
.sec h2{font-size:1.75rem;margin:.2rem 0 .4rem}
.sec h3,.sec h4{font-size:1.25rem;margin:1.8rem 0 .5rem}
.sec h4{color:var(--gold);padding-top:.6rem;border-top:1px solid var(--line);font-size:1.35rem}
.sec h5,.sec h6{font:600 .78rem var(--f-ui);letter-spacing:.09em;text-transform:uppercase;color:var(--mut);margin:1.5rem 0 .4rem}
.sec h5 *,.sec h6 *{font-family:inherit}
.sec h3.pp{font:500 .72rem var(--f-ui);letter-spacing:.08em;text-transform:uppercase;color:var(--mut);display:flex;align-items:center;gap:.7rem;margin:2.2rem 0 .8rem}
.sec h3.pp::after{content:"";flex:1;border-top:1px solid var(--line)}
.crumbs{font:400 13px var(--f-ui);color:var(--mut)}
.rks{display:flex;flex-wrap:wrap;gap:.35rem;margin:.6rem 0 1.4rem;font:500 12.5px var(--f-ui)}
.rks a{padding:.15rem .55rem;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:var(--fg)}
.rks a:hover{border-color:var(--acc);color:var(--acc)}
blockquote{margin:1rem 0;padding:0}
blockquote.bq{background:var(--verse);border-radius:6px;padding:.9rem 1.2rem;border-left:3px solid var(--gold)}
blockquote.bq p{margin:0}
blockquote.dev{font-family:var(--f-dev);font-size:1.18em;line-height:1.95}
blockquote.dev.bhashya{font-size:1em;line-height:1.85;border-left-color:var(--line);max-height:6.8rem;overflow:hidden;position:relative;cursor:pointer}
blockquote.dev.bhashya::before{content:"Sāyaṇa-bhāṣya · click to read";display:block;font:600 .7rem var(--f-ui);letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin-bottom:.4rem}
blockquote.dev.bhashya:not(.open)::after{content:"";position:absolute;inset:auto 0 0 0;height:2.6rem;background:linear-gradient(transparent,var(--verse))}
blockquote.dev.bhashya.open{max-height:none}
blockquote.dev.bhashya.open::before{content:"Sāyaṇa-bhāṣya"}
blockquote.iast{background:none;border-left:3px solid var(--line);color:var(--mut);padding:.2rem 1.2rem;margin-top:-.4rem;font-size:.95em}
p.remark,span.remark{color:var(--mut);font-size:.82em;font-family:var(--f-ui);font-style:normal}
p.remark{border-left:2px dotted var(--line);padding-left:.7rem}
span.remark{font-style:italic}
.hide-remarks .remark{display:none}
.hide-iast blockquote.iast{display:none}
.hide-dev blockquote.dev.verse,.hide-dev blockquote.dev.samhita,.hide-dev blockquote.dev.pada{display:none}
.hide-bhashya blockquote.bhashya{display:none}
mark.note{background:var(--note-bg);color:var(--note-fg);padding:0 .3em;border-radius:3px;font:600 .72em var(--f-ui);letter-spacing:.05em}
mark.q{background:none;color:var(--q);font-weight:600}
.hide-notes mark.note{background:none;color:inherit;font:inherit;padding:0}
mark.hl{background:var(--hl);color:inherit;border-radius:2px}
table{border-collapse:collapse;font-size:.92em}
.tw{overflow-x:auto;margin:1rem 0}
td,th{border:1px solid var(--line);padding:.3rem .55rem;vertical-align:top}
ul,ol{padding-left:1.3rem}
.pn{display:flex;justify-content:space-between;gap:1rem;margin-top:3rem;padding-top:1rem;border-top:1px solid var(--line);font:500 14px var(--f-ui)}
.pn a{text-decoration:none;max-width:48%}
.pn a small{display:block;color:var(--mut);font-weight:400}
.hero{padding-block:2.2rem 1.2rem;max-width:44rem}
.hero .dv{font:400 clamp(2.2rem,7vw,3.4rem)/1.15 var(--f-dev);color:var(--gold);margin:0}
.hero h1{font:400 clamp(1.5rem,4.5vw,2.1rem) var(--f-disp);margin:.2rem 0 .8rem}
.hero p{margin:.5rem 0}
.card{background:var(--surface);border:1px solid var(--line);border-radius:8px;padding:1rem 1.2rem}
.jump{display:flex;flex-wrap:wrap;gap:.5rem;align-items:center;font:500 14px var(--f-ui);margin:1.2rem 0}
.sect{margin-top:2.4rem}
.sect>h2{font-size:1.4rem;margin:0 0 .7rem}
.man{margin:1rem 0}
.man>summary{font:500 1.05rem var(--f-disp);cursor:pointer;padding:.3rem 0}
.chips{display:flex;flex-wrap:wrap;gap:.3rem;padding:.4rem 0 .8rem}
.chips a,.chips span{font:500 12.5px var(--f-ui);min-width:2.3rem;text-align:center;padding:.18rem .4rem;border:1px solid var(--line);border-radius:5px;text-decoration:none;color:var(--fg)}
.chips a:hover{border-color:var(--acc);color:var(--acc)}
.chips a.near{border-style:dashed}
.chips span{color:var(--mut);opacity:.5}
.vols{display:grid;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:.7rem;padding:0;list-style:none;margin:0}
.vols a{display:block;height:100%;padding:.8rem 1rem;background:var(--surface);border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--fg)}
.vols a:hover{border-color:var(--acc)}
.vols b{font:400 1.1rem var(--f-disp);color:var(--acc);display:block}
.vols span{font:400 13px/1.4 var(--f-ui);color:var(--mut)}
.res{list-style:none;padding:0}
.res li{padding:.7rem 0;border-bottom:1px solid var(--line)}
.res a{font-weight:600}
.res .sn{font-size:.9em;color:var(--mut);margin:.2rem 0 0}
.mut{color:var(--mut)}
@media(max-width:860px){.bar{position:static}.sec,.sec h4[id]{scroll-margin-top:1rem}.layout{display:block}aside.side{position:static;max-height:none;padding:.5rem 0}.bar form{margin-left:0;width:100%}.bar input[type=search]{flex:1;width:auto}}
@media(max-width:600px){:root{--size:17.5px}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
"""

# ───────────────────────── scripts ─────────────────────────
COMMON_JS = r"""
document.addEventListener('click',e=>{const m=document.querySelector('.menu[open]');if(m&&!m.contains(e.target))m.open=false});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){const m=document.querySelector('.menu[open]');if(m)m.open=false}});
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const store={get(k,d){try{const v=localStorage.getItem(k);return v===null?d:JSON.parse(v)}catch(e){return d}},
 set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const OPT=Object.assign({size:19,theme:'auto',remarks:false,notes:true,iast:true,dev:true,bhashya:true},store.get('rv-opts',{}));
function applyOpts(){const h=document.documentElement;
 h.style.setProperty('--size',OPT.size+'px');
 if(OPT.theme==='auto')h.removeAttribute('data-theme');else h.setAttribute('data-theme',OPT.theme);
 h.classList.toggle('hide-remarks',!OPT.remarks);h.classList.toggle('hide-notes',!OPT.notes);
 h.classList.toggle('hide-iast',!OPT.iast);h.classList.toggle('hide-dev',!OPT.dev);h.classList.toggle('hide-bhashya',!OPT.bhashya);}
applyOpts();
function initOpts(){const b=$('#optbtn'),p=$('#opts');if(!b||!p)return;
 const sync=()=>{$$('[data-o]',p).forEach(e=>{const k=e.dataset.o;if(e.type==='checkbox')e.checked=!!OPT[k];else if(e.tagName==='SELECT')e.value=OPT[k]})};sync();
 b.onclick=()=>{p.hidden=!p.hidden};
 document.addEventListener('click',e=>{if(!p.hidden&&!p.contains(e.target)&&e.target!==b)p.hidden=true});
 p.oninput=e=>{const t=e.target,k=t.dataset.o;if(!k)return;OPT[k]=t.type==='checkbox'?t.checked:t.value;store.set('rv-opts',OPT);applyOpts()};
 $('#sizeup').onclick=()=>{OPT.size=Math.min(28,OPT.size+1);store.set('rv-opts',OPT);applyOpts()};
 $('#sizedn').onclick=()=>{OPT.size=Math.max(14,OPT.size-1);store.set('rv-opts',OPT);applyOpts()};}
function initSearchBox(){const f=$('#sf');if(!f)return;f.onsubmit=e=>{e.preventDefault();const q=$('#q',f).value.trim();if(!q)return;
 try{sessionStorage.setItem('rv-q',q)}catch(x){}location.href=BASE+'search.html?q='+encodeURIComponent(q);}}
initOpts();initSearchBox();
"""

VOL_JS = r"""
if(matchMedia('(max-width:860px)').matches)$('#tocd').open=false;
const secs=$$('article.sec'),links=$$('#toc a'),NS=secs.length;let cur=-1;
const parse=()=>{const h=location.hash.slice(1);const m=/^s(\d+)(r\d+)?$/.exec(h);return m?{i:+m[1],r:m[2]?h:null}:{i:FIRST,r:null}};
const nz=s=>s.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
function highlight(el,q){if(!q)return;const words=(q.match(/"[^"]+"|\S+/g)||[]).map(w=>w.replace(/"/g,'')).filter(w=>w.length>1);if(!words.length)return;
 const re=new RegExp('('+words.map(w=>[...nz(w)].map(c=>c.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'[\\u0300-\\u036f]*').join('')).join('|')+')','gi');
 const tw=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);const nodes=[];while(tw.nextNode())nodes.push(tw.currentNode);
 nodes.forEach(n=>{const t=n.nodeValue.normalize('NFD');re.lastIndex=0;if(!re.test(t))return;re.lastIndex=0;const f=document.createDocumentFragment();let last=0,m;
  while((m=re.exec(t))){f.append(t.slice(last,m.index).normalize('NFC'));const k=document.createElement('mark');k.className='hl';k.textContent=m[0].normalize('NFC');f.append(k);last=m.index+m[0].length;if(m[0].length===0)re.lastIndex++}
  f.append(t.slice(last).normalize('NFC'));n.replaceWith(f)});}
function show(){const {i,r}=parse();const k=Math.min(Math.max(i,0),NS-1);
 if(k!==cur){if(cur>=0)secs[cur].hidden=true;secs[k].hidden=false;cur=k;
  links.forEach((a,j)=>a.classList.toggle('cur',j===k));const a=links[k];if(a&&a.scrollIntoView){const s=$('#side');const ar=a.getBoundingClientRect(),sr=s.getBoundingClientRect();if(ar.top<sr.top||ar.bottom>sr.bottom)s.scrollTop+=ar.top-sr.top-80}
  store.set('rv-last',{v:VOL,s:k,t:TITLES[k]});store.set('rv-last-'+VOL,k);
  $('#prev').hidden=k===0;$('#next').hidden=k===NS-1;
  if(k>0){$('#prev').href='#s'+(k-1);$('#prev b').textContent=TITLES[k-1]}
  if(k<NS-1){$('#next').href='#s'+(k+1);$('#next b').textContent=TITLES[k+1]}
  let q=null;try{q=sessionStorage.getItem('rv-hl');sessionStorage.removeItem('rv-hl')}catch(e){}highlight(secs[k],q);
  document.title='Vol '+VOL+' · '+TITLES[k];}
 if(r){const t=document.getElementById(r);if(t)t.scrollIntoView();}else window.scrollTo(0,0);}
addEventListener('hashchange',show);
document.addEventListener('keydown',e=>{if(/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)||e.altKey||e.ctrlKey||e.metaKey)return;
 if(e.key==='ArrowRight'&&cur<NS-1)location.hash='s'+(cur+1);if(e.key==='ArrowLeft'&&cur>0)location.hash='s'+(cur-1);});
document.addEventListener('click',e=>{if(e.target.closest('#toc a')&&matchMedia('(max-width:860px)').matches)$('#tocd').open=false;const b=e.target.closest('blockquote.bhashya');if(b)b.classList.toggle('open')});
show();
"""

SEARCH_JS = r"""
const input=$('#q'),out=$('#out'),stat=$('#stat'),vsel=$('#vs');let token=0;
for(let n=1;n<=30;n++){const o=document.createElement('option');o.value=n;o.textContent='Volume '+n;vsel.append(o)}
const cache={};
async function load(n){if(cache[n])return cache[n];const r=await fetch('v'+n+'/text.json');const d=await r.json();cache[n]=d;return d}
function rx(w){return [...w.normalize('NFD').replace(/[̀-ͯ]/g,'')].map(c=>c.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'[\\u0300-\\u036f]*').join('')}
function build(q){q=q.trim();const m=q.match(/^"(.+)"$/);
 if(m){const p=m[1].trim().split(/\s+/).map(rx).join('[\\s\\W]+');return [new RegExp(p,'i')]}
 return q.split(/\s+/).filter(Boolean).map(w=>new RegExp(rx(w),'i'))}
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
function snippet(t,res){let best=null;for(const r of res){const m=r.exec(t);if(m&&(best===null||m.index<best.index))best=m}
 if(!best)return '';const a=Math.max(0,best.index-110),b=Math.min(t.length,best.index+best[0].length+170);
 let s=esc(t.slice(a,b));const g=new RegExp('('+res.map(r=>r.source).join('|')+')','gi');
 s=s.replace(g,'<mark class="hl">$1</mark>');return (a>0?'… ':'')+s.replace(/\n/g,' ')+(b<t.length?' …':'')}
async function run(){const q=input.value.trim(),my=++token;out.innerHTML='';if(!q){stat.textContent='';return}
 try{sessionStorage.setItem('rv-q',q)}catch(e){}
 const res=build(q);const vols=vsel.value==='all'?[...Array(30).keys()].map(i=>i+1):[+vsel.value];let hits=0,secsN=0;const MAX=250;
 for(const n of vols){if(my!==token)return;stat.textContent='Searching volume '+n+' of '+(vsel.value==='all'?30:1)+'… '+secsN+' sections so far';
  let d;try{d=await load(n)}catch(e){continue}
  const frag=document.createDocumentFragment();
  d.x.forEach((t,i)=>{if(secsN>=MAX)return;if(!res.every(r=>r.test(t)))return;secsN++;
   const li=document.createElement('li');li.innerHTML='<a href="v'+n+'/index.html#'+(d.u?d.u[i]:'s'+i)+'" data-q="1">'+esc(d.t[i])+'</a> <span class="mut">· Volume '+n+'</span><p class="sn">'+snippet(t,res)+'</p>';frag.append(li)});
  out.append(frag);await new Promise(r=>setTimeout(r));if(secsN>=MAX)break}
 if(my===token)stat.textContent=secsN?secsN+(secsN>=MAX?'+':'')+' sections match':'No section matches. Searching covers the English text and the transliteration; try fewer words, or put a phrase in quotes.'}
$('#sform').onsubmit=e=>{e.preventDefault();run()};
out.addEventListener('click',e=>{if(e.target.dataset.q){try{sessionStorage.setItem('rv-hl',input.value.trim())}catch(x){}}});
let q0=new URLSearchParams(location.search).get('q');if(!q0){try{q0=sessionStorage.getItem('rv-q')}catch(e){}}
if(q0){input.value=q0;run()}
"""

HOME_JS = r"""
const MAP=__MAP__;
const last=store.get('rv-last',null);
if(last&&$('#cont')){$('#cont').hidden=false;const a=$('#cont a');a.href='v'+last.v+'/index.html#s'+last.s;a.textContent=last.t+' · Volume '+last.v}
$('#jf').onsubmit=e=>{e.preventDefault();const m=$('#jm').value,s=$('#js').value.trim();const hit=(MAP[m]||{})[s];
 if(!hit){$('#jmsg').textContent='Sūkta '+s+' of maṇḍala '+m+' is not in the site yet.';return}
 location.href='v'+hit[0]+'/index.html#s'+hit[1]};
"""


# ───────────────────────── markdown handling ─────────────────────────
def clean_title(h):
    return re.sub(r"\s+", " ", re.sub(r"[*_`]", "", h)).strip()


def split_sections(text):
    secs, cur, in_code = [], {"title": "", "lines": []}, False
    for ln in text.split("\n"):
        if ln.startswith("```"):
            in_code = not in_code
        if not in_code and ln.startswith("## "):
            secs.append(cur)
            cur = {"title": clean_title(ln[3:]), "lines": []}
        else:
            cur["lines"].append(ln)
    secs.append(cur)
    out = []
    for s in secs:
        body = [l for l in s["lines"] if l.strip()]
        if not body or all(l.startswith("#") for l in body) and not s["title"]:
            continue  # empty lead-in / only the volume's own title line
        if not s["title"]:
            s["title"] = "Volume title page"
        if re.match(r"^\*?\*?Progress note", "\n".join(body).strip()) and len(body) == 1:
            continue
        out.append(s)
    return out


def decorate(tokens, sid):
    """Class names for verse blocks, remarks, page markers; ids for ṛks. Returns ṛk list."""
    rks, mode, i = [], None, 0
    while i < len(tokens):
        t = tokens[i]
        if t.type == "heading_open":
            txt = tokens[i + 1].content
            if "सायणभाष्य" in txt:
                mode = "bhashya"
            elif "संहिताप" in txt:
                mode = "samhita"
            elif "पदपाठ" in txt:
                mode = "pada"
            if t.tag == "h3" and PP_RE.match(clean_title(txt) + " "):
                t.attrSet("class", "pp")
            if t.tag == "h4":
                m = RK_RE.match(clean_title(txt))
                if m:
                    mode = None
                    rid = f"{sid}r{m.group(1)}"
                    if any(a == rid for a, _ in rks):  # "Ṛk 3 (continued)": own id, no second chip
                        t.attrSet("id", f"{rid}c{len(rks)}")
                    else:
                        t.attrSet("id", rid)
                        rks.append((rid, f"Ṛk {m.group(1)}"))
        elif t.type == "inline" and t.level >= 0 and tokens[i - 1].type == "paragraph_open":
            c = t.content
            if "सायणभाष्य" in c and len(c) < 40:
                mode = "bhashya"
            elif "संहिताप" in c and len(c) < 40:
                mode = "samhita"
            elif "पदपाठ" in c and len(c) < 40:
                mode = "pada"
            ch = t.children or []
            if ch and ch[0].type == "em_open" and ch[-1].type == "em_close" and sum(x.type == "em_open" for x in ch) == 1 \
                    and (c.startswith("[") or c.startswith("Running head")):
                tokens[i - 1].attrSet("class", "remark")
        elif t.type == "blockquote_open":
            j, depth = i + 1, 1
            while j < len(tokens) and depth:
                depth += (tokens[j].type == "blockquote_open") - (tokens[j].type == "blockquote_close")
                j += 1
            body = " ".join(x.content for x in tokens[i:j] if x.type == "inline")
            if DEV.search(body):
                m = mode or "verse"
                t.attrSet("class", f"bq dev {m}")
                t.attrSet("lang", "sa")
            elif not KAN.search(body):
                t.attrSet("class", "bq iast")
        i += 1
    return rks


def render_section(lines, sid):
    tokens = md.parse("\n".join(lines))
    rks = decorate(tokens, sid)
    h = md.renderer.render(tokens, md.options, {})
    h = h.replace("<strong>NOTE</strong>", '<mark class="note">NOTE</mark>')
    h = h.replace("[?]", '<mark class="q">[?]</mark>')
    h = re.sub(r"<em>(\[[^<>]*\])</em>", r'<span class="remark">\1</span>', h)
    h = re.sub(r"<table>", '<div class="tw"><table>', h)
    h = h.replace("</table>", "</table></div>")
    h = h.replace("�", "&#xFFFD;")
    # plain text for search: English + transliteration only
    txt = []
    for t in tokens:
        if t.type == "inline":
            c = t.content
            if (c.startswith("*[") and c.endswith("]*")) or c.startswith("*Running head"):
                continue
            c = re.sub(r"[*_`]", "", c)
            c = DEV.sub("", KAN.sub("", c)).replace("⟦", "").replace("⟧", "").replace("‖", " ")
            c = re.sub(r"[ \t]+", " ", c).strip()
            if c:
                txt.append(c)
    return h, rks, unicodedata.normalize("NFD", "\n".join(txt))


# ───────────────────────── page chrome ─────────────────────────
def _pages():
    import pages  # menu, plates and static pages (same folder)
    return pages


def menu_html(base):
    return (f'<details class="menu"><summary>Menu</summary><nav aria-label="Site menu">{_pages().nav_html(base)}</nav></details>')


def head(title, extra=""):
    return (f'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{html.escape(title)}</title>{extra}<link rel="preconnect" href="https://fonts.googleapis.com">'
            f'<link rel="stylesheet" href="{FONTS}"><style>{CSS}{_pages().ART_CSS}</style>')


def opts_panel():
    return ('<div class="optw"><button id="optbtn" type="button" aria-haspopup="true">Reading options</button>'
            '<div id="opts" hidden><div class="row">Text size <button id="sizedn" type="button" aria-label="Smaller">A−</button>'
            '<button id="sizeup" type="button" aria-label="Larger">A+</button></div>'
            '<div class="row">Theme <select class="field" data-o="theme"><option value="auto">Match device</option>'
            '<option value="light">Light</option><option value="dark">Dark</option></select></div>'
            '<label><input type="checkbox" data-o="dev"> Devanagari verses</label>'
            '<label><input type="checkbox" data-o="iast"> Transliteration of verses</label>'
            '<label><input type="checkbox" data-o="bhashya"> Sāyaṇa-bhāṣya blocks</label>'
            '<label><input type="checkbox" data-o="notes"> Highlight editor’s NOTE marks</label>'
            '<label><input type="checkbox" data-o="remarks"> Translator remarks (older volumes)</label></div></div>')


def topbar(base, with_opts=True):
    return (f'<header class="bar wrap"><a class="brand" href="{base}index.html">Ṛgveda Saṃhitā<small>ENGLISH TRANSLATION</small></a>'
            f'<form id="sf" role="search"><input id="q" type="search" placeholder="Search the text" aria-label="Search the text">'
            f'<button type="submit">Search</button></form>{menu_html(base)}{opts_panel() if with_opts else ""}</header>')


def doc(title, body, js, base, extra_head=""):
    return (f'<!doctype html><html lang="en"><head>{head(title, extra_head)}</head><body>{body}'
            f'<script>const BASE="{base}";{COMMON_JS}{js}</script></body></html>')


# ───────────────────────── volume ─────────────────────────
def vol_progress(text):
    m = re.findall(r"Done through printed p\. (\d+)", text)
    if "is COMPLETE" in text[-3000:]:
        return "complete"
    return f"through printed p. {m[-1]}" if m else ""


def build_vol(n, out, smap):
    f = ROOT / f"vol{n}" / f"Rigveda_Samhita_Vol{n}_English_Translation.md"
    if not f.exists():
        return None
    text = f.read_text(encoding="utf-8")
    secs = split_sections(text)
    d = out / f"v{n}"
    d.mkdir(parents=True, exist_ok=True)
    cur_man = 1 if n <= 13 else None
    if cur_man is None:
        for s in secs:
            m = MAN_RE.search(s["title"])
            if m:
                cur_man = int(m.group(1)); break
        cur_man = cur_man or 1
    arts, titles, texts, nav = [], [], [], []
    first_sk = None
    for i, s in enumerate(secs):
        sid = f"s{i}"
        m = MAN_RE.search(s["title"])
        if m:
            cur_man = int(m.group(1))
        sk = SK_RE.search(s["title"]) or re.match(r"Rik\s+(\d+)\.", s["title"])
        if sk:
            num = int(sk.group(1)); smap.setdefault(cur_man, {}).setdefault(num, [n, i])
            if first_sk is None:
                first_sk = i
        body, rks, txt = render_section(s["lines"], sid)
        chips = ("<div class=\"rks\">" + "".join(f'<a href="#{a}">{b}</a>' for a, b in rks) + "</div>") if len(rks) > 1 else ""
        arts.append(f'<article class="sec" id="{sid}" hidden><h2>{html.escape(s["title"])}</h2>{chips}{body}</article>')
        titles.append(s["title"]); texts.append(txt)
        nav.append(f'<a href="#{sid}">{html.escape(s["title"][:80])}</a>')
    prog = vol_progress(text)
    first = first_sk if first_sk is not None else 0
    body = (topbar("../") + '<div class="wrap layout"><aside class="side" id="side"><p class="crumbs"><a href="../index.html">All volumes</a></p>'
            f'<details id="tocd" open><summary class="vh">Volume {n} · {len(secs)} sections</summary><nav id="toc" aria-label="Sections">{"".join(nav)}</nav></details></aside>'
            f'<main><div class="crumbs">Volume {n}{" · " + prog if prog else ""}</div>{"".join(arts)}'
            '<nav class="pn"><a id="prev" href="#"><small>← Previous</small><b></b></a><a id="next" href="#" style="text-align:right"><small>Next →</small><b></b></a></nav></main></div>')
    js = f"const VOL={n},FIRST={first},TITLES={json.dumps(titles, ensure_ascii=False)};" + VOL_JS
    (d / "index.html").write_text(doc(f"Volume {n} · Ṛgveda Saṃhitā", body, js, "../"), encoding="utf-8")
    (d / "text.json").write_text(json.dumps({"t": titles, "x": texts}, ensure_ascii=False, separators=(",", ":")).replace("�", "\\ufffd"), encoding="utf-8")
    ks = [k for k in smap if any(v[0] == n for v in smap[k].values())]
    return {"n": n, "sections": len(secs), "prog": prog, "mand": sorted(ks)}


# ───────────────────────── home / search ─────────────────────────
VOL_RANGES = {1: (1, 2), 2: (3, 19), 3: (20, 32), 4: (33, 46), 5: (47, 61), 6: (62, 80), 7: (81, 94), 8: (95, 110),
              9: (111, 121), 10: (122, 136), 11: (137, 157), 12: (158, 165), 13: (166, 191)}


def fill_near(smap):
    """Unlisted sūktas of maṇḍala 1 inside a volume's known range: link to the nearest earlier mapped one."""
    m1 = smap.setdefault(1, {})
    for v, (lo, hi) in VOL_RANGES.items():
        prev = None
        for k in range(lo, hi + 1):
            if k in m1 and m1[k][0] == v:
                prev = m1[k]
            elif k not in m1:
                m1[k] = (prev if prev is not None else [v, 0]) + [1]  # flag: near


def home_page(infos, smap, shell=False):
    cards = ""
    for i in infos:
        sp = ""
        mv = [(k, min(s for s, v in smap.get(k, {}).items() if v[0] == i["n"]), max(s for s, v in smap.get(k, {}).items() if v[0] == i["n"]))
              for k in i["mand"] if any(v[0] == i["n"] for v in smap.get(k, {}).values())]
        sp = " · ".join(f"Maṇḍala {k}, sūktas {a}–{b}" for k, a, b in mv)
        link = f'<a href="v{i["n"]}/index.html">' if not shell else '<a>'
        cards += f'<li>{link}<b>Volume {i["n"]}</b><span>{html.escape(sp) or "Preface and introductions"}{("<br>" + i["prog"]) if i["prog"] else ""}</span></a></li>'
    if shell:
        body = ""
    man = ""
    for m in range(1, 11):
        chips = ""
        found = 0
        for k in range(1, EXPECTED[m] + 1):
            h = smap.get(m, {}).get(k)
            if h:
                found += 1
                near = " near" if len(h) > 2 else ""
                chips += f'<a class="{near.strip()}" href="v{h[0]}/index.html#s{h[1]}" title="{"Near this sūkta" if near else ""}">{k}</a>'
            else:
                chips += f"<span>{k}</span>"
        man += (f'<details class="man"{" open" if m == 1 else ""}><summary>Maṇḍala {m} <span class="mut" style="font:400 13px var(--f-ui)">'
                f'· {found} of {EXPECTED[m]} sūktas in the site</span></summary><div class="chips">{chips}</div></details>')
    mapjs = {str(m): {str(k): v[:2] for k, v in d.items()} for m, d in smap.items()}
    mselect = "".join(f'<option value="{m}">Maṇḍala {m}</option>' for m in range(1, 11))
    body = (topbar("") +
            '<div class="wrap"><section class="hero"><p class="dv" lang="sa">ऋग्वेदसंहिता</p><h1>The Ṛgveda Saṃhitā in English</h1>'
            '<p>An English translation made from the 1949–52 Kannada edition of the Ṛgveda-saṃhitā, which carries Sāyaṇa’s Sanskrit commentary '
            'and H. P. Venkata Rao’s Kannada commentary. Thirty volumes: the ten maṇḍalas, with the verses, the word-by-word meanings and the commentary.</p>'
            '<form id="jf" class="jump"><span>Go to</span><select id="jm" class="field" aria-label="Maṇḍala">' + mselect + '</select>'
            '<input id="js" class="field" type="number" min="1" max="191" placeholder="sūkta" style="width:6rem" required aria-label="Sūkta number">'
            '<button type="submit">Open</button><span id="jmsg" class="mut"></span></form>'
            '<p id="cont" class="card" hidden>Continue reading: <a href="#"></a></p></section>'
            '<section class="sect"><h2>Browse by maṇḍala and sūkta</h2>'
            '<p class="mut" style="font:400 13px var(--f-ui)">Numbers in dashed boxes open the nearest sūkta in the volume that covers them; greyed numbers are not in the site yet.</p>'
            + man + '</section>'
            '<section class="sect"><h2>The thirty volumes</h2><ul class="vols">' + cards + '</ul></section>'
            '<section class="sect" style="max-width:44rem"><h2>About this edition</h2>'
            '<p>Each Sanskrit citation is given in Devanagari, in transliteration and in English. The Sāyaṇa-bhāṣya appears in Devanagari with an English gist. '
            'The Sanskrit is taken from the source texts by script; the English is the translation.</p>'
            '<p>This is a working draft for review. Places that need the editor’s decision are marked <mark class="note">NOTE</mark>, and older volumes still carry the '
            'translator’s remarks; both can be hidden under Reading options. Search covers the English text and the transliteration.</p></section></div>')
    js = HOME_JS.replace("__MAP__", json.dumps(mapjs, separators=(",", ":")))
    return doc("Ṛgveda Saṃhitā in English", body, js, "", '<link rel="artifact-thumbnail" href="thumb.png">')


def to_fragment(d):
    """Main page of an artifact is wrapped by the host: give it no doctype/html/head/body."""
    h = re.search(r"<head>(.*)</head>", d, re.S).group(1)
    h = re.sub(r'<meta charset="utf-8"><meta name="viewport"[^>]*>', '<meta name="claude:viewport-fit-sides" content="cover">', h)
    b = re.search(r"<body>(.*)</body>", d, re.S).group(1)
    return h + "\n" + b


def search_page():
    body = (topbar("", with_opts=False).replace('<form id="sf" role="search"><input id="q" type="search" placeholder="Search the text" aria-label="Search the text"><button type="submit">Search</button></form>', "") +
            '<div class="wrap"><main style="margin:0 auto"><h1 style="font-size:1.6rem">Search the text</h1>'
            '<form id="sform" class="jump"><input id="q" class="field" type="search" placeholder="e.g. Agni, or &quot;showerers of desires&quot;" style="flex:1;min-width:12rem" aria-label="Search">'
            '<select id="vs" class="field" aria-label="Volume"><option value="all">All volumes</option></select><button type="submit">Search</button></form>'
            '<p class="mut" style="font:400 13px var(--f-ui)">Finds sections that contain every word, ignoring capitals and diacritics (agni finds Agni and agniḥ). Put a phrase in quotes. Volumes load as needed, so the first search over all volumes takes a little while.</p>'
            '<p id="stat" class="mut" style="font:500 13px var(--f-ui)"></p><ul id="out" class="res"></ul></main></div>')
    return doc("Search · Ṛgveda Saṃhitā", body, SEARCH_JS, "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("vols", nargs="*", type=int)
    ap.add_argument("--out", default=str(ROOT / "site" / "review"))
    ap.add_argument("--shell", action="store_true", help="home and about only, no translation text")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    vols = a.vols or list(range(1, 31))
    smap, infos = {}, []
    if a.shell:
        # shell: ranges only, no text
        infos = [{"n": n, "prog": "", "mand": []} for n in vols]
        (out / "index.html").write_text(doc("Ṛgveda Saṃhitā in English", topbar("", False).replace("<form", "<form hidden") +
            '<div class="wrap"><section class="hero"><p class="dv" lang="sa">ऋग्वेदसंहिता</p><h1>The Ṛgveda Saṃhitā in English</h1>'
            '<p>An English translation of the Ṛgveda-saṃhitā in thirty volumes. The translation is not yet published.</p></section></div>', "", ""), encoding="utf-8")
        print("shell:", out); return
    for n in vols:
        t = time.time()
        r = build_vol(n, out, smap)
        if r:
            infos.append(r)
            sz = (out / f"v{n}" / "index.html").stat().st_size / 1e6
            print(f"vol{n}: {r['sections']} sections, page {sz:.1f} MB, {time.time()-t:.0f}s", flush=True)
    fill_near(smap)
    (out / "index.html").write_text(to_fragment(home_page(infos, smap)), encoding="utf-8")
    (out / "search.html").write_text(search_page(), encoding="utf-8")
    found = {m: len(smap.get(m, {})) for m in range(1, 11)}
    print("sūktas mapped per maṇḍala:", found)


if __name__ == "__main__":
    main()

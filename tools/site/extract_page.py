#!/usr/bin/env python3
"""extract.html: pick a Ṛk (or a range, or a whole sūkta) and the parts you want; copy or download the text.

The volume pages mark every part of a Ṛk (`<div class="part" data-p="samhita|pada|bhashya|summary|pratipada|bhavartha|english|vishesha|grammar">`)
after its `<h4 id="sNrK">`; this page fetches the volume page, finds the Ṛk and takes the parts. Nothing is stored apart from the choice of parts.
The same extraction from the dataset, on the command line: tools/site/extract.py."""
import json

JS = r"""
const MAP=__MAP__;
const PARTS=[['samhita','Saṃhitā text'],['pada','Pada text'],['bhashya','Sāyaṇa-bhāṣya (Sanskrit)'],['summary','Gist of the bhāṣya'],['pratipada','Word meanings (Pratipadārtha)'],
 ['bhavartha','Meaning (Bhāvārtha)'],['english','The edition’s English translation'],['vishesha','Special topics'],['grammar','Grammar']];
const Q=s=>document.querySelector(s),KEY='rv-extract';
let saved={};try{saved=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const sel=saved.p||['samhita','english'];
Q('#parts').innerHTML=PARTS.map(([k,n])=>`<label><input type="checkbox" data-p="${k}" ${sel.includes(k)?'checked':''}> ${n}</label>`).join('');
Q('#dev').checked=saved.dev!==false;Q('#iast').checked=saved.iast!==false;
function txt(n){let o='';n.childNodes.forEach(c=>{if(c.nodeType===3)o+=c.nodeValue;else if(c.nodeName==='BR')o+='\n';else{const b=/^(P|LI|BLOCKQUOTE|H[1-6]|DIV|UL|OL|TR)$/.test(c.nodeName);o+=(b?'\n':'')+txt(c)+(b?'\n':'')}});return o}
function partText(el,dev,iast){const c=el.cloneNode(true);
 c.querySelectorAll('.remark,mark.note').forEach(x=>x.remove());
 if(!dev)c.querySelectorAll('blockquote.dev').forEach(x=>x.remove());
 if(!iast)c.querySelectorAll('blockquote.iast').forEach(x=>x.remove());
 return txt(c).replace(/[ \t]+\n/g,'\n').replace(/\n{3,}/g,'\n\n').trim()}
const cache={};
async function vol(v){if(!cache[v]){const r=await fetch(`v${v}/index.html`);if(!r.ok)throw new Error('volume '+v+' not found');cache[v]=new DOMParser().parseFromString(await r.text(),'text/html')}return cache[v]}
function parse(a){const m=/^\s*(?:RV\s*)?(\d+)[.\s]+(\d+)(?:[.\s]+(\d+)(?:\s*[-–]\s*(\d+))?)?\s*$/i.exec(a);if(!m)return null;return{m:+m[1],s:+m[2],a:m[3]?+m[3]:null,b:m[4]?+m[4]:(m[3]?+m[3]:null)}}
async function run(){
 const out=Q('#out'),msg=Q('#msg');msg.textContent='';out.value='';
 const q=parse(Q('#addr').value);if(!q){msg.textContent='Write an address such as 3.62.10, 3.62.10-12 or 3.62.';return}
 const h=MAP[q.m]&&MAP[q.m][q.s];if(!h){msg.textContent='That sūkta is not in the volumes.';return}
 const want=[...document.querySelectorAll('#parts input:checked')].map(x=>x.dataset.p),dev=Q('#dev').checked,iast=Q('#iast').checked;
 if(!want.length){msg.textContent='Choose at least one part.';return}
 try{localStorage.setItem(KEY,JSON.stringify({p:want,dev,iast}))}catch(e){}
 msg.textContent='Reading volume '+h[0]+'…';
 let d;try{d=await vol(h[0])}catch(e){msg.textContent=String(e.message||e);return}
 const sec=d.getElementById('s'+h[1]);if(!sec){msg.textContent='Section not found.';return}
 const res=[];let n=0;
 sec.querySelectorAll('h4[id]').forEach(h4=>{
  const m=/Ṛk\s+(\d+)(?:\s*[–-]\s*(\d+))?/.exec(h4.textContent);if(!m)return;const lo=+m[1],hi=m[2]?+m[2]:lo;
  if(q.a!==null&&(hi<q.a||lo>q.b))return;
  n++;const blocks=[];let e=h4.nextElementSibling;
  while(e&&e.tagName!=='H4'){if(e.classList.contains('part')&&want.includes(e.dataset.p)){const t=partText(e,dev,iast);if(t)blocks.push(t)}e=e.nextElementSibling}
  const title=`RV ${q.m}.${q.s}.${lo}`+(hi!==lo?`–${hi}`:'');
  res.push(title+'\n'+'='.repeat(title.length)+'\n\n'+(blocks.join('\n\n')||'(none of the chosen parts exists for this Ṛk)'))});
 if(!n){msg.textContent='No such Ṛk in this sūkta.';return}
 out.value=res.join('\n\n\n')+'\n\n— Ṛgveda Saṃhitā in English, Volume '+h[0]+'\n';
 msg.textContent=n+' Ṛk'+(n>1?'s':'')+' · '+out.value.length.toLocaleString()+' characters';
 history.replaceState(null,'','?a='+encodeURIComponent(Q('#addr').value))}
Q('#go').onclick=run;Q('#addr').onkeydown=e=>{if(e.key==='Enter')run()};
Q('#cp').onclick=async()=>{const t=Q('#out').value;if(!t)return;try{await navigator.clipboard.writeText(t);Q('#msg').textContent='Copied.'}catch(e){Q('#out').select();document.execCommand('copy');Q('#msg').textContent='Copied.'}};
Q('#dl').onclick=()=>{const t=Q('#out').value;if(!t)return;const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/plain;charset=utf-8'}));a.download='rv-'+Q('#addr').value.replace(/[^0-9]+/g,'-')+'.txt';a.click()};
const qa=new URLSearchParams(location.search).get('a');if(qa){Q('#addr').value=qa;run()}
"""

CSS = """
.xform{display:grid;gap:1rem;max-width:46rem;margin:1.2rem 0}
.xform fieldset{border:1px solid var(--line);border-radius:10px;padding:.8rem 1rem;background:var(--surface)}
.xform legend{font:600 12px var(--f-ui);letter-spacing:.08em;text-transform:uppercase;color:var(--mut);padding:0 .4rem}
.xform label{display:block;font:400 14.5px var(--f-ui);margin:.3rem 0}
.xrow{display:flex;gap:.6rem;flex-wrap:wrap;align-items:center}
#out{width:100%;min-height:22rem;font:400 15px/1.6 var(--f-body);background:var(--surface);color:var(--fg);border:1px solid var(--line);border-radius:10px;padding:1rem;box-sizing:border-box}
"""


def page(smap, B):
    m = json.dumps({str(a): {str(k): v[:2] for k, v in d.items()} for a, d in smap.items()}, separators=(",", ":"))
    body = (B.topbar("") + '<div class="wrap"><main class="prose" style="margin:0;max-width:60rem;padding-top:1.6rem">'
            '<h1 style="font:400 clamp(1.8rem,5vw,2.4rem) var(--f-disp);margin:.2rem 0">Extract parts of a Ṛk</h1>'
            '<p class="mut" style="font-size:1.1rem;max-width:44rem">Every Ṛk has the same parts. Give an address, choose the parts you want, and copy or download them as plain text.</p>'
            '<div class="xform"><div class="xrow"><label for="addr" style="margin:0"><b>Address</b></label>'
            '<input id="addr" class="field" value="3.62.10" placeholder="3.62.10, 3.62.10-12 or 3.62" style="min-width:16rem" aria-label="Address">'
            '<button id="go" type="button" class="btn1" style="padding:.5rem 1rem;border-radius:6px;border:0;background:var(--acc);color:var(--bg);font:600 14px var(--f-ui);cursor:pointer">Extract</button></div>'
            '<fieldset><legend>Parts</legend><div id="parts"></div></fieldset>'
            '<fieldset><legend>Sanskrit lines</legend><label><input type="checkbox" id="dev"> Devanagari</label><label><input type="checkbox" id="iast"> Transliteration</label></fieldset></div>'
            '<div class="xrow" style="margin:.4rem 0"><button id="cp" type="button" class="field">Copy</button><button id="dl" type="button" class="field">Download .txt</button><span id="msg" class="mut" role="status"></span></div>'
            '<textarea id="out" readonly aria-label="Extracted text" placeholder="The extracted text appears here."></textarea>'
            '</main></div>')
    return B.doc("Extract parts of a Ṛk · Ṛgveda Saṃhitā", body, JS.replace("__MAP__", m), "", f"<style>{CSS}</style>")

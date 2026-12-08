"""The standard English contents section of a volume's English md (docs/prompts/CONTENTS_EN_TO_MD_PROMPT.md) for the builders that clean the md first
(build_vol45 / vol67_clean ...): the clean step drops everything before the first adhyāya heading, so the section is taken from the source md
and put at the head of the cleaned text.  printfix.contents_sections then turns it into the linked table."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
def section(vol):
    p = ROOT / f'vol{vol}' / f'Rigveda_Samhita_Vol{vol}_English_Translation.md'
    lines = p.read_text(encoding='utf-8').split('\n')
    s = next((i for i, l in enumerate(lines) if l.strip() == '## Table of Contents'), None)
    if s is None: return ''
    e = next((i for i in range(s + 1, len(lines)) if re.match(r'## ', lines[i]) or lines[i].strip() == '---'), len(lines))
    return '\n'.join(lines[s:e]).strip() + '\n'
def carry(md, vol):
    """md = the cleaned text; returns it with the contents section in front (unchanged when the md has none or already has one)."""
    sec = section(vol)
    if not sec or re.search(r'(?m)^## Table of Contents\s*$', md): return md
    return sec + '\n' + md

def strip(md):
    """The contents section out of the cleaned text: the builders set it aside (section() above) and print it once, in the front pages; left in the text it printed a second time as a chapter."""
    lines = md.split('\n')
    s = next((i for i, l in enumerate(lines) if l.strip() == '## Table of Contents'), None)
    if s is None: return md
    e = next((i for i in range(s + 1, len(lines)) if re.match(r'## ', lines[i]) or lines[i].strip() == '---'), len(lines))
    return '\n'.join(lines[:s] + lines[e:])

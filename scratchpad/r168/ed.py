import json,re
p='sayana_book/en/M1_S168.md'
rp='scratchpad/r168/rows.json'
def para(unit,new,rows):
    s=open(p,encoding='utf8').read()
    m=re.search(r'(## SBh '+re.escape(unit)+r'\n\n)(.*?)(\n\n## |\Z)',s,re.S)
    assert m
    s=s[:m.start(2)]+new.strip()+s[m.end(2):]
    open(p,'w',encoding='utf8').write(s)
    r=json.load(open(rp,encoding='utf8'))
    r+= [(unit,)+tuple(x) for x in rows]
    json.dump(r,open(rp,'w',encoding='utf8'),ensure_ascii=False)

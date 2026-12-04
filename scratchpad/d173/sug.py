import re,subprocess,sys
task=open('sayana_book/task/M1_S173.md').read()
units={}
cur=None
for line in task.split('\n'):
    m=re.match(r'### (SBh [\d.]+)',line)
    if m: cur=m.group(1)[4:]; units[cur]=''; continue
    if cur and line.startswith('>'): units[cur]+=' '+line
out=subprocess.run(['python3','tools/rv/wsbook.py','check','1','173'],capture_output=True,text=True).stdout
for l in out.split('\n'):
    m=re.match(r'  - SBh ([\d.]+): ⟦(.*)⟧ (is not in|.*)',l)
    if not m: 
        if l.strip(): print(l)
        continue
    u,c=m.group(1),m.group(2)
    toks=re.findall(r'[^\s।॥“”‘’"\'()]+',units[u])
    stem=c.split()[0][:3]
    cand=sorted(set(t for t in toks if stem in t or c[:4] in t))
    print(u,'|',c,'|',' , '.join(cand)[:200])

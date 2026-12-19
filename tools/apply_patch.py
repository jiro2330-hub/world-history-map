import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))).replace('\\','/')+'/'
# usage: python3 apply.py patch.js  — patch.js defines NEWD (details) and NEWE (event field patches)
import json, subprocess, sys, re
patch=_os.path.abspath(sys.argv[1]).replace('\\','/')
out=subprocess.check_output(['node','-e',f'''
global.window={{}};require("{patch}");
console.log(JSON.stringify({{D:window.NEWD||{{}},E:window.NEWE||{{}}}}));'''])
P=json.loads(out)
def span(s,start):
    # start at '{'; return end index after matching '}'
    i=start;depth=0;q=None
    while i<len(s):
        c=s[i]
        if q:
            if c=='\\': i+=2; continue
            if c==q: q=None
        else:
            if c in '"\'`': q=c
            elif c=='{': depth+=1
            elif c=='}':
                depth-=1
                if depth==0: return i+1
        i+=1
    raise Exception('unbalanced')
import glob
files=sorted(glob.glob(ROOT+'data/*.js'))
txt={f:open(f,encoding='utf8',newline='').read() for f in files}
def find_detail(id):
    pats=[re.compile(r'\n'+re.escape(id)+r'\s*:\s*\{'), re.compile(r'D\.'+re.escape(id)+r'\s*=\s*\{')]
    hits=[]
    for f,s in txt.items():
        for p in pats:
            for m in p.finditer(s): hits.append((f,m.end()-1))
    return hits
for id,obj in P['D'].items():
    h=find_detail(id)
    assert len(h)==1,(id,h)
    f,st=h[0];s=txt[f];en=span(s,st)
    txt[f]=s[:st]+json.dumps(obj,ensure_ascii=False)+s[en:]
    print('detail',id,f)
for id,fields in P['E'].items():
    hits=[(f,m.start()) for f,s in txt.items() for m in re.finditer(r'\{id:"'+re.escape(id)+'",y:',s)]
    assert len(hits)==1,(id,hits)
    f,st=hits[0];s=txt[f];en=span(s,st);ev=s[st:en]
    for k,v in fields.items():
        m=re.search(r'(?<![a-zA-Z_])'+k+r':"((?:[^"\\]|\\.)*)"',ev)
        assert m,(id,k)
        ev=ev[:m.start()]+k+':'+json.dumps(v,ensure_ascii=False)+ev[m.end():]
    txt[f]=s[:st]+ev+s[en:]
    print('event',id,f)
for f in files:
    if txt[f]!=open(f,encoding='utf8',newline='').read(): open(f,'w',encoding='utf8',newline='').write(txt[f]); print('wrote',f)

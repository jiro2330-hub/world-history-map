import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import pickle,json,numpy as np
from shapely import contains_xy
from collections import defaultdict
F=pickle.load(open(CACHE+'feats.pkl','rb')); KO=json.load(open(CACHE+'ev.json', encoding='utf8'))['ko']
ERAS=[(-3400,-501),(-500,499),(500,1499),(1500,1775),(1776,2026)]
xs,ys=np.meshgrid(np.arange(-180,180,0.5)+.25,np.arange(-56,80,0.5)+.25); xs=xs.ravel(); ys=ys.ravel()
pair=defaultdict(lambda:[0,set()])
years=list(range(-3000,2025,10))
for y in years:
  i=[k for k,(a,b) in enumerate(ERAS) if a<=y<=b][0]
  cov=defaultdict(list)
  for p,g in F[i]:
    if p['a']<=y<=p['b']:
      mn=g.bounds; sel=np.where((xs>=mn[0])&(xs<=mn[2])&(ys>=mn[1])&(ys<=mn[3]))[0]
      if len(sel)==0: continue
      m=contains_xy(g,xs[sel],ys[sel])
      for k in sel[m]: cov[k].append(p['n'])
  for k,ns in cov.items():
    u=sorted(set(ns))
    if len(u)>1:
      key=' + '.join(u); pair[key][0]+=1; pair[key][1].add(y)
out=sorted(pair.items(),key=lambda kv:-kv[1][0])
json.dump([(k,v[0],sorted(v[1])) for k,v in out],open(CACHE+'ovl.json','w', encoding='utf8', newline=''),ensure_ascii=False)
for k,(c,ys_) in out[:80]:
  ys_=sorted(ys_); print(c, KO.get(k,k) if 0 else ' + '.join(KO.get(n,n) for n in k.split(' + ')), ys_[0],'~',ys_[-1], len(ys_))

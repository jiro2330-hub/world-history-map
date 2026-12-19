import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json,numpy as np
from shapely import contains_xy
from collections import defaultdict
from fix2 import load
F=load()
ERAS=[(-3400,-501),(-500,499),(500,1499),(1500,1775),(1776,2026)]
xs,ys=np.meshgrid(np.arange(-180,180,0.5)+.25,np.arange(-56,80,0.5)+.25); xs=xs.ravel(); ys=ys.ravel()
pair=defaultdict(lambda:[0,set()])
import sys
y0,y1,st=map(int,sys.argv[1:4])
for y in range(y0,y1+1,st):
  i=[k for k,(a,b) in enumerate(ERAS) if a<=y<=b][0]
  cov=defaultdict(list)
  for p,g in F[i]:
    if p['a']<=y<=p['b']:
      mn=g.bounds; sel=np.where((xs>=mn[0])&(xs<=mn[2])&(ys>=mn[1])&(ys<=mn[3]))[0]
      if len(sel)==0: continue
      m=contains_xy(g,xs[sel],ys[sel])
      for k in sel[m]: cov[k].append(p['n'])
  for k,ns in cov.items():
    if len(set(ns))>1:
      top=ns[-1]; under=sorted(set(ns)-{top})
      key=top+'  ⟵위 | 아래⟶  '+', '.join(under); pair[key][0]+=1; pair[key][1].add(y)
out=sorted(pair.items(),key=lambda kv:-kv[1][0])
for k,(c,s) in out[:40]: s=sorted(s); print(c,k,s[0],'~',s[-1])

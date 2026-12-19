import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json,pickle,sys
from shapely.geometry import Point
from shapely.strtree import STRtree
F=pickle.load(open(CACHE+'feats.pkl','rb')); KO=json.load(open(CACHE+'ev.json', encoding='utf8'))['ko']
ERAS=[(-3400,-501),(-500,499),(500,1499),(1500,1775),(1776,2026)]
tree={i:STRtree([g for p,g in F[i]]) for i in F}
def at(lat,lon,y):
    i=[k for k,(a,b) in enumerate(ERAS) if a<=y<=b][0]; pt=Point(lon,lat); res=[]
    for k in tree[i].query(pt):
        p,g=F[i][k]
        if p['a']<=y<=p['b'] and g.contains(pt): res.append(KO.get(p['n'],p['n'])+('*' if p.get('fill') or p.get('fix') else ''))
    return '+'.join(sorted(set(res))) or '-'
P=json.loads(sys.argv[1]); y0,y1=int(sys.argv[2]),int(sys.argv[3])
for name,(lat,lon) in P.items():
    prev=None; segs=[]
    for y in range(y0,y1+1):
        v=at(lat,lon,y)
        if v!=prev: segs.append([y,v]); prev=v
    print(name+': '+' | '.join(f'{a}~ {v}' for a,v in segs))

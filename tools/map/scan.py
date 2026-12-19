import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json,pickle
from shapely.geometry import Point
from shapely.strtree import STRtree
F=pickle.load(open(CACHE+'feats.pkl','rb'))
D=json.load(open(CACHE+'ev.json', encoding='utf8')); KO=D['ko']
ERAS=[(-3400,-501),(-500,499),(500,1499),(1500,1775),(1776,2026)]
tree={i:STRtree([g for p,g in F[i]]) for i in F}
def at(lat,lon,y):
    y=min(y,2024)
    i=[k for k,(a,b) in enumerate(ERAS) if a<=y<=b]
    if not i: return None
    i=i[0]; pt=Point(lon,lat); res=[]
    for k in tree[i].query(pt):
        p,g=F[i][k]
        if p['a']<=y<=p['b'] and g.contains(pt): res.append(KO.get(p['n'],p['n'])+('*' if p.get('fill') or p.get('fix') else ''))
    # 근처(약 30km)
    if not res:
        for k in tree[i].query(pt.buffer(0.3)):
            p,g=F[i][k]
            if p['a']<=y<=p['b'] and g.distance(pt)<0.3: res.append('~'+KO.get(p['n'],p['n']))
    return res
R=[]
for e in D['ev']:
    if e['y']>2024: e['y2']=2024
    R.append(dict(e,pol=at(e['lat'],e['lon'],e['y'])))
json.dump(R,open(CACHE+'ev_pol.json','w', encoding='utf8', newline=''),ensure_ascii=False)
S=[]
for s in D['st']:
    if s['lat'] is None: continue
    S.append(dict(s,pol=at(s['lat'],s['lon'],s['y'])))
json.dump(S,open(CACHE+'st_pol.json','w', encoding='utf8', newline=''),ensure_ascii=False)
print(len(R),len(S))

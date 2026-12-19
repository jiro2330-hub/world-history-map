import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json
from shapely.geometry import Point
from fix2 import load
F=load(); D=json.load(open(CACHE+'ev.json', encoding='utf8')); KO=D['ko']
KO.update({"Byeonhan":"변한(가야 연맹)","Manchukuo":"만주국","Kingdom of Hawaii":"하와이 왕국","Republic of Hawaii":"하와이 공화국","Ryukyu Kingdom":"류큐 왕국","Hubaekje":"후백제"})
ERAS=[(-3400,-501),(-500,499),(500,1499),(1500,1775),(1776,2026)]
def at(lat,lon,y):
    y=min(y,2024); i=[k for k,(a,b) in enumerate(ERAS) if a<=y<=b][0]; pt=Point(lon,lat); top=None
    for p,g in F[i]:
        b=g.bounds
        if p['a']<=y<=p['b'] and b[0]<=lon<=b[2] and b[1]<=lat<=b[3] and g.contains(pt): top=KO.get(p['n'],p['n'])
    return top
R=[dict(e,top=at(e['lat'],e['lon'],e['y'])) for e in D['ev']]
json.dump(R,open(CACHE+'ev_top.json','w', encoding='utf8', newline=''),ensure_ascii=False)
old={r['id']:r['pol'] for r in json.load(open(CACHE+'ev_pol.json', encoding='utf8'))}
ch=[(r['y'],r['id'],r['t'][:16],old[r['id']],r['top']) for r in R if (old[r['id']] or [None])[-1:]!=[r['top']] and not (old[r['id']] and r['top'] in [x.strip('*~') for x in old[r['id']]] and len(old[r['id']])==1)]
for c in ch: print(c)
print('empty now',sum(1 for r in R if not r['top']))

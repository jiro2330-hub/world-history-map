import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json,sys
from shapely.geometry import Point
from fix2 import load
F=load(); KO=json.load(open(CACHE+'ev.json', encoding='utf8'))['ko']
KO.update({"Byeonhan":"변한(가야 연맹)","Manchukuo":"만주국","Kingdom of Hawaii":"하와이 왕국","Republic of Hawaii":"하와이 공화국","Ryukyu Kingdom":"류큐 왕국","Hubaekje":"후백제","Dongye":"동예","Dong-okjeo":"동옥저"})
ERAS=[(-3400,-501),(-500,499),(500,1499),(1500,1775),(1776,2026)]
def at(lat,lon,y):
    i=[k for k,(a,b) in enumerate(ERAS) if a<=y<=b][0]; pt=Point(lon,lat); top=None
    for p,g in F[i]:
        if p['a']<=y<=p['b'] and g.bounds[0]<=lon<=g.bounds[2] and g.bounds[1]<=lat<=g.bounds[3] and g.contains(pt): top=KO.get(p['n'],p['n'])
    return top or '-'
P=json.loads(sys.argv[1]); y0,y1=int(sys.argv[2]),int(sys.argv[3])
for name,(lat,lon) in P.items():
    prev=None; segs=[]
    for y in range(y0,y1+1):
        v=at(lat,lon,y)
        if v!=prev: segs.append([y,v]); prev=v
    print(name+': '+' | '.join(f'{a}~ {v}' for a,v in segs))

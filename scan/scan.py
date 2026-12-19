
import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json,re,sys,numpy as np
from shapely.geometry import Polygon,MultiPolygon
from shapely import contains_xy, prepare
def loadjs(path):
    s=open(path,encoding='utf8').read(); i=s.index('{"type"'); 
    # find matching end: last '}' before ';' at end
    j=s.rindex('}'); return json.loads(s[i:j+1])
def decode(t):
    tr=t.get('transform'); arcs=[]
    for a in t['arcs']:
        x=y=0; pts=[]
        for p in a:
            if tr: x+=p[0];y+=p[1]; pts.append((x*tr['scale'][0]+tr['translate'][0], y*tr['scale'][1]+tr['translate'][1]))
            else: pts.append(tuple(p))
        arcs.append(pts)
    def ring(r):
        out=[]
        for k in r:
            a=arcs[k] if k>=0 else arcs[~k][::-1]
            out.extend(a if not out else a[1:])
        return out
    def geom(g):
        try:
            if g['type']=='Polygon': return Polygon(ring(g['arcs'][0]),[ring(h) for h in g['arcs'][1:]]).buffer(0)
            if g['type']=='MultiPolygon': return MultiPolygon([Polygon(ring(p[0]),[ring(h) for h in p[1:]]) for p in g['arcs']]).buffer(0)
        except Exception as e: return None
    return geom
era=int(sys.argv[1]); Y0,Y1=int(sys.argv[2]),int(sys.argv[3])
L=loadjs(ROOT+'data/land.js'); lg=decode(L)
land=[lg(g) for g in list(L['objects'].values())[0].get('geometries',[list(L['objects'].values())[0]])]
from shapely.ops import unary_union
land=unary_union([g for g in land if g])
xs,ys=np.meshgrid(np.arange(-180,180,1.0)+.5,np.arange(-60,80,1.0)+.5); xs=xs.ravel();ys=ys.ravel()
m=contains_xy(land,xs,ys); xs,ys=xs[m],ys[m]; print('landpts',len(xs))
T=loadjs(ROOT+f'data/borders_e{era}.js'); dg=decode(T)
G=list(T['objects'].values())[0]['geometries']
NY=Y1-Y0+1; cov=np.zeros((NY,len(xs)),bool)
for g in G:
    p=g['properties']; a,b=max(p['a'],Y0),min(p['b'],Y1)
    if a>b: continue
    s=dg(g)
    if s is None or s.is_empty: continue
    minx,miny,maxx,maxy=s.bounds; sel=(xs>=minx)&(xs<=maxx)&(ys>=miny)&(ys<=maxy)
    if not sel.any(): continue
    idx=np.where(sel)[0]; inside=contains_xy(s,xs[idx],ys[idx])
    cov[a-Y0:b-Y0+1, idx[inside]]=True
np.savez(CACHE+f'cov{era}.npz',cov=cov,xs=xs,ys=ys,Y0=Y0)
# internal holes: uncovered run bounded by covered years
holes=[]
for j in range(len(xs)):
    c=cov[:,j]; 
    if not c.any(): continue
    first,last=np.argmax(c),NY-1-np.argmax(c[::-1])
    k=first
    while k<=last:
        if not c[k]:
            e=k
            while not c[e]: e+=1
            holes.append((k+Y0,e-1+Y0,xs[j],ys[j])); k=e
        else: k+=1
from collections import defaultdict
grp=defaultdict(list)
for a,b,x,y in holes: grp[(a,b)].append((x,y))
for (a,b),pts in sorted(grp.items(),key=lambda kv:-len(kv[1]))[:40]:
    P=np.array(pts); print(a,b,'pts',len(pts),'center',P.mean(0).round(1),'bbox',P.min(0),P.max(0))

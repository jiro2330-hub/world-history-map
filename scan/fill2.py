
import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json,sys
from collections import defaultdict
from shapely.geometry import mapping,MultiPolygon,shape
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import STRtree
exec(open('scan.py', encoding='utf8').read().split("era=int")[0])
era=int(sys.argv[1]); Y0,Y1=int(sys.argv[2]),int(sys.argv[3]); MAXGAP=20
SKIP={"Empire of Japan","Nazi Germany","Kingdom of Italy"}
T=loadjs(ROOT+f'data/borders_e{era}.js'); dg=decode(T)
feats=[]
for g in list(T['objects'].values())[0]['geometries']:
    s=dg(g)
    if s is not None and not s.is_empty: feats.append((g['properties'],s))
added=[]  # (props,geom)
def build():
    G=[s for _,s in feats]+[s for _,s in added]; P=[p for p,_ in feats]+[p for p,_ in added]
    return STRtree(G),G,P
def cut(piece,y,T3):
    tree,G,P=T3; idx=tree.query(piece)
    cov=[G[i] for i in idx if P[i]['a']<=y<=P[i]['b']]
    return piece.difference(unary_union(cov)) if cov else piece
def clean(p,minpart=0.15):
    if p is None or p.is_empty: return None
    p=p.buffer(0)
    parts=[p] if p.geom_type=='Polygon' else [g for g in getattr(p,'geoms',[]) if g.geom_type=='Polygon']
    parts=[g for g in parts if g.area>minpart]
    return MultiPolygon(parts) if parts else None
def emit(props,groups,tag):
    for a,b,g in groups:
        g=clean(g.simplify(0.02))
        if g is None or g.area<0.3: continue
        added.append(({**props,"a":a,"b":b,"fill":tag},g))
def group(runs):
    gs=[]
    for y,g in runs:
        if gs and gs[-1][2].symmetric_difference(g).area<0.05: gs[-1][1]=y
        else: gs.append([y,y,g])
    return gs
def sweep(s0,start,step,T3,limit):
    runs=[];piece=s0;y=start
    while Y0<=y<=Y1 and abs(y-start)<MAXGAP:
        nxt=clean(cut(piece,y,T3))
        if nxt is None: return runs,None
        runs.append((y,nxt)); piece=nxt; y+=step
    return runs,piece   # piece = 끝까지 안 채워진 부분
# ① 같은 이름 잇기
byname=defaultdict(list)
for p,s in feats: byname[p['n']].append((p,s))
T3=build()
for n,L in byname.items():
    L.sort(key=lambda x:x[0]['a'])
    for (p0,s0),(p1,s1) in zip(L,L[1:]):
        ga,gb=p0['b']+1,p1['a']-1
        if gb<ga or gb-ga+1>25 or gb<Y0 or ga>Y1: continue
        runs=[]
        for y in range(max(ga,Y0),min(gb,Y1)+1):
            g=clean(cut(s0,y,T3))
            if g is not None: runs.append((y,g))
        emit(p0,group(runs),1)
print('phase1',len(added))
# ② 직전 소유국
T3=build(); n1=len(added)
for p0,s0 in feats:
    if p0['n'] in SKIP and p0['b']>=1942: continue
    runs,rem=sweep(s0,p0['b']+1,1,T3,MAXGAP)
    if not runs: continue
    if rem is not None:  # 오래 비는 부분 제외
        runs=[(y,clean(g.difference(rem.buffer(0.01)))) for y,g in runs]; runs=[(y,g) for y,g in runs if g is not None]
    emit(p0,group(runs),2)
print('phase2',len(added)-n1)
# ③ 직후 소유국 (남은 구멍, 1943년 이후)
T3=build(); n2=len(added)
for p1,s1 in feats:
    if p1['a']<1944: continue
    runs,rem=sweep(s1,p1['a']-1,-1,T3,MAXGAP)
    if not runs: continue
    if rem is not None:
        runs=[(y,clean(g.difference(rem.buffer(0.01)))) for y,g in runs]; runs=[(y,g) for y,g in runs if g is not None]
    emit(p1,group(sorted(runs)),3)
print('phase3',len(added)-n2)
out=[]
for p,g in added:
    mp=MultiPolygon([orient(x,sign=-1.0) for x in g.geoms])
    out.append({"type":"Feature","properties":p,"geometry":mapping(mp)})
for p,g in sorted(added,key=lambda x:-x[1].area)[:45]: print(p['fill'],p['n'],p['a'],p['b'],round(g.area,1))
json.dump(out,open(f'fill{era}.json','w', encoding='utf8', newline=''),separators=(',',':'))
print('total',len(out))

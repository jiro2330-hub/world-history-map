import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
# 모든 사건 위치·연도에서 어느 정치체가 덮는지 계산
import json,sys,pickle,subprocess
sys.path.insert(0,ROOT+'scan')
from shapely.geometry import shape, Point, Polygon, MultiPolygon
from shapely.strtree import STRtree
def loadjs(path):
    s=open(path,encoding='utf8').read(); i=s.index('{"type"'); j=s.rindex('}'); return json.loads(s[i:j+1])
def decoder(t):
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
        except Exception: return None
    return geom
def loadfeat(path,var):
    s=open(path,encoding='utf8').read()
    out=subprocess.check_output(['node','-e',f'global.window={{}};eval(require("fs").readFileSync("{path}","utf8"));console.log(JSON.stringify(window.{var}))'])
    return json.loads(out)
F={}
for i in range(5):
    T=loadjs(ROOT+f'data/borders_e{i}.js'); dg=decoder(T)
    feats=[]
    for g in list(T['objects'].values())[0]['geometries']:
        p=dict(g['properties']); gm=dg(g)
        if gm is None or gm.is_empty: continue
        if p['n']=="Republic of China" and p['a']>=1950: p['n']=p['w']="Taiwan"
        if i==3 and p['n']=="Golden Horde" and p['a']>=1547: p['n']="Northern Yuan" if p['a']<1635 else "Khalkha Mongols"
        feats.append((p,gm))
    if i in (3,4):
        for f in loadfeat(ROOT+f'data/borders_fill_e{i}.js','BORDERS_FILL')[str(i)]:
            p=f['properties']; p['fill']=1; feats.append((p,shape(f['geometry']).buffer(0)))
    if i==2:
        X=loadfeat(ROOT+'data/borders_fix_e2.js','BORDERS_FIX')['2']
        rm={(r['n'],r['a'],r['b']) for r in X['remove']}
        feats=[x for x in feats if (x[0]['n'],x[0]['a'],x[0]['b']) not in rm]
        for f in X['add']:
            p=f['properties']; p['fix']=1; feats.append((p,shape(f['geometry']).buffer(0)))
    F[i]=feats; print(i,len(feats),flush=True)
pickle.dump(F,open(CACHE+'feats.pkl','wb'))

# 육지 도형(섬 보충용): data/land.js → CACHE/land.pkl
from shapely.ops import unary_union
LT=loadjs(ROOT+'data/land.js'); ldg=decoder(LT)
lg=[ldg(g) for g in LT['objects']['land']['geometries']]
LANDG=unary_union([g for g in lg if g is not None and not g.is_empty])
pickle.dump(LANDG,open(CACHE+'land.pkl','wb'))
print('land',LANDG.geom_type,round(LANDG.area,2))

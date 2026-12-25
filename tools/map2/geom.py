import pickle,shapely,sys,time,hashlib,collections,os
from shapely.geometry import MultiPolygon,Polygon,box
from shapely.ops import unary_union
from shapely import make_valid,STRtree
from base import polys
from multiprocessing import Pool
land,C=pickle.load(open('base.pkl','rb')); F,ko=pickle.load(open('feats.pkl','rb'))
mp=lambda g:MultiPolygon(polys(g))
KM=12364
def km2(p): import math; return p.area*KM*math.cos(math.radians(max(-80,min(80,p.centroid.y))))
if not os.path.exists('main.pkl'):
    main=[make_valid(p.simplify(.02)) for p in land if km2(p)>3000 and p.bounds[1]>-60]
    main=[q for p in main for q in polys(p)]
    mainU=unary_union(main); ocean_strip=mainU.intersection(mainU.boundary.buffer(.35)) 
    # 현대 나라 칸: 본토만, 바다 쪽은 .12도 넉넉히
    cs={n:make_valid(g.simplify(.01)) for n,g in C.items() if n!='Antarctica'}
    big={n:mp(unary_union([p for p in polys(g) if km2(p)>3000 or km2(p)>0.5*km2(max(polys(g),key=km2)) and km2(p)>900])) for n,g in cs.items()}
    big={n:g for n,g in big.items() if not g.is_empty}
    names=list(big); T=STRtree([big[n] for n in names]); cell={}
    for i,n in enumerate(names):
        g=make_valid(big[n].simplify(.05)).buffer(.13,quad_segs=2)
        o=[big[names[k]] for k in T.query(g) if k!=i]
        cell[n]=mp(unary_union([g,big[n]]).difference(unary_union(o)) if o else g)
    pickle.dump((main,mainU,ocean_strip,big,cell),open('main.pkl','wb'))
main,mainU,strip,big,cell=pickle.load(open('main.pkl','rb'))
names=list(cell); B50={n:make_valid(big[n].simplify(.05)) for n in names}; BT=STRtree([B50[n] for n in names])
mT=STRtree(polys(strip)); mP=polys(strip)
D=.2
def opened(g,d=D): return g.buffer(-d,quad_segs=2,join_style='mitre').buffer(d*1.02,quad_segs=2,join_style='mitre')
def snap(P,Uf=None):
    parts=[]; full=[]
    shapely.prepare(P)
    for k in BT.query(P,predicate='intersects'):
        n=names[k]; c=B50[n]; small=km2(c)<60000
        A=P.intersection(c); fr=A.area/c.area
        if fr>.985 or (small and fr>.75): full.append(n); continue
        if fr<.004 and A.area<.35: continue
        if small and fr<.2: continue
        gap=opened(c.difference(P)); 
        if gap.is_empty: full.append(n); continue
        if fr>.6 and Uf is not None:
            keep=[]
            for q in polys(gap):
                if q.area>.25*c.area or Uf().intersection(q).area>.2*q.area: keep.append(q)
            if not keep: full.append(n); continue
            gap=unary_union(keep)
        A1=opened(A)
        if A1.is_empty: continue
        r=cell[n].difference(gap).intersection(A1.buffer(.45,quad_segs=2))
        r=[q for q in polys(r) if q.area>.01 and q.intersects(A1)]
        if r: parts+=r
    return full,parts
def grow(P,U):
    # 같은 땅덩이에서 바다까지 남은 띠를 채움
    b=P.buffer(.33,quad_segs=2); s=[mP[k] for k in mT.query(b)]
    if not s: return P
    G=b.intersection(unary_union(s) if len(s)>1 else s[0]).difference(P)
    if not U.is_empty: G=G.difference(U)
    Pn=P.buffer(.01,quad_segs=1); g=[q for q in polys(G) if q.area>.0008 and q.intersects(Pn)]
    if not g: return P
    g=unary_union([q.buffer(.07,quad_segs=1).simplify(.04) for q in g])
    if not U.is_empty: g=g.difference(U)
    return make_valid(unary_union([P,g]))
W=[make_valid(shapely.set_precision(make_valid(f[4]),1e-4)) for f in F]; WT=STRtree(W)
def job(i):
    f=F[i]; p=f[3]; P=W[i]
    try:
        def near(lim):
            U=[W[k] for k in WT.query(P.buffer(.4)) if k!=i and F[k][0]==f[0] and F[k][3]['a']<=p['b'] and F[k][3]['b']>=p['a']]
            U=[u for u in U if u.intersection(P).area<.3*min(u.area,P.area)]
            return unary_union(U).difference(P) if U else Polygon()
        if f[0]==4 and p['b']>=1800:
            memo=[]
            def Uf():
                if not memo: memo.append(near(0))
                return memo[0]
            full,parts=snap(P,Uf); isl=[q for q in polys(P)]
            g=unary_union([cell[n] for n in full]+parts) if full or parts else None
            if g is not None and not g.is_empty:
                m=P.intersection(mainU).area; got=g.intersection(P).area
                if m<.02 or got>.8*m: 
                    rest=[q for q in isl if not q.intersects(g)]  # 칸에 안 걸린 작은 조각은 그대로
                    return i,mp(unary_union([g]+rest)),'snap'
        U=near(0)
        return i,mp(grow(P,U)),'grow'
    except Exception as e: return i,mp(P),'ERR '+str(e)[:80]
if __name__=='__main__':
    lim=sys.argv[1:] ; ids=range(len(F)) if not lim else list(range(0,len(F),int(lim[0])))
    t=time.time(); 
    with Pool(2) as p: R=p.map(job,ids,chunksize=8)
    print(len(R),round(time.time()-t),collections.Counter(r[2][:20] for r in R),sum(shapely.get_num_coordinates(r[1]) for r in R),sum(shapely.get_num_coordinates(W[r[0]]) for r in R))
    pickle.dump(R,open('geom_test.pkl' if lim else 'geom.pkl','wb'))

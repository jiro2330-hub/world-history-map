import json,shapely,numpy as np,pickle,collections,sys
from shapely.geometry import shape
from shapely import STRtree
land,C=pickle.load(open('base.pkl','rb')); G=[shapely.make_valid(g) for g in C.values()]; N=list(C)
xs,ys=np.meshgrid(np.arange(-179.75,180,.5),np.arange(-56,83,.5)); X=xs.ravel();Y=ys.ravel(); P=shapely.points(X,Y); W=np.cos(np.radians(Y))*3091
def own(G,N,last=True):
    o=np.full(len(P),None,object); i,j=STRtree(P).query(G,predicate='intersects')
    for a,b in zip(i,j): o[b]=N[a]
    return o
ne=own(G,N); m=np.array([v is not None for v in ne])
E=[json.loads(l) for l in open('b/e4.jsonl')]
for y in map(int,sys.argv[1:]):
    F=[f for f in E if f['properties']['a']<=y<=f['properties']['b']]; o=own([shapely.make_valid(shape(f['geometry'])) for f in F],[f['properties']['n'] for f in F])
    c=collections.defaultdict(collections.Counter)
    for k in np.where(m)[0]: c[ne[k]][o[k]]+=W[k]
    print('==',y)
    for n,k in c.items():
        t=k.most_common()
        bad=[(a,int(v)) for a,v in t[1:] if v>9000]
        if bad or t[0][0] is None: print(n,'|',t[0][0],'|',bad)
def lst(y,w,v):
    F=[f for f in E if f['properties']['a']<=y<=f['properties']['b']]; o=own([shapely.make_valid(shape(f['geometry'])) for f in F],[f['properties']['n'] for f in F])
    print(y,w,v,[(X[k],Y[k]) for k in np.where((ne==w)&(o==v))[0]][::7][:25])
if len(sys.argv)<2:
    lst(1995,'Russia',None);lst(1985,'Afghanistan','Union of Soviet Socialist Republics');lst(2024,'Azerbaijan','Republic of Armenia');lst(1995,'Bosnia and Herz.','Bosnia and Herzegovina');lst(2024,'Indonesia',None);lst(2024,'Chile',None)

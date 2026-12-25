import json,pickle,shapely,numpy as np,sys,collections
from shapely.geometry import shape
A=pickle.load(open('/tmp/w/app.pkl','rb')); O=pickle.load(open('/tmp/clio.pkl','rb'))
C=[(f['properties']['name'],shapely.make_valid(shape(f['geometry']))) for f in json.load(open('/tmp/w/countries-50m.geojson'))['features']]
ERA=lambda y:0 if y<-750 else 1 if y<477 else 2 if y<1500 else 3 if y<1800 else 4
import re
h=open('/home/claude/app/index.html').read(); m=re.search(r'const ERAS = \[(.*?)\];',h,re.S).group(1); R=[(int(a),int(b)) for a,b in re.findall(r'a:(-?\d+), ?b:(-?\d+)',m)]; print(R)
def era(y): return next(i for i,(a,b) in enumerate(R) if a<=y<=b)
step=0.25
xs,ys=np.meshgrid(np.arange(-179.9,180,step),np.arange(-56,78,step)); X=xs.ravel();Y=ys.ravel()
cid=np.full(X.size,-1)
for i,(n,g) in enumerate(C):
    if n=='Antarctica': continue
    b=g.bounds; k=np.where((X>=b[0])&(X<=b[2])&(Y>=b[1])&(Y<=b[3]))[0]; shapely.prepare(g); cid[k[shapely.contains_xy(g,X[k],Y[k])]]=i
L=np.where(cid>=0)[0]; X=X[L];Y=Y[L];cid=cid[L]; W=np.cos(np.radians(Y))*(step*111.2)**2; print(len(X))
def own(feats):
    o=np.full(X.size,None,dtype=object)
    for n,g in feats:
        b=g.bounds; k=np.where((X>=b[0])&(X<=b[2])&(Y>=b[1])&(Y<=b[3]))[0]
        if len(k): shapely.prepare(g); o[k[shapely.contains_xy(g,X[k],Y[k])]]=n
    return o
def app(y):
    e=era(y); return own([(a[3]['n'],a[4]) for a in A if a[0]==e and a[3]['a']<=y<=a[3]['b']])
def new(y):
    F=[(p['Name'],g) for p,g in O if p['FromYear']<=y<=p['ToYear'] and p['Type']=='POLITY']; F.sort(key=lambda t:-t[1].area); return own(F)
if __name__=='__main__':
    print(collections.Counter(p['Type'] for p,_ in O))
    for y in map(int,sys.argv[1:]):
        a=app(y); print('\n=====',y)
        for i,(n,g) in enumerate(C):
            k=np.where(cid==i)[0]
            if len(k)<3: continue
            c=collections.Counter()
            for j in k: c[a[j]]+=W[j]
            T=sum(c.values()); top=c.most_common(1)[0]
            bad=[(o,v,[(round(X[j],1),round(Y[j],1)) for j in k if a[j]==o]) for o,v in c.items() if o!=top[0] and v>6000 and v/T>.02]
            if bad: print(n,'|',top[0],round(top[1]/T,2),'|',*[f'{o}:{int(v)}km2@{P[len(P)//2]}' for o,v,P in sorted(bad,key=lambda t:-t[1])[:5]])

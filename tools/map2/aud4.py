# 연도마다 큰 땅 덩어리(>40만km²)가 이웃 연도와 달리 갑자기 비는지
import json,shapely,numpy as np
from shapely.geometry import shape
from shapely import STRtree
import pickle,collections
land,C=pickle.load(open('base.pkl','rb')); G=[shapely.make_valid(g) for g in C.values()]; N=list(C)
xs,ys=np.meshgrid(np.arange(-179.5,180,1),np.arange(-56,75,1)); P=shapely.points(xs.ravel(),ys.ravel()); T=STRtree(P)
ne=np.full(len(P),'',object); i,j=T.query(G,predicate='intersects')
for a,b in zip(i,j): ne[b]=N[a]
Ys=np.arange(-3400,2025); M=np.zeros((len(P),len(Ys)),bool)
for e in range(5):
    for l in open(f'b/e{e}.jsonl'):
        f=json.loads(l); p=f['properties']; k=T.query(shapely.make_valid(shape(f['geometry'])),predicate='intersects')
        M[np.ix_(k,range(max(0,p['a']+3400),min(len(Ys),p['b']+3401)))]=True
R=collections.Counter()
for k in np.where(ne!='')[0]:
    v=M[k]; z=np.where(np.diff(v.astype(int)))[0]
    for s,t in zip(z,z[1:]):
        if not v[s+1] and t-s<=15: R[(ne[k],int(Ys[s+1]),int(Ys[t]))]+=1
for (n,a,b),c in sorted(R.items(),key=lambda t:-t[1])[:45]: print(n,a,b,c)
print('=====')
c=[(p,g) for p,g in pickle.load(open('/tmp/clio.pkl','rb')) if p['Type']=='POLITY']
pre=lambda k,y:None
gr=collections.defaultdict(list)
for k in np.where(ne!='')[0]:
    v=M[k]; z=np.where(np.diff(v.astype(int)))[0]
    for s,t in zip(z,z[1:]):
        if not v[s+1] and t-s<=25: gr[(int(Ys[s+1]),int(Ys[t]))].append(k)
for (a,b),ks in sorted(gr.items(),key=lambda t:-len(t[1])):
    if len(ks)<4: break
    r=collections.Counter()
    for y in {a,b}:
        fs=[(p,g) for p,g in c if p['FromYear']<=y<=p['ToYear']]
        for p,g in fs:
            n=sum(shapely.intersects(g,P[ks])); 
            if n: r[(p['Name'],p['FromYear'],p['ToYear'])]+=int(n)
    print(a,b,len(ks),collections.Counter(ne[ks]).most_common(3),'|',r.most_common(4))

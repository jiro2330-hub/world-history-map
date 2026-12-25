import pickle,shapely
from shapely import STRtree
from collections import Counter
land,C=pickle.load(open('base.pkl','rb')); T,add=pickle.load(open('isl10b.pkl','rb')); n=len(land); cn=list(C.items()); tr=STRtree([g for _,g in cn])
none=Counter()
for k,L in T.items():
    if k>=n: continue
    p=land[k].centroid; last=L[-1][2] if L else ''
    for i,t in enumerate(L):
        if t[2]=='Nazi Germany' and t[0]==1936 and i and last in('Republic of Croatia','Kingdom of Norway','Kingdom of Sweden'):
            e=1944 if 'Sweden' in last else 1940 if 'Croatia' in last else 1939; L[i-1][1]=e
            if e<t[1]: t[0]=e+1
            else: L[i]=None
    T[k]=[t for t in L if t]
    if not any(t[1]==2024 for t in L if t):
        q=tr.query(land[k],predicate='intersects'); none[cn[q[0]][0] if len(q) else '?']+=1
pickle.dump((T,add),open('isl10b.pkl','wb')); print(none.most_common(70))

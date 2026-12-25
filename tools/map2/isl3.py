import pickle
from collections import Counter
land,C=pickle.load(open('base.pkl','rb')); T,add=pickle.load(open('isl10b.pkl','rb')); n=len(land); c=0
for k,L in T.items():
    if k>=n: continue
    p=land[k].centroid; X=[]
    for t in L:
        if t[2]=='Nazi Germany' and t[0]<1941:
            gr=19<p.x<28.5 and 34<p.y<41.2; de=6<p.x<15 and p.y>53
            if gr:
                X.append([t[0],1940,'Kingdom of Greece']); t=[1941,t[1],t[2]]; c+=1
            elif not de and t[0]<1940: print(round(p.x,1),round(p.y,1),L[-6:]); 
        if t[0]<=t[1]: X.append(t)
    T[k]=X
print(c); pickle.dump((T,add),open('isl10b.pkl','wb'))
# 이상한 주인: 1900~2024 나라별 섬 수
for y in (1910,1938,1960,2024): print(y,Counter(next((t[2] for t in L if t[0]<=y<=t[1]),None) for L in T.values()).most_common(60))

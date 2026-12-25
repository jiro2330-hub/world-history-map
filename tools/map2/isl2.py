import sys,pickle; 
exec(open('isl.py').read().split("if __name__=='__main__'")[0])
T,add=pickle.load(open('isl10.pkl','rb')); n=len(land)
names={f[3]['n'] for f in F}; print([x for x in names if 'Ryu' in x])
EU={'Spain','Portugal','Italy','Greece','France','United Kingdom','Denmark','Sweden','Norway','Croatia','Japan','South Korea','North Korea','China','Turkey','Finland','Estonia','Germany','Netherlands','Ireland'}
allr=[(k,land[k]) for k in T if k<n]; filled=gap=0
for k,p in allr:
    q=[int(j) for j in CT.query(p,predicate='intersects')]; ne=CN[max(q,key=lambda j:CN[j][1].intersection(p).area)][0] if q else None
    if ne is None:
        j=int(CT.nearest(p)); ne=CN[j][0] if CN[j][1].distance(p)<.1 else None
    c=p.centroid; L=T[k]
    # 앞뒤 주인이 같은 짧은 공백
    M=[]
    for t in L:
        if M and M[-1][2]==t[2] and 1<t[0]-M[-1][1]<=12: M[-1]=[M[-1][0],t[1],t[2]]; gap+=1
        else: M.append(list(t))
    if ne in PT and ne not in SKIP and ne not in SOV:
        d=big[ne].distance(p); lo=1500 if ne in EU else 1700
        if d>4: lo=1900
        if ne=='Portugal' and c.x<-15: lo=1500
        if c.y>74 or c.y<-50: lo=1925
        if ne=='Japan' and c.y<28.6 and c.x<131.5: lo=1879
        if ne=='Japan' and c.x>139.9 and c.y<28: lo=1876
        if ne=='Russia' and 144<c.x<157 and 43<c.y<51.2: lo=1945
        if ne=='India' and 92<c.x<95 and c.y<15: lo=1858
        if ne=='United States of America': lo=max(lo,1867 if c.x<-130 and c.y>50 else 1898 if c.x<-150 or c.x>160 else 1783 if c.x>-82 else 1848)
        if ne=='Canada': lo=max(lo,1763)
        if ne=='New Zealand': lo=1840
        if ne=='Australia': lo=1829
        have=lambda y:any(a<=y<=b for a,b,_ in M)
        ys=[y for y in range(lo,1945) if not have(y)]; 
        for y in ys:
            o=cellown(ne,y)
            if o: M.append([y,y,o]); filled+=1
        M.sort(); X=[]
        for t in M:
            if X and X[-1][2]==t[2] and X[-1][1]==t[0]-1: X[-1][1]=t[1]
            else: X.append(t)
        M=X
    if ne=='Japan' and c.y<28.6 and c.x<131.5 and 'Ryukyu Kingdom' in names: M=[[max(t[0],1879),t[1],t[2]] if t[1]>=1879 else t for t in M if t[1]>=1879 or t[1]<1429]+([[1429,1878,'Ryukyu Kingdom']] if c.y<28 else []); M.sort()
    if ne in('Hong Kong','Macao'):
        e=1997 if ne=='Hong Kong' else 1999; M=[t if t[1]<=e else [t[0],e,t[2]] for t in M if t[0]<=e]+[[e+1,2024,"People's Republic of China"]]
    T[k]=M
print('짧은 공백',gap,'채운 해',filled,'빈 섬',sum(not v for v in T.values()))
pickle.dump((T,add),open('isl10b.pkl','wb'))
for q,nm in [((3,39.6),'마요르카'),((142.2,27.1),'오가사와라'),((125.3,24.8),'미야코'),((114.17,22.28),'홍콩'),((25.4,37.05),'낙소스'),((-25.5,37.8),'아조레스'),((124.7,37.95),'백령'),((92.8,12),'안다만'),((-157.9,21.5),'오아후')]:
    k,p=min(allr,key=lambda t:t[1].distance(Point(q))); print(nm,T[k][-6:])

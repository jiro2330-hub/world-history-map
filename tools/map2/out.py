import pickle,json,shapely
from base import polys
F,ko=pickle.load(open('feats.pkl','rb')); R={r[0]:r for r in pickle.load(open('geom.pkl','rb'))}
fh=[open(f'b/e{e}.jsonl','w') for e in range(5)]
rd=lambda c:[[round(x,3),round(y,3)] for x,y in c]
import collections; err=[]
from shapely.geometry import box
HK=box(113.75,22.1,114.5,22.6)
extra=[]
for i,f in enumerate(F):
    if f[0]==4 and f[3]['n']=='British Colonial Empire' and f[3]['a']==1996:
        g=R[i][1]; q=g.intersection(HK); f[3]['b']=1997
        c=[f[0],f[1],-1,dict(f[3]),g.difference(HK)]; c[3].update(a=1998,b=1999); extra.append((c,c[4]))
        d=[f[0],f[1],-1,{'n':"People's Republic of China",'a':1998,'b':1999,'w':'China','g':''},q]; extra.append((d,q)); print('홍콩',q.area)
# 검토에서 찾은 오류: 추코트카 서경 부분 빠짐, 1980년대 아프가니스탄 안 소련 조각, 2024년 카라바흐
land,C=pickle.load(open('base.pkl','rb')); mv=shapely.make_valid
CH=mv(C['Russia']).intersection(box(-180,60,-168,73)).buffer(.13).intersection(box(-180,60,-168.9,73)); AF=mv(C['Afghanistan']); AZ=mv(C['Azerbaijan'])
w=shapely.Point(-175,66.5); e=shapely.Point(178.5,66.5); cnt=[0,0,0]
idx=[i for i,f in enumerate(F) if f[0]==4 and i in R]
W=[(F[i][3]['a'],F[i][3]['b']) for i in idx if R[i][1].intersects(w)]
for i in idx:
    p=F[i][3]; g=R[i][1]; h=g
    if R[i][1].bounds[2]>177 and g.intersects(e) and not any(a<=p['b'] and p['a']<=b for a,b in W): h=mv(h).union(CH); cnt[0]+=1; print(p['n'],p['a'],p['b'])
    if 1979<=p['a']<=1986:
        if p['n']=='Union of Soviet Socialist Republics': h=mv(h).difference(AF); cnt[1]+=1; print('소련',p['a'],p['b'])
        if p['n']=='Afghanistan': h=mv(h).union(AF); print('아프간',p['a'],p['b'])
    if p['a']==2024 and p['n']=='Republic of Armenia': h=mv(h).difference(AZ); cnt[2]+=1
    if p['a']==2024 and p['n']=='Republic of Azerbaijan': h=mv(h).union(AZ)
    if h is not g: R[i]=(i,h,R[i][2])
print(cnt)
# 비어 있던 해 채우기와 돌궐 이름 바로잡기 (docs/검증목록.md 지도 검토 2026-12-25)
UP=[(p,g) for p,g in pickle.load(open('/tmp/clio.pkl','rb')) if p['Type']=='POLITY']; LU=shapely.unary_union([mv(q) for q in land if q.area>.05])
def ch(a): return 0 if a<=-501 else 1 if a<=499 else 2 if a<=1499 else 3 if a<=1775 else 4
def at(a,b,not_=()): return mv(shapely.unary_union([mv(R[i][1]) for i,f in enumerate(F) if i in R and f[0]==ch(a) and f[3]['a']<=b and f[3]['b']>=a and f[3]['n'] not in not_]))
def get(n,a,b): return mv(shapely.unary_union([mv(R[i][1]) for i,f in enumerate(F) if i in R and f[3]['n']==n and f[3]['a']<=b and f[3]['b']>=a]))
def put(n,a,b,g,w=None,gg='',mn=.15):
    g=shapely.MultiPolygon([q for q in polys(mv(g)) if q.area>mn])
    if g.is_empty: print('빈칸',n,a,b); return
    R[len(F)]=(len(F),g,'snap'); F.append([ch(a),0,-1,{'n':n,'a':a,'b':b,'w':w or n,'g':gg},g]); print('추가',n,a,b,round(g.area,1))
nc=lambda *N: shapely.unary_union([mv(C[n]).buffer(.13) for n in N])
US=nc('United States of America'); US=mv(C['United States of America']).union(US.difference(mv(C['Mexico'])).difference(mv(C['Canada'])).intersection(box(-125,24,-96,49)))
def cut(i,cell,years,to,w=None,gg=''):   # i번 나라 중 cell 안쪽을 years 기간에 to로 바꾼다
    f=F[i]; p=f[3]; g=mv(R[i][1]); x=g.intersection(cell)
    if x.area<.2: return
    a,b=max(p['a'],years[0]),min(p['b'],years[1])
    if a>b: return
    A,B=p['a'],p['b']; rest=g.difference(cell)
    def add(n,a,b,g,w,gg):
        if a<=b and not g.is_empty: extra.append(([f[0],0,-1,{'n':n,'a':a,'b':b,'w':w,'g':gg},g],g))
    if A<a: add(p['n'],A,a-1,g,p['w'],p['g'])
    if b<B: add(p['n'],b+1,B,g,p['w'],p['g'])
    if to: add(to,a,b,x,w or to,gg)
    if rest.area<.05: R.pop(i); 
    else: R[i]=(i,rest,'snap'); p['a'],p['b']=a,b
    print('바꿈',p['n'],a,b,'→',to,round(x.area,1))
cell=lambda n: mv(C[n]).union(nc(n).difference(shapely.unary_union([mv(g) for m,g in C.items() if m!=n and mv(g).distance(mv(C[n]))<.3])))
NG,CM,LB,IN_,GM=map(cell,['Nigeria','Cameroon','Libya','India','Gambia'])
nF=len(F)
for i in range(nF):
    if i not in R or F[i][0]!=4: continue
    n=F[i][3]['n']
    if 'Mexic' in n and F[i][3]['b']<=1900: cut(i,US,(1848,1900),'United States of America','United States')
    if n=='British Gold Coast': cut(i,CM,(1916,1961),'British Cameroons'); 
    if n=='British Gold Coast' and i in R: cut(i,NG,(1886,1960),'British Nigeria')
    if n=='British Africa' and F[i][3]['b']<=1911: cut(i,LB,(1900,1911),'Ottoman Tripolitania')
    elif n=='British Africa' and F[i][3]['b']<=1929: cut(i,LB,(1911,1929),'Italian Africa')
    if n=='Kingdom of Bhutan': cut(i,IN_,(1939,1946),'British Raj')
    if n=='Kingdom of Bhutan' and F[i][3]['a']>=1947: cut(i,IN_,(1947,2024),'Republic of India')
    if n=='British East Africa' and i in R:
        cut(i,GM,(1961,1964),'British Africa') if F[i][3]['a']==1961 else cut(i,GM,(1963,1966),'Republic of The Gambia') if F[i][3]['a']==1963 else cut(i,GM,(1967,1968),None)
for f,g in extra: R[len(F)]=(len(F),g,'snap'); f[4]=g; F.append(f)
extra=[]
E_=box(88,30,130,60); STK='Second Turkic Khaganate'
for i,f in enumerate(F):
    if f[3]['n']=='Türgesh' and i in R and f[3]['a']<=741:
        g=mv(R[i][1]); a,b=f[3]['a'],f[3]['b']; e=g.intersection(E_); w=g.difference(E_)
        if a==692: f[3].update(n=STK,w=STK); f[2]=-1; G692=g; continue
        R[i]=(i,w,'snap')
        if b==749: extra.append(([2,0,-1,{'n':STK,'a':a,'b':744,'w':STK,'g':''},e],e)); extra.append(([2,0,-1,{'n':'Uyghur Khaganate','a':745,'b':749,'w':'Uyghur Khaganate','g':''},e],e))
        else: extra.append(([2,0,-1,{'n':STK,'a':a,'b':b,'w':STK,'g':''},e],e))
put(STK,682,691,G692.difference(at(682,691)))
U=get('Umayyad Caliphate',692,704).intersection(box(24,10,60,38)).difference(at(682,691)); L=nc('Egypt','Sudan','Libya','Israel','Palestine','Jordan','Syria','Lebanon','Turkey')
put('Umayyad Caliphate',682,682,U); put('Umayyad Caliphate',683,691,U.intersection(L)); put('Zubayrids',683,691,U.difference(L))
IT=get('Western Roman Empire',469,475).union(get('Ostrogothic Kingdom',500,509)).intersection(box(6.5,36.5,17,49))
put('Kingdom of Odoacer',476,479,IT.difference(at(476,479))); put('Kingdom of Odoacer',480,489,IT.difference(at(480,489))); put('Kingdom of Odoacer',490,492,IT.difference(at(490,492))); put('Ostrogoths',493,499,IT.difference(at(493,499)))
put('British Colonial Empire',1775,1775,get('British Colonial Empire',1772,1774).difference(at(1775,1775)),'British Empire','British Empire')
put('Afghanistan',1987,1989,AF.difference(at(1987,1989,('Union of Soviet Socialist Republics',))))
for n,a,b,bx in [('Russian Empire',1796,1796,None),('Russian Empire',1797,1798,None),('Russian Republic',1917,1917,None),('Canada',1932,1948,None),('Russian Federation',1992,2013,None),('Kingdom of Portugal',1885,1889,box(30,-28,42,-10)),('Kingdom of Portugal',1890,1894,box(30,-28,42,-10))]:
    u=shapely.unary_union([mv(g) for p,g in UP if p['Name']==n and p['FromYear']<=b and p['ToYear']>=a])
    if bx is not None: u=u.intersection(bx)
    m=next((f[3] for f in F if f[3]['n']==n),{'w':n,'g':''}); put(n,a,b,u.intersection(LU).difference(at(a,b)),m['w'],m['g'],.4)
for f,g in extra: R[len(F)]=(len(F),g,'snap'); f[4]=g; F.append(f)
for i,f in enumerate(F):
    if i not in R: continue
    g=R[i][1]; 
    if R[i][2].startswith('ERR'): err.append((f[3]['n'],f[3]['a'],f[3]['b']))
    ps=[]
    for p in polys(g):
        if p.area<2e-4 and f[4].area>.05: continue
        p=shapely.geometry.polygon.orient(p,-1.0) # d3: 바깥 시계방향
        ps.append([rd(p.exterior.coords)]+[rd(h.coords) for h in p.interiors if shapely.Polygon(h).area>5e-4 and not shapely.Polygon(h).buffer(0).buffer(-.012).is_empty])
    if ps: fh[f[0]].write(json.dumps({'type':'Feature','properties':{k:f[3].get(k,'') for k in('n','a','b','w','g')},'geometry':{'type':'MultiPolygon','coordinates':ps}},ensure_ascii=False)+'\n')
print(len(err),err[:60])

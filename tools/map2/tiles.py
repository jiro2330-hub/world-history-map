import pickle,json,math,os,shapely,shutil
from shapely.geometry import box,Polygon,Point
from shapely import STRtree,make_valid
from base import polys,unstitch
land,C=pickle.load(open('base.pkl','rb')); T,add=pickle.load(open('isl10b.pkl','rb')); T={k:[list(t) for t in L] for k,L in T.items()}
Q=1000
# 류큐(북위 27.1도 남쪽)는 1972년 5월, 오가사와라는 1968년 6월까지 미국이 다스렸다
for k,L in T.items():
    if k>=len(land): continue
    c=land[k].centroid; e=1971 if 122.5<c.x<131.6 and 23.5<c.y<27.12 else 1967 if 139.9<c.x<154.5 and 23<c.y<28 else 0
    if e and any(t[2]=='Japan' for t in L):
        for t in L:
            if t[2]=='United States of America': t[1]=e
            if t[2]=='Japan': t[0]=max(t[0],e+1)
for k,L in T.items():
    if k<len(land) and 2.7<land[k].centroid.x<11:
        for t in L:
            if t[2]=='British Gold Coast': t[2]='British Nigeria'
def enc(c):
    r=[];px=py=0
    for x,y in c:
        a,b=round(x*Q),round(y*Q)
        if r and a==px and b==py: continue
        r+=[a-px,b-py]; px,py=a,b
    return r
names=[];ni={}
def iv(L):
    o=[]
    for a,b,n in L:
        if n not in ni: ni[n]=len(names); names.append(n)
        o+=[a,b,ni[n]]
    return o
D='/home/claude/app/data/detail/'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
S=20; tiles={}
P=[make_valid(p.simplify(.002)) if p.area>.02 else p for p in land]; P=[(k,q) for k,g in enumerate(P) for q in polys(g)]+[(k,g) for k,g in add]
tree=STRtree([q for _,q in P]); tot=0; idx=[]
for i in range(18):
    for j in range(9):
        x0,y0=-180+i*S,-90+j*S
        if y0<-60: continue
        B=box(max(-180,x0-.02),y0-.02,min(180,x0+S+.02),min(90,y0+S+.02)); o=[];isl=[]
        for t in tree.query(B,predicate='intersects'):
            k,q=P[t]
            for r in polys(q.intersection(B)): o.append(enc(r.exterior.coords)); o+=[enc(h.coords) for h in r.interiors]
            if k in T:
                c=q.centroid
                if x0<=c.x<x0+S and y0<=c.y<y0+S: isl.append([enc(q.exterior.coords),iv(T[k])])
        if not o: continue
        s=f'(window.DETAIL=window.DETAIL||{{}})["{i}_{j}"]='+json.dumps({'o':o,'i':isl},separators=(',',':'))+';'
        open(D+f'{i}_{j}.js','w').write(s); tot+=len(s); idx.append(f'{i}_{j}')
# 50m 작은 섬
import subprocess
rings=json.loads(subprocess.check_output(['node','-e','global.window={};const fs=require("fs");eval(fs.readFileSync("/home/claude/app/data/land.js","utf8"));const t=require("/home/claude/app/lib/topojson-client.min.js");const L=t.feature(window.LAND,window.LAND.objects.land);const f=L.features||[L];console.log(JSON.stringify(f.flatMap(x=>x.geometry.type=="Polygon"?[x.geometry.coordinates]:x.geometry.coordinates)))'],))
km2=lambda p:p.area*12364*math.cos(math.radians(max(-80,min(80,p.centroid.y))))
S10=[(k,q) for k,q in P if k in T]; t10=STRtree([q for _,q in S10]); low={}
for k,c in enumerate(rings):
    q=make_valid(Polygon(c[0]))
    if km2(q)>12000 or q.bounds[2]-q.bounds[0]>180: continue
    h=[m for m in t10.query(q,predicate='intersects')]
    if not h: continue
    m=max(h,key=lambda m:S10[m][1].intersection(q).area)
    if S10[m][1].intersection(q).area<.5*q.area: continue
    low[k]=iv(T[S10[m][0]])
json.dump(names,open('islnames.json','w'),ensure_ascii=False)
open('/home/claude/app/data/isles.js','w').write('// 섬 주인: 나라 이름표, 넓게 볼 때 쓰는 섬(land.js 순서), 확대 조각 목록. 만든 곳: tools/map2/tiles.py\nwindow.ISLES='+json.dumps({'n':names,'low':low,'tiles':idx},ensure_ascii=False,separators=(',',':'))+';\n')
print(len(idx),round(tot/1e6,2),'MB',len(low),len(names),max(os.path.getsize(D+f) for f in os.listdir(D)))

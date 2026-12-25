# 섬 주인: 섬마다 [[부터,까지,나라]...]
import pickle,shapely,json,math,collections,sys
from shapely.geometry import Point,Polygon,shape
from shapely import STRtree,make_valid
from base import polys,unstitch
land,C=pickle.load(open('base.pkl','rb')); F,ko=pickle.load(open('feats.pkl','rb')); G={r[0]:r[1] for r in pickle.load(open('geom.pkl','rb'))}
O=[(p,make_valid(g)) for p,g in pickle.load(open('/tmp/clio.pkl','rb')) if p['Type']=='POLITY']
main,mainU,strip,big,cell=pickle.load(open('main.pkl','rb'))
W=[make_valid(shapely.set_precision(make_valid(f[4]),1e-4)) for f in F]; WT=STRtree(W); OT=STRtree([g for _,g in O])
km2=lambda p:p.area*12364*math.cos(math.radians(max(-80,min(80,p.centroid.y))))
E=lambda y:0 if y<=-501 else 1 if y<=499 else 2 if y<=1499 else 3 if y<=1775 else 4
EB=[(-3400,-501),(-500,499),(500,1499),(1500,1775),(1776,2024)]
SOV={'Falkland Is.':'United Kingdom','S. Geo. and the Is.':'United Kingdom','Saint Helena':'United Kingdom','Bermuda':'United Kingdom','Cayman Is.':'United Kingdom','Turks and Caicos Is.':'United Kingdom','British Virgin Is.':'United Kingdom','Anguilla':'United Kingdom','Montserrat':'United Kingdom','Pitcairn Is.':'United Kingdom','Br. Indian Ocean Ter.':'United Kingdom','Jersey':'United Kingdom','Guernsey':'United Kingdom','Isle of Man':'United Kingdom','Gibraltar':'United Kingdom','Akrotiri':'United Kingdom','Dhekelia':'United Kingdom',
'New Caledonia':'France','Fr. Polynesia':'France','Wallis and Futuna Is.':'France','St. Pierre and Miquelon':'France','St-Martin':'France','St-Barthélemy':'France','Fr. S. Antarctic Lands':'France','Clipperton I.':'France',
'Puerto Rico':'United States of America','U.S. Virgin Is.':'United States of America','Guam':'United States of America','N. Mariana Is.':'United States of America','American Samoa':'United States of America','U.S. Minor Outlying Is.':'United States of America',
'Åland':'Finland','Faeroe Is.':'Denmark','Greenland':'Denmark','Aruba':'Netherlands','Curaçao':'Netherlands','Sint Maarten':'Netherlands','Norfolk Island':'Australia','Indian Ocean Ter.':'Australia','Heard I. and McDonald Is.':'Australia','Coral Sea Is.':'Australia','Ashmore and Cartier Is.':'Australia','Hong Kong':'China','Macao':'China'}
SKIP={'Spratly Is.','Scarborough Reef','Bajo Nuevo Bank','Serranilla Bank','Antarctica','Siachen Glacier'}
BP={n:make_valid(g.simplify(.05)).representative_point() for n,g in big.items()}
# 해마다 나라 칸 주인(본토의 대표 여러 점)
import random; random.seed(1)
def pts(g,n=9):
    b=g.bounds; r=[]; shapely.prepare(g)
    for _ in range(4000):
        q=Point(random.uniform(b[0],b[2]),random.uniform(b[1],b[3]))
        if g.contains(q): r.append(q)
        if len(r)>=n: break
    return r
PT={n:pts(make_valid(g.simplify(.05))) for n,g in big.items()}
from functools import lru_cache
@lru_cache(None)
def cellown(n,y):
    if n not in PT: return None
    c=collections.Counter()
    for q in PT[n]:
        k=[j for j in WT.query(q,predicate='intersects') if F[j][0]==E(y) and F[j][3]['a']<=y<=F[j][3]['b']]
        if k: c[F[max(k)][3]['n']]+=1
    if not c: return None
    w,v=c.most_common(1)[0]; return w if v>=5 else None
CN=[(n,q) for n,g in C.items() for q in polys(g)]; CT=STRtree([q for _,q in CN])
J=pickle.load(open('names.pkl','rb'))[0]
def table(rings,extra={}):
    out={}
    for k,p in rings:
        a=km2(p); p=make_valid(p); c=p.centroid
        nb=[int(j) for j in WT.query(p.buffer(.25))]; on=[int(j) for j in OT.query(p,predicate='intersects')]
        ne=None
        q=[int(j) for j in CT.query(p,predicate='intersects')]
        if q: ne=CN[max(q,key=lambda j:CN[j][1].intersection(p).area)][0]
        elif a<50:
            j=int(CT.nearest(p)); ne=CN[j][0] if CN[j][1].distance(p)<.1 else None
        ov={j:W[j].intersection(p).area/p.area for j in nb}; oo={j:O[j][1].intersection(p).area/p.area for j in on}
        near={j:W[j].distance(p) for j in nb if ov[j]<.1}
        res=[]
        for e,(A0,B0) in enumerate(EB):
            nbe=[j for j in nb if F[j][0]==e]
            br={A0,B0+1}
            for j in nbe: br|={F[j][3]['a'],F[j][3]['b']+1}
            for j in on: br|={O[j][0]['FromYear'],O[j][0]['ToYear']+1}
            if e==4: br|=set(range(1945,2025))
            br=sorted(b for b in br if A0<=b<=B0+1)
            for y,y2 in zip(br,br[1:]):
                act=[j for j in nbe if F[j][3]['a']<=y<=F[j][3]['b']]; o=None
                c1=[j for j in act if ov[j]>=.1]
                if c1: m=max(ov[j] for j in c1); o=F[max(j for j in c1 if ov[j]>=m*.8)][3]['n']
                if not o and ne not in SKIP and y>=1945 and ne:
                    s=SOV.get(ne,ne); o=cellown(s,y)
                    if s!=ne and ne in('Hong Kong','Macao'): o=None
                if not o:
                    c2=[j for j in on if O[j][0]['FromYear']<=y<=O[j][0]['ToYear'] and oo[j]>=.2]
                    if c2:
                        nm=O[max(c2,key=lambda j:oo[j])][0]['Name']
                        h=[f for f in Fy(e,y) if f[1]==nm]
                        if h: o=h[0][0]
                if not o and a<600 and not (y>=1945 and ne in SKIP):
                    c3=[j for j in act if j in near and near[j]<.2]
                    if c3: o=F[min(c3,key=lambda j:near[j])][3]['n']
                if o:
                    if res and res[-1][2]==o and res[-1][1]==y-1: res[-1][1]=y2-1
                    else: res.append([y,y2-1,o])
        if k in extra: res=extra[k]
        out[k]=res
    return out
@lru_cache(None)
def Fy(e,y): return [(f[3]['n'],(lambda j:j[1] if j[0]>.35 else None)(J.get((f[0],f[2]),(0,None)))) for f in F if f[0]==e and f[3]['a']<=y<=f[3]['b']]
if __name__=='__main__':
    small=[(k,p) for k,p in enumerate(land) if km2(p)<=3000 and p.bounds[1]>-60]
    dok=Polygon([(131.8615,37.2435),(131.8640,37.2450),(131.8655,37.2425),(131.8625,37.2405)]); dok2=Polygon([(131.8685,37.2410),(131.8710,37.2425),(131.8725,37.2395),(131.8695,37.2380)])
    mat=Polygon([(119.90,26.14),(119.92,26.17),(119.96,26.18),(119.98,26.16),(119.95,26.14)])
    n=len(land); add=[(n,dok),(n+1,dok2),(n+2,mat)]
    T=table(small); ul=min(small,key=lambda t:t[1].distance(Point(130.87,37.5)))[0]
    T[n]=T[n+1]=T[ul]; T[n+2]=[[y,b,o] for y,b,o in table([(n+2,mat)])[n+2] if y<1950]+[[1950,2024,'Taiwan']]
    kin=min(small,key=lambda t:t[1].distance(Point(118.37,24.46)))[0]; T[kin]=[t for t in T[kin] if t[0]<1950 and t[1]<1950]+[[1950,2024,'Taiwan']]
    print('독도',T[n]); print('진먼',T[kin][-3:]); print(len(T),sum(len(v) for v in T.values()),'빈 섬',sum(not v for v in T.values()))
    for q,nm in [((26.3,39.2),'레스보스'),((-2.1,49.2),'저지'),((3,39.6),'마요르카(큰섬)'),((129.3,34.4),'쓰시마'),((126.3,33.4),'제주'),((-59,-51.8),'포클랜드'),((126.7,33.5),'우도'),((147.8,44.5),'이투루프/쿠릴'),((146.8,43.8),'시코탄'),((123.5,25.75),'센카쿠'),((114.17,22.28),'홍콩섬')]:
        k,p=min(small,key=lambda t:t[1].distance(Point(q))); print(nm,round(p.distance(Point(q)),2),T[k][-4:])
    pickle.dump((T,add),open('isl10.pkl','wb'))
    L=json.load(open('/dev/stdin')) if False else None

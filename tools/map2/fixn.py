# 이름·시기 바로잡기 → feats.pkl
import pickle,shapely,collections
from shapely.geometry import MultiPolygon,box
from base import polys
A=pickle.load(open('app2.pkl','rb')); O=[(p,g) for p,g in pickle.load(open('/tmp/clio.pkl','rb')) if p['Type']=='POLITY']
R=[ # (원래, 부터, 까지, 새 영문, 새 한글)
('Argentine Confederation',1861,1929,'Argentine Republic','아르헨티나'),
('British Empire',1762,1858,'British East India Company','영국 동인도 회사'),
('Novgorod Republic',1056,1138,"Kievan Rus'",None),
('Small Horde',1564,1587,'Nogai Horde','노가이 칸국'),
('Hamdanid Emirates',1028,1065,'Uqaylid Dynasty','우카일 왕조'),('Hamdanid Emirates',1192,1201,'Zengid dynasty',None),
('Halych-Volhynia occupation',1066,1191,'Principality of Volhynia','볼히니아 공국'),
('Burgundian Kingdom',612,660,'Kingdom of the Franks',None),
('Almohad Caliphate',1270,1343,'Marinid Sultanate','마린 왕조'),
('Papua New Guinea',1946,1975,'Territory of Papua and New Guinea','파푸아뉴기니(오스트레일리아 관할)'),
('New Kingdom of Egypt',-1000,-801,'Third Intermediate Period of Egypt','이집트 제3중간기'),
('Denmark-Norway',1814,1939,'Denmark','덴마크'),
('Qatar Protectorate',1947,1955,'Sultanate of Muscat and Oman','무스카트 오만'),
('Kingdom of Italy',587,774,'Kingdom of the Lombards','랑고바르드 왕국'),
('Hashemite Arab Federation',1415,1439,'Jalayirid Sultanate','잘라이르 왕조'),
('Hungarian Republic',1920,1943,'Kingdom of Hungary (1920-1946)','헝가리 왕국'),
('First Hellenic Republic',1834,1923,'Kingdom of Greece','그리스 왕국'),('First Hellenic Republic',1924,1935,'Second Hellenic Republic','그리스 제2공화국'),('First Hellenic Republic',1936,1940,'Kingdom of Greece','그리스 왕국'),
('Principality of Bulgaria',1908,1946,'Kingdom of Bulgaria','불가리아 왕국'),
('United Principalities of Moldavia and Wallachia',1880,1916,'Kingdom of Romania','루마니아 왕국'),
('Ngô Dynasty',970,1406,'Đại Việt','대월'),
('Serbs',1815,1879,'Principality of Serbia','세르비아 공국'),('Serbs',1880,1918,'Kingdom of Serbia','세르비아 왕국'),
('Republic of Baja California',1856,1856,'Republic of Nicaragua','니카라과'),
('Kingdom of Georgia',1763,1802,'Kingdom of Kartli-Kakheti','카르틀리-카헤티 왕국'),
('Natalia Republic',1848,1910,'Colony of Natal','나탈 식민지(영국)'),
('Empire of Haiti',1822,1845,'Republic of Haiti','아이티 공화국'),
('Republic of Florence',1572,1737,'Grand Duchy of Tuscany','토스카나 대공국'),
('Portuguese Ceylon',1659,1686,'Dutch Ceylon','네덜란드령 실론'),
('Mujahideen',2014,2024,'Syrian opposition','시리아 반군'),
('Kingdom of Naples (Napoleonic)',1762,1805,'Kingdom of Naples','나폴리 왕국'),
('Caliphate of Córdoba',1034,1071,'Taifa of Córdoba','코르도바 타이파'),
('Mali Federation',1961,2024,'Republic of Mali','말리'),
('Principality of Vladimir-Suzdal',1380,1500,'Grand Principality of Moscow','모스크바 대공국'),
('Astrakhan Khanate',1557,1775,'Nogai Horde','노가이 칸국'),
]
ko={}; cnt=collections.Counter()
for n,a,b,m,k in R:
    if k: ko[m]=k
    for f in A:
        p=f[3]
        if p['n']==n and p['a']>=a and p['b']<=b: p['n']=p['w']=m; p['g']=''; cnt[(n,m)]+=1
for n,a,b,m,k in R: print(n,'->',m,cnt[(n,m)])
new=[]
def split(f,sel,name,w=None):
    P=polys(f[4]); s=[p for p in P if sel(p.representative_point())]
    if not s: return
    r=[p for p in P if p not in s]; q=dict(f[3]); q.update(n=name,w=name,g='')
    new.append([f[0],f[1]+.5,f[2]+'s',q,MultiPolygon(s)]); f[4]=MultiPolygon(r)
ko['British Cameroons']='영국령 카메룬'; ko['French New Caledonia']='프랑스령 뉴칼레도니아'
for f in A:
    p=f[3]
    if p['n']=='British Gold Coast' and p['a']>=1916: split(f,lambda c:c.x>8,'British Cameroons')
    if f[0]==4 and p['a']>=1853 and ('French' in p['n'] or 'France' in p['n']): split(f,lambda c:c.x>160 and c.y<-17,'French New Caledonia')
# 오만 1956~1972: 영국으로 칠해진 땅 위에 무스카트 오만
om=next(f for f in A if f[3]['n']=='Sultanate of Oman' and f[3]['a']==1973)
for a,b in [(1956,1972)]: new.append([4,99990,'n:oman',dict(n='Sultanate of Muscat and Oman',w='Oman',g='',a=a,b=b),om[4]])
# 잠비아·말라위 1964 독립, 보츠와나 1966
for n,y in [('Zambia',1964),('Malawi',1964),('Botswana',1966),('Rhodesia',1965)]:
    c=[f for f in A if n in f[3]['n'] and f[3]['a']>=1964]
    print(n,[(f[3]['n'],f[3]['a'],f[3]['b'],round(f[4].area)) for f in c][:4])
    if c:
        c=min(c,key=lambda f:f[3]['a']); 
        if c[3]['a']>y: new.append([4,99991,'n:'+n,dict(c[3],a=y,b=c[3]['a']-1),c[4]])
A+=new; A=[f for f in A if not f[4].is_empty]; A.sort(key=lambda f:(f[0],f[1]))
pickle.dump((A,ko),open('feats.pkl','wb')); print(len(A),len(new))
for n in ['Nogai Horde','Grand Principality of Moscow','Astrakhan Khanate','Marinid Sultanate',"Kievan Rus'"]: print(n,sorted({(f[3]['a'],f[3]['b']) for f in A if f[3]['n']==n})[:4])
for q in ['Zengid dynasty',"Kievan Rus'",'Kingdom of the Franks','Đại Việt']: print(q, sum(f[3]['n']==q for f in A))

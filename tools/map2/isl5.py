import pickle,json
from shapely import STRtree
land,C=pickle.load(open('base.pkl','rb')); T,add=pickle.load(open('isl10b.pkl','rb')); n=len(land); cn=list(C.items()); tr=STRtree([g for _,g in cn])
I={'Maldives':(1965,'Maldives','몰디브'),'Solomon Is.':(1978,'Solomon Islands','솔로몬 제도'),'Kiribati':(1979,'Kiribati','키리바시'),'Bahamas':(1973,'Bahamas','바하마'),'Vanuatu':(1980,'Vanuatu','바누아투'),'Marshall Is.':(1986,'Marshall Islands','마셜 제도'),'Micronesia':(1986,'Federated States of Micronesia','미크로네시아 연방'),'Cook Is.':(1965,'Cook Islands','쿡 제도(뉴질랜드와 자유 연합)'),'Tonga':(1970,'Tonga','통가'),'Seychelles':(1976,'Seychelles','세이셸'),'Tuvalu':(1978,'Tuvalu','투발루'),'Palau':(1994,'Palau','팔라우'),'St. Vin. and Gren.':(1979,'Saint Vincent and the Grenadines','세인트빈센트 그레나딘'),'St. Kitts and Nevis':(1983,'Saint Kitts and Nevis','세인트키츠 네비스'),'Samoa':(1962,'Samoa','사모아'),'Antigua and Barb.':(1981,'Antigua and Barbuda','앤티가 바부다'),'Niue':(1974,'Niue','니우에(뉴질랜드와 자유 연합)'),'Grenada':(1974,'Grenada','그레나다'),'Nauru':(1968,'Nauru','나우루'),'São Tomé and Principe':(1975,'Sao Tome and Principe','상투메 프린시페')}
c=0
import shapely
cn=[(a,shapely.make_valid(g)) for a,g in cn]
for k,p in enumerate(land):

    q=[int(j) for j in tr.query(p,predicate='intersects')]
    q=[j for j in q if cn[j][0] in I]
    if not q: continue
    w=cn[max(q,key=lambda j:cn[j][1].intersection(p).area)][0]
    if w not in I or any(t[1]==2024 for t in T.get(k,[])) : continue
    y,nm,_=I[w]; L=[[a,min(b,y-1),o] for a,b,o in T.get(k,[]) if a<y]
    T[k]=L+[[y,2024,nm]]; c+=1
print(c); pickle.dump((T,add),open('isl10b.pkl','wb')); json.dump({v[1]:v[2] for v in I.values()},open('islko.json','w'),ensure_ascii=False)

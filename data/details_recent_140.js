// 상세 이야기 140 — 현대 재해 보강 2 (2026-12-14)
(function(){
const D = window.DETAILS = window.DETAILS || {};

D.heat2003 = {
 background:"2003년 여름 유럽 위에 거대한 고기압이 머물며 비를 막았다. 에어컨이 드문 프랑스에서는 8월 휴가철에 홀로 남은 노인들이 가장 위험했다.",
 steps:[
  {y:2003,m:6,title:"움직이지 않는 고기압",lat:46.0000,lon:5.0000,zoom:4,text:"유럽 서부 위에 고기압이 자리 잡고 가뭄과 더위가 시작되었다."},
  {y:2003,m:8,d:1,title:"47.3도",lat:38.2000,lon:-7.2300,zoom:7,text:"포르투갈 아마렐레자의 기온이 47.3도까지 올랐다. 산불이 번졌다."},
  {y:2003,m:8,d:4,title:"파리의 열대야",lat:48.8566,lon:2.3522,zoom:11,text:"파리의 기온이 9일 연속 35도를 넘었고 밤에도 식지 않았다."},
  {y:2003,m:8,d:10,title:"영국의 38도",lat:51.3000,lon:0.8800,zoom:8,text:"켄트주 브로그데일에서 영국 처음으로 38도를 넘는 기온이 기록되었다."},
  {y:2003,m:8,d:11,title:"넘쳐 난 영안실",lat:48.7600,lon:2.3600,zoom:11,text:"영안실이 모자라 룅지스 시장의 냉장 창고와 냉동 트럭에 시신을 보관했다."},
  {y:2003,m:8,d:18,title:"보건 총국장 사임",lat:48.8566,lon:2.3522,zoom:10,text:"늦은 대응에 대한 비판 속에 보건 총국장이 물러났다."},
  {y:2003,m:9,d:3,title:"찾아가지 않은 시신",lat:48.7000,lon:2.4000,zoom:10,text:"가족이 찾지 않은 시신들이 파리 근교 공동묘지에 묻혔다."},
  {y:2004,m:12,title:"기후 원인 분석의 시작",lat:51.5074,lon:-0.1278,zoom:5,text:"영국 연구진이 기후 변화로 이런 폭염의 위험이 적어도 두 배 커졌다고 발표했다."}
 ],
 people:[{name:"자크 시라크",role:"프랑스 대통령"},{name:"파트리크 플루",role:"응급의학 의사, 정부 대응 비판"}],
 figures:[{label:"유럽 초과 사망",value:"7만 명 이상",note:"2003년 여름"},{label:"프랑스 사망",value:"약 1만 5천 명",note:"8월 1~20일"},{label:"최고 기온",value:"47.3도",note:"포르투갈 아마렐레자"}],
 outcome:[{who:"프랑스",text:"폭염 국가 계획과 노인 명부, 경보 체계를 만들었다."},{who:"유럽",text:"폭염이 가장 치명적인 기상 재해로 인식되었다."},{who:"과학계",text:"극한 기상의 기후 원인 분석 연구가 시작되었다."}],
 perspectives:[{who:"프랑스 정부",text:"예측하기 어려운 이례적 폭염이었다고 했다."},{who:"의료진",text:"노인 돌봄 체계의 실패라고 비판했다."},{who:"기후 과학자",text:"기후 변화가 폭염의 위험을 키웠다고 본다."}],
 links:[{title:"영국 기상청 — 2003년 폭염",url:"https://weather.metoffice.gov.uk/learn-about/weather/case-studies/heatwave"},{title:"프랑스 공중보건청 — 2003년 8월 폭염, 무슨 일이 있었나",url:"https://www.santepubliquefrance.fr/index.php/en/climat/fortes-chaleurs-canicule/article/august-2003-heat-wave-what-happened"},{title:"Al Jazeera — 유럽의 죽음의 여름(2003)",url:"https://www.aljazeera.com/news/2003/8/31/europes-summer-of-death"}]
};

D.kashmir2005 = {
 background:"인도와 파키스탄이 나누어 다스리는 카슈미르는 히말라야 서쪽 끝의 단층 지대였다. 토요일 아침 수업 중인 학교들이 부실하게 지어져 있었다.",
 steps:[
  {y:1947,m:10,title:"갈라진 카슈미르",lat:34.0837,lon:74.7973,zoom:6,text:"인도-파키스탄 분할 뒤 전쟁으로 카슈미르가 실질 통제선으로 나뉘었다."},
  {y:2005,m:10,d:8,title:"아침 8시 50분",lat:34.4900,lon:73.6300,zoom:9,text:"무자파라바드 북동쪽 얕은 곳에서 규모 7.6의 지진이 일어났다."},
  {y:2005,m:10,d:8,title:"무너진 학교들",lat:34.3700,lon:73.4700,zoom:11,text:"수업 중이던 학교 수천 채가 무너져 학생 약 1만 9천 명이 숨졌다."},
  {y:2005,m:10,d:8,title:"발라코트와 마르갈라 타워",lat:34.5480,lon:73.3520,zoom:10,text:"발라코트가 거의 통째로 무너졌다. 이슬라마바드의 아파트도 무너졌다."},
  {y:2005,m:10,d:12,title:"막힌 고속도로",lat:34.6000,lon:73.4000,zoom:9,text:"닷새 동안 막혔던 카라코람 고속도로가 다시 열렸다. 헬기가 산간 마을로 구호품을 날랐다."},
  {y:2005,m:10,d:26,title:"두 번째 죽음의 물결 경고",lat:34.3700,lon:73.4700,zoom:8,text:"겨울을 앞두고 천막 없는 생존자들의 추위가 우려되었다."},
  {y:2005,m:11,d:7,title:"통제선을 넘은 구호",lat:34.1000,lon:74.0000,zoom:8,text:"인도와 파키스탄이 실질 통제선에 구호 통로를 열어 갈라진 가족이 만났다."},
  {y:2006,m:4,title:"재건청과 새 기준",lat:33.6844,lon:73.0479,zoom:7,text:"지진 재건 재활청이 세워지고 내진 건축 기준이 만들어졌다."}
 ],
 people:[{name:"페르베즈 무샤라프",role:"파키스탄 대통령"},{name:"코피 아난",role:"유엔 사무총장, 구호 호소"}],
 figures:[{label:"사망자",value:"8만 6천~8만 8천 명"},{label:"숨진 학생",value:"약 1만 9천 명"},{label:"집을 잃은 사람",value:"약 280만 명"}],
 outcome:[{who:"파키스탄",text:"내진 기준과 재해 관리 기구를 만들었다."},{who:"인도-파키스탄",text:"재난 속에 일시적인 협력의 문이 열렸다."},{who:"발라코트",text:"새 도시 이전 계획이 오래 지체되었다."}],
 perspectives:[{who:"파키스탄 정부",text:"군과 국제 사회의 신속한 구호를 강조했다."},{who:"피해 주민",text:"부실한 학교 건물과 늦은 구호를 비판했다."},{who:"분석가",text:"무장 단체 계열 자선 단체의 영향력 확대를 우려했다."}],
 links:[{title:"USGS — 무자파라바드 규모 7.6 지진",url:"https://earthquake.usgs.gov/earthquakes/eventpage/usp000e12e/impact"},{title:"HISTORY — 카슈미르 지진",url:"https://www.history.com/articles/kashmir-earthquake"},{title:"GlobalSecurity — 2005년 파키스탄 지진",url:"https://www.globalsecurity.org/military/world/pakistan/earthquake-2005.htm"}]
};

D.nargis2008 = {
 background:"맹그로브 숲이 사라진 낮은 이라와디 삼각주에 수백만 명이 살았다. 1988년부터 다스린 군정은 군부 권력을 보장할 헌법 국민투표를 앞두고 있었다.",
 steps:[
  {y:2007,m:9,title:"사프란 혁명",lat:16.7985,lon:96.1495,zoom:11,text:"승려들이 이끈 시위가 무력으로 짓밟혔다."},
  {y:2008,m:4,d:27,title:"벵골만의 저기압",lat:13.0000,lon:88.0000,zoom:4,text:"벵골만에서 생긴 나르기스가 동쪽 미얀마로 방향을 틀었다."},
  {y:2008,m:5,d:2,title:"삼각주의 폭풍 해일",lat:15.8000,lon:95.0000,zoom:8,text:"폭풍 해일이 내륙 40km까지 밀려들어 마을들을 통째로 쓸어 갔다."},
  {y:2008,m:5,d:3,title:"라부타와 양곤",lat:16.1500,lon:94.7600,zoom:9,text:"라부타에서만 8만 명이 숨진 것으로 알려졌다. 사이클론은 양곤도 휩쓸었다."},
  {y:2008,m:5,d:9,title:"막힌 국제 구호",lat:16.8000,lon:96.1500,zoom:6,text:"군정이 외국 구호 요원의 비자를 내주지 않았고 구호 군함들이 바다에서 기다렸다."},
  {y:2008,m:5,d:10,title:"강행된 국민투표",lat:19.7633,lon:96.0785,zoom:6,text:"재난 일주일 만에 국민투표가 강행되었다. 군정은 찬성 92.4%를 발표했다."},
  {y:2008,m:5,d:23,title:"반기문과 탄 슈웨",lat:19.7633,lon:96.0785,zoom:10,text:"유엔 사무총장과의 회담 뒤 외국 구호 요원의 입국이 허락되었다."},
  {y:2010,m:11,d:7,title:"2008년 헌법 아래의 선거",lat:16.8000,lon:96.1500,zoom:6,text:"새 헌법에 따라 선거가 치러졌다. 이 헌법은 군부의 권력을 보장했다."}
 ],
 people:[{name:"탄 슈웨",role:"미얀마 군정 최고 지도자"},{name:"반기문",role:"유엔 사무총장"},{name:"자가나르",role:"민간 구호를 벌인 코미디언, 투옥"}],
 figures:[{label:"사망·실종",value:"13만 8천 명 이상"},{label:"피해 인구",value:"약 240만 명"},{label:"국민투표 찬성 발표",value:"92.4%"}],
 outcome:[{who:"미얀마 군정",text:"헌법을 통과시키고 형식적 민정 이양을 준비했다."},{who:"삼각주 주민",text:"외부 구호가 늦게 닿아 고통이 길어졌다."},{who:"시민 사회",text:"자원봉사와 국제 구호 속에 조금씩 자랐다."}],
 perspectives:[{who:"군정",text:"주권과 자립을 내세워 외국 개입을 경계했다."},{who:"인권 단체",text:"정권이 국민의 생명보다 권력을 앞세웠다고 비판했다."},{who:"국제 사회",text:"재난 구호에서의 '보호 책임' 논쟁이 벌어졌다."}],
 links:[{title:"Human Rights Watch — 사이클론 나르기스의 교훈",url:"https://www.hrw.org/news/2009/05/03/lessons-cyclone-nargis"},{title:"NOAA AOML — 사이클론 나르기스 10주년",url:"https://www.aoml.noaa.gov/hurricane_blog/tenth-anniversary-of-very-severe-tropical-cyclone-nargis"},{title:"Myanmar Now — 여전히 나르기스에 시달리는 미얀마",url:"https://myanmar-now.org/en/news/still-haunted-by-nargis-remembering-the-worst-disaster-in-myanmars-history/"}]
};

D.chile2010 = {
 background:"1960년 관측 사상 최대 지진을 겪은 칠레는 엄격한 내진 기준을 만들었다. 마울레 앞바다는 1835년 이후 큰 지진이 없던 지진 공백이었다.",
 steps:[
  {y:1835,m:2,d:20,title:"다윈이 겪은 콘셉시온 지진",lat:-36.8270,lon:-73.0503,zoom:9,text:"비글호 항해 중 다윈이 지진과 솟아오른 땅을 관찰했다."},
  {y:1960,m:5,d:22,title:"발디비아 대지진",lat:-39.8142,lon:-73.2459,zoom:6,text:"관측 사상 가장 큰 규모 9.5의 지진 뒤 칠레는 엄격한 내진 기준을 만들었다."},
  {y:2010,m:2,d:27,title:"새벽 3시 34분",lat:-36.1220,lon:-72.8980,zoom:7,text:"마울레 앞바다에서 규모 8.8의 지진이 일어나 3분 가까이 땅이 흔들렸다."},
  {y:2010,m:2,d:27,title:"쓰러진 알토 리오",lat:-36.8270,lon:-73.0503,zoom:13,text:"콘셉시온의 15층 아파트가 옆으로 쓰러지고 다리들이 끊어졌다."},
  {y:2010,m:2,d:27,title:"경보 없는 쓰나미",lat:-35.3333,lon:-72.4167,zoom:10,text:"쓰나미 경보가 취소된 사이 쓰나미가 콘스티투시온 등 해안을 덮쳤다."},
  {y:2010,m:2,d:28,title:"군 투입과 통행금지",lat:-36.8270,lon:-73.0503,zoom:11,text:"약탈이 벌어지자 바첼레트 대통령이 군을 배치하고 통행금지를 내렸다."},
  {y:2010,m:3,d:11,title:"취임식의 여진",lat:-33.0472,lon:-71.6127,zoom:10,text:"피녜라 대통령 취임식 중에 규모 6.9의 여진이 의회를 흔들었다."},
  {y:2014,m:4,d:1,title:"새 경보 체계의 시험",lat:-20.2133,lon:-70.1503,zoom:8,text:"이키케 지진 때 새 경보 체계로 수십만 명이 신속히 대피했다."}
 ],
 people:[{name:"미첼 바첼레트",role:"칠레 대통령(지진 당시)"},{name:"세바스티안 피녜라",role:"2010년 3월 취임한 대통령"}],
 figures:[{label:"규모",value:"8.8"},{label:"사망자",value:"약 525명"},{label:"피해액",value:"약 300억 달러"}],
 outcome:[{who:"칠레",text:"쓰나미 경보 체계를 새로 만들었다."},{who:"건축",text:"엄격한 내진 기준의 효과가 확인되었다."},{who:"책임자",text:"경보 실패로 관리들이 재판에 넘겨졌다."}],
 perspectives:[{who:"건축 전문가",text:"내진 기준이 수많은 생명을 구했다고 평가한다."},{who:"해안 주민",text:"정부가 쓰나미 경보를 취소한 실패를 비판했다."},{who:"정치권",text:"대응 속도를 둘러싼 책임 논쟁이 벌어졌다."}],
 links:[{title:"USGS — 2010 칠레 규모 8.8 지진",url:"https://earthquake.usgs.gov/earthquakes/eventpage/official20100227063411530_30"},{title:"Al Jazeera — 칠레 중부를 강타한 지진",url:"https://www.aljazeera.com/news/2010/2/27/earthquake-hits-central-chile"},{title:"ScienceDaily(USGS) — 칠레 대지진, 태평양을 건넌 쓰나미",url:"https://www.sciencedaily.com/releases/2010/02/100227210429.htm"}]
};

D.pakistan2010 = {
 background:"파키스탄 사람들은 인더스강과 그 둑에 기대어 산다. 2010년 여름 정체된 대기 흐름 속에 몬순이 유난히 강했다.",
 steps:[
  {y:2010,m:7,d:28,title:"북서부의 폭우",lat:34.0151,lon:71.5249,zoom:8,text:"카이베르파크툰크와에 기록적인 비가 쏟아졌다. 페샤와르의 7월 비는 평년의 몇 배였다."},
  {y:2010,m:7,d:30,title:"스와트 계곡의 급류",lat:35.2227,lon:72.4258,zoom:9,text:"스와트와 노우셰라에서 강이 넘쳐 마을과 다리를 휩쓸었다."},
  {y:2010,m:8,d:6,title:"대통령의 해외 순방",lat:48.8566,lon:2.3522,zoom:5,text:"홍수가 한창일 때 자르다리 대통령이 유럽 순방을 계속해 비판을 받았다."},
  {y:2010,m:8,d:12,title:"펀자브의 곡창",lat:30.2000,lon:71.4700,zoom:7,text:"홍수가 인더스강을 따라 남쪽으로 내려가 곡창 지대를 삼켰다."},
  {y:2010,m:8,d:15,title:"반기문의 방문",lat:30.0000,lon:71.0000,zoom:6,text:"유엔 사무총장이 최악의 재해라 했지만 구호금은 요청액의 20%만 모였다."},
  {y:2010,m:8,d:19,title:"국토의 5분의 1",lat:27.0000,lon:68.5000,zoom:6,text:"신드주의 둑이 터지며 국토의 약 5분의 1이 물에 잠겼다."},
  {y:2010,m:10,d:24,title:"1,985명의 희생",lat:33.6844,lon:73.0479,zoom:5,text:"국가재난관리청이 1,985명 사망, 2,000만 명 피해를 집계했다."},
  {y:2022,m:8,title:"12년 뒤의 더 큰 홍수",lat:26.3700,lon:67.7000,zoom:5,text:"2022년 국토의 3분의 1이 잠기는 더 큰 홍수가 찾아왔다."}
 ],
 people:[{name:"아시프 알리 자르다리",role:"파키스탄 대통령"},{name:"반기문",role:"유엔 사무총장"}],
 figures:[{label:"사망자",value:"1,985명"},{label:"피해 인구",value:"약 2,000만 명"},{label:"피해액",value:"약 430억 달러"}],
 outcome:[{who:"파키스탄",text:"홍수 예보와 둑 관리 체계를 손보았다."},{who:"민간 정부",text:"늦은 대응으로 신뢰를 잃고 군의 위상이 높아졌다."},{who:"국제 구호",text:"느린 지원이 비판을 받았다."}],
 perspectives:[{who:"파키스탄 정부",text:"유례없는 몬순 폭우의 피해자라고 강조했다."},{who:"농촌 주민",text:"도시를 지키려 둑을 끊어 피해를 떠넘겼다고 분노했다."},{who:"구호 단체",text:"국제 사회의 무관심을 비판했다."}],
 links:[{title:"ReliefWeb — 파키스탄 홍수 2010년 7월",url:"https://reliefweb.int/disaster/fl-2010-000141-pak"},{title:"NASA Earth Observatory — 2010 파키스탄 홍수",url:"https://science.nasa.gov/earth/earth-observatory/pakistan-floods/"},{title:"PMC — 2010 파키스탄 홍수의 보건 영향",url:"https://pmc.ncbi.nlm.nih.gov/articles/PMC3625620"}]
};

D.ahr2021 = {
 background:"아르 계곡의 와인 마을들은 좁고 가파른 계곡을 따라 늘어서 있었다. 옛 홍수의 기억은 잊혔고, 많은 곳에서 사이렌이 사라져 있었다.",
 steps:[
  {y:1910,m:6,title:"잊힌 옛 홍수",lat:50.5420,lon:7.1200,zoom:10,text:"1804년과 1910년에도 아르강의 큰 홍수가 있었지만 기억은 희미해졌다."},
  {y:2021,m:7,d:12,title:"멈춰 선 저기압 베른트",lat:50.5000,lon:6.5000,zoom:6,text:"저기압이 고기압 사이에 갇혀 서유럽 위에 머물렀다. 홍수 경보가 나왔다."},
  {y:2021,m:7,d:14,title:"하루에 두 달 치 비",lat:50.4000,lon:6.8000,zoom:8,text:"아이펠과 벨기에 동부에 100~150mm 넘는 비가 쏟아졌다."},
  {y:2021,m:7,d:15,title:"아르강의 범람",lat:50.4500,lon:6.9500,zoom:11,text:"밤사이 수위가 7m 넘게 치솟아 슐트 등 마을의 집과 다리가 쓸려 갔다."},
  {y:2021,m:7,d:15,title:"진치히 요양 시설",lat:50.5450,lon:7.2500,zoom:13,text:"장애인 요양 시설 1층에 갇힌 12명이 숨졌다."},
  {y:2021,m:7,d:16,title:"블레셈의 구덩이와 리에주",lat:50.8000,lon:6.7700,zoom:10,text:"채석장으로 물이 쏟아져 집들이 꺼졌다. 벨기에 베스드르 계곡도 쑥대밭이 되었다."},
  {y:2021,m:7,d:17,title:"웃음의 대가",lat:50.6000,lon:6.8500,zoom:9,text:"피해 현장에서 웃는 모습이 잡힌 총리 후보 라셰트가 비판을 받았다."},
  {y:2023,m:2,d:23,title:"셀 브로드캐스트 도입",lat:52.5200,lon:13.4050,zoom:5,text:"독일이 모든 휴대 전화에 보내는 재난 경보를 도입했다."}
 ],
 people:[{name:"앙겔라 메르켈",role:"독일 총리"},{name:"아르민 라셰트",role:"노르트라인베스트팔렌 주지사, 총리 후보"},{name:"말루 드라이어",role:"라인란트팔츠 주지사"}],
 figures:[{label:"사망자",value:"약 240명",note:"독일 약 190명, 벨기에 약 40명"},{label:"아르 계곡 사망",value:"130명 이상"},{label:"피해액",value:"약 540억 유로"}],
 outcome:[{who:"독일",text:"300억 유로 재건 기금을 만들고 경보 체계를 바꾸었다."},{who:"정치",text:"홍수 대응이 9월 총선에 영향을 미쳤다."},{who:"유럽",text:"부유한 나라도 극한 기상에 취약하다는 경각심이 커졌다."}],
 perspectives:[{who:"주민",text:"경고가 제때 전해지지 않았다고 비판했다."},{who:"과학자",text:"기후 변화가 폭우의 가능성과 강도를 키웠다고 분석했다."},{who:"정부",text:"전례 없는 홍수였다며 재건을 약속했다."}],
 links:[{title:"PreventionWeb — 2021년 7월 유럽 홍수",url:"https://preventionweb.net/quick/72795"},{title:"The Local — 독일 서부를 휩쓴 홍수",url:"https://www.thelocal.com/20220714/how-flash-floods-left-a-trail-of-destruction-in-western-germany"},{title:"Fathom — 2021 독일 급류 홍수 보고서",url:"https://www.fathom.global/event-response/the-german-flash-floods-2021/"}]
};

D.valencia2024 = {
 background:"1957년 대홍수 뒤 발렌시아 시내는 강을 돌려 보호했지만, 남쪽 교외의 포요 하천 주변에는 아파트와 공장이 빼곡했다. 2024년 지중해는 역대 최고로 뜨거웠다.",
 steps:[
  {y:1957,m:10,d:14,title:"투리아강 대홍수",lat:39.4699,lon:-0.3763,zoom:11,text:"발렌시아 시내가 잠긴 뒤 강의 물길을 도시 남쪽으로 돌렸다."},
  {y:2024,m:10,d:25,title:"기상청의 첫 경고",lat:40.4168,lon:-3.7038,zoom:5,text:"기상청이 다가오는 다나가 큰 피해를 줄 수 있다고 경고했다."},
  {y:2024,m:10,d:29,title:"아침의 적색 경보",lat:39.5000,lon:-0.7500,zoom:9,text:"오전 7시 36분 기상청이 적색 경보를 내렸다. 내륙에 엄청난 비가 쏟아졌다."},
  {y:2024,m:10,d:29,title:"'저녁이면 약해진다'",lat:39.4699,lon:-0.3763,zoom:11,text:"오후 1시 무렵 주지사가 폭풍이 저녁에 약해질 것이라고 말했다."},
  {y:2024,m:10,d:29,title:"포요 하천의 범람",lat:39.4280,lon:-0.4170,zoom:13,text:"저녁 무렵 물이 파이포르타 등 교외로 쏟아져 사람들이 차와 지하 주차장에 갇혔다."},
  {y:2024,m:10,d:29,title:"저녁 8시 11분의 경보",lat:39.4699,lon:-0.3763,zoom:10,text:"범람이 시작된 뒤에야 모든 휴대 전화로 경보가 발송되었다."},
  {y:2024,m:11,d:3,title:"진흙을 던진 주민들",lat:39.4280,lon:-0.4170,zoom:14,text:"국왕과 총리, 주지사가 파이포르타를 찾자 분노한 주민들이 진흙을 던졌다."},
  {y:2025,m:11,title:"주지사 사임",lat:39.4699,lon:-0.3763,zoom:9,text:"1년 뒤 마손 주지사가 비판 속에 물러났다."}
 ],
 people:[{name:"카를로스 마손",role:"발렌시아 주지사, 2025년 사임"},{name:"페드로 산체스",role:"스페인 총리"},{name:"펠리페 6세",role:"스페인 국왕"}],
 figures:[{label:"사망자",value:"약 230명",note:"발렌시아주 220명 이상"},{label:"투리스 강우",value:"하루 약 770mm"},{label:"경보 발송",value:"저녁 8시 11분"}],
 outcome:[{who:"발렌시아 교외",text:"마을들이 진흙과 부서진 차로 뒤덮였다."},{who:"정치",text:"주정부와 중앙 정부의 책임 공방 끝에 주지사가 사임했다."},{who:"경보 체계",text:"재난 경보 발송 기준이 다시 검토되었다."}],
 perspectives:[{who:"주민",text:"경보만 제때 왔어도 살 수 있었다고 분노했다."},{who:"주정부",text:"하천 관리 기관의 정보가 늦었다고 주장했다."},{who:"기상학자",text:"예보는 정확했지만 전달이 실패했다고 본다."}],
 links:[{title:"Copernicus/FloodList — 스페인 동부 대홍수",url:"https://european-flood.emergency.copernicus.eu/en/node/1115"},{title:"Malay Mail(Reuters) — 스페인 홍수, 무엇이 잘못되었나",url:"https://www.malaymail.com/news/world/2024/11/10/spains-oct-flood-was-its-worst-in-recent-history-heres-what-went-wrong/156322"},{title:"그라나다 대학 — 발렌시아 다나 시간표",url:"https://www.ugr.es/~mm3/dana/timeline-dana.html"}]
};

D.lafire2025 = {
 background:"비가 많던 두 해 동안 자란 풀과 덤불이 2024년의 가뭄으로 바짝 말랐다. 겨울의 샌타애나 바람이 로스앤젤레스를 향해 불어왔다.",
 steps:[
  {y:2025,m:1,d:1,title:"새해 첫날의 작은 불",lat:34.0600,lon:-118.5400,zoom:12,text:"퍼시픽팰리세이즈 위쪽에서 작은 불이 났다가 꺼졌다. 불씨는 땅속에 남았다."},
  {y:2025,m:1,d:6,title:"특히 위험한 상황",lat:34.0522,lon:-118.2437,zoom:8,text:"기상청이 시속 최대 145km 돌풍을 예보하며 적색 깃발 경보를 냈다."},
  {y:2025,m:1,d:7,title:"팰리세이즈 화재",lat:34.0450,lon:-118.5260,zoom:12,text:"오전 불이 강풍을 타고 주택가로 번졌다. 선셋 대로에 차들이 갇혔다."},
  {y:2025,m:1,d:7,title:"이턴 화재",lat:34.1897,lon:-118.1312,zoom:12,text:"저녁 알타디나에서 또 다른 불이 났다. 강풍에 소방 항공기가 뜨지 못했다."},
  {y:2025,m:1,d:8,title:"마른 소화전",lat:34.0450,lon:-118.5260,zoom:13,text:"소화전의 물이 말랐다는 보도와 비어 있던 저수지가 논란이 되었다."},
  {y:2025,m:1,d:31,title:"진화",lat:34.0522,lon:-118.2437,zoom:9,text:"비가 내린 뒤 두 불이 모두 꺼졌다. 1만 6천 채 넘는 건물이 사라졌다."},
  {y:2025,m:10,title:"방화 용의자 체포",lat:34.0450,lon:-118.5260,zoom:10,text:"새해 첫날 불을 지른 혐의로 한 남성이 체포되었다."},
  {y:2026,m:1,d:7,title:"1년 뒤의 재건",lat:34.1897,lon:-118.1312,zoom:10,text:"보험 위기 속에 재건은 더디게 이어졌다."}
 ],
 people:[{name:"캐런 배스",role:"로스앤젤레스 시장, 화재 당시 가나 방문 중"},{name:"개빈 뉴섬",role:"캘리포니아 주지사"}],
 figures:[{label:"불탄 건물",value:"1만 6천 채 이상",note:"알타디나 약 9,400채, 팰리세이즈 약 6,800채"},{label:"사망자",value:"31명"},{label:"예보 돌풍",value:"시속 최대 145km"}],
 outcome:[{who:"로스앤젤레스",text:"알타디나와 퍼시픽팰리세이즈의 동네가 사라졌다."},{who:"보험",text:"화재 보험 거부와 보험료 폭등이 이어졌다."},{who:"정치",text:"물 관리와 소방 예산을 두고 거센 논쟁이 벌어졌다."}],
 perspectives:[{who:"주와 시 정부",text:"전례 없는 바람 속의 불이었다고 강조했다."},{who:"비판자",text:"소화전 물 부족과 늦은 대피 경보를 비판했다."},{who:"기후 과학자",text:"습한 해와 건조한 해가 번갈아 오는 기후 채찍질이 위험을 키웠다고 본다."}],
 links:[{title:"PBS(AP) — 1년 뒤 숫자로 본 LA 산불",url:"https://www.pbs.org/newshour/nation/a-year-after-the-la-wildfire-disaster-key-numbers-show-how-it-unfolded-and-the-toll-left-behind"},{title:"ABC News — LA 산불 시간표",url:"https://abcnews.com/US/los-angeles-wildfires-timeline-palisades-eaton/story?id=117643473"},{title:"Spectrum News — LA 산불 1년 뒤의 숫자",url:"https://spectrumnews1.com/ca/southern-california/wildfires/2026/01/06/la-fires-numbers-1-year-later"}]
};
})();

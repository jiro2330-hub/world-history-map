# 국경 보정 2차 — 지도 검토(2026-12-17)에서 찾은 오류를 바로잡는 데이터 생성
# 실행: python3 scan/gen_fix2.py  (먼저 tools/map/build.py로 feats.pkl, land.pkl 생성)
# 결과: data/borders_fix2.js  → window.BORDERS_FIX2[era] = {add:[GeoJSON], raise:[{n,a,b}], rename:[{n,a,b,to}]}
#  add   : 위에 덧그리는 조각(앱이 데이터 순서대로 다시 정렬하므로 원본 위에 그려짐)
#  raise : 겹쳐 있는 식민 본국·점령국 다각형보다 위로 올릴 나라(그 나라의 실제 영토가 보이게)
#  rename: 이름만 바꿀 다각형
import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))).replace('\\','/')+'/'
CACHE=ROOT+'tools/map/cache/'
_os.makedirs(CACHE,exist_ok=True)
import json, pickle, math
from shapely.geometry import Point, box, mapping
from shapely.ops import unary_union

F = pickle.load(open(CACHE+'feats.pkl', 'rb'))
LAND = pickle.load(open(CACHE+'land.pkl', 'rb'))
ERAS = [(-3400, -501), (-500, 499), (500, 1499), (1500, 1775), (1776, 2026)]
OUT = {i: {'add': [], 'raise': [], 'rename': [], 'retime': [], 'remove': []} for i in range(5)}

def feat(i, n, a=None, b=None):
    r = [(p, g) for p, g in F[i] if p['n'] == n and (a is None or p['a'] == a) and (b is None or p['b'] == b)]
    assert r, (i, n, a, b)
    return r[0]

def props(i, n, a=None, b=None):
    p = dict(feat(i, n, a, b)[0]); return {k: p[k] for k in ('n', 'w', 'g') if k in p}

def clean(g, tol=0.01):
    g = g.buffer(0).simplify(tol, preserve_topology=True)
    return g

def rnd(o):
    if isinstance(o, (list, tuple)): return [rnd(x) for x in o]
    return round(o, 4)

def add(a, b, pr, g, note):
    """a~b년에 걸친 조각을 해당하는 모든 시대 묶음에 넣음"""
    g = clean(g)
    if g.is_empty: return
    gj = mapping(g); gj = {'type': gj['type'], 'coordinates': rnd(gj['coordinates'])}
    for i, (ea, eb) in enumerate(ERAS):
        aa, bb = max(a, ea), min(b, eb)
        if aa > bb: continue
        p = dict(pr); p['a'] = aa; p['b'] = bb; p['fix2'] = note
        OUT[i]['add'].append({'type': 'Feature', 'properties': p, 'geometry': gj})

def raise_(n, a=-9999, b=9999):
    for i, (ea, eb) in enumerate(ERAS):
        if max(a, ea) <= min(b, eb): OUT[i]['raise'].append({'n': n, 'a': a, 'b': b})

def rename(i, n, a, b, to):
    OUT[i]['rename'].append({'n': n, 'a': a, 'b': b, 'to': to})

def retime(i, n, a, b, na, nb):
    OUT[i]['retime'].append({'n': n, 'a': a, 'b': b, 'na': na, 'nb': nb})

def clip(i, cname, locals_):
    """식민 본국·점령국(cname) 다각형에서 같은 해 독립국(locals_) 영역을 빼서 다시 넣음(이름표가 독립국 위에 뜨지 않게)"""
    L = [(p, g) for p, g in F[i] if p['n'] in locals_]
    for p, g in [(p, g) for p, g in F[i] if p['n'] == cname]:
        hits = [(q, h) for q, h in L if q['b'] >= p['a'] and q['a'] <= p['b'] and h.intersects(g)]
        if not hits: continue
        cuts = {p['a'], p['b'] + 1}
        for q, h in hits: cuts |= {max(p['a'], q['a']), min(p['b'], q['b']) + 1}
        cuts = sorted(c for c in cuts if p['a'] <= c <= p['b'] + 1)
        OUT[i]['remove'].append({'n': p['n'], 'a': p['a'], 'b': p['b']})
        for a, b in zip(cuts, cuts[1:]):
            act = [h for q, h in hits if q['a'] <= a and q['b'] >= b - 1]
            gg = g.difference(unary_union(act)) if act else g
            pr = {k: p[k] for k in ('n', 'w', 'g') if k in p}; pr['a'] = a; pr['b'] = b - 1; pr['fix2'] = '독립국 영역 제외'
            gg = clean(gg, 0.01)
            if gg.is_empty: continue
            gj = mapping(gg); gj = {'type': gj['type'], 'coordinates': rnd(gj['coordinates'])}
            OUT[i]['add'].append({'type': 'Feature', 'properties': pr, 'geometry': gj})

def geoms(i, names, y0, y1):
    return [g for p, g in F[i] if p['n'] in names and p['b'] >= y0 and p['a'] <= y1]

# ── 한국 고대 ───────────────────────────────────────────────
# 1) 고조선 멸망 기원전 108년: 원본은 기원전 92년까지 고조선 → 기원전 108~92년 한(漢) 군현으로 덧그림
p, g = feat(1, 'Gojoseon', -110, -92)
add(-108, -92, props(1, 'Han Dynasty', -110, -92), g, '고조선 멸망 BC108, 한 군현 설치')
retime(1, 'Gojoseon', -110, -92, -110, -109)
# 2) 고구려 건국 기원전 37년(원본 -36년 시작) + 졸본·국내성 일대가 43~312년 한·위·진 영역으로 칠해진 오류
g0 = feat(1, 'Goguryeo', -36, 22)[1]
add(-37, -37, props(1, 'Goguryeo', -36, 22), g0, '고구려 건국 BC37')
# 국내성(집안, 압록강 중류) 일대: 원본 23~42년 고구려 다각형에서 북위 40.5도·동경 125.3도 이북·이동 부분만 잘라 씀
# (서쪽의 무순 일대 현도군과 남쪽 평양의 낙랑군은 건드리지 않음)
g1 = feat(1, 'Goguryeo', 23, 42)[1].intersection(box(125.3, 40.5, 132, 44))
chinese = geoms(1, {'Han Dynasty', 'Xin Dynasty', 'Cao Cao', 'Cao Wei', 'Western Jin'}, 3, 312)
core = g1.intersection(unary_union(chinese))
add(3, 312, props(1, 'Goguryeo', -36, 22), core, '국내성 일대는 고구려(수도 국내성 3~427년)')
# 3) 612~616년 수나라가 요동을 차지한 것처럼 칠해진 오류(수의 침공은 실패)
gg = feat(2, 'Goguryeo', 612, 616)[1]; su = feat(2, 'Sui Dynasty', 612, 616)[1]
add(612, 616, props(2, 'Goguryeo', 612, 616), feat(2, 'Goguryeo', 617, 632)[1].intersection(su), '수의 고구려 침공 실패, 요동은 고구려')
add(633, 633, props(2, 'Goguryeo', 617, 632), feat(2, 'Goguryeo', 617, 632)[1], '633년 한 해 빈칸 메움')
# 4) 고구려 멸망 668년(원본 673년까지 고구려) → 668~673년 당(안동도호부)
add(668, 673, props(2, 'Tang Dynasty', 666, 673), feat(2, 'Goguryeo', 634, 673)[1], '고구려 멸망 668, 당 안동도호부')
retime(2, 'Goguryeo', 634, 673, 634, 667)
# 5) 신라: 671년 소부리주(백제 옛 땅), 676년 나당전쟁 종결 → 원본은 682년부터 통일신라
u682 = feat(2, 'Unified Silla', 682, 891)[1]
bj = feat(2, 'Baekje', 656, 660)[1]
add(671, 675, props(2, 'Silla', 674, 681), u682.intersection(bj), '671 소부리주 설치, 백제 옛 땅 신라 편입')
add(676, 681, props(2, 'Unified Silla', 682, 891), u682, '676 나당전쟁 종결')
retime(2, 'Silla', 674, 681, 674, 675)
# 6) 발해 건국 698년 동모산(둔화) — 원본은 705년부터, 건국지 둔화는 741년부터 들어감
dm = Point(128.22, 43.37).buffer(1.5)
b741 = feat(2, 'Balhae', 741, 824)[1]
early = unary_union([feat(2, 'Balhae', 705, 740)[1], b741.intersection(dm)])
add(698, 704, props(2, 'Balhae', 705, 740), b741.intersection(dm), '발해 건국 698 동모산 일대(근사)')
add(705, 740, props(2, 'Balhae', 705, 740), b741.intersection(dm), '건국지 동모산 일대(근사)')
# 7) 고려 건국 918년(원본 922년), 조선 건국 1392년(원본 1395년)
add(918, 921, props(2, 'Goryeo', 922, 935), feat(2, 'Taebong', 911, 921)[1], '고려 건국 918')
retime(2, 'Taebong', 911, 921, 911, 917)
add(1392, 1394, props(2, 'Joseon', 1395, 1414), feat(2, 'Goryeo', 1385, 1394)[1], '조선 건국 1392')
retime(2, 'Goryeo', 1385, 1394, 1385, 1391)

# ── 한국 근세·근현대 ─────────────────────────────────────────
# 8) 1595~1599 일본(센고쿠)·1636~1639 후금 다각형이 조선 본토를 덮은 오류 → 조선을 위로
raise_('Joseon')
# 원본은 이 두 시기 조선 다각형에서 일본·후금 점령 구역을 도려냄 → 앞뒤 시기의 조선 영역으로 덧그림
# (정유재란 때 일본군은 1597~1598년 순천~울산 해안의 왜성에만 머묾 — 지도 단위가 '해'라 표시하지 않음)
add(1595, 1599, props(3, 'Joseon', 1600, 1621), feat(3, 'Joseon', 1600, 1621)[1], '정유재란기에도 조선 영토(일본군은 남해안 왜성 일부)')
add(1636, 1639, props(3, 'Joseon', 1640, 1859), feat(3, 'Joseon', 1640, 1859)[1], '병자호란 뒤에도 조선 영토 유지')
raise_('Korean Empire')
# 홍타이지는 1636년 국호를 청으로 바꿈 → 1636~1644년 '후금'을 '청'으로
for (a, b) in [(1636, 1639), (1640, 1641), (1642, 1644)]:
    rename(3, 'Later Jin Dynasty', a, b, 'Qing Dynasty')
# 9) 1948년 이후 미국 다각형이 대한민국을 덮음(1966년까지)
raise_('Republic of Korea'); raise_("Democratic People's Republic of Korea")

# ── 섬(원본 다각형에 빠진 제주·울릉·대마도·오키나와·하와이) ─────────
def island(bx):
    return LAND.intersection(box(*bx))
JEJU = island((126.0, 33.0, 127.1, 33.7)); ULL = island((130.7, 37.4, 131.0, 37.6))
TSU = island((129.1, 34.0, 129.6, 34.8)); OKI = island((126.5, 24.0, 131.5, 28.5))
HAW = island((-161, 18.5, -154.5, 22.5))

def series(geom, seq, note):
    for a, b, i, n, pa, pb in seq:
        add(a, b, props(i, n, pa, pb), geom, note)

KOREA_MODERN = [
    (1500, 1594, 3, 'Joseon', 1516, 1571), (1595, 1859, 3, 'Joseon', 1640, 1859),
    (1860, 1897, 4, 'Joseon', 1860, 1894), (1898, 1910, 4, 'Korean Empire', 1898, 1899),
    (1911, 1945, 4, 'Empire of Japan', 1911, 1914), (1946, 1947, 4, 'United States of America', 1947, 1966),
    (1948, 2024, 4, 'Republic of Korea', 1953, 2023)]
series(JEJU, KOREA_MODERN, '제주(원본 다각형 누락)')
series(ULL, [(512, 675, 2, 'Silla', 567, 660), (676, 935, 2, 'Unified Silla', 682, 891),
             (936, 1391, 2, 'Goryeo', 1385, 1394), (1392, 1515, 2, 'Joseon', 1395, 1414)] + KOREA_MODERN,
       '울릉도(512 우산국 신라 복속, 원본 누락)')
# 대마도: 같은 해 규슈(후쿠오카)를 덮는 일본 정치체를 그대로 따름
FUK = Point(130.40, 33.59)
for i in range(5):
    spans = sorted({(p['a'], p['b'], p['n']) for p, g in F[i] if g.contains(FUK)})
    for a, b, n in spans:
        pr = {k: v for k, v in [(k, [pp for pp, gg in F[i] if pp['n'] == n and pp['a'] == a][0].get(k)) for k in ('n', 'w', 'g')] if v is not None}
        g = TSU.buffer(0)
        gj = mapping(clean(g)); gj = {'type': gj['type'], 'coordinates': rnd(gj['coordinates'])}
        p2 = dict(pr); p2['a'] = a; p2['b'] = b; p2['fix2'] = '대마도(원본 누락, 규슈와 같은 정치체)'
        OUT[i]['add'].append({'type': 'Feature', 'properties': p2, 'geometry': gj})
# 오키나와: 류큐 왕국 1429~1878, 일본 1879~1945, 미국 1946~1971(1945년 점령), 일본 1972~
RYU = {'n': 'Ryukyu Kingdom', 'w': 'Ryukyu Kingdom', 'g': ''}
add(1429, 1878, RYU, OKI, '류큐 왕국(1429 통일, 1879 오키나와현)')
series(OKI, [(1879, 1945, 4, 'Empire of Japan', 1880, 1894), (1946, 1971, 4, 'United States of America', 1947, 1966),
             (1972, 2024, 4, 'Japan', 1973, 2023)], '오키나와(원본 누락)')
# 하와이: 하와이 왕국 1810~1892, 하와이 임시정부·공화국 1893~1897, 미국 1898~
add(1810, 1892, {'n': 'Kingdom of Hawaii', 'w': 'Kingdom of Hawaii', 'g': ''}, HAW, '하와이 왕국(1810 통일)')
add(1893, 1897, {'n': 'Republic of Hawaii', 'w': 'Republic of Hawaii', 'g': ''}, HAW, '1893 왕정 전복, 1894 공화국')
series(HAW, [(1898, 2024, 4, 'United States of America', 1947, 1966)], '1898 미국 병합')

# ── 중국 ─────────────────────────────────────────────────────
# 10) 1917~1925년 '국민당 정부' 다각형이 베이징·상하이까지 덮음 → 당시 국제적으로 승인된 정부는 베이징의 북양 정부(중화민국)
for (a, b) in [(1917, 1917), (1918, 1919), (1920, 1921), (1922, 1923), (1924, 1925)]:
    rename(4, 'Kuomintang', a, b, 'Republic of China')
# 11) 만주국(1932~1945) — 원본은 일본 제국으로만 칠함
man = feat(4, 'Empire of Japan', 1932, 1935)[1].intersection(feat(4, 'Republic of China', 1930, 1931)[1])
add(1932, 1945, {'n': 'Manchukuo', 'w': 'Manchukuo', 'g': ''}, man, '만주국(1932~1945, 일본의 괴뢰국)')
raise_('Taiwan')

# ── 식민 본국·점령국 다각형이 독립 뒤에도 남은 오류 → 독립국을 위로 ──────
for n in ["People's Democratic Republic of Algeria", 'Republic of Djibouti', 'Republic of Suriname', 'Sultanate of Oman',
          'United Arab Emirates', 'Canada', 'New Zealand', 'Federal Republic of Germany',
          'Japan', 'Socialist Republic of Vietnam', 'Republic of Vietnam', 'Republic of Iraq']:
    raise_(n)
raise_('Papua New Guinea', 1976)   # 1975년 독립 뒤만(1946~1975 다각형은 오스트레일리아 관할 시기)
# 12) 남베트남 1967~1972년: 원본 다각형이 후에 등 중부를 빠뜨리고 '미국'이 덮음 → 1956~1966년 영역으로 덧그림
add(1967, 1972, props(4, 'Republic of Vietnam', 1956, 1966), feat(4, 'Republic of Vietnam', 1956, 1966)[1], '베트남 공화국(1955~1975)')
# 카빈다(앙골라의 월경지): 1979년 이후 원본이 포르투갈 '에스타두 노부'로 칠함 → 1975년 앙골라 독립 때 앙골라에 편입(분리 독립 운동은 지속)
rename(4, 'Estado Novo', 1979, 2023, "People's Republic of Angola")
rename(4, 'Estado Novo', 2024, 2024, "People's Republic of Angola")
# 13) 이라크 2006~2013년이 '미국'으로만 칠해짐(2004년 6월 주권 이양)
add(2006, 2013, props(4, 'Republic of Iraq', 2014, 2023), feat(4, 'Iraqi Republic', 2000, 2005)[1], '이라크(2004 주권 이양)')

# 이름표가 독립국 위에 뜨는 큰 식민 다각형은 독립국 영역을 잘라냄(미국·중국처럼 본토가 가장 큰 나라는 위로 올리기만)
clip(4, 'French Fifth Republic', {"People's Democratic Republic of Algeria", 'Republic of Djibouti', 'Republic of Cabo Verde'})
clip(4, 'Kingdom of Great Britain', {'Sultanate of Oman', 'United Arab Emirates', 'State of Qatar', 'State of Kuwait'})
clip(4, 'Netherlands Antilles', {'Republic of Suriname'})
clip(4, 'British Colonial Empire', {'Canada', 'New Zealand', 'Republic of Fiji', 'Guyana', 'Belize'})
clip(4, 'British East Africa', {'Republic of Kenya', 'Zambia', 'Republic of Botswana', 'Republic of Uganda', 'Malawi', 'Rhodesia'})
clip(4, 'British Gold Coast', {'Ghana'})
clip(4, 'United Arab Republic', {"Ba'athist Syria", 'Republic of Syria'})
F[4].append(({'n': 'Manchukuo', 'a': 1932, 'b': 1945}, man))
clip(4, 'Empire of Japan', {'Manchukuo'})
F[4].pop()

js = '// 국경 보정 2차(지도 검토, 2026-12-17) — scan/gen_fix2.py로 생성\n'
js += '// add: 덧그리는 조각, raise: 식민 본국·점령국 다각형 위로 올릴 나라, rename: 이름 바로잡기\n'
js += 'window.BORDERS_FIX2=' + json.dumps(OUT, ensure_ascii=False, separators=(',', ':')) + ';\n'
open(ROOT+'data/borders_fix2.js', 'w', encoding='utf8', newline='').write(js)
print({i: (len(OUT[i]['add']), len(OUT[i]['raise']), len(OUT[i]['rename'])) for i in OUT}, len(js))

# 정밀 지도를 만든 과정 (2026-12-25)

1. dump.js: 그때까지의 모든 보정을 적용한 국경을 한 파일로 뽑음
2. aud1, aud2, names: Cliopatria 새 판과 비교해 이름·영토 차이를 찾음. fixn: 이름 바로잡기
3. geom, retry: 1800년 뒤는 Natural Earth 1:1000만 국경에 맞추고, 앞 시대는 해안까지 채움
4. isl, isl2~isl5: 섬마다 해별 주인 정하기
5. out, topo: 영토 오류와 빈칸을 고치고 data/borders_e0~e4.js를 만듦
6. tiles: data/detail/, data/isles.js를 만듦
7. aud3(현대 나라와 비교), aud4(몇 해만 비는 땅 찾기)

중간 파일(수십 MB)은 넣지 않았다. 다음 보정은 결과 파일(borders_e*.js, topojson)을 직접 고치면 된다.

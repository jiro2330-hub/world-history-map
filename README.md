# World History Map — Same Time, Different Places
# 한때 — 같은 시간, 다른 장소 (옛 이름: 세계사 지도)

An interactive map of world history: see what happened around the world at the same time, how borders changed, and how events caused one another.

같은 시기 세계에서 일어난 사건, 국경 변화, 사건 사이의 원인과 결과를 지도 위에서 보는 웹 앱입니다.

- 기원전 3400년부터 2026년까지 연도·월을 움직이면 그 시기의 나라 경계와 사건이 지도에 표시됩니다.
- 사건 462건 모두에 단계별 상세 이야기(지도 따라가기), 관련 인물, 숫자, 결과, 여러 관점, 출처가 있습니다.
- 국경 데이터에 나라가 없는 땅은 빗금으로 표시됩니다(부족·유목 사회 등).
- 휴대폰에서 '홈 화면에 추가'하면 앱처럼 설치되고, 한 번 연 뒤에는 인터넷 없이도 열립니다.

## 실행

빌드 과정이 없는 정적 파일입니다. GitHub Pages로 바로 실행됩니다.

`https://<사용자이름>.github.io/world-history-map/`

내 컴퓨터에서 볼 때는 `index.html`을 더블클릭하면 됩니다. (서비스 워커·오프라인 기능은 웹 주소로 열 때만 동작합니다.)

## 폴더 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 앱 본체 |
| `sw.js` | 오프라인 실행용 서비스 워커 |
| `manifest.webmanifest` | 홈 화면 설치 정보 |
| `data/` | 사건(events_*), 상세 이야기(details_*), 국경(borders_e0~e4, borders_fill_e4), 인물·테마 여행·한글 이름 |
| `data/detail/`, `data/isles.js` | 확대할 때만 불러오는 정밀 해안선 조각과 섬 주인 |
| `lib/` | d3, topojson-client |
| `fonts/`, `icons/` | 글꼴과 앱 아이콘 |

## 내용을 고친 뒤

`sw.js` 맨 위의 `VERSION` 값을 바꿔야 이미 앱을 연 휴대폰에도 새 내용이 퍼집니다.

## 데이터 출처

- 국경: [Cliopatria](https://github.com/Seshat-Global-History-Databank/cliopatria) (Seshat Global History Databank, CC BY 4.0)을 가공
- 사건 설명: 각 이야기의 '출처' 링크 참고

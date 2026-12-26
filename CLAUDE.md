# 한때 (옛 이름: 세계사 지도, World History Map) — 작업 안내

- 앱 이름은 "한때"(2026-12-25 사용자 결정). GitHub 저장소·PC 폴더 이름과 저장 키는 옛 이름 그대로 둔다. 아이콘 원본은 icons/src/.

이 폴더는 정적 PWA 앱이다. 빌드 과정이 없고 GitHub Pages(저장소 world-history-map)로 배포된다. 모든 답은 한국어로 한다.

## 사용자의 큰 방침
- 목표: "최대한 모든 사건을 넣는 것". 모든 사건에 상세 이야기를 붙인다.
- 사실 확인: 요약·본문·상세 단계·수치·인물은 검색으로 확인한 것만 넣는다. 출처가 갈리면 두 설이나 범위를 객관적으로 함께 적고, 확인되지 않으면 빼거나 확인된 사실로 바꾼다. 링크는 검색 결과에 나온 주소만 쓰고, 주소를 지어내지 않는다.
- 분쟁: 역사적 분쟁이 있는 내용은 분쟁의 내용을 객관적으로 넣는다.
- 한국 관련 표기와 지도는 한국 정부 기준이다(독도, 동해 / 영어판 Dokdo, East Sea). 다른 나라의 다른 주장은 설명에 객관적으로 밝힌다. 한국과 관계없는 분쟁은 중립성 검토 담당이 판단한다.
- 최종 목표: 한국에서는 한국어, 한국 밖에서는 영어로 보이게 하고, 설정에 한국어·영어 전환 버튼을 둔다(아직 시작 전).

## "이어서"를 들으면 (총괄 = 이 대화의 Claude)
1. `docs/진행목록.md`의 마지막 기록과 `docs/검증목록.md`의 "검증 기록"을 보고 이번 묶음 종류를 정한다. 순서는 **검증 3회 : 새 사건 1회**를 번갈아 하고, 한 묶음은 8건이다. 지도 검토 묶음은 사용자가 요청할 때 한다.
2. `docs/팀운영규칙.md`의 흐름대로 `.claude/agents/`의 담당자를 차례로 부른다.
   - 새 사건 묶음: event-planner → researcher → fact-checker → neutrality-reviewer → map-reviewer → design-ux → red-team
   - 검증 묶음: researcher → fact-checker → neutrality-reviewer → map-reviewer → red-team
   - 지도 검토 묶음: map-reviewer → neutrality-reviewer → design-ux → red-team
   - 영어판 작업이 시작된 뒤에는 매 묶음에서 red-team 앞에 localizer를 넣는다.
   - **모든 묶음은 검토까지 한 번에 한다**(사용자, 2026-12-25). 글을 쓴 뒤 자료와 다시 대조하고, 양쪽 견해·저작권·지도 위치·화면 재생을 확인해 고친 다음에만 넘긴다. 검토에서 고친 것은 보고에 적는다.
3. 아래 "검사"를 모두 통과시키고, `sw.js`의 VERSION을 올린다(형식 `whm-YYYY-MM-DD-NNN`, NNN은 앞 값 +1).
4. `docs/검증목록.md`에서 이번 묶음 8건을 `[x]`로 표시하고 "검증 기록"에 한 줄을 더한다. 새 사건이면 `docs/진행목록.md`의 "사건 추가 완료"에 한 줄을 더한다.
5. 총괄 보고를 한국어로 짧게 쓴다.
   - 팀별로 한 일
   - 레드 팀과 중립성 검토가 찾은 문제, 그리고 그 문제를 고쳤는지 남겼는지
   - 범위로 적은 항목, 확인되지 않아 뺀 항목
   - 다음 묶음
6. 사용자가 원하면 GitHub Desktop으로 커밋·푸시하도록 안내하거나 git으로 커밋한다. 푸시는 사용자가 요청할 때만 한다.

## 데이터 형식
- 사건: `window.EVENTS`. 필드는 id, y, m, title, place, lat, lon, cat, sum, detail, causes. **causes는 원인이 없어도 반드시 `causes:[]`** (없으면 앱이 멈춘다).
  - 새 사건 파일: `data/events_add_NN.js` = `(function(){ const E = window.EVENTS; E.push(...); const add = ...; add(기존id, {id:새id, why}) })();`
- 상세: `window.DETAILS[id]`. 필드는 background, (선택) dateNote, steps, people, figures, outcome, perspectives, links(3개).
  - steps 원소: `{y, m, d, title, lat, lon, zoom, text, ev?}`. **m은 0이 될 수 없고 필수**이며, y*12+m 오름차순이다. 기원전은 음수 y.
  - 새 상세 파일: `data/details_recent_NN.js` = `Object.assign(window.DETAILS, {...})`. index.html의 앞 details 태그 다음 줄과 sw.js CORE 목록 끝에 등록한다.
- 음력 날짜는 m을 양력으로 환산하고 d 글에 음력을 적는다. 구력(율리우스력) 날짜도 같은 방식이다.
- causes는 그 사건보다 이른 사건만 넣는다(같은 해면 월까지 비교).
- 카테고리: 혁명, 외교, 정치, 전쟁, 경제·기술, 한국사, 재해.
- 본문에 한자·일본 문자(CJK)를 넣지 않는다. 예전 사건에는 `연(燕)` 같은 한자가 남아 있으니, 검증하거나 새로 넣은 사건의 글에서는 한자를 풀어 쓴다.
- 한국사 링크는 한국민족문화대백과(encykorea.aks.ac.kr), 조선왕조실록사전(dh.aks.ac.kr), 국가기록원 우선.
- **2026-12-25부터 국경은 `data/borders_e0~e4.js`만 쓴다.** 아래 fix2·fill·fix_e2는 이 파일 안에 이미 합쳐졌고 앱이 더는 읽지 않는다. 새 보정은 borders_e 파일을 직접 고치는 도구로 한다(본보기 `tools/map/fix_taiwan.js`, 만든 과정 `tools/map2/README.md`). 섬 주인은 `data/isles.js`(넓은 지도)와 `data/detail/*.js`(확대)에 함께 있으니 둘 다 고친다.
- 국경 보정: `data/borders_fix2.js`는 `scan/gen_fix2.py`로 생성한다. 형식은 `window.BORDERS_FIX2[era] = {add, raise, rename, retime, remove}`.
  - 순서: `python tools/map/build.py`(국경·육지 캐시) → `node tools/map/make_ev.js`(사건·상세 위치 목록) → 점검 `python tools/map/scan.py`, `tl2.py`, `ovl2.py` → 보정을 `scan/gen_fix2.py`에 더하고 `python scan/gen_fix2.py`.
  - gen_fix2.py를 고치지 않고 다시 돌리면 borders_fix2.js가 한 글자도 바뀌지 않아야 한다(2026-12-19 확인).

## 고치는 방법
- 기존 사건이나 상세를 바꿀 때는 패치 파일(사실 검증은 `work/vNN.js`, 중립성 검토는 `work/nNN.js`)에 `window.NEWE = {id:{sum:..., detail:...}}`, `window.NEWD = {id:{...전체 상세...}}`를 쓰고 `python tools/apply_patch.py work/v04.js`로 적용한다. 바뀐 파일마다 `wrote`가 출력된다.
- `work/`, `tools/out/`, `tools/map/cache/`는 git에 올리지 않는다.

## 검사 (폴더 맨 위에서 실행)
- `node tools/check_events.js` → 끝 두 줄이 `problems 0`, `late 0`
- `node tools/check_details.js data/details_recent_NN.js` → 바꾼 상세 파일마다
- `node tools/next_todo.js` → 첫 줄 세 숫자의 마지막이 0(상세 없는 사건 없음)
- `node tools/find_ids.js id1 id2` (id 확인), `node tools/find_dup.js "정규식"` (중복 확인. 새 사건을 정하기 전에 기존 사건 본문과 상세 단계에 이미 들어 있는지 반드시 본다)
- 한자·일본 문자 검사: `node tools/check_cjk.js data/바꾼파일.js` → 이번 묶음 사건 줄에 나오는 것이 없어야 한다
- 재생 시험: `python tools/playtest.py "사건 제목" ...` → PC·모바일 모두 `errs []`. 스크린샷은 `tools/out/`에 생기며 화면을 직접 확인한다.
- 지도 확인: `python tools/mapshot.py "사건 제목" ...`
- 필요한 프로그램: Node.js, Python 3, `pip install playwright shapely numpy` 후 `python -m playwright install chromium`. 없으면 먼저 설치한다. 윈도우에서 `python`이 없으면 `py`로 실행한다.
- 파이썬 도구는 모두 UTF-8로 읽고 쓰며 줄바꿈을 바꾸지 않는다. 새 도구를 만들 때도 `open(..., encoding='utf8')`을 쓴다(윈도우 기본값은 cp949).

## 문서
- 이 폴더의 `docs/`가 기준 문서다. claude.ai 프로젝트의 같은 이름 문서(claude/세계사지도_*)는 2026-12-19까지의 사본이므로, 내용이 다르면 `docs/`를 따른다.
- `docs/팀운영규칙.md`: 열 역할과 흐름
- `docs/저작권대장.md`: 이미지·자료의 이용 조건 기록. 새 이미지는 copyright-reviewer의 확인을 거친 뒤에만 넣는다
- `docs/검증목록.md`: 전체 1,183건 검증 순서와 기록, 지도(국경) 검토 기록과 남은 문제
- `docs/진행목록.md`: 파일 규칙과 사건 추가 기록

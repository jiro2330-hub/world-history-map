// ── 홈 시험판 ──
{
  const page = document.getElementById("page"), OK = new Set(window.HOME_OK || []);
  const good = id => byId[id] && DET[id] && OK.has(id);
  const img = id => DET[id] && DET[id].doc && DET[id].doc.img;
  let day = new Date(), here = "home";
  const p2 = d => Math.floor((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate())) / 864e5);
  const pickBy = (a, k) => a[(((p2(day) - 20817) * k) % a.length + a.length) % a.length];   // 20817 = 2026년 12월 30일

  // 날짜가 분명한 단계만 모음: 음력과 1582년 이전(달력이 다름)은 뺌
  const DAYS = new Map();
  for (const id in DET){
    if (!byId[id]) continue;
    const e = byId[id], sp = (window.STEP_PHOTO || {})[id];
    for (const s of DET[id].steps || []){
      const t = String(s.d || ""); if (/음력|~|구력/.test(t) || s.y < 1583) continue;
      const m = t.match(/(\d{1,2})월 (\d{1,2})일/);
      const k = m ? m[1] + "-" + m[2] : /^\d{1,2}$/.test(t) && s.m ? s.m + "-" + (+t) : ""; if (!k) continue;
      const main = s.y === e.y && s.m === e.m, ph = sp && sp[0] === s.title;
      const sc = (OK.has(id) ? 20 : 0) + (main ? 4 : 0) + (ph ? 4 : 0) + (img(id) ? 2 : 0) + (e.cat === "한국사" ? 5 : 0) - (s.y > 2015 ? 6 : 0);
      if (!DAYS.has(k)) DAYS.set(k, []); DAYS.get(k).push({id, s, sc, ph});
    }
  }
  const dayList = () => {
    const seen = new Set();
    return (DAYS.get((day.getMonth()+1) + "-" + day.getDate()) || []).slice().sort((a,b) => b.sc - a.sc).filter(x => !seen.has(x.id) && seen.add(x.id));
  };
  const ASKS = [];
  for (const id of OK) if (good(id)) for (const p of DET[id].perspectives || []) if (/(나|가|까)$/.test(p.who) && /나$|인가$|까$/.test(p.who) && p.who.length > 6 && p.text.length > 70) ASKS.push({id, p});

  const row = (id, sub, y) => { const e = byId[id], i = img(id); return `<button class="row" data-ev="${id}"><span class="yy">${fyShort(y ?? e.y)}</span><span class="rt">${esc(e.title)}<small>${esc(sub || e.place || "")}</small></span>${i ? `<img src="${esc(i)}" alt="" loading="lazy">` : ""}</button>`; };
  const tourRow = ([k, t]) => `<button class="row" data-tour="${k}"><span class="rt">${esc(t.title)}<small>${esc(t.sub || "")}</small></span><span class="yy" style="width:auto">${t.steps.length}단계</span></button>`;
  const gap = n => n === 0 ? "" : n === 1 ? "한 해 차이" : n + "년 차이";

  let dayAll = false;
  function home(){
    const [a, b, say] = pickBy((window.HOME_PAIRS || []).filter(p => byId[p[0]] && byId[p[1]]), 1);
    const A = byId[a], B = byId[b], L = dayList(), top = L[0], rest = L.slice(1, dayAll ? 40 : 4), Q = pickBy(ASKS, 7);
    const last = store.get("whm_home_last", null), T = Object.entries(TOURS).filter(([,t]) => !t.user), tr = pickBy(T, 5);
    const one = (e) => `<button data-ev="${e.id}"><span class="ph"><img src="${esc(img(e.id) || "")}" alt="${esc((DET[e.id].doc || {}).alt || "")}"></span><span class="ln"></span><span class="pl">${esc(String(e.place || "").replace(/\(.*?\)/g, "").trim())}</span><span class="nm">${esc(e.title.replace(/ \(.*\)$/, ""))}</span></button>`;
    const isToday = p2(day) === p2(new Date());
    page.innerHTML = `<div class="in">
      <div class="hd"><div><b>한때</b><span>같은 시간, 다른 장소</span></div>
        <div class="dday"><button data-day="-1" aria-label="하루 앞">‹</button>${day.getMonth()+1}월 ${day.getDate()}일 ${"일월화수목금토"[day.getDay()]}요일<button data-day="1" aria-label="하루 뒤">›</button></div></div>
      <section class="pair"><p class="pt">같은 때, 다른 곳${A.y !== B.y ? ` · ${gap(Math.abs(A.y - B.y))}` : ""}</p>
        <div class="py">${A.y}<i>년</i></div>
        <div class="two">${one(A)}${one(B)}</div>
        <p class="say">${esc(say)}</p>
        <button class="see" data-pair="${a},${b}">지도에서 함께 보기</button></section>
      ${last && (last.kind === "tour" ? TOURS[last.id] : byId[last.id]) ? `<button class="goon" data-resume="1"><span><small>보던 이야기</small>${esc(last.kind === "tour" ? TOURS[last.id].title : byId[last.id].title)}</span><b>이어서 보기</b></button>` : ""}
      ${top ? `<h2>${isToday ? "오늘" : "이날"}의 사건<small>역사 속 ${day.getMonth()+1}월 ${day.getDate()}일에 있었던 일</small></h2>
      <button class="day1" data-ev="${top.id}">${img(top.id) ? `<img src="${esc(img(top.id))}" alt="${esc(DET[top.id].doc.alt || "")}">` : ""}<span class="yy">${top.s.y}년 · ${day.getFullYear() - top.s.y}년 전</span><span class="tt">${esc(top.s.title)}</span><p>${esc(top.s.text)}</p></button>
      <div class="rows">${rest.map(x => row(x.id, x.s.title, x.s.y)).join("")}</div>
      ${!dayAll && L.length > 4 ? `<button class="more" data-dayall="1">이날의 다른 일 ${L.length - 4}개 더 보기</button>` : ""}` : ""}
      <h2>오늘의 물음<small>역사가들의 생각이 갈리는 문제</small></h2>
      <button class="ask" aria-expanded="false" data-ask="${Q.id}"><span class="qq">${esc(Q.p.who)}?</span><small>${esc(byId[Q.id].title)}, ${fy(byId[Q.id].y)}</small><p>${esc(Q.p.text)}</p><em>서로 다른 생각 보기</em></button>
      <h2>오늘의 여행<small>한 가지 이야기를 따라 여러 시대를 건너기</small></h2>
      <button class="trip" data-tour="${tr[0]}"><b>${esc(tr[1].title)}</b><span>${esc(tr[1].sub || "")}<br>${tr[1].steps.length}단계</span></button>
      <p class="foot">한때는 어느 해를 고르면 그때 온 세계에서 일어난 일을 한 지도 위에 보여 줍니다. 사건 ${EV.length.toLocaleString()}개와 여행 ${T.length}개가 들어 있고, 생각이 갈리는 역사는 서로 다른 쪽의 말을 함께 싣습니다.</p></div>`;
  }
  function tours(){
    const st = store.get("whm_stamps", {}), G = {};
    for (const x of Object.entries(TOURS)) (G[x[1].group || "그 밖"] ??= []).push(x);
    page.innerHTML = `<div class="in"><p class="big">여행</p><p class="lead">한 가지 이야기를 따라 시대와 나라를 건너갑니다. 다녀온 여행 ${Object.keys(st).filter(k => TOURS[k]).length}개.</p><button class="more" data-newtour="1" style="margin:0">나만의 여행 만들기</button>${Object.entries(G).map(([g, l]) => `<h2>${esc(g)}</h2><div class="rows" style="margin:0">${l.map(tourRow).join("")}</div>`).join("")}</div>`;
  }
  let fEra = -1, fCat = "", fShow = 30;
  function find(){
    page.innerHTML = `<div class="in"><p class="big">찾기</p><p class="lead">사건, 인물, 여행과 본문 속 낱말까지 찾습니다.</p><input id="fq" type="search" placeholder="예: 종이, 안중근, 이스탄불" autocomplete="off" aria-label="낱말로 찾기"><div id="fr"></div></div>`;
    const q = document.getElementById("fq"); let t = 0;
    q.addEventListener("input", () => { clearTimeout(t); t = setTimeout(() => { fShow = 30; results(); }, 140); });
    results();
  }
  function results(){
    const raw = document.getElementById("fq").value, box = document.getElementById("fr");
    if (norm(raw)){
      const R = searchAll(raw);
      box.innerHTML = R.list.length ? `<h2>${R.list.length.toLocaleString()}개를 찾았습니다</h2><div class="rows" style="margin:0">${R.list.slice(0, fShow).map(r => r.kind === "사건" ? row(r.id) : `<button class="row" data-${r.kind === "인물" ? "person" : "tour"}="${r.id}"><span class="yy">${r.kind === "인물" ? "인물" : "여행"}</span><span class="rt">${esc(r.t)}<small>${esc(r.sub || "")}</small></span></button>`).join("")}</div>${R.list.length > fShow ? `<button class="more" data-fmore="1">더 보기</button>` : ""}`
        : `<p class="none">'${esc(raw)}'이(가) 나오는 글이 없습니다. 낱말을 줄이거나 바꾸어 찾아 보세요.</p>`;
      return;
    }
    const E = ERAS.map((x, i) => ({i, n:x.name || x.label || x.t || x[0], a:x.y0 ?? x.from ?? x.a ?? x[1], b:x.y1 ?? x.to ?? x.b ?? x[2]})), cats = [...new Set(EV.map(e => e.cat))];
    const on = fEra >= 0 || fCat, L = on ? EV.filter(e => (fEra < 0 || e.y >= E[fEra].a && e.y <= E[fEra].b) && (!fCat || e.cat === fCat)).sort((a,b) => a.y - b.y) : [];
    box.innerHTML = `<h2>시대로 고르기</h2><div class="pick">${E.map(x => `<button data-era="${x.i}" class="${x.i === fEra ? "on" : ""}">${esc(x.n)}</button>`).join("")}</div>
      <h2>갈래로 고르기</h2><div class="pick">${cats.map(c => `<button data-cat="${c}" class="${c === fCat ? "on" : ""}">${c}</button>`).join("")}</div>
      ${on ? `<h2>${L.length.toLocaleString()}개의 사건</h2><div class="rows" style="margin:0">${L.slice(0, fShow).map(e => row(e.id)).join("")}</div>${L.length > fShow ? `<button class="more" data-fmore="1">더 보기</button>` : ""}` : ""}`;
  }
  function mine(){
    const seen = store.get("whm_home_seen", []).filter(id => byId[id]), st = store.get("whm_stamps", {}), done = Object.keys(st).filter(k => TOURS[k]), my = Object.entries(TOURS).filter(([,t]) => t.user);
    page.innerHTML = `<div class="in"><p class="big">내 기록</p><p class="lead">이 기기에만 저장됩니다.</p>
      <h2>최근에 본 사건</h2>${seen.length ? `<div class="rows" style="margin:0">${seen.slice(0, 20).map(id => row(id)).join("")}</div>` : `<p class="none">아직 없습니다. 홈이나 지도에서 사건을 열어 보면 여기에 모입니다.</p>`}
      <h2>다녀온 여행</h2>${done.length ? `<div class="rows" style="margin:0">${done.map(k => tourRow([k, TOURS[k]])).join("")}</div>` : `<p class="none">여행을 끝까지 따라가고 퀴즈를 풀면 여기에 남습니다.</p>`}
      <h2>내가 만든 여행</h2>${my.length ? `<div class="rows" style="margin:0">${my.map(tourRow).join("")}</div>` : ""}<button class="more" data-newtour="1">나만의 여행 만들기</button></div>`;
  }
  const P = {home, tours, find, mine};
  function go(v, keep){
    if (v === "map"){ if (here !== "map") store.set("whm_home_from", here); }
    else { if (state.story) endStory(); if (state.playing) togglePlay(); }
    const same = here === v; here = v;
    document.body.classList.toggle("at-map", v === "map");
    document.querySelectorAll("#tabbar button").forEach(b => { b.classList.toggle("on", b.dataset.go === v); b.setAttribute("aria-current", b.dataset.go === v ? "page" : "false"); });
    if (v !== "map"){ const y = page.scrollTop; P[v](); page.scrollTop = keep ? y : 0; }
    else { closeMenu(); layoutVars(); if (V2()) drawDial(); }
  }
  document.getElementById("tabbar").addEventListener("click", ev => { const b = ev.target.closest("[data-go]"); if (b) go(b.dataset.go); });
  page.addEventListener("click", ev => {
    const b = ev.target.closest("button"); if (!b) return; const d = b.dataset;
    if (d.day){ day = new Date(day.getFullYear(), day.getMonth(), day.getDate() + (+d.day)); dayAll = false; go("home"); }
    else if (d.dayall){ dayAll = true; go("home", true); }
    else if (d.ev){ go("map"); selectEvent(d.ev, true); if (isPortrait()) setSnap("half"); }
    else if (d.pair){ const [a, c] = d.pair.split(","); go("map"); state.win = Math.max(2, Math.abs(byId[a].y - byId[c].y)); d3.select("#win").property("value", String([0,2,5,10].find(w => w >= state.win))); state.win = +d3.select("#win").property("value"); setYear(byId[a].y, 0); fitTo([a, c].map(i => projection([byId[i].lon, byId[i].lat])), 4); }
    else if (d.tour){ go("map"); startStory("tour", d.tour, -1); }
    else if (d.person){ go("map"); selectPerson(d.person); }
    else if (d.resume){ const l = store.get("whm_home_last", null); go("map"); startStory(l.kind, l.id, l.i); }
    else if (d.ask){ if (b.classList.contains("on")){ go("map"); selectEvent(d.ask, true); if (isPortrait()) setSnap("half"); } else { b.classList.add("on"); b.setAttribute("aria-expanded", "true"); b.querySelector("em").textContent = "이 사건 자세히 보기"; } }
    else if (d.newtour){ go("map"); openEditor(null); }
    else if (d.era !== undefined){ fEra = fEra === +d.era ? -1 : +d.era; fShow = 30; results(); }
    else if (d.cat){ fCat = fCat === d.cat ? "" : d.cat; fShow = 30; results(); }
    else if (d.fmore){ fShow += 30; results(); }
  });
  // 본 사건과 보던 자리를 기억 (이 기기에만)
  let mark = "";
  setInterval(() => {
    if (here !== "map") return;
    const s = state.story, k = s ? s.kind + s.id + s.i : state.sel || ""; if (!k || k === mark) return; mark = k;
    if (state.sel && !(s && s.kind === "tour")){ const l = store.get("whm_home_seen", []).filter(x => x !== state.sel); l.unshift(state.sel); store.set("whm_home_seen", l.slice(0, 60)); }
    if (s && s.i >= 0 && storyData()) store.set("whm_home_last", s.i >= storyData().steps.length - 1 ? null : {kind:s.kind, id:s.id, i:s.i});
  }, 700);
  // 처음에 홈을 엶. 지도는 뒤에서 준비됨
  go("home");
}

// 홈 화면 시험판 만들기: index.html + 홈·여행·찾기·내 기록 탭 → home_test.html (원래 앱은 건드리지 않음)
// 실행: node tools/make_home_test.js
const fs = require("fs"), path = require("path");
process.chdir(path.join(__dirname, ".."));
let h = fs.readFileSync("index.html", "utf8");
const rep = (a, b) => { if (h.split(a).length !== 2) throw new Error("자리 못 찾음: " + a.slice(0, 60)); h = h.replace(a, () => b); };
const ok = [...fs.readFileSync("docs/검증목록.md", "utf8").matchAll(/^- \[x\] (\S+)/gm)].map(m => m[1]);
fs.writeFileSync("data/home_ok.js", "// 검증을 마친 사건 목록 (tools/make_home_test.js가 docs/검증목록.md에서 만듦)\nwindow.HOME_OK = " + JSON.stringify(ok) + ";\n");
const src = n => fs.readFileSync("tools/home/" + n, "utf8");
rep("</style>", src("home.css") + "</style>");
rep('<div id="map">', src("home.html") + '<div id="map">');
rep('<script src="data/step_photos.js"></script>', '<script src="data/step_photos.js"></script>\n<script src="data/home_ok.js"></script>\n<script src="data/home_pairs.js"></script>');
rep('if (sn === "full") return Math.round(h - top - 8);', 'if (sn === "full") return Math.round(h - top - 8 - (V2() ? 58 : 0));');
rep("fit(); renderTimeline(); render();\n})();", "fit(); renderTimeline(); render();\n" + src("home.js") + "\n})();");
fs.writeFileSync("home_test.html", h);
console.log("home_test.html", h.length, "검증 사건", ok.length);

// 한때 (옛 이름: 세계사 지도) — 오프라인 실행을 위한 서비스 워커
// 내용(데이터)을 고친 뒤에는 VERSION 숫자를 올리면 휴대폰에 새 버전이 퍼집니다.
const VERSION = "whm-2026-12-27-198";
const CORE = [
  "./",
  "index.html",
  "manifest.webmanifest",
  "icons/icon-192.png",
  "icons/icon-512.png",
  "lib/d3.min.js",
  "lib/topojson-client.min.js",
  "data/land.js",
  "data/isles.js",
  "data/names_ko.js",
  "data/polities_ko.js",
  "data/names_ko_pre.js",
  "data/events.js",
  "data/events_pre.js",
  "data/events_kr.js",
  "data/events_world2.js",
  "data/events_region.js",
  "data/events_add_01.js",
  "data/events_add_02.js",
  "data/events_add_03.js",
  "data/events_add_04.js",
  "data/events_add_05.js",
  "data/events_add_06.js",
  "data/events_add_07.js",
  "data/events_add_08.js",
  "data/events_add_09.js",
  "data/events_add_10.js",
  "data/events_add_11.js",
  "data/events_add_12.js",
  "data/events_add_13.js",
  "data/events_add_14.js",
  "data/events_add_15.js",
  "data/events_add_16.js",
  "data/events_add_17.js",
  "data/events_add_18.js",
  "data/events_add_19.js",
  "data/events_add_20.js",
  "data/events_add_21.js",
  "data/events_add_22.js",
  "data/events_add_23.js",
  "data/events_add_24.js",
  "data/events_add_25.js",
  "data/events_add_26.js",
  "data/events_add_27.js",
  "data/events_add_28.js",
  "data/events_add_29.js",
  "data/events_add_30.js",
  "data/events_add_31.js",
  "data/events_add_32.js",
  "data/events_add_33.js",
  "data/events_add_34.js",
  "data/events_add_35.js",
  "data/events_add_36.js",
  "data/events_add_37.js",
  "data/events_add_38.js",
  "data/events_add_39.js",
  "data/events_add_40.js",
  "data/events_add_41.js",
  "data/events_add_42.js",
  "data/events_add_43.js",
  "data/events_add_44.js",
  "data/events_add_45.js",
  "data/events_add_46.js",
  "data/events_add_47.js",
  "data/events_add_48.js",
  "data/events_add_49.js",
  "data/events_add_50.js",
  "data/events_add_51.js",
  "data/events_add_52.js",
  "data/events_add_53.js",
  "data/events_add_54.js",
  "data/events_add_55.js",
  "data/events_add_56.js",
  "data/events_add_57.js",
  "data/events_add_58.js",
  "data/events_add_59.js",
  "data/events_add_60.js",
  "data/events_add_61.js",
  "data/events_add_62.js",
  "data/events_add_63.js",
  "data/events_add_64.js",
  "data/events_add_65.js",
  "data/events_add_66.js",
  "data/events_add_67.js",
  "data/events_add_68.js",
  "data/events_add_69.js",
  "data/events_add_70.js",
  "data/events_add_71.js",
  "data/events_add_72.js",
  "data/events_add_73.js",
  "data/events_add_74.js",
  "data/events_add_75.js",
  "data/events_add_76.js",
  "data/events_add_77.js",
  "data/events_add_78.js",
  "data/events_add_79.js", "data/events_add_80.js", "data/events_add_81.js", "data/events_add_82.js", "data/events_add_83.js", "data/events_add_84.js", "data/events_add_85.js", "data/events_add_86.js", "data/events_add_87.js", "data/events_add_88.js", "data/events_add_89.js","data/events_add_90.js","data/events_add_91.js","data/events_add_92.js","data/events_add_93.js",
  "data/details.js",
  "data/details_more.js",
  "data/details_kr.js",
  "data/details_recent_01.js",
  "data/details_recent_02.js",
  "data/details_recent_03.js",
  "data/details_recent_04.js",
  "data/details_recent_05.js",
  "data/details_recent_06.js",
  "data/details_recent_07.js",
  "data/details_recent_08.js",
  "data/details_recent_09.js",
  "data/details_recent_10.js",
  "data/details_recent_11.js",
  "data/details_recent_12.js",
  "data/details_recent_13.js",
  "data/details_recent_14.js",
  "data/details_recent_15.js",
  "data/details_recent_16.js",
  "data/details_recent_17.js",
  "data/details_recent_18.js",
  "data/details_recent_19.js",
  "data/details_recent_20.js",
  "data/details_recent_21.js", "data/details_recent_22.js", "data/details_recent_23.js", "data/details_recent_24.js", "data/details_recent_25.js", "data/details_recent_26.js", "data/details_recent_27.js", "data/details_recent_28.js", "data/details_recent_29.js","data/details_recent_30.js","data/details_recent_31.js","data/details_recent_32.js","data/details_recent_33.js","data/details_recent_34.js","data/details_recent_35.js","data/details_recent_36.js","data/details_recent_37.js","data/details_recent_38.js","data/details_recent_39.js","data/details_recent_40.js","data/details_recent_41.js","data/details_recent_42.js","data/details_recent_43.js","data/details_recent_44.js","data/details_recent_45.js","data/details_recent_46.js","data/details_recent_47.js","data/details_recent_48.js","data/details_recent_49.js","data/details_recent_50.js","data/details_recent_51.js","data/details_recent_52.js","data/details_recent_53.js","data/details_recent_54.js","data/details_recent_55.js","data/details_recent_56.js","data/details_recent_57.js","data/details_recent_58.js","data/details_recent_59.js","data/details_recent_60.js","data/details_recent_61.js","data/details_recent_62.js","data/details_recent_63.js","data/details_recent_64.js","data/details_recent_65.js","data/details_recent_66.js","data/details_recent_67.js","data/details_recent_68.js","data/details_recent_69.js","data/details_recent_70.js","data/details_recent_71.js","data/details_recent_72.js","data/details_recent_73.js","data/details_recent_74.js","data/details_recent_75.js","data/details_recent_76.js","data/details_recent_77.js","data/details_recent_78.js","data/details_recent_79.js","data/details_recent_80.js","data/details_recent_81.js","data/details_recent_82.js","data/details_recent_83.js","data/details_recent_84.js","data/details_recent_85.js","data/details_recent_86.js","data/details_recent_87.js","data/details_recent_88.js","data/details_recent_89.js","data/details_recent_90.js","data/details_recent_91.js","data/details_recent_92.js","data/details_recent_93.js","data/details_recent_94.js","data/details_recent_95.js","data/details_recent_96.js","data/details_recent_97.js","data/details_recent_98.js","data/details_recent_99.js","data/details_recent_100.js","data/details_recent_101.js","data/details_recent_102.js","data/details_recent_103.js","data/details_recent_104.js","data/details_recent_105.js","data/details_recent_106.js","data/details_recent_107.js","data/details_recent_108.js","data/details_recent_109.js","data/details_recent_110.js","data/details_recent_111.js","data/details_recent_112.js","data/details_recent_113.js","data/details_recent_114.js","data/details_recent_115.js","data/details_recent_116.js","data/details_recent_117.js","data/details_recent_118.js","data/details_recent_119.js","data/details_recent_120.js","data/details_recent_121.js","data/details_recent_122.js","data/details_recent_123.js","data/details_recent_124.js","data/details_recent_125.js","data/details_recent_126.js","data/details_recent_127.js","data/details_recent_128.js","data/details_recent_129.js","data/details_recent_130.js","data/details_recent_131.js","data/details_recent_132.js","data/details_recent_133.js","data/details_recent_134.js","data/details_recent_135.js","data/details_recent_136.js","data/details_recent_137.js","data/details_recent_138.js","data/details_recent_139.js","data/details_recent_140.js","data/details_recent_141.js","data/details_recent_142.js","data/details_recent_143.js","data/details_recent_144.js","data/details_recent_145.js","data/details_recent_146.js","data/details_recent_147.js","data/details_recent_148.js","data/details_recent_149.js","data/details_recent_150.js","data/details_recent_151.js","data/details_recent_152.js","data/details_recent_153.js","data/details_recent_154.js","data/details_recent_155.js","data/details_recent_156.js","data/details_recent_157.js","data/details_recent_158.js","data/details_recent_159.js", "data/step_photos.js",
  "data/tours.js",
  "data/tours_more.js",
  "data/tours_extra.js",
  "data/tours_kr.js",
  "data/tours_world.js",
  "data/people.js",
  "data/people_kr.js",
  "data/portraits.js",
  "data/links_extra.js",
  "data/links_kr.js",
  "fonts/BodoniModa.woff2",
  "fonts/PretendardVariable.woff2"
];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// 인터넷이 되면 항상 새 파일을 먼저 받고(수정이 바로 보임), 안 되면 저장된 것을 씁니다.
// 크고 바뀌지 않는 원본 국경 파일(borders_e0~e4.js)만 저장된 것을 먼저 씁니다.
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET" || new URL(req.url).origin !== location.origin) return;
  const bigStatic = /\/data\/(borders_e\d|detail\/\d+_\d+)\.js$/.test(new URL(req.url).pathname);
  e.respondWith(caches.open(VERSION).then(async cache => {
    const hit = await cache.match(req, {ignoreSearch: true});
    if (bigStatic && hit) return hit;
    try {
      const res = await fetch(req, {cache: "no-cache"});
      if (res.ok) cache.put(req, res.clone());
      return res;
    } catch (err) {
      if (hit) return hit;
      throw err;
    }
  }));
});

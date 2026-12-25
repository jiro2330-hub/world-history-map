const fs=require('fs'),{topology}=require('/tmp/ne/node_modules/topojson-server');
for(let e=0;e<5;e++){const fe=fs.readFileSync(`/tmp/w/b/e${e}.jsonl`,'utf8').trim().split('\n').map(JSON.parse);
const t=topology({p:{type:'FeatureCollection',features:fe}},1e5);delete t.bbox;
const s=`window.BORDERS_CHUNKS=window.BORDERS_CHUNKS||{};window.BORDERS_CHUNKS[${e}]=${JSON.stringify(t)};`;fs.writeFileSync(`/tmp/w/b/borders_e${e}.js`,s);
console.log(e,fe.length,t.arcs.length,t.arcs.reduce((a,b)=>a+b.length,0),(s.length/1e6).toFixed(2)+'MB',(require('zlib').gzipSync(s).length/1e6).toFixed(2)+'MB gz')}

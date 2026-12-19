// 한자·일본 문자 검사. 사용: node tools/check_cjk.js data/파일1.js data/파일2.js ...  (인자 없으면 data/ 전체의 events·details 파일)
const fs=require('fs'),path=require('path');const ROOT=path.resolve(__dirname,'..');
let files=process.argv.slice(2);
if(!files.length)files=fs.readdirSync(path.join(ROOT,'data')).filter(f=>/^(events|details)/.test(f)&&!/wikidata/.test(f)).map(f=>'data/'+f);
let total=0;
for(const f of files){const s=fs.readFileSync(path.resolve(ROOT,f),'utf8');const lines=s.split('\n');let n=0;
 lines.forEach((l,i)=>{const m=l.match(/[\u3040-\u30FF\u4E00-\u9FFF]/g);if(m){n+=m.length;const j=l.search(/[\u3040-\u30FF\u4E00-\u9FFF]/);console.log(`${f}:${i+1}: ${l.slice(Math.max(0,j-20),j+15)}`)}});
 total+=n;}
console.log('CJK',total);

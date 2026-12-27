// 따라가기 사진(data/step_photos.js)이 실제 단계·사진과 맞는지 확인
const fs=require('fs'),R=require('path').resolve(__dirname,'..')+'/';global.window={};
const html=fs.readFileSync(R+'index.html','utf8');
for(const m of [...html.matchAll(/src="(data\/(?:events|details|step_photos)[^"]*\.js)"/g)].filter(m=>!m[1].includes("wikidata"))) eval(fs.readFileSync(R+m[1],'utf8'));
let bad=0;for(const [id,[t]] of Object.entries(window.STEP_PHOTO)){const d=window.DETAILS[id];
 if(!d||!d.doc||!fs.existsSync(R+d.doc.img)){console.log('NO PHOTO',id);bad++;continue}
 if(d.steps.filter(s=>s.title===t).length!==1){console.log('STEP TITLE',id,t);bad++}}
console.log('step photos',Object.keys(window.STEP_PHOTO).length,'problems',bad);

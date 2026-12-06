const DURS=+(process.env.DURS||34);const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const out=process.argv[2];fs.mkdirSync(out,{recursive:true});const only=process.argv[3]?process.argv[3].split(',').map(s=>Math.round(+s*30)):null;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const pg=await b.newPage({viewport:{width:720,height:1280}});
pg.on('pageerror',e=>console.log('ERR',e.message));pg.on('console',m=>{if(m.type()==='error')console.log('CERR',m.text())});await pg.goto('file://'+__dirname+'/'+(process.env.PAGE||'scene.html')+(process.env.Q||''));
await pg.evaluate(()=>ready());
const N=30*DURS;let idx=only||[...Array(N).keys()];if(process.argv[4])idx=idx.slice(+process.argv[4],+process.argv[5]);
for(const i of idx){const [a,o,js]=await pg.evaluate(i=>render(i),i);const n=String(i).padStart(5,'0');fs.writeFileSync(`${out}/f${n}.jpg`,Buffer.from(a.split(',')[1],'base64'));fs.writeFileSync(`${out}/o${n}.png`,Buffer.from(o.split(',')[1],'base64'));if(js)fs.writeFileSync(`${out}/h${n}.json`,js)}
await b.close()})();

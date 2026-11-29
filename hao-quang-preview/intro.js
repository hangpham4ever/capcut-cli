const {chromium}=require('playwright');const fs=require('fs');const W=process.cwd();
const P=JSON.parse(fs.readFileSync('plan.json'));const [a,e,s,act,sub]=P.segs[0];
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1440}});
await pg.goto('file://'+W+'/scenes.html?'+new URLSearchParams({s,a:act,sub,anim:1}));await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(300);
fs.rmSync('intro',{recursive:true,force:true});fs.mkdirSync('intro');const N=Math.round((e-a)*30);
for(let i=0;i<N;i++){await pg.evaluate(t=>seek(t),i/30);await pg.screenshot({path:`intro/${String(i).padStart(4,'0')}.png`});}
await b.close();console.log(N)})();

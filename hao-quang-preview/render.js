const {chromium}=require('playwright');const fs=require('fs');const W=process.cwd();
const P=JSON.parse(fs.readFileSync('plan.json'));
const ts=s=>{const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return `${String(h).padStart(2,'0')}:${String(m).padStart(2,'0')}:${x.toFixed(3).padStart(6,'0').replace('.',',')}`};
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1440}});
fs.mkdirSync('fr',{recursive:true});let list='',srt='';
for(let i=0;i<P.segs.length;i++){const [a,e,s,act,sub]=P.segs[i];
 await pg.goto('file://'+W+'/scenes.html?'+new URLSearchParams({s,a:act,sub}));await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(250);
 const f=`${W}/fr/${String(i).padStart(3,'0')}.png`;await pg.screenshot({path:f});
 list+=`file '${f}'\nduration ${(e-a).toFixed(3)}\n`;srt+=`${i+1}\n${ts(a)} --> ${ts(e)}\n${sub}\n\n`;}
list+=`file '${W}/fr/${String(P.segs.length-1).padStart(3,'0')}.png'\n`;
fs.writeFileSync('fr/list.txt',list);fs.writeFileSync('phude.srt',srt);await b.close()})();

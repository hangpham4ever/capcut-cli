// node render.cjs <BUILD_DIR> [giây,giây,...]  -> preview pv_<t>.png, hoặc cả lớp chữ ov.mov (qtrle có alpha, 30fps)
const {chromium}=require('playwright');const fs=require('fs');const {spawn}=require('child_process');
const B=process.argv[2],only=process.argv[3],T=JSON.parse(fs.readFileSync(B+'/timeline.json'));
(async()=>{const br=await chromium.launch();const pg=await br.newPage({viewport:{width:1080,height:1920}});
await pg.goto('file://'+B+'/ov.html');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(800);
await pg.evaluate(t=>init(t),T);
if(only){for(const t of only.split(',').map(Number)){await pg.evaluate(t=>render(t),t);await pg.screenshot({path:`${B}/pv_${t}.png`,omitBackground:true});}await br.close();return}
const N=Math.ceil(T.total*30);
const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','qtrle','-pix_fmt','argb',B+'/ov.mov'],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i++){await pg.evaluate(t=>render(t),i/30);const buf=await pg.screenshot({omitBackground:true});
 if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r)); if(i%300==0)console.log('khung',i,'/',N);}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await br.close();})();

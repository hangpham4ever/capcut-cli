// Dựng lớp chữ động thành chuỗi PNG trong suốt (30 fps).
// - Kiểu 2 ảnh: xuất 1 vòng lặp hiệu ứng nảy chữ (ghép bằng -stream_loop -1).
// - Kiểu danh sách: xuất đủ thời lượng DUR (giây) vì các dòng sáng theo lời nói.
// Cách dùng: WORK=<thư mục có frame.html + ảnh> [DUR=<giây>] NODE_PATH=$(npm root -g) node render-overlays.js
const {chromium}=require('playwright');const fs=require('fs');
const W=process.env.WORK||process.cwd();const FPS=30;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1440}});
fs.mkdirSync(W+'/ov',{recursive:true});
await pg.goto('file://'+W+'/frame.html');await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(500);
const {loop,tl}=await pg.evaluate(()=>({loop:window.LOOP,tl:window.HAS_TIMELINE}));
if(tl&&!process.env.DUR) throw new Error('Kiểu danh sách cần DUR=<thời lượng video, giây>');
const N=Math.ceil((tl?+process.env.DUR:loop)*FPS);
for(let i=0;i<N;i++){
  await pg.evaluate(t=>window.render(t),i/FPS);
  await pg.screenshot({path:`${W}/ov/${String(i).padStart(4,'0')}.png`,omitBackground:true});}
console.log(`ov/: ${N} khung (${tl?'cả video':'1 vòng lặp '+loop.toFixed(2)+'s'})`);
await b.close();})();

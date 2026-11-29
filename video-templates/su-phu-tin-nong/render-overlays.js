// Dựng lớp chữ động (1 vòng lặp của hiệu ứng nảy chữ) thành chuỗi PNG trong suốt.
// Cách dùng: WORK=<thư mục có frame.html + ảnh> NODE_PATH=$(npm root -g) node render-overlays.js
const {chromium}=require('playwright');const fs=require('fs');
const W=process.env.WORK||process.cwd();const FPS=30;
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1440}});
fs.mkdirSync(W+'/ov',{recursive:true});
await pg.goto('file://'+W+'/frame.html?t=0');await pg.evaluate(()=>document.fonts.ready);
const loop=await pg.evaluate(()=>window.LOOP);const N=Math.round(loop*FPS);
for(let i=0;i<N;i++){
  await pg.goto('file://'+W+'/frame.html?t='+(i/FPS).toFixed(4));
  await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(60);
  await pg.screenshot({path:`${W}/ov/${String(i).padStart(4,'0')}.png`,omitBackground:true});}
console.log(`ov/: ${N} khung, vòng lặp ${loop.toFixed(2)}s`);
await b.close();})();

const {chromium}=require('playwright');
const fonts=`<link href="https://fonts.googleapis.com/css2?family=Anton&family=Be+Vietnam+Pro:wght@500;700;800&family=Playfair+Display:wght@600;800&family=Cormorant+Garamond:wght@600;700&display=swap" rel="stylesheet">`;
const vid=(extra='')=>`<div class="vid" style="${extra}"><div class="ph"><div class="head"></div><div class="body"></div><span>VIDEO GỐC<br>(giữ nguyên màu)</span></div></div>`;
const base=`*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'Be Vietnam Pro',sans-serif}
.ph{position:absolute;inset:0;background:linear-gradient(#9db4c8,#c9b79c 60%,#7d8a6a);display:flex;align-items:flex-end;justify-content:center}
.ph .head{position:absolute;left:50%;top:34%;width:130px;height:150px;margin-left:-65px;border-radius:50%;background:#6b5b4f}
.ph .body{position:absolute;left:50%;top:48%;width:330px;height:60%;margin-left:-165px;border-radius:150px 150px 0 0;background:#3f4650}
.ph span{position:absolute;top:8px;right:14px;font:600 20px 'Be Vietnam Pro';color:#fff;opacity:.8;text-align:right;text-shadow:0 1px 3px #000}
.vid{position:absolute;overflow:hidden}`;
const styles={
A:`<style>${base}
body{background:#2a0508}
.rays{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 70%,#5e0a10 0 6deg,#3a060a 6deg 12deg)}
.pill{position:absolute;top:150px;left:50%;transform:translateX(-50%);background:#d6121f;border:5px solid #fff;border-radius:60px;padding:12px 44px;color:#fff;font:800 40px 'Be Vietnam Pro';white-space:nowrap}
.t1{position:absolute;top:990px;width:100%;text-align:center;font:400 120px Anton;color:#39ff14;text-shadow:0 0 24px #39ff14,0 6px 0 #0a5c00;transform:rotate(-4deg)}
.t2{position:absolute;top:1130px;left:90px;right:90px;text-align:center;font:400 78px Anton;color:#ffe600;background:#d6121f;border:6px solid #fff;padding:14px;transform:rotate(-4deg)}
.card{position:absolute;top:1310px;left:130px;right:130px;display:flex;gap:40px;justify-content:center}
.card div{flex:1;border:4px solid #ffd400;border-radius:20px;background:#1a0306;color:#fff;font:800 32px 'Be Vietnam Pro';text-align:center;padding:18px 8px}
.sub{position:absolute;top:1540px;width:100%;text-align:center;color:#fff;font:800 50px 'Be Vietnam Pro';-webkit-text-stroke:2px #000;paint-order:stroke;padding:0 120px}
.bar{position:absolute;top:1700px;left:0;right:0;background:#ffe600;text-align:center;font:400 54px Anton;padding:14px}</style>
<div class="rays"></div>${vid('top:0;left:0;width:1080px;height:1000px')}
<div class="pill">▶ Clip ___ || __/__/____</div>
<div class="t1">NHÂN QUẢ LÀ GÌ?</div><div class="t2">BẠN CÓ SỢ NÓ KHÔNG?</div>
<div class="card"><div>🚫 3.000 ĐỒNG<br>năm xưa</div><div style="opacity:.6">➜</div><div>💰 HÀNG NGHÌN ĐÔ<br>20 năm sau</div></div>
<div class="sub">Tôi lén lấy hai, ba nghìn đồng…</div>
<div class="bar">NỢ NHỎ NHÂN QUẢ VẪN TÍNH LẠI</div>`,
B:`<style>${base}
.vid{inset:0}
.shade{position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,.55),transparent 30%,transparent 55%,rgba(0,0,0,.75))}
.lotus{position:absolute;top:170px;width:100%;text-align:center;font-size:60px;filter:drop-shadow(0 2px 6px #000)}
.t{position:absolute;top:250px;width:100%;text-align:center;color:#fff;font:700 92px 'Cormorant Garamond',serif;text-shadow:0 4px 18px #000;line-height:1.05;padding:0 80px}
.t em{color:#f3d48a;font-style:normal}
.line{position:absolute;top:520px;left:50%;width:160px;margin-left:-80px;border-top:3px solid #f3d48a}
.sub{position:absolute;top:1360px;width:100%;text-align:center;color:#fff;font:600 54px 'Be Vietnam Pro';text-shadow:0 3px 14px #000;padding:0 110px;line-height:1.35}
.sub b{color:#f3d48a}
.foot{position:absolute;top:1700px;width:100%;text-align:center;color:#f3d48a;font:600 40px 'Cormorant Garamond',serif;letter-spacing:6px}</style>
${vid()}<div class="shade"></div><div class="lotus">🪷</div>
<div class="t">Nhân quả là gì?<br><em>Bạn có sợ nó không?</em></div><div class="line"></div>
<div class="sub">Từ <b>ba nghìn đồng</b>, sau hai mươi năm,<br>nhân quả tính lại thành <b>hàng nghìn đô</b></div>
<div class="foot">NAM MÔ A DI ĐÀ PHẬT</div>`,
C:`<style>${base}
body{background:#f3ead7}
body:before{content:'';position:absolute;inset:0;background:radial-gradient(circle at 50% 40%,#fff6e0,#e8d9b5)}
.frame{position:absolute;top:200px;left:90px;width:900px;height:760px;border:8px solid #8a1c1c;border-radius:36px;overflow:hidden;box-shadow:0 14px 30px rgba(0,0,0,.25)}
.vid{inset:0}
.seal{position:absolute;top:110px;left:90px;background:#b3201f;color:#fff3d6;font:700 34px 'Playfair Display',serif;padding:8px 22px;border-radius:6px}
.date{position:absolute;top:118px;right:90px;color:#6b3a1b;font:600 32px 'Be Vietnam Pro'}
.t{position:absolute;top:1010px;width:100%;text-align:center;font:800 86px 'Playfair Display',serif;color:#6b1414;line-height:1.1;padding:0 70px}
.t2{position:absolute;top:1200px;width:100%;text-align:center;font:600 54px 'Playfair Display',serif;color:#a8741a;font-style:italic}
.quote{position:absolute;top:1330px;left:110px;right:110px;border-top:3px double #8a1c1c;border-bottom:3px double #8a1c1c;padding:30px;text-align:center;font:600 46px 'Be Vietnam Pro';color:#3b2a1a;line-height:1.4}
.sub{position:absolute;top:1640px;width:100%;text-align:center;font:700 50px 'Be Vietnam Pro';color:#2b1a0e;padding:0 110px}</style>
${vid('display:none')}<div class="seal">Clip ___</div><div class="date">__/__/____</div>
<div class="frame">${vid('inset:0')}</div>
<div class="t">Nhân quả là gì?</div><div class="t2">Bạn có sợ nó không?</div>
<div class="quote">“Hơn hai mươi năm sau, món nợ ba nghìn đồng đã thành hàng nghìn đô.”</div>
<div class="sub">Tôi lén lấy tiền của người bà con…</div>`,
D:`<style>${base}
body{background:#000}
.vid{top:360px;left:0;width:1080px;height:1200px}
.t{position:absolute;top:120px;width:100%;text-align:center;color:#fff;font:700 76px 'Cormorant Garamond',serif;letter-spacing:4px;line-height:1.1;padding:0 60px}
.t small{display:block;font:500 34px 'Be Vietnam Pro';letter-spacing:8px;color:#bbb;margin-top:16px}
.cnt{position:absolute;top:1190px;left:60px;right:60px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.cnt div{background:rgba(0,0,0,.62);border-left:6px solid #ffd24a;color:#fff;padding:16px 26px;font:800 52px 'Be Vietnam Pro'}
.cnt i{color:#ffd24a;font:400 70px Anton;font-style:normal}
.sub{position:absolute;top:1620px;width:100%;text-align:center;color:#ffe9a6;font:500 52px 'Be Vietnam Pro';padding:0 100px;line-height:1.4}
.vig{position:absolute;top:360px;left:0;width:1080px;height:1200px;box-shadow:inset 0 0 160px rgba(0,0,0,.7)}</style>
<div class="t">NHÂN QUẢ LÀ GÌ?<small>BẠN CÓ SỢ NÓ KHÔNG?</small></div>${vid()}<div class="vig"></div>
<div class="cnt"><div>3.000đ</div><i>20 NĂM ➜</i><div>$1.000+</div></div>
<div class="sub">Tôi nào ngờ, món nợ nhỏ năm xưa<br>lại lớn lên theo năm tháng…</div>`,
E:`<style>${base}
body{background:linear-gradient(#0e1b2e,#1c2e4a)}
.vid{top:150px;left:60px;width:960px;height:620px;border-radius:30px;border:4px solid #fff}
.pill{position:absolute;top:70px;left:60px;color:#9fd0ff;font:700 36px 'Be Vietnam Pro'}
.t{position:absolute;top:810px;width:100%;text-align:center;color:#fff;font:400 100px Anton;line-height:1.1}
.t span{color:#ffcf33}
.flow{position:absolute;top:1060px;left:60px;right:60px;display:flex;align-items:center;gap:18px}
.box{flex:1;border-radius:24px;padding:30px 18px;text-align:center;color:#fff;font:800 40px 'Be Vietnam Pro';line-height:1.3}
.n{background:#a31f2c}.q{background:#1f7a46}
.box small{display:block;font:500 28px 'Be Vietnam Pro';opacity:.85;margin-top:8px}
.arrow{font:400 70px Anton;color:#ffcf33}
.steps{position:absolute;top:1350px;left:60px;right:60px;color:#fff;font:700 40px 'Be Vietnam Pro';line-height:1.9}
.steps b{display:inline-block;width:56px;height:56px;border-radius:50%;background:#ffcf33;color:#000;text-align:center;line-height:56px;margin-right:16px}
.sub{position:absolute;top:1730px;width:100%;text-align:center;color:#fff;font:800 48px 'Be Vietnam Pro';-webkit-text-stroke:2px #000;paint-order:stroke}</style>
<div class="pill">▶ Clip ___ || __/__/____</div>${vid()}
<div class="t">NHÂN QUẢ <span>BÁO NHÃN TIỀN?</span></div>
<div class="flow"><div class="box n">NHÂN<small>lén lấy 3.000đ</small></div><div class="arrow">➜</div><div class="box q">QUẢ<small>20 năm sau, hàng nghìn đô</small></div></div>
<div class="steps"><div><b>1</b>Nhận ra lỗi cũ</div><div><b>2</b>Thiền, quán chiếu</div><div><b>3</b>Lạy sám hối, tu tập</div></div>
<div class="sub">Chỉ có một con đường: tu tập</div>`
};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(const [k,h] of Object.entries(styles)){await p.setContent(`<html><head>${fonts}</head><body>${h}</body></html>`,{waitUntil:'networkidle'}).catch(()=>{});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`phong-cach-${k}.png`});}
await b.close()})();

const {chromium}=require('playwright');const W=process.cwd();
const subs={1:"Những lời dạy quý báu của Sư Phụ Thiên Tuấn Kiệt",2:"Làm sao để chúng con giữ được hào quang luôn sáng?",3:"Điều quan trọng nhất là phải biết làm chủ tâm mình",4:"Tâm của các con giống như một con ruồi, bay vo ve",5:"Nhưng khi nó đậu xuống thì lại rất yên lặng",6:"Kinh Thiên Tâm và ngồi thiền giúp con ruồi ấy chịu đậu xuống",7:"Chỉ khi tâm yên tịnh thì hào quang mới tỏa sáng",8:"Màu vàng kim: có những tia sáng tỏa ra, màu tốt nhất",9:"Trước hết phải biết tu sửa chính mình",10:"Hãy quay về nhìn lại chính mình",11:"Tu hành còn là cách chúng con sống với mọi người",12:"Thiên Thuba kính bút"};
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1440}});
for(let s=1;s<=12;s++){await pg.goto('file://'+W+'/scenes.html?'+new URLSearchParams({s,a:s==8?6:0,sub:subs[s]}));
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);await pg.screenshot({path:`c${String(s).padStart(2,'0')}.png`});}
await b.close()})();

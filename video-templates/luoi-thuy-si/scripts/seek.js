// window.seek(t): sets every style for time t (seconds). No CSS animations, so each frame is exact.
const B=[...document.querySelectorAll('.beat')].map(e=>({e,s:+e.dataset.s,e2:+e.dataset.e,tag:e.dataset.tag,pops:[...e.querySelectorAll('.pop')]}));
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const oc=p=>1-Math.pow(1-p,3);
const ob=p=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(p-1,3)+c1*Math.pow(p-1,2)};
const bounce=p=>{const n=7.5625,d=2.75;if(p<1/d)return n*p*p;if(p<2/d)return n*(p-=1.5/d)*p+.75;if(p<2.5/d)return n*(p-=2.25/d)*p+.9375;return n*(p-=2.625/d)*p+.984375};
const DUR=__DUR__, FINAL=__FINAL__;
const segs=[...document.querySelectorAll('.seg')];
const L=[...document.querySelectorAll('.L')];
const starts=B.map(b=>b.s).slice(1);
window.seek=function(t){
  // header: name slides up, rule draws, date fades in
  const hp=C((t-0.05)/0.45); document.getElementById('hd').style.transform=`translateY(${(1-oc(hp))*70}px)`;
  document.getElementById('rule').style.transform=`scaleX(${oc(C((t-0.1)/0.6))})`;
  document.getElementById('date').style.opacity=C((t-0.35)/0.3);
  let cur=0; B.forEach((b,i)=>{if(t>=b.s)cur=i});
  // progress bar: one segment per beat
  segs.forEach((s,i)=>{const b=B[i];const f=i<cur?1:i>cur?0:C((t-b.s)/(Math.min(b.e2,DUR)-b.s));s.style.width=(f*100)+'%';s.style.background=i<cur?'__INK__':'__RED__'});
  // chapter tag flips in
  const tg=document.getElementById('tag'); tg.textContent=B[cur].tag;
  const tp=C((t-B[cur].s-0.05)/0.35); tg.style.transform=`translateY(${(1-ob(tp))*-40}px)`; tg.style.opacity=C(tp*3);
  // beats: every .pop pops on at its data-t (the spoken word's start)
  B.forEach(b=>{
    if(t<b.s||t>=b.e2){b.e.style.display='none';return}
    b.e.style.display='block';
    const out=C((t-(b.e2-0.18))/0.18); b.e.style.opacity=1-out; b.e.style.transform=`translateY(${-40*oc(out)}px)`;
    b.pops.forEach(el=>{
      const tt=t-Math.max(+el.dataset.t,b.s+0.08);
      if(tt<0){el.style.opacity=0;return}
      const p=C(tt/0.38); el.style.opacity=C(tt/0.1);
      let base;
      if(el.classList.contains('row')) base=`translateX(${(1-oc(p))*-120}px)`;
      else if(el.classList.contains('arr')) base=`translateX(${(1-oc(p))*-50}px) translateX(${Math.sin(t*6)*6}px)`;
      else base=`translateY(${(1-oc(p))*50}px) scale(${.3+.7*ob(p)})`;
      if(el.classList.contains('ic')) base+=idle(el,t);
      el.style.transform=base;
      el.querySelectorAll('.draw').forEach((d,k)=>{const dd=+(el.dataset.dur||0.5);d.style.strokeDasharray=1;d.style.strokeDashoffset=1-oc(C((tt-k*0.25)/dd))});
    });
  });
  // title: wipes in, letters drop with a bounce, jumps on every beat start and on FINAL; shine every 4 s
  const tl=document.getElementById('title');
  const kp=C((t-0.2)/0.4); document.getElementById('kick').style.clipPath=`inset(0 ${(1-oc(kp))*100}% 0 0)`;
  const mp=C((t-0.35)/0.3); document.getElementById('main').style.clipPath=`inset(0 ${(1-oc(mp))*100}% 0 0)`;
  let pulse=1; starts.forEach(s=>{const q=(t-s)/0.45; if(q>=0&&q<=1) pulse=1+0.10*Math.sin(Math.PI*q)*(1-q*0.3)});
  const fin=(t-FINAL)/0.6; if(fin>=0&&fin<=1) pulse=1+0.16*Math.sin(Math.PI*fin);
  tl.style.transform=`scale(${pulse}) translateY(${Math.sin(t*1.6)*4}px)`;
  L.forEach((l,i)=>{
    let y=0; const d=(t-(0.45+i*0.06))/0.7;
    if(d<0) y=-160; else if(d<1) y=-160*(1-bounce(d));
    starts.concat([FINAL]).forEach(s=>{const q=(t-s-i*0.045)/0.32; if(q>=0&&q<=1) y-=34*Math.sin(Math.PI*q)});
    l.style.transform=`translateY(${y}px)`; l.style.opacity=d<0?0:1;
  });
  const sh=((t-1.6)%4)/0.9; document.getElementById('shine').style.left=(t>1.6&&sh<=1?(-200+sh*1000):-200)+'px';
};
function idle(el,t){
  const k=el.dataset.idle, q=el.querySelectorAll.bind(el);
  if(k==='sound'){q('.w1,.w2,.w3').forEach((w,i)=>w.style.opacity=.25+.75*Math.max(0,Math.sin(2*Math.PI*(t*1.4-i*0.22))));return ''}
  if(k==='bolt') return ` scale(${1+0.12*Math.max(0,Math.sin(t*9))})`;
  if(k==='rock') return ` rotate(${Math.sin(t*4)*6}deg)`;
  if(k==='moon'){q('.z1,.z2').forEach((z,i)=>{const c=((t*0.9+i*0.5)%1);z.style.transform=`translateY(${-c*40}px)`;z.style.opacity=Math.sin(Math.PI*c)});return ` rotate(${Math.sin(t*2)*7}deg)`}
  if(k==='beat') return ` scale(${1+0.05*Math.sin(t*5)})`;
  if(k==='breathe') return ` scale(${1+0.06*Math.sin(t*2.5)})`;
  if(k==='bob') return ` translateY(${Math.sin(t*3)*5}px)`;
  if(k==='bob2') return ` translateY(${Math.sin(t*3+1.5)*5}px)`;
  if(k==='spin'){q('.spin').forEach(g=>{g.style.transformOrigin='120px 120px';g.style.transform=`rotate(${t*40}deg)`});return ''}
  return '';
}

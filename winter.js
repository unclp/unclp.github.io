(()=>{
'use strict';
const root=document.documentElement;
// Match the CSP-protected theme bootstrap independently of the selected theme.
  function isPhone(){
    const ua=navigator.userAgent;
    const touch=navigator.maxTouchPoints>0;
    const appleTablet=/iPad/i.test(ua)||(/Macintosh/i.test(ua)&&navigator.maxTouchPoints>1);
    if(appleTablet||/Tablet|PlayBook|Kindle|Silk\/|Nexus (7|9|10)\b|SM-T\w+/i.test(ua))return false;
    if(/iPhone|iPod|Windows Phone/i.test(ua))return true;
    if(/Android/i.test(ua))return /\bMobile\b/i.test(ua);
    if(/Windows NT|Macintosh|CrOS/i.test(ua))return false;
    if(navigator.userAgentData?.mobile||/\b(Mobile|Mobi|IEMobile)\b/i.test(ua))return true;
    const shortSide=Math.min(screen.width,screen.height);
    return touch && matchMedia('(pointer:coarse)').matches && shortSide>0 && shortSide<600;
  }
const phone=isPhone();
const cardURL=new URL('assets/weihnachtsgruss.webp',document.currentScript.src);
const text={
de:['Wintereffekte','Frohe Weihnachten und einen guten Start ins neue Jahr.','Ich wünsche Ihnen und Ihren Familien erholsame Feiertage, inspirierende Begegnungen und einen zuversichtlichen Blick auf das kommende Jahr.'],
en:['Winter effects','Merry Christmas and a happy New Year.','I wish you and your families a restful holiday season, inspiring conversations and a sense of optimism for the year ahead.'],
fr:['Effets hivernaux','Joyeux Noël et bonne année !','Je vous souhaite, ainsi qu’à vos proches, des fêtes reposantes, des rencontres inspirantes et beaucoup de confiance en l’année à venir.'],
nl:['Wintereffecten','Fijne kerstdagen en een goed begin van het nieuwe jaar.','Ik wens u en uw familie ontspannen feestdagen, inspirerende ontmoetingen en een hoopvolle blik op het komende jaar.']
}[root.lang];
if(!text||!document.querySelector('.hero .scene'))return;
const snow='<svg viewBox="0 0 32 32" aria-hidden="true">'+[0,60,120].map(a=>'<path transform="rotate('+a+' 16 16)" d="M16 1v30M11.5 4l4.5 4 4.5-4m-9 24 4.5-4 4.5 4"/>').join('')+'<path class="slash" d="M3 3l26 26"/></svg>';
const hat=`<g id="season-hat" aria-hidden="true">
<defs>
<linearGradient id="velvet" x2="1" y2=".24"><stop stop-color="#891728"/><stop offset=".42" stop-color="#ed3e45"/><stop offset=".83" stop-color="#c82032"/><stop offset="1" stop-color="#8f1129"/></linearGradient>
<linearGradient id="fur" x2="0" y2="1"><stop stop-color="#fff"/><stop offset=".55" stop-color="#f6fbff"/><stop offset="1" stop-color="#afc7dc"/></linearGradient>
</defs>
<g stroke-linejoin="round" stroke-width=".8" stroke="#812137">
<path fill="url(#velvet)" d="M-26-6Q-25-23-15-35Q-8-45-18-43Q-29-39-36-24L-44-27Q-37-53-16-54Q3-56 12-36L27-5Z"/>
<path stroke="none" fill="#781427" opacity=".53" d="M-26-7Q-21-26-12-33L-7-40Q-11-30-10-25L-5-17Q-5-24-2-29Q-3-18 8-11Z"/>
<path fill="none" stroke="#ff9d90" stroke-width="1.4" d="M-35-41Q-17-62-2-46"/>
</g>
<g fill="url(#fur)" stroke="#7995ae" stroke-width="1">
<path d="M-29-8Q-28-14-20-13Q-12-16-4-14Q4-16 13-14Q22-15 28-11Q32-10 30-3Q31 3 24 4Q13 1 4 2Q-8 1-23 4Q-32 5-29-8Z"/>
<circle cx="-41" cy="-23" r="9"/>
</g><circle cx="-43" cy="-26" r="4" fill="white"/></g>`;
const dateMode=d=>d.getMonth()===11?(d.getDate()<=26?'christmas':'winter'):d.getMonth()===0&&d.getDate()<=6?'winter':'off';
const forced=location.protocol==='file:'?new URLSearchParams(location.search).get('season'):null;
const calendar=()=>['christmas','winter','off'].includes(forced)?forced:dateMode(new Date());
let mode,enabled=true,dispose=()=>{};
const button=document.createElement('button');
button.id='snow-switch';button.type='button';button.title=text[0];button.setAttribute('aria-label',text[0]);button.innerHTML=snow;
button.onclick=()=>{enabled=!enabled;update()};
function update(){
 dispose();dispose=()=>{};mode=calendar();
 if(mode==='off'){button.remove();return}
 if(!button.isConnected)document.getElementById('theme').after(button);
 button.setAttribute('aria-pressed',String(enabled));
 if(!enabled)return;
 const brand=document.querySelector('.brand'),scene=document.querySelector('.hero .scene');
 const greet=document.createElement('section');
 if(mode==='christmas'){
  brand.insertAdjacentHTML('beforeend',hat);
  if(phone){
    greet.className="text-greeting";
    greet.id='season-greeting';greet.setAttribute('aria-labelledby','season-title');
    greet.innerHTML='<div class="ornament">'+snow.replace('<path class="slash" d="M3 3l26 26"/>','')+'</div><h2 id="season-title">'+text[1]+'</h2><p>'+text[2]+'</p><strong>Peter Schmithuisen</strong>';
  }else{
    greet.id='season-greeting';
    const card=new Image(2083,755);
    card.alt=[text[1],text[2],'Peter Schmithuisen'].join(' ');
    card.decoding='async';
    card.src=cardURL.href;
    greet.append(card);
  }
  document.getElementById('wege').after(greet);
 }
 const canvas=document.createElement('canvas');canvas.id='season-art';canvas.setAttribute('aria-hidden','true');scene.append(canvas);
 const ctx=canvas.getContext('2d'),reduced=matchMedia('(prefers-reduced-motion: reduce)');
 let w,h,flakes=[],time=0,last=0,frame=0;
 function crystal(x,y,r,alpha,angle){
  ctx.save();ctx.translate(x,y);ctx.rotate(angle);ctx.globalAlpha=alpha;ctx.lineWidth=Math.max(.7,r/20);
  ctx.beginPath();
  for(let i=0;i<6;i++){
   ctx.moveTo(0,0);ctx.lineTo(0,-r);
   for(let j of [-1,1]){ctx.moveTo(0,-r*.55);ctx.lineTo(j*r*.27,-r*.82)}
   ctx.rotate(Math.PI/3)
  }
  ctx.stroke();ctx.restore()
 }
 function paint(){
  const dark=root.dataset.theme==='dark',wide=innerWidth>1100;
  ctx.clearRect(0,0,w,h);
  ctx.strokeStyle=dark?'#d8f6ff':'#257cbb';
  for(let i=0;i<6;i++)crystal(w*(wide?[.013,.987,.955,.021,.865,.993]:[.02,.98,.92,.07,.78,.99])[i],h*[.4,.28,.74,.8,.18,.91][i],Math.min(w/24,23)*[1.2,1.3,.55,.65,.52,1.15][i],dark?.32:.29,.4*i);
  for(const f of flakes){
   let x=f.x*w+Math.sin(time*.65+f.p)*9+Math.sin(time*.29)*7,y=(f.y*h+time*f.v)%(h+18)-9;
   if(wide&&(y<68||x>w*.032&&x<w*.51))continue;
   ctx.globalAlpha=f.a;ctx.fillStyle=dark?'#edfaff':y<h*.43?'#509bd1':'#fff';
   if(f.r>2.42){crystal(x,y,4.4,f.a,.1*time+f.p);continue}
   ctx.beginPath();ctx.arc(x,y,f.r,0,Math.PI*2);ctx.fill()
  }
  if(mode==='christmas')for(let [x,y,j] of [[.515,.84,0],[.62,.68,2],[.74,.47,4],[.88,.32,6],[.94,.39,1],[.79,.66,3],[.58,.78,5]]){
   let k=.55+.4*Math.sin(time*1.35+j*2.7),r=2+k*5;
   ctx.save();ctx.translate(x*w,y*h);ctx.globalAlpha=k;ctx.shadowColor='#ffd270';ctx.shadowBlur=10;
   ctx.fillStyle=dark?'#ffde89':'#f4af26';ctx.beginPath();
   for(let n=0;n<8;n++){const q=n%2?r*.23:r;ctx.lineTo(Math.cos(n*Math.PI/4)*q,Math.sin(n*Math.PI/4)*q)}ctx.fill();ctx.restore()
  }
  ctx.globalAlpha=1
 }
 function resize(){
  w=scene.clientWidth;h=scene.clientHeight;
  const scale=Math.min(2,devicePixelRatio||1);
  canvas.width=Math.round(w*scale);canvas.height=Math.round(h*scale);ctx.setTransform(scale,0,0,scale,0,0);
  flakes=Array.from({length:Math.min(190,Math.max(34,Math.round(w*h/4500)))},()=>{let z=Math.random();return {x:Math.random(),y:Math.random(),r:.65+z*2,v:9+z*21,a:.31+.55*z,p:Math.random()*7}});
  paint()
 }
 function loop(now){
  if(now-last>32){time+=Math.min(.075,(now-last)/1000);last=now;paint()}
  frame=requestAnimationFrame(loop)
 }
 function sync(){
  cancelAnimationFrame(frame);paint();
  if(root.classList.contains('running')&&!document.hidden&&!reduced.matches){last=performance.now();frame=requestAnimationFrame(loop)}
 }
 const ro=new ResizeObserver(resize),mo=new MutationObserver(sync);
 ro.observe(scene);mo.observe(root,{attributes:true,attributeFilter:['class','data-theme']});
 reduced.addEventListener('change',sync);document.addEventListener('visibilitychange',sync);
 dispose=()=>{cancelAnimationFrame(frame);ro.disconnect();mo.disconnect();reduced.removeEventListener('change',sync);document.removeEventListener('visibilitychange',sync);canvas.remove();greet.remove();brand.querySelector('#season-hat')?.remove()};
 resize();sync()
}
function check(){if(mode!==calendar())update()}
function schedule(){
 const d=new Date();d.setHours(24,0,0,100);
 setTimeout(()=>{check();schedule()},Math.max(100,d-Date.now()))
}
update();schedule();addEventListener('pageshow',check);document.addEventListener('visibilitychange',check)
})();
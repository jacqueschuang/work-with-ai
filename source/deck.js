{const $=i=>document.getElementById(i),S=[...document.querySelectorAll('.s')],still=matchMedia('(prefers-reduced-motion:reduce)').matches;
const mx=S.map(s=>Math.max(0,...[...s.querySelectorAll('[data-b]')].map(e=>+e.dataset.b)));const total=CAMS.reduce((a,c)=>a+c.m,0);
let i=0,b=0,t0=0,last=-1,pend=false;
// 高度圖：與 3D 路線同一條函式
const Yf=window.World.Y,ys=[];for(let k=0;k<=200;k++)ys.push(Yf(k/200));const lo=Math.min(...ys),hi=Math.max(...ys),py=t=>82-(Yf(t)-lo)/(hi-lo)*70;
const path=ys.map((_,k)=>`${k?'L':'M'}${k*7} ${py(k/200).toFixed(1)}`).join('');
$('alt').innerHTML=`<defs><clipPath id="cp"><rect id="cr" width="0" height="90"/></clipPath></defs><path d="${path}V90H0Z" fill="currentColor" opacity=".14"/><path d="${path}" fill="none" stroke="currentColor" stroke-width="2" vector-effect="non-scaling-stroke" opacity=".5"/><g clip-path="url(#cp)"><path d="${path}V90H0Z" fill="#0071ce" opacity=".42"/><path d="${path}" fill="none" stroke="#0071ce" stroke-width="4" vector-effect="non-scaling-stroke"/></g>`;
let box=null;const meas=()=>{const a=$('alt').getBoundingClientRect(),h=$('hud').getBoundingClientRect();box={x:a.left-h.left,y:a.top-h.top,w:a.width,h:a.height};$('mk').innerHTML=PINS.map(([n,t])=>`<b style="left:${box.x+t*box.w}px;top:${box.y+py(t)/90*box.h}px">${n}</b>`).join('')};
const tick=o=>{if(!box)return;$('cr').setAttribute('width',o.t*1400);$('cm').style.left=box.x+o.t*box.w+'px';$('cm').style.top=box.y+py(o.t)/90*box.h+'px';$('hp1').textContent=Math.round(o.pitch)+'°';$('hr').textContent=Math.round(o.roll)+'°';$('ha').textContent=Math.round(800+o.alt*28).toLocaleString('en-US')+' ft'};
const gl=window.THREE&&World.init($('cv'),PINS,tick);
function fit(){$('stage').style.transform=`translate(-50%,-50%) scale(${Math.min(innerWidth/1920,innerHeight/1080)})`;meas()}
function meta(){const e=t0?Math.floor((Date.now()-t0)/1000):0,f=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');const plan=CAMS.slice(0,i).reduce((a,c)=>a+c.m,0)*60;$('ntm').textContent=`${f(e)} / ${f(total*60)}\n這頁應從 ${f(plan)} 開始\n步驟 ${b} / ${mx[i]}\n下一頁：${S[i+1]?.dataset.t??'結束'}`}
function show(){const c=CAMS[i],ch=last!==i;S.forEach((s,j)=>{s.classList.toggle('on',j===i);s.classList.toggle('k1',j===i&&b>=1);s.classList.toggle('k2',j===i&&b>=2)});
 S[i].querySelectorAll('[data-b]').forEach(e=>e.classList.toggle('v',+e.dataset.b<=b));
 if(ch){const near=last>=0&&Math.abs(last-i)===1,birth=pend&&i===0;pend=false;if(birth){World.to(INTRO,0);setTimeout(()=>World.to(c,4800),2100)}else if(gl)World.to(c,still||last<0?0:near?2600:1800);else{tick({t:c.t,pitch:0,roll:0,alt:Yf(c.t)});document.body.style.background=c.tone==='d'?'#16324d':'#dcecef'}
  $('sc').className=c.tone+' '+c.scrim;$('wh').classList.add('off');for(const q of['hud','nav'])$(q).classList.toggle('d',c.tone==='d');S.forEach(s=>s.style.transitionDelay='');$('hud').style.transitionDelay=S[i].style.transitionDelay=birth?'4.7s':'';$('hud').classList.remove('off');last=i;
  $('ntx').textContent=S[i].querySelector('aside').textContent;$('nt').scrollTop=0;history.replaceState(null,'','#s'+(i+1));[...$('ov').children].forEach((x,j)=>x.setAttribute('aria-current',j===i))}
 $('pg').textContent=`${i+1} / ${S.length}`;meta()}
const intro=()=>{pend=!!gl&&!still;last=-1;$('wh').classList.remove('off');go(0)};
const go=(j,k=0)=>{i=Math.max(0,Math.min(S.length-1,j));b=k;show()};
const next=()=>{if(!t0)t0=Date.now();if(b<mx[i]){b++;show()}else if(i<S.length-1)go(i+1)},prev=()=>{if(b>0){b--;show()}else if(i>0)go(i-1,mx[i-1])};
$('ov').innerHTML=S.map((s,j)=>`<button data-j="${j}"><b>${j+1}</b>${s.dataset.t}</button>`).join('');$('ov').onclick=e=>{const x=e.target.closest('button');if(x){$('ov').classList.remove('v');go(+x.dataset.j)}};
const tg=q=>$(q).classList.toggle('v');$('bn').onclick=next;$('bp').onclick=prev;$('bh').onclick=()=>tg('hp');
$('vp').onclick=e=>{if($('hp').classList.contains('v'))return tg('hp');e.clientX<innerWidth/4?prev():next()};
addEventListener('keydown',e=>{if(e.metaKey||e.ctrlKey||e.altKey)return;const k=e.key,onb=document.activeElement?.tagName==='BUTTON'&&(k===' '||k==='Enter');if(onb)return;
 if(['ArrowRight','ArrowDown',' ','PageDown','Enter'].includes(k)){e.preventDefault();next()}else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(k)){e.preventDefault();prev()}
 else if(k==='Home')intro();else if(k==='End')go(S.length-1);else if(/^n$/i.test(k))tg('nt');else if(/^o$/i.test(k))tg('ov');else if(/^r$/i.test(k)){t0=Date.now();meta()}else if(k==='?')tg('hp');else if(k==='Escape')['ov','hp','nt'].forEach(x=>$(x).classList.remove('v'));
 else if(/^f$/i.test(k)){try{(document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen())?.catch(()=>{})}catch(_){}}});
let sx=null;addEventListener('touchstart',e=>{sx=e.touches[0].clientX},{passive:true});addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-(sx??0);if(sx!==null&&Math.abs(d)>50)d<0?next():prev();sx=null},{passive:true});
const hs=()=>{const m=/^#s(\d+)$/.exec(location.hash);if(m&&+m[1]-1!==i)go(+m[1]-1)};addEventListener('hashchange',hs);addEventListener('resize',fit);setInterval(()=>t0&&meta(),1000);
fit();document.fonts?.ready.then(meas);const m=/^#s(\d+)$/.exec(location.hash);m&&m[1]!=='1'?go(+m[1]-1):intro()}

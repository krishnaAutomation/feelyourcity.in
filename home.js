/* Feel Your City · home page. No sound ever plays unless the visitor taps ▶. */
(function(){
const $=id=>document.getElementById(id);
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- cities ---------- */
const CITIES=[
  {id:'knp',name:'Kanpur',script:'कानपुर',code:'KNU',dial:'Kanpuriya',known:'Kachori · bakaiti',fm:'93.5',c:'#ffb020'},
  {id:'blr',name:'Bengaluru',script:'ಬೆಂಗಳೂರು',code:'BLR',dial:'Kannada · Hindi',known:'Silk Board · tech parks',fm:'98.3',c:'#ff4d8d'},
  {id:'ind',name:'Indore',script:'इंदौर',code:'IDR',dial:'Malwi',known:'Poha · namkeen',fm:'91.9',c:'#3ddc84'},
  {id:'bpl',name:'Bhopal',script:'भोपाल',code:'BHO',dial:'Bhopali',known:'Lakes · shayari',fm:'94.3',c:'#38e1ff'},
  {id:'jbp',name:'Jabalpur',script:'जबलपुर',code:'JLR',dial:'Bundeli',known:'Narmada · Sanskardhani',fm:'92.7',c:'#b884ff'},
  {id:'prg',name:'Prayagraj',script:'प्रयागराज',code:'IXD',dial:'Awadhi',known:'Sangam · exam season',fm:'95.1',c:'#ff7a45'},
  {id:'kol',name:'Kolkata',script:'কলকাতা',code:'CCU',dial:'Bangla',known:'Howrah Bridge · fuchka',fm:'96.7',c:'#ffd23f'},
  {id:'jpr',name:'Jaipur',script:'जयपुर',code:'JAI',dial:'Jaipuri',known:'Pink City · kachori',fm:'97.3',c:'#ff6fa8'},
  {id:'pat',name:'Patna',script:'पटना',code:'PAT',dial:'Bhojpuri · Magahi',known:'Coming soon',c:'#888',soon:1}
];
const CLIPS=window.CLIPS||{};

/* ---------- intro (once per visit) ---------- */
const intro=$('intro');
if(sessionStorage.getItem('fycIntro')||reduce){intro.classList.add('gone')}
else{sessionStorage.setItem('fycIntro','1');setTimeout(()=>intro.classList.add('gone'),1500)}

/* ---------- header ---------- */
const top=$('top');const onScroll=()=>top.classList.toggle('solid',scrollY>40);addEventListener('scroll',onScroll,{passive:true});onScroll();

/* ---------- hero slideshow ---------- */
const slides=[...$('slides').children];let si=0;
if(!reduce)setInterval(()=>{slides[si].classList.remove('on');si=(si+1)%slides.length;slides[si].classList.add('on')},5200);

/* ---------- tagline ---------- */
const tg=[...$('tagline').children];let ti=0;
setInterval(()=>{tg[ti].classList.remove('on');ti=(ti+1)%tg.length;tg[ti].classList.add('on')},3000);

/* ---------- city marquee ---------- */
const mqHtml=CITIES.map(c=>`<span>${c.name}<i>${c.script}</i></span><b>✦</b>`).join('');
$('mq').innerHTML=mqHtml+mqHtml;

/* ---------- speedometer + wanted stars ---------- */
const RIDES_SPD=[['SUPERCAR',248],['HELICOPTER',290],['A380',1100],['HORSE',42],['TRUCK',96],['AUTO',58]];
let ri=0,cur=0;const kmh=$('kmh'),veh=$('veh');
function speedTo(t){const s=cur,t0=performance.now();(function f(now){const k=Math.min(1,(now-t0)/1400);cur=Math.round(s+(t-s)*(1-Math.pow(1-k,3)));kmh.textContent=cur;if(k<1)requestAnimationFrame(f)})(t0)}
function nextRide(){const[r,s]=RIDES_SPD[ri];veh.textContent=r;speedTo(s);ri=(ri+1)%RIDES_SPD.length}
nextRide();setInterval(nextRide,3400);
const stars=[...$('stars').children];let wl=0;
setInterval(()=>{wl=(wl+1)%6;stars.forEach((s,i)=>s.classList.toggle('lit',i<wl))},900);

/* ---------- radio ticker (English lines from the cities) ---------- */
const lines=[];for(const c of CITIES)for(const x of(CLIPS[c.id]||[]))lines.push(`"${x.en}" · ${c.name}`);
let li=0;const tk=$('ticker');
function nextLine(){if(!lines.length)return;tk.textContent=lines[li];li=(li+1)%lines.length;tk.style.animation='none';void tk.offsetWidth;tk.style.animation=''}
nextLine();tk.addEventListener('animationiteration',nextLine);

/* ---------- counters ---------- */
const cio=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){cio.unobserve(e.target);const el=e.target;if(el.dataset.txt)return;
  const n=+el.dataset.n,plus=el.dataset.plus,t0=performance.now();(function f(now){const k=Math.min(1,(now-t0)/1600);el.textContent=Math.round(n*(1-Math.pow(1-k,3))).toLocaleString('en-IN')+(plus&&k===1?'+':'');if(k<1)requestAnimationFrame(f)})(t0)}},{threshold:.5});
document.querySelectorAll('[data-n]').forEach(el=>cio.observe(el));

/* ---------- reveal on scroll ---------- */
const rio=new IntersectionObserver(es=>{for(const e of es)if(e.isIntersecting){e.target.classList.add('in');rio.unobserve(e.target)}},{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>rio.observe(el));

/* ---------- audio player (one clip at a time, only on tap) ---------- */
const audio=new Audio();audio.preload='none';let playing=null,onEnd=null;
const bigeq=$('bigeq');for(let i=0;i<14;i++)bigeq.appendChild(document.createElement('i'));const bars=[...bigeq.children];
let eqT=null;
function eqRun(on){clearInterval(eqT);if(!on){bars.forEach(b=>b.style.height='6px');return}eqT=setInterval(()=>bars.forEach(b=>b.style.height=(8+Math.random()*52)+'px'),110)}
function stop(){audio.pause();eqRun(false);if(onEnd)onEnd();onEnd=null;playing=null}
function play(src,key,ended){if(playing===key){stop();return false}stop();audio.src='audio/'+src;audio.currentTime=0;
  audio.play().then(()=>{eqRun(true)}).catch(()=>{});playing=key;onEnd=ended;return true}
audio.addEventListener('ended',stop);

/* ---------- city tickets ---------- */
const tk2=$('tickets');
for(const c of CITIES){const d=document.createElement('div');d.className='ticket reveal'+(c.soon?' soon':'');d.style.setProperty('--c',c.c);
  const first=(CLIPS[c.id]||[])[0];
  d.innerHTML=`<div class="code">${c.code}</div><div class="nm">${c.name} <span class="sc">${c.script}</span></div>
    <div class="meta"><div>Dialect<b>${c.dial}</b></div><div>Known for<b>${c.known}</b></div></div>
    ${first?`<button class="hear" type="button"><span class="pl">▶</span>Hear ${c.name}</button><div class="line"></div>`:''}
    <div class="stub"><span class="pl">✈</span><span>GATE</span><span style="color:#fff;font-size:16px">${c.soon?'--':c.code.slice(0,1)+(CITIES.indexOf(c)+1)}</span><div class="barcode"></div></div>`;
  if(first){const b=d.querySelector('.hear'),ln=d.querySelector('.line');
    b.onclick=()=>{const on=play(first.f,'t-'+c.id,()=>{b.classList.remove('on');b.querySelector('.pl').textContent='▶'});
      if(on){b.classList.add('on');b.querySelector('.pl').textContent='■';ln.innerHTML=`${first.t}<br><span style="color:var(--dim);font-style:normal">${first.en}</span>`;showRadio(c.id,0)}}}
  tilt(d);tk2.appendChild(d);rio.observe(d)}

/* ---------- radio section ---------- */
const ctabs=$('ctabs'),clipsEl=$('clips');let radioCity=null;
for(const c of CITIES){if(!CLIPS[c.id])continue;const b=document.createElement('button');b.type='button';b.dataset.id=c.id;b.innerHTML=`${c.name}<small>${c.dial.split(' ·')[0]}</small>`;b.onclick=()=>{stop();showRadio(c.id)};ctabs.appendChild(b)}
function showRadio(id,activeIdx){const c=CITIES.find(x=>x.id===id);if(radioCity!==id){radioCity=id;
    [...ctabs.children].forEach(b=>b.classList.toggle('on',b.dataset.id===id));
    $('fmName').textContent='Radio Rocky · '+c.name;$('fmFreq').innerHTML=c.fm+'<small>FM</small>';$('fmScale').style.setProperty('--p',(18+CITIES.indexOf(c)*12)+'%');
    clipsEl.innerHTML='';
    (CLIPS[id]||[]).forEach((x,i)=>{const b=document.createElement('button');b.type='button';b.className='clip';
      b.innerHTML=`<span class="pl">▶</span><span><span class="who">${x.kind==='rj'?'📻 Radio Rocky':'🧍 On the street'}</span><span class="tx">${x.t}</span><span class="en">${x.en}</span></span>`;
      b.onclick=()=>{const on=play(x.f,'r-'+id+i,()=>{b.classList.remove('on');b.querySelector('.pl').textContent='▶';$('fmWho').textContent='Tap a clip to play ▶'});
        if(on){clipsEl.querySelectorAll('.clip').forEach(o=>{o.classList.remove('on');o.querySelector('.pl').textContent='▶'});b.classList.add('on');b.querySelector('.pl').textContent='■';
          $('fmWho').textContent=(x.kind==='rj'?'📻 Rocky live from ':'🧍 A voice from ')+c.name}};
      clipsEl.appendChild(b)})}
  if(activeIdx!=null){const b=clipsEl.children[activeIdx];if(b){clipsEl.querySelectorAll('.clip').forEach(o=>{o.classList.remove('on');o.querySelector('.pl').textContent='▶'});b.classList.add('on');b.querySelector('.pl').textContent='■';$('fmWho').textContent='📻 Rocky live from '+c.name}}}
showRadio('knp');
$('heroListen').onclick=()=>{$('radio').scrollIntoView({behavior:'smooth'});setTimeout(()=>{const b=clipsEl.querySelector('.clip');if(b&&!playing)b.click()},700)};

/* ---------- garage ---------- */
const RIDES=[
  {n:'Supercar',img:'img/car2.jpg',t:'Your first ride, every game. Low, loud and blue. Weave through the traffic, jump the flyovers, and try not to scratch it.',s:[86,80,70]},
  {n:'Helicopter',img:'img/heli.jpg',t:'Helipads near the big places of every city, or watch a short ad and one lands right next to you. Fly over the rooftops, fire three missiles at once.',s:[78,60,90]},
  {n:'A380',img:'img/plane2.jpg',t:'A runway in every city. Lift off at 330 km/h, cruise at 1100 km/h around 35,000 ft, ride out a storm, and land with Rocky guiding you down.',s:[100,30,95]},
  {n:'Horse',img:'img/horse.jpg',t:'Ride a horse, a cow, a buffalo or even an elephant down the main road. Each one moves and tires like the real thing.',s:[30,55,65]},
  {n:'Truck',img:'img/car.jpg',t:'Your old truck is parked right behind you for delivery jobs across the city. Heavy, slow to stop, and hard to argue with.',s:[45,35,75]}
];
const screen=$('screen'),rides=$('rides');
RIDES.forEach((r,i)=>{const im=document.createElement('img');im.src=r.img;im.alt=r.n;im.loading='lazy';screen.appendChild(im);
  const b=document.createElement('button');b.type='button';b.textContent=r.n;b.onclick=()=>pickRide(i);rides.appendChild(b)});
function pickRide(i){const r=RIDES[i];[...rides.children].forEach((b,k)=>b.classList.toggle('on',k===i));[...screen.querySelectorAll('img')].forEach((im,k)=>im.classList.toggle('on',k===i));
  $('rideTag').textContent=r.n.toUpperCase();$('rideName').textContent=r.n;$('rideText').textContent=r.t;
  ['b1','b2','b3'].forEach((id,k)=>{$(id).style.width='0';setTimeout(()=>$(id).style.width=r.s[k]+'%',60);$('v'+(k+1)).textContent=r.s[k]})}
pickRide(0);
let gi=0,gAuto=setInterval(()=>{gi=(gi+1)%RIDES.length;pickRide(gi)},6000);rides.addEventListener('click',()=>clearInterval(gAuto),{once:true});

/* ---------- lightbox ---------- */
const lb=$('lb');document.querySelectorAll('#film img').forEach(im=>im.onclick=()=>{lb.querySelector('img').src=im.src;lb.classList.add('on')});lb.onclick=()=>lb.classList.remove('on');
addEventListener('keydown',e=>{if(e.key==='Escape')lb.classList.remove('on')});

/* ---------- 3D tilt on tickets ---------- */
function tilt(el){if(reduce||matchMedia('(hover:none)').matches)return;
  el.addEventListener('pointermove',e=>{const r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.transform=`perspective(700px) rotateY(${x*10}deg) rotateX(${-y*10}deg) translateY(-4px)`});
  el.addEventListener('pointerleave',()=>el.style.transform='')}
})();

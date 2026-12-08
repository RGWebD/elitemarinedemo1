(()=>{"use strict";
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* intro */
const intro=$('.intro');
if(intro){ if(!RM&&!sessionStorage.getItem('emIntro')){sessionStorage.setItem('emIntro','1');intro.hidden=false;let done=false;
  const end=()=>{if(done)return;done=true;intro.classList.add('out');setTimeout(()=>intro.remove(),520);removeEventListener('keydown',end)};
  intro.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2300);} else intro.remove();}
/* reveal */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);onIn(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
$$('[data-r]').forEach(el=>RM?(el.classList.add('in'),onIn(el)):io.observe(el));
function onIn(el){ if(el.classList.contains('sd')) roll(el); }
function roll(sd){$$('.od-c',sd).forEach((c,i)=>{const v=+c.dataset.v;const s=c.firstElementChild;s.style.transitionDelay=(i*.12)+'s';s.style.transform=`translateY(${-v}em)`})}
/* progress + header + mbar */
const tb=$('.tidebar'),mbar=$('.mbar');
const onScroll=()=>{const h=document.documentElement;const p=h.scrollTop/((h.scrollHeight-h.clientHeight)||1);tb&&tb.style.setProperty('--sp',Math.min(1,Math.max(0,p)).toFixed(4));mbar&&mbar.classList.toggle('show',h.scrollTop>480);course()};
addEventListener('scroll',onScroll,{passive:true});
/* nav */
const bg=$('.burger'),mn=$('#mnav');bg&&bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')==='true';bg.setAttribute('aria-expanded',!o);mn.hidden=o;bg.setAttribute('aria-label',o?'Open menu':'Close menu')});
$$('.dd-btn').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();const li=b.parentElement;const o=li.classList.toggle('open');b.setAttribute('aria-expanded',o)}));
document.addEventListener('click',()=>$$('.has-dd.open').forEach(li=>{li.classList.remove('open');$('.dd-btn',li).setAttribute('aria-expanded','false')}));
addEventListener('keydown',e=>{if(e.key==='Escape')$$('.has-dd.open').forEach(li=>{li.classList.remove('open');$('.dd-btn',li).setAttribute('aria-expanded','false')})});
/* demo pill */
const demo=$('.demo');if(demo){if(sessionStorage.getItem('emDemo'))demo.remove();else $('.demo-x',demo).addEventListener('click',()=>{sessionStorage.setItem('emDemo','1');demo.remove()})}
/* live hours (America/New_York): Mon-Sat 8-18 */
(function(){const f=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false});
 const parts=Object.fromEntries(f.formatToParts(new Date()).map(p=>[p.type,p.value]));const days=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'];const d=days.indexOf(parts.weekday);const m=(+parts.hour%24)*60+(+parts.minute);
 const open=d>=0&&d<6&&m>=480&&m<1080;let msg;
 if(open)msg='Open now · until 6 PM';else if(d<6&&m<480&&d>=0)msg='Closed · opens 8 AM today';else msg='Closed · opens 8 AM '+(d===5||d===6?'Monday':'tomorrow');
 $$('.lamp').forEach(l=>l.classList.add(open?'open':'closed'));$$('.log-chip .status,.live-st').forEach(s=>s.textContent=msg);
 $$('.hours li').forEach(li=>{if(+li.dataset.d===d)li.classList.add('today')});})();
/* compass window carousel */
const cw=$('.cw');
if(cw){const imgs=$$('.cw-win img',cw),cap=$('.cw-cap',cw),wpt=$('.cw-wpt',cw),rip=$('.cw-ripple',cw),bz=$('.cw-bezel',cw);let i=0,t=null,paused=false;const n=imgs.length;
 const eager=k=>{const im=imgs[k];if(im&&im.loading==='lazy'){im.loading='eager'}};
 const go=k=>{k=(k+n)%n;if(k===i)return;eager(k);eager((k+1)%n);imgs[i].classList.remove('on');imgs[k].classList.add('on');i=k;cap.textContent=imgs[k].dataset.cap;wpt.textContent=`WPT ${String(k+1).padStart(2,'0')}/${String(n).padStart(2,'0')}`;
   bz.style.setProperty('--bz',(-k*51)+'deg');if(!RM){rip.classList.remove('go');void rip.offsetWidth;rip.classList.add('go')}};
 $('.port',cw).addEventListener('click',()=>{go(i-1);rs()});$('.stbd',cw).addEventListener('click',()=>{go(i+1);rs()});
 const rs=()=>{clearInterval(t);if(!RM&&!paused)t=setInterval(()=>{if(!document.hidden)go(i+1)},5200)};
 cw.addEventListener('mouseenter',()=>{paused=true;clearInterval(t)});cw.addEventListener('mouseleave',()=>{paused=false;rs()});
 cw.addEventListener('focusin',()=>{paused=true;clearInterval(t)});cw.addEventListener('focusout',()=>{paused=false;rs()});
 addEventListener('load',()=>setTimeout(()=>eager(1),1200));rs();}
/* course */
const route=$('.route');
function course(){if(!route)return;const r=route.getBoundingClientRect();const vh=innerHeight;const q=Math.min(1,Math.max(0,(vh*.85-r.top)/(r.height+vh*.35)));route.style.setProperty('--q',q.toFixed(3));
 $$('.wp',route).forEach((w,k)=>{if(q>=(k+.5)/4.6)w.classList.add('on')})}
if(RM&&route){route.style.setProperty('--q',1);$$('.wp',route).forEach(w=>w.classList.add('on'))}
onScroll();
/* planner */
$$('.planner').forEach(f=>{const boxes=$$('input[name=part]',f),list=$('.pl-list',f),cnt=$('.pl-count',f),mail=$('.pl-mail',f);
 const q=new URLSearchParams(location.search).get('p');const map={'custom-docks':['walk','head'],'boathouses':['walk','head','bh','lift'],'boat-jet-ski-lifts':['walk','head','lift','jet'],'seawalls-bulkheads':['wall'],'decks-stairs-railings':['deck']};
 if(q&&map[q])boxes.forEach(b=>b.checked=map[q].includes(b.value));
 const upd=()=>{const on=boxes.filter(b=>b.checked);boxes.forEach(b=>{const g=$(`.pl-part[data-p="${b.value}"]`,f);g&&g.classList.toggle('off',!b.checked)});
  const piles=$('.pl-piles',f);piles&&piles.classList.toggle('pl-part',true);piles&&piles.classList.toggle('off',!on.some(b=>['walk','head'].includes(b.value)));
  const v=f.vessel.value,a=f.area.value,notes=f.notes.value.trim();
  const items=on.map(b=>b.dataset.name);list.innerHTML='';(items.length?items:['Not sure yet: help me plan']).forEach(t=>{const li=document.createElement('li');li.textContent=t;list.appendChild(li)});
  const extra=[`Vessel: ${v}`,`Location: ${a}`];extra.forEach(t=>{const li=document.createElement('li');li.textContent=t;li.style.fontWeight=400;list.appendChild(li)});
  cnt.textContent=items.length;
  const body=`Hi William,\n\nI'd like to talk about a waterfront project.\n\nWhat I have in mind:\n${(items.length?items:['Not sure yet']).map(t=>'- '+t).join('\n')}\n\nVessel: ${v}\nProperty location: ${a}\nProperty address: \n${notes?'\nNotes: '+notes+'\n':''}\nI'll attach a few photos of the waterfront.\n\nThanks!`;
  mail.href=`mailto:info@elitemarineofnefl.com?subject=${encodeURIComponent('Waterfront project: '+a)}&body=${encodeURIComponent(body)}`;f._body=body};
 f.addEventListener('input',upd);f.addEventListener('change',upd);upd();});
if(location.hash==='#planner'&&location.search){const p=$('#planner');p&&setTimeout(()=>p.scrollIntoView(),100)}
/* tabs (lumber tags) */
$$('[role=tablist]').forEach(tl=>{const tabs=$$('[role=tab]',tl);const sel=t=>{tabs.forEach(x=>{const s=x===t;x.setAttribute('aria-selected',s);x.tabIndex=s?0:-1;const p=document.getElementById(x.getAttribute('aria-controls'));if(p)p.hidden=!s})};
 tabs.forEach((t,k)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{let j=null;if(e.key==='ArrowRight'||e.key==='ArrowDown')j=(k+1)%tabs.length;if(e.key==='ArrowLeft'||e.key==='ArrowUp')j=(k-1+tabs.length)%tabs.length;if(e.key==='Home')j=0;if(e.key==='End')j=tabs.length-1;if(j!==null){e.preventDefault();sel(tabs[j]);tabs[j].focus()}})})});
/* gallery filter */
$$('.chips-f').forEach(cf=>{const tiles=$$('.gt');$$('.chip',cf).forEach(c=>c.addEventListener('click',()=>{$$('.chip',cf).forEach(x=>{x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',x===c)});const f=c.dataset.f;tiles.forEach(t=>t.classList.toggle('hide',f!=='all'&&t.dataset.c!==f))}))});
/* lightbox */
const lb=$('.tlb');if(lb){const li=$('img',lb),lc=$('figcaption',lb);let list=[],k=0,last=null;
 const show=()=>{const b=list[k];li.src=b.dataset.full;li.alt=b.dataset.cap;lc.textContent=b.dataset.cap};
 const open=b=>{const box=b.closest('.strip,.gg')||document;list=$$('.lbx',box).filter(x=>!x.closest('.hide,[hidden]'));k=list.indexOf(b);last=b;show();lb.hidden=false;document.body.style.overflow='hidden';$('.tlb-x',lb).focus()};
 const close=()=>{lb.hidden=true;document.body.style.overflow='';li.removeAttribute('src');last&&last.focus()};
 $$('.lbx').forEach(b=>b.addEventListener('click',()=>open(b)));
 $('.tlb-x',lb).addEventListener('click',close);$('.tlb-p',lb).addEventListener('click',()=>{k=(k-1+list.length)%list.length;show()});$('.tlb-n',lb).addEventListener('click',()=>{k=(k+1)%list.length;show()});
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft'){k=(k-1+list.length)%list.length;show()}if(e.key==='ArrowRight'){k=(k+1)%list.length;show()}
  if(e.key==='Tab'){const f=$$('button',lb);const a=document.activeElement;if(e.shiftKey&&a===f[0]){e.preventDefault();f[f.length-1].focus()}else if(!e.shiftKey&&a===f[f.length-1]){e.preventDefault();f[0].focus()}}});
 let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50){k=(k+(dx<0?1:-1)+list.length)%list.length;show()}sx=null})}
/* checklist */
$$('.chk').forEach(c=>{const n=$('.chk-n',c),bx=$$('input',c);const u=()=>n.textContent=bx.filter(b=>b.checked).length;c.addEventListener('change',u);const p=$('.chk-print',c);p&&p.addEventListener('click',()=>print())});
/* easter egg: AHOY */
const egg=$('.egg');let buf='';
addEventListener('keydown',e=>{if(!egg||e.target.closest('input,textarea,select'))return;buf=(buf+e.key.toUpperCase()).slice(-4);if(buf==='AHOY'){buf='';
 const F={A:'<rect width="20" height="30" fill="#fff"/><path d="M20 0H40L30 15L40 30H20Z" fill="#1f4fbf"/>',H:'<rect width="20" height="30" fill="#fff"/><rect x="20" width="20" height="30" fill="#d4483b"/>',O:'<rect width="40" height="30" fill="#f2c230"/><path d="M0 0H40V30Z" fill="#d4483b"/>',Y:'<rect width="40" height="30" fill="#f2c230"/><g fill="#d4483b"><path d="M-12 30L-6 30L24 0L18 0Z"/><path d="M0 30L6 30L36 0L30 0Z"/><path d="M12 30L18 30L48 0L42 0Z"/><path d="M24 30L30 30L60 0L54 0Z"/></g>'};
 egg.innerHTML='<span class="mast"></span><div class="hoist">'+'AHOY'.split('').map(c=>`<svg viewBox="0 0 40 30">${F[c]}</svg>`).join('')+'</div><p class="ahoy">AHOY!</p>';egg.hidden=false;
 if(RM){egg.querySelector('.hoist').style.transform='translateY(-28vh)'}setTimeout(()=>{egg.hidden=true;egg.innerHTML=''},4000)}});
})();

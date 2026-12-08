# -*- coding: utf-8 -*-
from core import *
from planner import planner
def compass_window():
    slides=''
    for i,(k,_) in enumerate(WAYPOINTS):
        p=PH[k]; sizes="(max-width:900px) 86vw, 560px"
        im=img(k,'cw-img'+(' on' if i==0 else ''),sizes,eager=(i==0))
        if i>0: im=im.replace('loading="lazy"','loading="lazy" data-lazy')
        slides+=im.replace('<img ',f'<img data-cap="{esc(p["cap"])}" data-i="{i}" ',1)
    n=len(WAYPOINTS)
    return f'''<div class="cw" role="region" aria-roledescription="carousel" aria-label="Elite Marine project photos" data-r>
<div class="cw-ring"><svg class="cw-bezel" viewBox="0 0 200 200" aria-hidden="true">{bezel_ticks()}</svg>
<div class="cw-win">{slides}<span class="cw-ripple" aria-hidden="true"></span></div>
<div class="cw-osd mono" aria-hidden="true"><span>{LOGO_COORDS[0]}</span><span>{LOGO_COORDS[1]}</span></div></div>
<div class="cw-ctl"><button class="cw-btn port" aria-label="Previous photo (port)"><span aria-hidden="true">◀</span><small>PORT</small></button>
<p class="plate cw-plate" aria-live="polite"><span class="rv"></span><span class="cw-wpt mono">WPT 01/{n:02d}</span><span class="cw-cap">{esc(PH[WAYPOINTS[0][0]]['cap'])}</span><span class="rv"></span></p>
<button class="cw-btn stbd" aria-label="Next photo (starboard)"><small>STBD</small><span aria-hidden="true">▶</span></button></div></div>'''
def soundings():
    stats=[('25','Years of marine construction experience','yrs'),('6','Kinds of waterfront structures we build','types'),('8','Northeast Florida communities served','towns'),('0','Copper azole or ACQ boards in our marine work','boards')]
    out=''
    for i,(v,l,u) in enumerate(stats):
        digs=''.join(f'<span class="od-c" data-v="{c}"><span>0123456789</span></span>' for c in v)
        out+=f'''<div class="sd" style="--i:{i}" data-r><div class="staff" aria-hidden="true"><span class="water" style="--lv:{[0.86,0.62,0.74,0.18][i]}"></span></div><div><p class="od" aria-hidden="true">{digs}</p><span class="sr">{v}</span><p class="sd-l">{l}</p></div></div>'''
    return out
def home():
    svcs=''.join(svc_card(s,i) for i,s in enumerate(SERVICES))
    logs=''.join(log_entry(r,i) for i,r in enumerate(REVIEWS))
    steps=''.join(f'<li class="wp" style="--i:{i}"><span class="buoy {"g" if i%2==0 else "r"}" aria-hidden="true">{i+1}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(PROCESS))
    mq_items=[s['name'] for s in SERVICES]+['Jacksonville','Jacksonville Beach','Atlantic Beach','Neptune Beach','Ponte Vedra','Nocatee','St. Augustine']
    mq=''.join(f'<span>{esc(x)}</span><svg class="knot" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M2 12h5M17 12h5" stroke="currentColor" stroke-width="2.4"/></svg>' for x in mq_items)
    pillars=''.join(f'<div class="cleat" data-r style="--i:{i}"><svg viewBox="0 0 80 30" aria-hidden="true"><path d="M4 18 Q4 10 14 10 H66 Q76 10 76 18 Z" fill="#d9b56b"/><rect x="30" y="18" width="20" height="10" fill="#a8873f"/></svg><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(PILLARS))
    teas=[('work.html','redroof-build','Project log','Current builds and finished docks, boathouses and lifts.'),('areas.html','lake-dock','Service-area chart','Jacksonville and the Beaches to Ponte Vedra, Nocatee and St. Augustine.'),('guides.html','dock-progress','Planning guides','Dock costs, seawalls, lift selection and planning a custom dock.'),('about.html','under-lifts','Meet William','The owner behind every Elite Marine project.')]
    tz=''.join(f'<a class="tz" href="{h}" data-r style="--i:{i}">{img(k,"", "(max-width:700px) 100vw, 25vw")}<span class="tz-tx"><small class="mono">WPT {i+1:02d}</small><b>{t}</b><span>{d}</span></span></a>' for i,(h,k,t,d) in enumerate(teas))
    body=f'''
<div class="intro" hidden aria-hidden="true"><div class="intro-in">{mark_svg(150,"intro-mk")}<p class="intro-c mono"><span>{LOGO_COORDS[0]}</span><span>{LOGO_COORDS[1]}</span></p><p class="intro-t">SETTING COURSE</p></div></div>
<section class="hero"><div class="chart-bg" aria-hidden="true"><svg class="contours" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMid slice">{''.join(f'<path d="M-50 {120+i*90} C 300 {80+i*90+(i%3)*30}, 600 {170+i*90}, 900 {120+i*90} S 1300 {90+i*90}, 1500 {130+i*90}" />' for i in range(9))}</svg></div>
<div class="wrap hero-in"><div class="hero-tx">
<p class="kick light mono-k"><span class="kdot"></span>{LOGO_COORDS[0]} · {LOGO_COORDS[1]} · Northeast Florida</p>
<h1 class="wl"><span class="sr">{esc(NAME)}: custom docks, boathouses, seawalls and boat lifts in Jacksonville and Northeast Florida.</span><span class="wl-a" aria-hidden="true">Built for the water.</span><span class="wl-b" aria-hidden="true">Made to last.</span></h1>
<p class="lead speak">Custom docks, seawalls, boathouses and boat and jet ski lifts, planned around your shoreline, your vessel and everyday access in Jacksonville and Northeast Florida.</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn ghost lt xl" href="#planner">Plot your waterfront {ic("arrow")}</a></div>
<div class="log-chip"><span class="lamp"></span><span class="status">Mon–Sat 8 AM–6 PM</span><span class="sep"></span><span>Owner-led · William Hoover</span></div>
</div>{compass_window()}</div></section>
<div class="mq" aria-label="Services and areas"><div class="mq-track">{mq}{mq}</div></div>
<section class="sec svcs"><div class="wrap">{sec_h('Channel markers · Services','From shoreline to open water','Five kinds of work, one crew, planned as a single waterfront system.')}<div class="mk-grid">{svcs}</div>
<p class="rrr mono" data-r>Red, right, returning: every marker leads back to your waterfront.</p></div></section>
<section class="sec std"><div class="wrap std-grid"><div>{sec_h('The Elite Standard','Do it right. Build it strong. Stand behind the work.','','light')}<div class="cleats">{pillars}</div></div>
<div class="sounds"><p class="kick light"><span class="kdot"></span>Soundings</p>{soundings()}</div></div></section>
{planner()}
<section class="sec logs"><div class="wrap">{sec_h("Ship's log · Reviews",'Built to last, in their words')}<div class="log-grid">{logs}</div>
<p class="more-reviews" data-r><a href="{MAPS_CID}" target="_blank" rel="noopener">Read every review on Google {ic("arrow")}</a></p></div></section>
<section class="sec course"><div class="wrap">{sec_h('Plotting the course','How a project goes','Straight answers at every waypoint, from the first photo you send to the last board.')}
<div class="route"><svg class="route-line" viewBox="0 0 1000 120" preserveAspectRatio="none" aria-hidden="true"><path d="M20 60 C 180 10, 300 110, 500 60 S 820 10, 980 60" pathLength="1"/></svg><ol class="wps">{steps}</ol></div></div></section>
<section class="sec teas"><div class="wrap">{sec_h('Next waypoints','Explore the rest of the chart')}<div class="tz-grid">{tz}</div></div></section>
{faq_block(FAQ[:5],'Questions on deck','Quick answers before you call')}
{cta_band('Ready to improve your waterfront?','Tell William about your property and the work you have in mind. Planning starts with the shoreline, the vessel and the way you want to use the water.')}'''
    title='Dock Builder in Jacksonville, FL | Custom Docks & Boathouses | Elite Marine'
    desc='Elite Marine Construction of NEFL builds custom docks, boathouses, seawalls, bulkheads and boat and jet ski lifts in Jacksonville, the Beaches, Ponte Vedra and St. Augustine. Call (904) 903-6809.'
    return page('index.html',title,desc,body,cur='',home=True,lds=[faq_ld(FAQ[:5])])

AREA_HERO={'jacksonville':'structure','jacksonville-beach':'under-lifts','atlantic-neptune-beach':'house-deck','ponte-vedra-nocatee':'finished-roof','st-augustine-st-johns-county':'bh-framing'}
# -*- coding: utf-8 -*-
from core import *
from planner import planner
from chart import chart
def rel_reviews(names):
    rs=[r for r in REVIEWS if r['name'] in names]
    if not rs: return ''
    return f'<section class="sec logs sm"><div class="wrap">{sec_h("Ship\u2019s log","What customers say")}<div class="log-grid n{len(rs)}">{"".join(log_entry(r,i) for i,r in enumerate(rs))}</div></div></section>'
def strip(keys, cap=True):
    out=''.join(f'<figure class="sf" data-r style="--i:{i}"><button class="lbx" data-full="{src(k)}" data-cap="{esc(PH[k]["cap"])}" aria-label="Open photo: {esc(PH[k]["cap"])}">{img(k,"","(max-width:700px) 80vw, 30vw")}</button>{f"<figcaption>{esc(PH[k][chr(99)+chr(97)+chr(112)])}</figcaption>" if cap else ""}</figure>' for i,k in enumerate(keys))
    return f'<div class="strip" tabindex="0" aria-label="Photo strip, scroll sideways">{out}</div>'
def uc_decoder():
    tabs=''.join(f'<button role="tab" id="uct-{i}" aria-controls="ucp-{i}" aria-selected="{"true" if i==4 else "false"}" tabindex="{0 if i==4 else -1}" class="uct"><span class="tag-hole"></span><b>{c}</b><small>{n}</small></button>' for i,(c,n,g,x) in enumerate(UC))
    pans=''.join(f'<div role="tabpanel" id="ucp-{i}" aria-labelledby="uct-{i}" class="ucp"{"" if i==4 else " hidden"}><p class="mono ucp-k">{c} · {n.upper()}</p><p><b>Good for:</b> {esc(g)}</p><p><b>{"Important:" if c=="UC5C" else "Not for:"}</b> {esc(x)}</p></div>' for i,(c,n,g,x) in enumerate(UC))
    wd=''.join(f'<li><b>{t}</b><span>{esc(d)}</span></li>' for t,d in WEARDECK)
    return f'''<section class="sec lumber"><div class="wrap">{sec_h('Read the end tag','Pressure treated does not mean dock ready','Treated lumber has two key specifications: its preservative and its exposure rating. Check the stamped end tag for the use category, preservative, retention, treating company and inspection agency. Tap a tag.')}
<div class="ucd" data-r><div role="tablist" aria-label="AWPA use categories" class="uc-tabs">{tabs}</div><div class="uc-pans">{pans}</div></div>
<div class="mat-grid" data-r><div class="mat"><p class="kick"><span class="kdot"></span>Wood</p><h3>CCA treated lumber</h3><p>When a project calls for wood, we use CCA treated lumber and match the treatment to the component and its exposure, including the required rating for marine use. We do not use copper azole or ACQ lumber for marine construction.</p></div>
<div class="mat rec"><p class="kick"><span class="kdot"></span>Recommended composite</p><h3>WearDeck FRP composite</h3><p>WearDeck by Owens Corning is our primary source for FRP composite lumber. Fiberglass reinforces its HDPE material, and it contains no wood, resisting rot, rust, moisture and outdoor exposure.</p><ul class="wd">{wd}</ul></div></div>
<p class="fine" data-r>Retention numbers vary by preservative, wood species, product and end use, so the AWPA Use Category is the clearer starting point. Final material selection follows manufacturer specifications, project design, permitting requirements and site conditions.</p></div></section>'''
def fernandina():
    keys=['fb-0400','fb-0403','fb-0405','fb-0407','fb-0408']
    st=['st-framing','st-progress','st-railing','st-complete']
    steps=''.join(f'<li>{img(k,"", "(max-width:700px) 50vw, 25vw")}<span class="mono">0{i+1}</span><b>{esc(PH[k]["cap"])}</b></li>' for i,k in enumerate(st))
    return f'''<section class="sec proj"><div class="wrap">{sec_h('Current project · Fernandina Beach','Decks, stairs and railings across several levels','Follow the work from upper deck framing to decking, custom stairs and white railings.')}
{strip(keys)}
<div class="vid" data-r><video controls preload="none" playsinline poster="img/fb-0419-1600.webp" width="1600" height="1200"><source src="media/fernandina-walkthrough.mp4" type="video/mp4">Your browser does not play this video.</video><p class="mono">JOBSITE WALKTHROUGH · FERNANDINA BEACH</p></div>
<h3 class="sub-h" data-r>Exterior stair and landing project</h3><ol class="stair-steps" data-r>{steps}</ol></div></section>'''

def service_page(s):
    path=f'services/{s["slug"]}.html'; trail=[('Home',''),('Services','services.html'),(s['name'],path)]
    inc=''.join(f'<li>{ic("check")}<span>{esc(x)}</span></li>' for x in s['includes'])
    uses=''.join(f'<li>{esc(u)}</li>' for u in s['uses'])
    sib=''.join(svc_card(o,i) for i,o in enumerate([o for o in SERVICES if o['slug']!=s['slug']][:4]))
    g=GUIDE.get(s['guide']) if s['guide'] else None
    gl=f'<a class="guide-link" href="guides/{g["slug"]}.html" data-r><small class="mono">PLANNING GUIDE</small><b>{esc(g["title"])}</b><span>{esc(g["sub"])}</span>{ic("arrow")}</a>' if g else ''
    extra=uc_decoder() if s['slug']=='custom-docks' else (fernandina() if s['slug']=='decks-stairs-railings' else '')
    gallery='' if s['slug']=='decks-stairs-railings' else f'<section class="sec gal-s"><div class="wrap">{sec_h("From the project log",s["name"]+" we have built")}{strip(s["alt_photos"])}</div></section>'
    areas=', '.join(a['name'] for a in AREAS)
    body=f'''{phero('Channel marker '+s['n'].lstrip('0')+' · '+s['short'], s['name']+'<span class="h-sub"> in Jacksonville &amp; Northeast Florida</span>', s['lead'], s.get('hero',s['photo']), 'WPT · '+s['name'].upper(), [(n,u or 'index.html') for n,u in trail])}
<section class="sec svc-body"><div class="wrap svc-grid"><div class="svc-main">{sec_h('On the plan','What the work includes')}<ul class="inc" data-r>{inc}</ul>
<div class="uses" data-r><h3>Common reasons owners call</h3><ul class="chips">{uses}</ul></div>{gl}</div>
<aside class="svc-card" data-r><p class="mono">PLAN SHEET</p><h3>{s['name']}</h3><p>Serving {areas}, and projects elsewhere in Florida by conversation.</p><a class="btn call" href="tel:{TEL}">{ic("phone")} {PHONE}</a><a class="btn brass" href="contact.html?p={s['slug']}#planner">Plan this project</a><p class="fine">Mon–Sat 8 AM–6 PM</p></aside></div></section>
{extra}{gallery}{rel_reviews(s['reviews'])}{faq_block(s['faqs'],'Questions on deck',s['name']+' questions')}
<section class="sec sibs"><div class="wrap">{sec_h('Other channel markers','More waterfront work')}<div class="mk-grid four">{sib}</div></div></section>
{cta_band('Planning '+s['short'].lower()+'?','Send the property address, a few waterfront photos and what you have in mind. William will talk it through with you.')}'''
    title=f'{s["name"]} in Jacksonville, FL | Elite Marine Construction of NEFL'
    desc=f'{s["name"]} in Jacksonville, the Beaches, Ponte Vedra and St. Augustine by Elite Marine Construction of NEFL. Call (904) 903-6809 to plan yours.'
    svc_ld={'@type':'Service','name':s['name'],'serviceType':s['name'],'description':s['lead'],'provider':{'@id':BASE+'#business'},'areaServed':[{'@type':'City','name':a['name']} for a in AREAS],'url':BASE+path}
    return path, page(path,title,desc,body,cur='services.html',lds=[svc_ld,faq_ld(s['faqs'])],og=s.get('hero',s['photo']),trail=trail)

def services_hub():
    trail=[('Home',''),('Services','services.html')]
    cards=''.join(svc_card(s,i) for i,s in enumerate(SERVICES))
    body=f'''{phero('Channel markers','Marine construction services','Custom docks, seawalls and bulkheads, boathouses, boat and jet ski lifts, and the decks and stairs that connect a home to the water. One crew plans them as one waterfront system.','covered-lift','WPT · SERVICES',[('Home','index.html'),('Services','services.html')])}
<section class="sec svcs"><div class="wrap">{sec_h('Pick a marker','What we build')}<div class="mk-grid">{cards}</div></div></section>
{planner()}{faq_block([FAQ[0],FAQ[7],FAQ[8],FAQ[9],FAQ[11]])}{cta_band('One waterfront, built as a whole.','Dock, boathouse, lift and shoreline work planned together produce a more functional layout.')}'''
    return 'services.html', page('services.html','Docks, Boathouses, Seawalls & Lifts | Elite Marine Services, Jacksonville FL','Marine construction services from Elite Marine Construction of NEFL: custom docks, boathouses, seawalls and bulkheads, boat and jet ski lifts, and waterfront decks and stairs in Northeast Florida.',body,cur='services.html',lds=[faq_ld([FAQ[0],FAQ[7],FAQ[8],FAQ[9],FAQ[11]])],og='covered-lift',trail=trail)

def work_page():
    trail=[('Home',''),('Our Work','work.html')]
    chips=''.join(f'<button class="chip{" on" if k=="all" else ""}" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{n}</button>' for k,n in CATS)
    order=[k for k in PH if k not in ('hero-dusk',)]
    tiles=''.join(f'<figure class="gt" data-c="{PH[k]["cat"]}"><button class="lbx" data-full="{src(k)}" data-cap="{esc(PH[k]["cap"])}" aria-label="Open photo: {esc(PH[k]["cap"])}">{img(k,"","(max-width:700px) 50vw, 25vw")}</button><figcaption><span class="mono">{PH[k]["cat"].upper() if PH[k]["cat"]!="inprogress" else "IN PROGRESS"}</span>{esc(PH[k]["cap"])}</figcaption></figure>' for k in order)
    body=f'''{phero('Project log','Docks, boathouses and lifts we have built','Real Elite Marine projects across Northeast Florida: active boathouse construction, completed docks and lifts, shoreline work and the decks and stairs around waterfront homes.','hero-dusk','WPT · PROJECT LOG',[('Home','index.html'),('Our Work','work.html')])}
<section class="sec gallery"><div class="wrap">{sec_h('Photo log','Every photo is an Elite Marine job')}<div class="chips-f" role="toolbar" aria-label="Filter photos">{chips}</div><div class="gg">{tiles}</div></div></section>
{cta_band('Want yours on the log?','Send the property address and a few photos of your waterfront to start the conversation.')}'''
    return 'work.html', page('work.html','Dock & Boathouse Projects | Elite Marine Construction of NEFL Photo Gallery','Photos of Elite Marine projects in Northeast Florida: covered docks and boat lifts, boathouse roof framing, custom docks, gangways, a residential bulkhead and decks and stairs in Fernandina Beach.',body,cur='work.html',og='redroof',trail=trail)

def areas_hub():
    trail=[('Home',''),('Service Areas','areas.html')]
    cards=''.join(f'<a class="ar-card" href="areas/{a["slug"]}.html" data-r style="--i:{i}"><small class="mono">{a["county"].upper()}</small><b>{esc(a["name"])}</b><span>{esc(a["h"])}</span><span class="wl2">{" · ".join(a["water"])}</span></a>' for i,a in enumerate(AREAS))
    body=f'''{phero('Service-area chart','Marine construction across Northeast Florida','From our base in Jacksonville Beach we build for waterfront homes in Jacksonville and the Beaches, Ponte Vedra, Nocatee, St. Johns County and St. Augustine. Projects elsewhere in Florida start with a conversation.','lake-dock','WPT · SERVICE AREAS',[('Home','index.html'),('Service Areas','areas.html')])}
<section class="sec areas"><div class="wrap ar-grid">{chart()}<div class="ar-list">{sec_h('Ports of call','Where we work')}{cards}</div></div></section>
{faq_block([FAQ[2],AREA['st-augustine-st-johns-county']['faqs'][0],AREA['jacksonville']['faqs'][1]])}
{cta_band('Is your waterfront on the chart?','Call with the property address and William will tell you straight whether the project fits.')}'''
    return 'areas.html', page('areas.html','Service Areas | Dock Builder for Jacksonville, Ponte Vedra & St. Augustine | Elite Marine','Elite Marine Construction of NEFL serves Jacksonville, Jacksonville Beach, Atlantic Beach, Neptune Beach, Ponte Vedra, Nocatee, St. Johns County and St. Augustine with docks, boathouses, seawalls and lifts.',body,cur='areas.html',lds=[faq_ld([FAQ[2],AREA['st-augustine-st-johns-county']['faqs'][0],AREA['jacksonville']['faqs'][1]])],og='lake-dock',trail=trail)

def area_page(a):
    path=f'areas/{a["slug"]}.html'; trail=[('Home',''),('Service Areas','areas.html'),(a['name'],path)]
    fit=''.join(f'<a class="fit" href="services/{SVC[k]["slug"]}.html" data-r style="--i:{i}">{daymark(SVC[k]["mk"],SVC[k]["n"].lstrip("0"))}<b>{SVC[k]["name"]}</b><span>{esc(SVC[k]["tag"])}</span></a>' for i,k in enumerate(a['focus']))
    water=''.join(f'<li>{esc(w)}</li>' for w in a['water'])
    others=''.join(f'<a href="areas/{o["slug"]}.html">{esc(o["name"])}</a>' for o in AREAS if o['slug']!=a['slug'])
    ph=''.join(f'<figure class="ap" data-r>{img(k,"","(max-width:700px) 100vw, 40vw")}<figcaption>{esc(PH[k]["cap"])}</figcaption></figure>' for k in a['photos'])
    body=f'''{phero(a['county']+' · Port of call', 'Dock builder in '+esc(a['name']).replace('&amp;','&amp;'), a['h']+' Custom docks, boathouses, seawalls, bulkheads and boat and jet ski lifts, planned around the property, the shoreline and your vessel.', AREA_HERO[a['slug']], 'WPT · '+a['name'].upper(), [(n,u or 'index.html') for n,u in trail])}
<section class="sec local"><div class="wrap loc-grid"><div>{sec_h('Local waters','Building on '+esc(a['name'])+' waterfronts')}{''.join(f'<p class="speak" data-r>{esc(p)}</p>' for p in a['ctx'])}<ul class="water-l" data-r>{water}</ul></div>
<div class="loc-side">{chart(a['slug'],'chart mini')}</div></div></section>
<section class="sec fitsec"><div class="wrap">{sec_h('Channel markers','What we build in '+esc(a['name']))}<div class="fit-grid">{fit}</div><div class="ap-grid">{ph}</div></div></section>
{faq_block(a['faqs'],'Questions on deck',esc(a['name'])+' questions')}
<section class="sec other-areas"><div class="wrap"><p class="kick"><span class="kdot"></span>Other ports of call</p><div class="oa">{others}<a href="areas.html">All service areas</a></div></div></section>
{cta_band('Building in '+esc(a['name'])+'?','Send the property address and a few waterfront photos. Planning starts with the shoreline, the vessel and the way you use the water.')}'''
    title=f'Dock Builder in {a["name"]}, FL | Docks, Boathouses & Seawalls | Elite Marine'
    desc=f'Docks, boathouses, seawalls, bulkheads and boat lifts in {a["name"]}' + ('' if a['county'].split()[0] in a['name'] else f', {a["county"]}') + '. Elite Marine Construction of NEFL: (904) 903-6809.'
    svc_ld={'@type':'Service','name':f'Marine construction in {a["name"]}','serviceType':'Dock and marine construction','provider':{'@id':BASE+'#business'},'areaServed':{'@type':'Place','name':a['name']+', FL'},'url':BASE+path}
    return path, page(path,title,desc,body,cur='areas.html',lds=[svc_ld,faq_ld(a['faqs'])],og=AREA_HERO[a['slug']],trail=trail)

def guides_hub():
    trail=[('Home',''),('Guides','guides.html')]
    cards=''.join(f'<a class="gd-card" href="guides/{g["slug"]}.html" data-r style="--i:{i}">{img(g["photo"],"","(max-width:700px) 100vw, 45vw")}<span><small class="mono">{g["kick"].upper()}</small><b>{esc(g["title"])}</b><em>{esc(g["sub"])}</em></span></a>' for i,g in enumerate(GUIDES))
    body=f'''{phero('Chart room','Waterfront planning guides','Practical guidance for planning a custom dock, pricing it in Jacksonville, evaluating shoreline protection and choosing a boat or jet ski lift. Reviewed by William Hoover.','rope-landing','WPT · CHART ROOM',[('Home','index.html'),('Guides','guides.html')])}
<section class="sec gds"><div class="wrap">{sec_h('Good projects begin with good questions','Read before you build')}<div class="gd-grid">{cards}</div></div></section>
{cta_band('Questions about your property?','Call William with the property location, shoreline conditions, vessel and the work you have in mind.')}'''
    return 'guides.html', page('guides.html','Dock & Seawall Planning Guides for Jacksonville Waterfronts | Elite Marine','Planning guides from Elite Marine Construction of NEFL: dock cost in Jacksonville, planning a custom dock, seawall or bulkhead, and choosing a boat or jet ski lift.',body,cur='guides.html',og='rope-landing',trail=trail)

def guide_page(g):
    path=f'guides/{g["slug"]}.html'; trail=[('Home',''),('Guides','guides.html'),(g['short'],path)]
    secs=''.join(f'<h2 data-r>{esc(h)}</h2>'+''.join(f'<p data-r>{esc(p)}</p>' for p in ps) for h,ps in g['secs'])
    chk=''.join(f'<li><label><input type="checkbox"><span class="box">{ICON["check"]}</span><span>{esc(c)}</span></label></li>' for c in g['check'])
    rel=''.join(f'<a href="services/{k}.html">{SVC[k]["name"]} {ic("arrow")}</a>' for k in g['svcs'])
    other=''.join(f'<a href="guides/{o["slug"]}.html">{esc(o["short"])}</a>' for o in GUIDES if o['slug']!=g['slug'])
    body=f'''{phero(g['kick'],esc(g['title']),g['sub'],g['photo'],'WPT · '+g['kick'].upper(),[(n,u or 'index.html') for n,u in trail],extra='<p class="byline mono">REVIEWED BY WILLIAM HOOVER, OWNER · 25 YEARS OF MARINE CONSTRUCTION EXPERIENCE</p>')}
<section class="sec art"><div class="wrap art-grid"><article class="art-body"><div class="direct speak" data-r><p class="mono">DIRECT ANSWER</p><h2>{esc(g['q'])}</h2><p>{esc(g['a'])}</p></div>{secs}</article>
<aside class="art-side"><div class="chk" data-r><p class="mono">PLANNING CHECKLIST · <span class="chk-n">0</span>/{len(g['check'])}</p><h3>Information to gather</h3><ul>{chk}</ul><button class="btn brass sm chk-print" type="button">Print this list</button></div>
<div class="rel" data-r><p class="mono">RELATED SERVICES</p>{rel}</div><div class="rel" data-r><p class="mono">MORE GUIDES</p>{other}</div></aside></div></section>
{faq_block(g['faqs'],'Common questions',esc(g['short'])+': quick answers')}
{cta_band('Ready to plan your project?','Call William Hoover at (904) 903-6809 or send the property details and the type of work you are considering.')}'''
    art={'@type':'Article','headline':g['title'],'description':g['sub'],'author':{'@type':'Person','name':OWNER},'publisher':{'@id':BASE+'#business'},'dateModified':'2026-09-23','image':BASE+src(g['photo']),'mainEntityOfPage':BASE+path}
    return path, page(path,g['title']+' | Elite Marine',g['a'][:155].rsplit(' ',1)[0]+'…',body,cur='guides.html',lds=[art,faq_ld([(g['q'],g['a'])]+g['faqs'])],og=g['photo'],trail=trail)

def about_page():
    trail=[('Home',''),('About','about.html')]
    pillars=''.join(f'<div class="cleat" data-r style="--i:{i}"><svg viewBox="0 0 80 30" aria-hidden="true"><path d="M4 18 Q4 10 14 10 H66 Q76 10 76 18 Z" fill="#d9b56b"/><rect x="30" y="18" width="20" height="10" fill="#a8873f"/></svg><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate(PILLARS))
    body=f'''{phero('At the helm','Experience built on the water','Elite Marine Construction of NEFL is led by owner William Hoover, who brings 25 years of marine construction experience to waterfront projects across Northeast Florida.','under-lifts','WPT · WILLIAM HOOVER',[('Home','index.html'),('About','about.html')])}
<section class="sec owner"><div class="wrap own-grid"><div class="own-badge" data-r><img src="brand/badge-640.webp" width="640" height="640" alt="Elite Marine Construction of North East Florida badge logo with a compass rose, pilings and a pile-driving barge" loading="lazy"></div>
<div>{sec_h('Meet the owner','William Hoover')}<p class="speak" data-r>William brings a practical approach and careful attention to detail to every waterfront project. Planning begins with the property, the shoreline and how the owner wants to use the water.</p><p data-r>Clear communication, quality materials and lasting craftsmanship guide the work from the first conversation through construction.</p>
<blockquote class="std-q" data-r>“{STANDARD}”<cite>The Elite Standard</cite></blockquote>
<div class="yrs" data-r><b>25</b><span>years of marine construction experience</span></div></div></div></section>
<section class="sec std"><div class="wrap">{sec_h('What guides the work','Local experience. Quality materials. Straight answers.','','light')}<div class="cleats three">{pillars}</div></div></section>
{rel_reviews(['Federico Nalos','NeeCee Lee','Camille Gregg'])}
<section class="sec areas"><div class="wrap ar-grid">{chart()}<div>{sec_h('Home port','Serving Northeast Florida waterfronts')}<p data-r>Based in Jacksonville Beach, Elite Marine serves Jacksonville, Jacksonville Beach, Atlantic Beach, Neptune Beach, Ponte Vedra, Nocatee, St. Augustine, St. Johns County and surrounding Northeast Florida communities. Contact William to discuss projects elsewhere in Florida.</p><p data-r><a class="btn ghost" href="areas.html">Explore service areas {ic("arrow")}</a></p></div></div></section>
{cta_band('Talk with William.','Share the property location, shoreline conditions, vessel and the work you have in mind.')}'''
    person={'@type':'Person','name':OWNER,'jobTitle':'Owner','worksFor':{'@id':BASE+'#business'},'description':'25 years of marine construction experience'}
    return 'about.html', page('about.html','About William Hoover | Owner, Elite Marine Construction of NEFL','Meet William Hoover, owner of Elite Marine Construction of NEFL in Jacksonville Beach, with 25 years of marine construction experience building docks, boathouses and seawalls.',body,cur='about.html',lds=[person],og='under-lifts',trail=trail)

def faq_page():
    trail=[('Home',''),('FAQ','faq.html')]
    body=f'''{phero('Questions on deck','Marine construction FAQ','Direct answers for Florida waterfront owners planning docks, shoreline protection, boathouses and lifts. Every shoreline still deserves a review of the property.','gangway2','WPT · FAQ',[('Home','index.html'),('FAQ','faq.html')])}
{faq_block(FAQ,'Answered by experience','What waterfront owners ask')}
{cta_band('Have a question about your property?','Share the property location, shoreline conditions, vessel and the work you have in mind.')}'''
    return 'faq.html', page('faq.html','Dock & Marine Construction FAQ | Jacksonville, FL | Elite Marine','Answers about dock cost, timelines, seawalls vs bulkheads, jet ski lifts, lumber and estimates from Elite Marine Construction of NEFL in Jacksonville Beach.',body,cur='',lds=[faq_ld(FAQ)],og='gangway2',trail=trail)

def contact_page():
    trail=[('Home',''),('Contact','contact.html')]
    soc=''.join(f'<a class="soc-l" href="{u}" target="_blank" rel="noopener">{ICON[i]}<span>{n}</span></a>' for n,u,i in SOCIAL)
    body=f'''{phero('Hail the dock','Contact Elite Marine','Tell us about your property and the work you have in mind. Call William directly, or sketch the project below and the planner will write the email for you.','dock-bh','WPT · CONTACT',[('Home','index.html'),('Contact','contact.html')])}
<section class="sec contact"><div class="wrap ct-grid">
<div class="ct-card" data-r><p class="mono">CALL THE OWNER</p><a class="big-phone" href="tel:{TEL}">{PHONE}</a><p>William Hoover, Owner</p><a class="btn call" href="tel:{TEL}">{ic("phone")} Call now</a></div>
<div class="ct-card" data-r><p class="mono">EMAIL</p><a class="big-mail" href="mailto:{EMAIL}">{EMAIL}</a><p>Include the property address, waterfront photos and vessel details.</p><a class="btn ghost" href="mailto:{EMAIL}">{ic("mail")} Write an email</a></div>
<div class="ct-card" data-r><p class="mono">HOURS · <span class="live-st">Mon–Sat</span></p><ul class="hours big">{hours_rows()}</ul><p>Based in {CITY}, {REGION} {ZIP}</p></div>
<div class="ct-card" data-r><p class="mono">FIND US ONLINE</p><div class="soc-list">{soc}</div></div></div></section>
{planner()}
{faq_block([FAQ[5],FAQ[3],FAQ[14]],'Before you call','What happens next')}'''
    return 'contact.html', page('contact.html','Contact Elite Marine | Dock Builder in Jacksonville Beach, FL | (904) 903-6809','Call William Hoover at (904) 903-6809 or email info@elitemarineofnefl.com. Elite Marine Construction of NEFL is open Monday to Saturday, 8 AM to 6 PM, in Jacksonville Beach.',body,cur='contact.html',lds=[faq_ld([FAQ[5],FAQ[3],FAQ[14]]),{'@type':'ContactPage','url':BASE+'contact.html'}],og='dock-bh',trail=trail)

def page404():
    body=f'''<section class="lost"><div class="chart-bg" aria-hidden="true"></div><div class="wrap lost-in">{mark_svg(160,"lost-mk")}<p class="mono">ERR 404 · POSITION UNKNOWN</p><h1>Uncharted waters.</h1><p class="lead">This page isn't on the chart. Let's get you back to port.</p><div class="ctas"><a class="btn brass xl" href="/elitemarinedemo1/index.html">Return to port</a><a class="btn call xl" href="tel:{TEL}">{ic("phone")} {PHONE}</a></div></div></section>'''
    return '404.html', page('404.html','Page not found | Elite Marine Construction of NEFL','This page is not on the chart. Return to Elite Marine Construction of NEFL.',body,speak=False)

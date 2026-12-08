# -*- coding: utf-8 -*-
import json, os, html as H
from data import *
from brand import mark_svg
PREVIEW = os.environ.get('EM_PREVIEW')=='1'
BASE='https://rgwebd.github.io/elitemarinedemo1/'
PH=json.load(open(os.path.join(os.path.dirname(__file__),'photos.json')))
def esc(s): return H.escape(s, quote=True)

# ---------- photos ----------
def img(k, cls='', sizes='(max-width:900px) 100vw, 50vw', eager=False, alt=None):
    p=PH[k]; a=esc(alt if alt is not None else p['alt'])
    srcs=', '.join(f'img/{k}-{s}.webp {tw}w' for s,tw in zip(p['sizes'],p['tw']))
    big=p['sizes'][-1]; w=p['tw'][-1]; h=round(p['h']*w/p['w'])
    ld='fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img class="{cls}" src="img/{k}-{big}.webp" srcset="{srcs}" sizes="{sizes}" width="{w}" height="{h}" alt="{a}" {ld}>'
def src(k, size=1600):
    p=PH[k]; s=size if size in p['sizes'] else p['sizes'][-1]; return f'img/{k}-{s}.webp'

# ---------- small svg icons ----------
def daymark(kind, n, cls='dm'):
    if kind=='g':  # green square daymark (odd numbers)
        return f'<svg class="{cls} g" viewBox="0 0 60 70" aria-hidden="true"><rect x="27" y="40" width="6" height="30" fill="#5b4632"/><rect x="6" y="2" width="48" height="44" rx="3" fill="#2f9e6a" stroke="#f4efe3" stroke-width="3"/><text x="30" y="33" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="24" fill="#f4efe3">{n}</text></svg>'
    return f'<svg class="{cls} r" viewBox="0 0 60 70" aria-hidden="true"><rect x="27" y="40" width="6" height="30" fill="#5b4632"/><path d="M30 2 L56 46 L4 46 Z" fill="#d4483b" stroke="#f4efe3" stroke-width="3" stroke-linejoin="round"/><text x="30" y="40" text-anchor="middle" font-family="Barlow Condensed,sans-serif" font-weight="800" font-size="20" fill="#f4efe3">{n}</text></svg>'
FLAG={
 'A':'<rect width="20" height="30" fill="#fff"/><path d="M20 0H40L30 15L40 30H20Z" fill="#1f4fbf"/>',
 'E':'<rect width="40" height="15" fill="#1f4fbf"/><rect y="15" width="40" height="15" fill="#d4483b"/>',
 'H':'<rect width="20" height="30" fill="#fff"/><rect x="20" width="20" height="30" fill="#d4483b"/>',
 'I':'<rect width="40" height="30" fill="#f2c230"/><circle cx="20" cy="15" r="8" fill="#111"/>',
 'L':'<rect width="40" height="30" fill="#111"/><rect width="20" height="15" fill="#f2c230"/><rect x="20" y="15" width="20" height="15" fill="#f2c230"/>',
 'T':'<rect width="14" height="30" fill="#d4483b"/><rect x="13" width="14" height="30" fill="#fff"/><rect x="26" width="14" height="30" fill="#1f4fbf"/>',
 'O':'<rect width="40" height="30" fill="#f2c230"/><path d="M0 0H40V30Z" fill="#d4483b"/>',
 'Y':'<rect width="40" height="30" fill="#f2c230"/><g fill="#d4483b">'+''.join(f'<path d="M{x} 30L{x+6} 30L{x+36} 0L{x+30} 0Z"/>' for x in (-36,-24,-12,0,12,24))+'</g>',
}
def flags(word, cls='flags'):
    out=[]
    for i,c in enumerate(word):
        out.append(f'<svg class="flag" style="--i:{i}" viewBox="0 0 40 30" aria-hidden="true"><g>{FLAG[c]}</g><rect width="40" height="30" fill="none" stroke="rgba(0,0,0,.25)"/></svg>')
    return f'<div class="{cls}" aria-hidden="true"><span class="halyard"></span>{"".join(out)}</div>'
ICON={
 'phone':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.5 15.5 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18v14H3z" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
 'anchor':'<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="5" r="2.2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7.5V21M7 11h10M4 14c0 4 4 7 8 7s8-3 8-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 'facebook':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8h3V4h-3c-2.8 0-4 1.8-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.6c0-.4.3-.6 1-.6z" fill="currentColor"/></svg>',
 'google':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21.6 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.4a4.6 4.6 0 0 1-2 3v2.5h3.2c1.9-1.7 3-4.3 3-7.3z" fill="currentColor"/><path d="M12 22c2.7 0 5-.9 6.6-2.4l-3.2-2.5c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3.1v2.6A10 10 0 0 0 12 22z" fill="currentColor" opacity=".8"/><path d="M6.4 14c-.4-1.3-.4-2.7 0-4V7.4H3.1a10 10 0 0 0 0 9.2z" fill="currentColor" opacity=".6"/><path d="M12 6c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3.1 7.4L6.4 10C7.2 7.7 9.4 6 12 6z" fill="currentColor" opacity=".9"/></svg>',
 'yelp':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10.5 2.3c.5-.2 3 .5 3.4.9.3.3.3.6.3 1l-.4 7.4c0 .8-1 1.1-1.5.4L8.2 5.6c-.3-.5-.2-1 .2-1.3.6-.7 1.4-1.6 2.1-2zM5.4 12.4l4.3 1.4c.8.3.8 1.4 0 1.7l-4.4 1.2c-.5.1-1-.2-1.1-.7-.2-.9-.2-1.9 0-2.8.1-.6.7-.9 1.2-.8zm6.9 3.3 2.6 3.7c.3.4.2 1-.2 1.3-.8.5-1.7.9-2.6 1.1-.5.1-1-.3-1-.8l.1-4.6c0-.8 1-1.1 1.1-.7zm1.8-2.3 4.4-1.2c.5-.1 1 .2 1.1.7.2.9.2 1.9 0 2.8-.1.5-.7.9-1.2.7l-4.3-1.4c-.8-.3-.8-1.4 0-1.6zm-.1-2.1 2.6-3.7c.3-.4.9-.5 1.3-.2.7.6 1.3 1.3 1.7 2.1.2.5 0 1-.5 1.2l-4.3 1.6c-.8.3-1.4-.6-.8-1z" fill="currentColor"/></svg>',
 'linkedin':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h3.5v11H4zM5.8 3.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM10 9h3.3v1.6c.5-.9 1.7-1.9 3.5-1.9 3.6 0 4.2 2.3 4.2 5.4V20h-3.5v-5.2c0-1.3 0-2.9-1.8-2.9s-2.1 1.4-2.1 2.8V20H10z" fill="currentColor"/></svg>',
 'check':'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
def ic(n): return f'<span class="ic">{ICON[n]}</span>'

# ---------- page chrome ----------
NAV=[('services.html','Services'),('work.html','Our Work'),('areas.html','Service Areas'),('guides.html','Guides'),('about.html','About'),('contact.html','Contact')]
def header(cur):
    dd=''.join(f'<a href="services/{s["slug"]}.html">{daymark(s["mk"],s["n"].lstrip("0"),"dmi")}<span>{s["name"]}</span></a>' for s in SERVICES)
    items=[]
    for href,label in NAV:
        a=' aria-current="page"' if cur==href else ''
        if href=='services.html':
            items.append(f'<li class="has-dd"><a href="{href}"{a}>{label}</a><button class="dd-btn" aria-expanded="false" aria-controls="dd-svc" aria-label="Show services"><svg viewBox="0 0 12 8" aria-hidden="true"><path d="m1 1 5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button><div class="dd" id="dd-svc"><a class="dd-all" href="services.html">All services {ic("arrow")}</a>{dd}</div></li>')
        else: items.append(f'<li><a href="{href}"{a}>{label}</a></li>')
    mob=''.join(f'<a href="{h}">{l}</a>' for h,l in NAV)
    msvc=''.join(f'<a class="sub" href="services/{s["slug"]}.html">{s["name"]}</a>' for s in SERVICES)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="tidebar" aria-hidden="true"><span class="rope"></span><span class="boat"><svg viewBox="0 0 40 20"><path d="M2 11h36l-6 7H8z" fill="#f4efe3"/><path d="M12 11V4h12l4 7z" fill="#d9b56b"/><path d="M0 18q5-3 10 0t10 0 10 0 10 0" fill="none" stroke="#9fc4ff" stroke-width="1.6"/></svg></span></div>
<header class="hdr" id="top"><div class="hdr-in">
<a class="logo" href="index.html" aria-label="{esc(NAME)} home">{mark_svg(40,"mk")}<span class="lw"><b>ELITE MARINE</b><small>CONSTRUCTION OF NEFL</small></span></a>
<nav class="nav" aria-label="Main"><ul>{"".join(items)}</ul></nav>
<div class="hdr-cta"><a class="btn call sm" href="tel:{TEL}">{ic("phone")}<span>{PHONE}</span></a><a class="btn brass sm hide-s" href="contact.html#planner">Plan a project</a>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div>
</div>
<div class="mnav" id="mnav" hidden><div class="mnav-in">{mob.replace('<a href="services.html">Services</a>','<a href="services.html">Services</a>'+msvc)}<a class="btn call" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn brass" href="contact.html#planner">Plan a project</a></div></div>
</header>'''

def hours_rows():
    return ''.join(f'<li data-d="{i}"><span>{d}</span><span>{(o+" – "+c) if o else "Closed"}</span></li>' for i,(d,o,c) in enumerate(HOURS))
def footer():
    svc=''.join(f'<li><a href="services/{s["slug"]}.html">{s["name"]}</a></li>' for s in SERVICES)
    ar=''.join(f'<li><a href="areas/{a["slug"]}.html">{a["name"]}</a></li>' for a in AREAS)
    gd=''.join(f'<li><a href="guides/{g["slug"]}.html">{g["short"]}</a></li>' for g in GUIDES)
    soc=''.join(f'<a class="soc" href="{u}" target="_blank" rel="noopener" aria-label="{n}">{ICON[i]}</a>' for n,u,i in SOCIAL)
    return f'''<footer class="foot"><div class="foot-wave" aria-hidden="true"></div><div class="wrap foot-grid">
<div class="fb"><img class="badge" src="brand/badge-320.webp" width="160" height="160" alt="Elite Marine Construction of North East Florida badge logo" loading="lazy">
<p class="fname">{esc(NAME)}</p><p>Custom docks, seawalls, bulkheads, boathouses, boat lifts and jet ski lifts for Northeast Florida waterfronts.</p>
<p class="coords mono">{LOGO_COORDS[0]} · {LOGO_COORDS[1]}</p><div class="socs">{soc}</div></div>
<div><h2 class="fh">Services</h2><ul>{svc}<li><a href="services.html">All services</a></li></ul><h2 class="fh">Company</h2><ul><li><a href="work.html">Our Work</a></li><li><a href="about.html">About William Hoover</a></li><li><a href="faq.html">FAQ</a></li><li><a href="contact.html">Contact</a></li></ul></div>
<div><h2 class="fh">Service Areas</h2><ul>{ar}<li><a href="areas.html">Area chart</a></li></ul><h2 class="fh">Guides</h2><ul>{gd}</ul></div>
<div><h2 class="fh">Home port</h2><p>Based in {CITY}, {REGION} {ZIP}<br>Serving Jacksonville and Northeast Florida</p>
<p><a class="fphone" href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<ul class="hours">{hours_rows()}</ul></div>
</div><div class="wrap foot-bot"><p>© 2026 {esc(LEGAL)}</p><p class="egg-hint">Psst… type <kbd>A</kbd><kbd>H</kbd><kbd>O</kbd><kbd>Y</kbd></p></div></footer>
<div class="mbar" aria-label="Quick actions"><a class="btn call" href="tel:{TEL}">{ic("phone")} Call</a><a class="btn brass" href="contact.html#planner">Plan a project</a></div>
<div class="demo" role="note"><span>Design preview by <b>RGWebD</b></span><button class="demo-x" aria-label="Dismiss design preview note">×</button></div>
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="tlb-x" aria-label="Close">×</button><button class="tlb-p" aria-label="Previous photo">‹</button><figure><img alt=""><figcaption></figcaption></figure><button class="tlb-n" aria-label="Next photo">›</button></div>
<div class="egg" hidden aria-hidden="true"></div>'''

# ---------- JSON-LD ----------
def biz_ld(full=False):
    d={'@type':'GeneralContractor','@id':BASE+'#business','name':NAME,'legalName':LEGAL,'alternateName':SHORT,'url':BASE,
       'telephone':'+1-904-903-6809','email':EMAIL,'image':BASE+'img/hero-dusk-1600.webp','logo':BASE+'brand/badge-512.png',
       'description':'Marine contractor in Jacksonville Beach, Florida building custom docks, seawalls, bulkheads, boathouses, boat lifts and jet ski lifts across Jacksonville and Northeast Florida.',
       'address':{'@type':'PostalAddress','addressLocality':CITY,'addressRegion':REGION,'postalCode':ZIP,'addressCountry':'US'},
       'areaServed':[{'@type':'City','name':c} for c in ['Jacksonville','Jacksonville Beach','Atlantic Beach','Neptune Beach','Ponte Vedra Beach','Nocatee','St. Augustine','St. Augustine Beach']]+[{'@type':'AdministrativeArea','name':'St. Johns County, FL'},{'@type':'AdministrativeArea','name':'Duval County, FL'}],
       'openingHoursSpecification':[{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],'opens':'08:00','closes':'18:00'}],
       'founder':{'@type':'Person','name':OWNER,'jobTitle':'Owner'},
       'sameAs':[u for _,u,_ in SOCIAL],
       'knowsAbout':['Custom docks','Seawalls','Bulkheads','Boathouses','Boat lifts','Jet ski lifts','Decks and exterior stairs','CCA treated lumber','FRP composite lumber'],
       'slogan':STANDARD}
    if full:
        d['hasOfferCatalog']={'@type':'OfferCatalog','name':'Marine construction services','itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':s['name'],'url':BASE+'services/'+s['slug']+'.html'}} for s in SERVICES]}
        d['review']=[{'@type':'Review','author':{'@type':'Person','name':r['name']},'reviewRating':{'@type':'Rating','ratingValue':r['stars'],'bestRating':5},'reviewBody':r['text'].replace('\n',' '),'publisher':{'@type':'Organization','name':'Google'}} for r in REVIEWS]
    return d
def faq_ld(faqs): return {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in faqs]}
def crumbs_ld(trail):
    return {'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+u} for i,(n,u) in enumerate(trail)]}
def ld(*objs):
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':list(objs)},ensure_ascii=False)+'</script>'

def short_desc(d, n=160):
    if len(d)<=n: return d
    for suf in (' Call (904) 903-6809.',):
        if d.endswith(suf) and len(d)-len(suf)<=n: return d[:-len(suf)]
    if d.endswith(' Call (904) 903-6809.'): d=d[:-len(' Call (904) 903-6809.')]
    cut=d[:n]; i=cut.rfind('. ')
    if i>90: return cut[:i+1]
    i=cut.rfind(', '); return cut[:i]+'.'
def page(path, title, desc, body, cur='', lds=(), og='hero-dusk', trail=None, home=False, speak=True):
    canon=BASE+('' if path=='index.html' else path)
    desc=short_desc(desc)
    webpage={'@type':'WebPage','@id':canon+'#webpage','url':canon,'name':title,'description':desc,'isPartOf':{'@type':'WebSite','@id':BASE+'#website','name':NAME,'url':BASE},'about':{'@id':BASE+'#business'}}
    if speak: webpage['speakable']={'@type':'SpeakableSpecification','cssSelector':['.speak','h1']}
    objs=[webpage,biz_ld(home)]+list(lds)
    if trail: objs.append(crumbs_ld(trail))
    robots='<meta name="robots" content="noindex,nofollow">' if PREVIEW else '<meta name="robots" content="index,follow,max-image-preview:large">'
    ogi=BASE+src(og)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><script>document.documentElement.classList.add("js")</script><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{robots}
<link rel="canonical" href="{canon}"><meta property="og:type" content="website"><meta property="og:site_name" content="{esc(NAME)}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{ogi}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{ogi}">
<meta name="theme-color" content="#07182b"><link rel="icon" href="brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="brand/favicon.ico" sizes="32x32"><link rel="apple-touch-icon" href="brand/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Fraunces:ital,opsz,wght@1,9..144,400;1,9..144,600&family=IBM+Plex+Mono:wght@500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
{ld(*objs)}
</head><body class="{'home' if home else 'inner'}">
{header(cur)}
<main id="main">{body}</main>
{footer()}
<script src="script.js" defer></script></body></html>'''

# ---------- shared components ----------
def sec_h(kick, title, sub='', cls=''):
    s=f'<p class="sub">{sub}</p>' if sub else ''
    return f'<div class="sec-h {cls}" data-r><p class="kick"><span class="kdot"></span>{kick}</p><h2>{title}</h2>{s}</div>'
def crumbs(trail):
    lis=''.join((f'<li><a href="{u}">{esc(n)}</a></li>' if i<len(trail)-1 else f'<li aria-current="page">{esc(n)}</li>') for i,(n,u) in enumerate(trail))
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{lis}</ol></nav>'
def porthole(k, label, cls=''):
    """Inner-page prop: rope-ringed compass window with a brass nameplate."""
    return f'''<figure class="ph {cls}" data-r><div class="ph-ring"><svg class="ph-bezel" viewBox="0 0 200 200" aria-hidden="true">{bezel_ticks()}</svg><div class="ph-win">{img(k,'',"(max-width:900px) 80vw, 520px",eager=True)}</div></div><figcaption class="plate"><span class="rv"></span>{esc(label)}<span class="rv"></span></figcaption></figure>'''
def bezel_ticks():
    import math
    t=[]
    for i in range(72):
        a=math.radians(i*5); L=9 if i%6==0 else 4; r1=96; r2=r1-L
        t.append(f'<line x1="{100+r1*math.sin(a):.1f}" y1="{100-r1*math.cos(a):.1f}" x2="{100+r2*math.sin(a):.1f}" y2="{100-r2*math.cos(a):.1f}" stroke="currentColor" stroke-width="{1.6 if i%6==0 else .9}"/>')
    for lab,ang in (('N',0),('E',90),('S',180),('W',270)):
        a=math.radians(ang); r=78
        t.append(f'<text x="{100+r*math.sin(a):.1f}" y="{100-r*math.cos(a)+4:.1f}" text-anchor="middle" font-size="12" font-weight="700" fill="currentColor" font-family="Barlow Condensed,sans-serif">{lab}</text>')
    return ''.join(t)
def phero(kick, h1, lead, k, label, trail, extra=''):
    return f'''<section class="phero"><div class="chart-bg" aria-hidden="true"></div><div class="wrap phero-in">
<div class="phero-tx">{crumbs(trail)}<p class="kick light"><span class="kdot"></span>{kick}</p><h1 data-r>{h1}</h1><p class="lead speak" data-r>{lead}</p>
<div class="ctas" data-r><a class="btn call" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn ghost lt" href="contact.html#planner">Plan your project {ic("arrow")}</a></div>{extra}</div>
{porthole(k,label)}</div></section>'''
def cta_band(title, sub, word='ELITE'):
    return f'''<section class="cta-band"><div class="waves" aria-hidden="true"><i></i><i></i><i></i></div>{flags(word)}
<div class="wrap cta-in" data-r><p class="kick light"><span class="kdot"></span>Make way</p><h2>{title}</h2><p>{sub}</p>
<div class="ctas"><a class="btn call xl" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a><a class="btn brass xl" href="contact.html#planner">Plan your project</a></div>
<p class="cta-meta mono">Mon–Sat 8 AM–6 PM · <a href="mailto:{EMAIL}">{EMAIL}</a></p></div></section>'''
def faq_block(faqs, kick='Questions on deck', title='What waterfront owners ask'):
    items=''.join(f'<details class="qa"><summary><span>{esc(q)}</span><i aria-hidden="true"></i></summary><div class="speak"><p>{esc(a)}</p></div></details>' for q,a in faqs)
    return f'<section class="sec faq"><div class="wrap narrow">{sec_h(kick,title)}<div class="qas" data-r>{items}</div></div></section>'
def log_entry(r, i=0):
    t=esc(r['text']).replace('\n','<br>')
    return f'''<figure class="log" style="--i:{i}"><div class="log-h mono"><span>LOG ENTRY</span><span>{esc(r["age"])}</span></div><blockquote class="rq">{t}</blockquote><figcaption><span class="sig">{esc(r["name"])}</span><span class="src">Google review · <span class="stars" aria-label="{r["stars"]} out of 5 stars">★★★★★</span></span></figcaption></figure>'''
def svc_card(s, i=0):
    return f'''<a class="mark-card" href="services/{s["slug"]}.html" style="--i:{i}" data-r><div class="mc-img">{img(s["photo"],"", "(max-width:700px) 100vw, 33vw")}</div><div class="mc-tx">{daymark(s["mk"],s["n"].lstrip("0"))}<h3>{s["name"]}</h3><p>{s["tag"]}</p><span class="more">Explore {ic("arrow")}</span></div></a>'''

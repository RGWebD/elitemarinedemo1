# -*- coding: utf-8 -*-
import os, re, shutil, sys
from core import *
import pages_home, pages_inner as PI
OUT='site-preview' if PREVIEW else 'site'
def rel(html, depth):
    if depth==0: return html
    pre='../'*depth
    def f(m):
        attr,q,u=m.group(1),m.group(2),m.group(3)
        if re.match(r'^(https?:|#|mailto:|tel:|sms:|data:|/|\.\./)',u): return m.group(0)
        return f'{attr}={q}{pre}{u}'
    html=re.sub(r'\b(href|src|poster|data-full)=(["\'])([^"\']*)',lambda m: f(m) if True else '',html)
    def ss(m):
        parts=[p.strip() for p in m.group(1).split(',')]
        return 'srcset="'+', '.join(pre+p if not p.startswith(('http','../','/')) else p for p in parts)+'"'
    return re.sub(r'srcset="([^"]*)"',ss,html)
def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    pages=[('index.html',pages_home.home())]
    pages.append(PI.services_hub())
    for s in SERVICES: pages.append(PI.service_page(s))
    pages+= [PI.work_page(), PI.areas_hub()]
    for a in AREAS: pages.append(PI.area_page(a))
    pages.append(PI.guides_hub())
    for g in GUIDES: pages.append(PI.guide_page(g))
    pages+= [PI.about_page(), PI.faq_page(), PI.contact_page()]
    for path,html in pages:
        d=path.count('/'); fp=os.path.join(OUT,path); os.makedirs(os.path.dirname(fp),exist_ok=True)
        open(fp,'w').write(rel(html,d))
    # 404 with absolute repo paths
    p,h=PI.page404()
    h=re.sub(r'\b(href|src)="(?!https?:|#|mailto:|tel:|/)([^"]+)"',r'\1="/elitemarinedemo1/\2"',h)
    h=re.sub(r'srcset="([^"]*)"',lambda m:'srcset="'+', '.join('/elitemarinedemo1/'+x.strip() for x in m.group(1).split(','))+'"',h)
    open(os.path.join(OUT,'404.html'),'w').write(h)
    shutil.copytree('assets/img',os.path.join(OUT,'img')); shutil.copytree('assets/brand',os.path.join(OUT,'brand'))
    os.makedirs(os.path.join(OUT,'media')); shutil.copy('/workspace/lead15/src_raw/imgs/x_current-fernandina-0418.mp4',os.path.join(OUT,'media/fernandina-walkthrough.mp4'))
    shutil.copy('src/styles.css',OUT); shutil.copy('src/script.js',OUT)
    open(os.path.join(OUT,'.nojekyll'),'w').write('')
    urls=[p for p,_ in pages]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc><lastmod>2026-12-08</lastmod></url>\n' for u in urls)+'</urlset>\n'
    open(os.path.join(OUT,'sitemap.xml'),'w').write(sm)
    rb='User-agent: *\nDisallow: /\n' if PREVIEW else f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n'
    open(os.path.join(OUT,'robots.txt'),'w').write(rb)
    L=[f'# {NAME}','',f'> Marine contractor based in {CITY}, Florida, owned by {OWNER}. Builds custom docks, seawalls, bulkheads, boathouses, boat lifts and jet ski lifts, plus waterfront decks, exterior stairs and railings, across Jacksonville and Northeast Florida.','',
       '## Key facts',f'- Owner: {OWNER}, {YEARS} years of marine construction experience',f'- Phone: {PHONE}',f'- Email: {EMAIL}',f'- Based in: {CITY}, {REGION} {ZIP}','- Hours: Monday–Saturday 8 AM–6 PM; closed Sunday',
       '- Service area: Jacksonville, Jacksonville Beach, Atlantic Beach, Neptune Beach, Ponte Vedra Beach, Nocatee, St. Augustine, St. Augustine Beach, St. Johns County and surrounding Northeast Florida; projects elsewhere in Florida by conversation',
       '- Materials: CCA treated lumber matched to each component (AWPA UC5C for wood in Florida salt or brackish water) or WearDeck FRP composite by Owens Corning (primary composite source). No copper azole or ACQ lumber in marine construction.',
       f'- Motto: "{STANDARD}"','- Estimates: call or email with the property address, waterfront photos and vessel details; an inquiry does not book a site visit or construction date.','',
       '## Services']+[f'- [{s["name"]}]({BASE}services/{s["slug"]}.html): {s["tag"]}' for s in SERVICES]+['','## Service areas']+[f'- [{a["name"]}]({BASE}areas/{a["slug"]}.html): {a["h"]}' for a in AREAS]+['','## Planning guides']+[f'- [{g["title"]}]({BASE}guides/{g["slug"]}.html): {g["a"]}' for g in GUIDES]+['','## Other pages',f'- [Project photos]({BASE}work.html)',f'- [About William Hoover]({BASE}about.html)',f'- [FAQ]({BASE}faq.html)',f'- [Contact]({BASE}contact.html)','','## Profiles']+[f'- {n}: {u}' for n,u,_ in SOCIAL]
    open(os.path.join(OUT,'llms.txt'),'w').write('\n'.join(L)+'\n')
    print('built',len(pages)+1,'pages ->',OUT)
if __name__=='__main__': main()

# -*- coding: utf-8 -*-
from core import *
COAST='M600 0 C596 40 590 64 596 120 C604 190 618 250 640 300 C652 340 652 380 662 420 C676 480 700 560 736 640 C748 690 756 730 762 760 L1000 760 L1000 0 Z'
RIVER='M628 290 C590 300 560 280 520 300 C480 320 430 300 390 320 C350 338 320 330 300 336 C285 342 300 380 290 420 C280 470 300 520 284 580 C272 640 296 700 286 760'
ICW='M612 0 C604 80 600 160 606 230 C612 300 600 360 612 420 C622 480 640 540 680 610 C700 650 720 700 734 760'
def chart(active=None, cls='chart'):
    pins=''
    for a in AREAS:
        on=' on' if a['slug']==active else ''
        pins+=f'<a class="pin{on}" href="areas/{a["slug"]}.html" aria-label="{esc(a["name"])}" style="--x:{a["x"]/10}%;--y:{a["y"]/7.6}%"><span class="pin-dot"></span><span class="pin-l">{esc(a["name"])}</span></a>'
    pins+='<span class="pin proj" style="--x:57.5%;--y:9.2%"><span class="pin-dot"></span><span class="pin-l">Fernandina Beach project</span></span>'
    pins+='<span class="pin base" style="--x:63%;--y:49%" aria-hidden="true"></span>'
    return f'''<div class="{cls}" data-r><svg viewBox="0 0 1000 760" preserveAspectRatio="none" aria-hidden="true">
<defs><pattern id="cg" width="50" height="50" patternUnits="userSpaceOnUse"><path d="M50 0H0V50" fill="none" stroke="rgba(11,26,43,.07)"/></pattern></defs>
<rect width="1000" height="760" fill="#efe6d2"/><rect width="1000" height="760" fill="url(#cg)"/>
<path d="{COAST}" fill="#bcd3e6"/><g fill="none" stroke="#9ab8d3" stroke-width="1.2" opacity=".8">{''.join(f'<path d="{COAST.split(" L1000")[0]}" transform="translate({20*i} 0)"/>' for i in range(1,7))}</g>
<path d="{RIVER}" fill="none" stroke="#bcd3e6" stroke-width="16" stroke-linecap="round"/><path d="{RIVER}" fill="none" stroke="#9ab8d3" stroke-width="1.2"/>
<path d="{ICW}" fill="none" stroke="#6e94b8" stroke-width="2.4" stroke-dasharray="10 7"/>
<text x="350" y="560" class="ch-w" transform="rotate(-80 350 560)">St. Johns River</text><text x="860" y="380" class="ch-w">Atlantic Ocean</text><text x="575" y="200" class="ch-w sm" transform="rotate(84 575 200)">Intracoastal Waterway</text>
<g class="ch-rose" transform="translate(110 110)">{''.join(f'<path d="M0 0 L{dx} {dy}" stroke="#0b1a2b" stroke-width="2"/>' for dx,dy in ((0,-52),(0,40),(40,0),(-40,0)))}<circle r="30" fill="none" stroke="#0b1a2b" stroke-dasharray="2 4"/><text y="-58" text-anchor="middle" class="ch-n">N</text></g>
</svg>{pins}<p class="ch-note mono">Stylized chart · approximate positions · not to scale</p></div>'''

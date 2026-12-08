# -*- coding: utf-8 -*-
"""Waterfront planner: illustrated plan view, toggles -> plan sheet -> mailto/call."""
from core import *
OPTS=[('walk','Dock walkway','custom-docks',True),('head','Platform / T-head','custom-docks',True),('bh','Boathouse roof','boathouses',False),
      ('lift','Boat lift','boat-jet-ski-lifts',True),('jet','Jet ski lift','boat-jet-ski-lifts',False),('wall','Seawall / bulkhead','seawalls-bulkheads',False),('deck','Deck & stairs at the house','decks-stairs-railings',False)]
def plan_svg():
    planks=''.join(f'<line x1="289" x2="311" y1="{y}" y2="{y}"/>' for y in range(136,330,8))
    hplanks=''.join(f'<line x1="{x}" x2="{x}" y1="96" y2="134"/>' for x in range(214,388,8))
    piles=''.join(f'<circle cx="{x}" cy="{y}" r="3.2"/>' for x,y in [(287,140),(313,140),(287,200),(313,200),(287,260),(313,260),(287,320),(313,320),(212,94),(388,94),(212,136),(388,136),(300,94)])
    return f'''<svg class="plan" viewBox="0 0 600 430" role="img" aria-labelledby="plan-t"><title id="plan-t">Illustrated plan view of a waterfront: shoreline, dock and the structures you select</title>
<defs><pattern id="pl-grid" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="rgba(159,196,255,.12)"/></pattern>
<pattern id="pl-hatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#8a7a62"/><line x1="0" y1="0" x2="0" y2="8" stroke="#5f523f" stroke-width="3"/></pattern></defs>
<rect width="600" height="430" fill="#0c2a4a"/><rect width="600" height="430" fill="url(#pl-grid)"/>
<g class="pl-contours" fill="none" stroke="rgba(159,196,255,.22)" stroke-width="1.2"><path d="M0 250 C120 230 200 262 300 245 S480 228 600 250"/><path d="M0 170 C140 150 230 186 330 165 S500 150 600 172"/><path d="M0 90 C110 76 240 108 340 86 S520 70 600 92"/></g>
<path class="pl-land" d="M0 332 C80 322 140 344 220 334 S380 322 460 336 S560 328 600 334 V430 H0Z" fill="#2c4a2e"/>
<path d="M0 332 C80 322 140 344 220 334 S380 322 460 336 S560 328 600 334" fill="none" stroke="#c9b48a" stroke-width="3"/>
<g class="pl-part" data-p="wall"><path d="M0 328 C80 318 140 340 220 330 S380 318 460 332 S560 324 600 330 L600 340 C560 334 520 340 460 344 S300 330 220 342 S80 330 0 340Z" fill="url(#pl-hatch)"/><text x="40" y="322" class="pl-lab">SEAWALL</text></g>
<g class="pl-part" data-p="deck"><rect x="232" y="366" width="136" height="44" rx="2" fill="#a77b4f" stroke="#f4efe3" stroke-width="1.5"/><g stroke="#7d5a37" stroke-width="1">{''.join(f'<line x1="{x}" x2="{x}" y1="367" y2="409"/>' for x in range(240,368,8))}</g><path d="M290 366 v-22 h20 v22" fill="#a77b4f" stroke="#f4efe3" stroke-width="1.5"/><text x="300" y="424" text-anchor="middle" class="pl-lab">DECK &amp; STAIRS</text></g>
<g class="pl-part" data-p="walk"><rect x="288" y="132" width="24" height="200" fill="#c79a63" stroke="#f4efe3" stroke-width="1.5"/><g stroke="#9c7445" stroke-width="1">{planks}</g><text x="282" y="300" text-anchor="end" class="pl-lab">WALKWAY</text></g>
<g class="pl-part" data-p="head"><rect x="210" y="92" width="180" height="44" fill="#c79a63" stroke="#f4efe3" stroke-width="1.5"/><g stroke="#9c7445" stroke-width="1">{hplanks}</g><text x="300" y="86" text-anchor="middle" class="pl-lab">PLATFORM</text></g>
<g class="pl-piles" fill="#5b4632" stroke="#f4efe3" stroke-width="1">{piles}</g>
<g class="pl-part" data-p="lift"><rect x="336" y="150" width="8" height="120" fill="#cfd8e3"/><rect x="420" y="150" width="8" height="120" fill="#cfd8e3"/><rect x="336" y="160" width="92" height="6" fill="#9fb6cf"/><rect x="336" y="250" width="92" height="6" fill="#9fb6cf"/>
<path class="pl-boat" d="M382 146 C404 160 410 196 406 262 L358 262 C354 196 360 160 382 146Z" fill="#f4efe3" stroke="#0c2a4a" stroke-width="1.5"/><rect x="368" y="198" width="28" height="22" rx="3" fill="#2f8cff" opacity=".8"/><text x="382" y="290" text-anchor="middle" class="pl-lab">BOAT LIFT</text></g>
<g class="pl-part" data-p="jet"><rect x="218" y="168" width="50" height="64" rx="3" fill="#3a4d63" stroke="#f4efe3" stroke-width="1.5"/><path d="M243 174 C254 182 256 204 252 224 L234 224 C230 204 232 182 243 174Z" fill="#d4483b" stroke="#f4efe3" stroke-width="1"/><text x="243" y="248" text-anchor="middle" class="pl-lab">JET SKI LIFT</text></g>
<g class="pl-part" data-p="bh"><rect x="326" y="130" width="112" height="150" fill="rgba(212,72,59,.55)" stroke="#f4efe3" stroke-width="2"/><path d="M326 130 L382 160 L438 130 M326 280 L382 250 L438 280 M382 160 V250" fill="none" stroke="#f4efe3" stroke-width="1.5"/><text x="448" y="146" class="pl-lab">BOATHOUSE</text></g>
<g class="pl-compass" transform="translate(548 52)">{''.join(f'<path d="M0 0 L{dx} {dy}" stroke="#d9b56b" stroke-width="2"/>' for dx,dy in ((0,-26),(0,18),(18,0),(-18,0)))}<text y="-30" text-anchor="middle" class="pl-lab">N</text></g>
<text x="14" y="22" class="pl-lab dim">ILLUSTRATED PLAN · NOT TO SCALE</text>
</svg>'''
def planner(hid='planner', heading=True):
    opts=''.join(f'<label class="opt"><input type="checkbox" name="part" value="{k}" data-name="{esc(n)}"{" checked" if on else ""}><span class="box">{ICON["check"]}</span><span>{esc(n)}</span></label>' for k,n,_,on in OPTS)
    areas=''.join(f'<option>{esc(a["name"])}</option>' for a in AREAS)+'<option>Fernandina Beach / Nassau County</option><option>Elsewhere in Florida</option>'
    hd=sec_h('Plot your waterfront','Sketch the project, then send it to William','Tick what you have in mind. The plan updates as you go, and the plan sheet writes your email for you. Nothing is sent until you press send in your own email app.') if heading else ''
    return f'''<section class="sec planner-sec" id="{hid}"><div class="wrap">{hd}
<form class="planner" data-r onsubmit="return false" aria-label="Waterfront planner">
<div class="pl-stage">{plan_svg()}</div>
<div class="pl-side">
<fieldset><legend>1 · What are we building?</legend><div class="opts">{opts}</div></fieldset>
<fieldset class="row2"><legend>2 · Vessel and location</legend>
<label class="fld"><span>Vessel</span><select name="vessel"><option>Boat</option><option>Jet ski / PWC</option><option>Boat + jet ski</option><option>No vessel yet</option><option>Not sure</option></select></label>
<label class="fld"><span>Where is the property?</span><select name="area">{areas}</select></label>
<label class="fld wide"><span>Anything else? (optional)</span><textarea name="notes" rows="2" placeholder="Water depth, existing dock, boat length, timing…"></textarea></label></fieldset>
<div class="sheet" aria-live="polite"><p class="sheet-h mono">PLAN SHEET · <span class="pl-count">0</span> items</p><ul class="pl-list"></ul></div>
<div class="ctas"><a class="btn brass pl-mail" href="mailto:{EMAIL}">{ic("mail")} Email this plan</a><a class="btn call" href="tel:{TEL}">{ic("phone")} Call {PHONE}</a></div>
<p class="fine">Add waterfront photos in your email app before sending. An inquiry starts the conversation; it does not book a site visit or reserve a construction date.</p>
</div></form></div></section>'''

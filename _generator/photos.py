"""Export curated real photos to site/img as WebP (w800 + w1600). Run once; build.py copies img/."""
import os, json
from PIL import Image, ImageOps
import numpy as np
R='/workspace/lead15/src_raw/imgs/'; G='/workspace/lead15/img/g/'
# id: (source, alt, caption, category)
P = {
 'hero-dusk':      (G+'g06.jpg','Covered boathouse lit at dusk with dock lights and landscape lighting','Boathouse at dusk','boathouse'),
 'redroof':        (G+'g02.jpg','Covered boathouse with a red metal roof and two boats on lifts','Covered boathouse with twin lifts','boathouse'),
 'redroof-build':  (G+'g05.jpg','Boathouse under construction with new roof sheathing and paver walkway','Boathouse roof going on','inprogress'),
 'under-lifts':    (G+'g01.jpg','View under a boathouse roof showing boat lifts and timber framing','Under the boathouse roof','lifts'),
 'roof-motor':     (G+'g03.jpg','Boat lift motor mounted under a boathouse roof','Lift motor under the roof','lifts'),
 'house-deck':     (G+'g04.jpg','Wood deck, steps and screened porch built along a lakeside home','Deck and steps at a lake home','decks'),
 'lake-walk':      (G+'g07.jpg','Dock walkway with railings and steps leading out over a lake','Lake dock walkway','docks'),
 'lake-dock':      (G+'g08.jpg','Long dock with boat lifts on a cypress-lined lake','Dock and lifts on the lake','docks'),
 'aerial':         (G+'g09.jpg','Aerial view of a dock with a covered boathouse and an upper deck','Boathouse with an upper deck','boathouse'),
 'pool-night':     (G+'g13.jpg','Pool deck at night with a lit dock and boathouse across the water','Lit waterfront at night','decks'),
 'roof-fascia':    (R+'00b033_gallery-2026-img_4944.jpg','Boathouse roof and fascia installation with a red metal roof underside','Roof and fascia installation','inprogress'),
 'roof-framing':   (R+'00e044_gallery-2026-img_4066.jpg','Timber roof framing for a boathouse in progress','Boathouse roof framing','inprogress'),
 'covered-build':  (R+'0f72a6_gallery-2026-img_4115.jpg','Covered dock under construction on the water','Covered dock build','inprogress'),
 'structure':      (R+'187513_gallery-2026-img_4926.jpg','Dock and boathouse structure framing on the water','Dock and boathouse structure','inprogress'),
 'lakefront-bh':   (R+'1fb554_gallery-2026-img_4767.jpg','Completed lakefront boathouse framed by oak branches','Lakefront boathouse','boathouse'),
 'bulkhead':       (R+'27b87c_gallery-2026-fxpq9761.jpg','Residential bulkhead along a marsh shoreline','Residential bulkhead','shoreline'),
 'dock-lift':      (R+'2dff5d_gallery-2026-img_4058.jpg','Dock and boat lift system on a wide river','Dock and lift system','lifts'),
 'covered-lift':   (R+'3806b3_gallery-2026-img_4353.jpg','Covered dock with a boat lift on open water','Covered dock and boat lift','boathouse'),
 'dock-bh':        (R+'45deb9_gallery-2026-img_4339.jpg','Long custom dock leading to a boathouse','Custom dock and boathouse','docks'),
 'gangway':        (R+'5f582f_gallery-2026-img_0675.jpg','Boat lift and aluminum gangway under a covered dock','Boat lift and aluminum gangway','lifts'),
 'bh-framing':     (R+'70e4e9_gallery-2026-img_4352.jpg','Boathouse roof framing seen from below','Boathouse roof framing detail','inprogress'),
 'finished-roof':  (R+'884e59_gallery-2026-img_4927.jpg','Finished boathouse roof structure from below','Finished roof structure','boathouse'),
 'metal-roof':     (R+'8b3430_gallery-2026-img_4943.jpg','Metal roof installation on a covered dock','Metal roof installation','inprogress'),
 'roof-system':    (R+'9c233c_gallery-2026-img_4026.jpg','Covered dock roof system over open water','Covered dock roof system','boathouse'),
 'bh-detail':      (R+'ea5db3_gallery-2026-img_4351.jpg','Boathouse roof detail and marine carpentry','Boathouse roof detail','boathouse'),
 'rope-landing':   (R+'d7c454_gallery-2026-eoem0522.jpg','Dock landing with steps and rope rails','Dock landing with rope rails','docks'),
 'gangway2':       (R+'cbc105_gallery-2026-img_4975.jpg','Dockside aluminum gangway down to a floating platform','Dockside gangway','lifts'),
 'dock-progress':  (R+'dae6a4_gallery-2026-img_4064.jpg','Dock build in progress with fresh decking','Dock build progress','inprogress'),
 'fb-0400':        (R+'c722c0_current-fernandina-0400.jpg','Upper deck framing and stair opening at a Fernandina Beach home','Upper deck framing','decks'),
 'fb-0403':        (R+'bd6a63_current-fernandina-0403.jpg','Exterior view of a Fernandina Beach deck during construction','Exterior deck construction','decks'),
 'fb-0405':        (R+'c2090a_current-fernandina-0405.jpg','New exterior stair treads between deck levels','Custom stair installation','decks'),
 'fb-0407':        (R+'1c6bd8_current-fernandina-0407.jpg','White railing installation around an upper deck','Railing installation','decks'),
 'fb-0408':        (R+'828d15_current-fernandina-0408.jpg','Deck boards, railing and finish work on an upper level','Decking and finish work','decks'),
 'fb-0419':        (R+'e7f32f_current-fernandina-0419.jpg','Completed railings and stairs across several deck levels','Deck progress across levels','decks'),
 'st-framing':     (R+'x_jobsite-stairs-framing.webp','Framing for an exterior stair and landing','Stair framing','decks'),
 'st-progress':    (R+'x_jobsite-stairs-progress.webp','Exterior stair construction in progress','Stair construction','decks'),
 'st-railing':     (R+'x_jobsite-stairs-railing-progress.webp','Black railing installation on exterior stairs','Railing installation','decks'),
 'st-complete':    (R+'x_jobsite-stairs-complete.webp','Completed exterior stairs with black metal railings','Completed stairs','decks'),
}
def trim_bars(im):
    a=np.asarray(im.convert('L')).astype(float); h=a.shape[0]
    b=h
    while b>h*0.5 and a[b-1].std()<4: b-=1
    t=0
    while t<h*0.3 and a[t].std()<4: t+=1
    return im.crop((0,t,im.width,b)) if (b<h or t>0) else im
def run(out):
    os.makedirs(out,exist_ok=True); meta={}
    for k,(src,alt,cap,cat) in P.items():
        im=ImageOps.exif_transpose(Image.open(src)).convert('RGB'); im=trim_bars(im)
        w,h=im.size; ws=[]
        for tw in (800,1600):
            if tw>w and ws: continue
            t=im.copy(); 
            if t.width>tw: t=t.resize((tw,round(h*tw/w)),Image.LANCZOS)
            t.save(f'{out}/{k}-{tw}.webp','WEBP',quality=80,method=5); ws.append((tw,t.width,t.height))
        meta[k]={'alt':alt,'cap':cap,'cat':cat,'w':w,'h':h,'sizes':[x[0] for x in ws],'tw':[x[1] for x in ws]}
    json.dump(meta,open('photos.json','w'),indent=1)
    print(len(meta),'photos')
if __name__=='__main__': run('assets/img')

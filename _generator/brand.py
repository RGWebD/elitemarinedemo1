"""Brand assets: compass-star mark (from the logo's compass rose), favicons, logo badge exports."""
import math, os
from PIL import Image
def star(cx=50,cy=50,R=46,r=9,R2=30,cls=''):
    # 8-point compass rose: 4 long points + 4 short diagonals, each split light/dark for a bevel
    out=[]
    for i in range(8):
        a=math.radians(i*45-90); L=R if i%2==0 else R2
        tip=(cx+L*math.cos(a),cy+L*math.sin(a))
        l=(cx+r*math.cos(a-math.radians(45)),cy+r*math.sin(a-math.radians(45)))
        rr=(cx+r*math.cos(a+math.radians(45)),cy+r*math.sin(a+math.radians(45)))
        f1='var(--st1,#f4ecd9)' if i%2==0 else 'var(--st3,#9fb6cf)'; f2='var(--st2,#c9a35a)' if i%2==0 else 'var(--st4,#5f7d9c)'
        out.append(f'<path d="M{cx:.1f} {cy:.1f}L{l[0]:.1f} {l[1]:.1f}L{tip[0]:.1f} {tip[1]:.1f}Z" fill="{f1}"/>')
        out.append(f'<path d="M{cx:.1f} {cy:.1f}L{tip[0]:.1f} {tip[1]:.1f}L{rr[0]:.1f} {rr[1]:.1f}Z" fill="{f2}"/>')
    # draw diagonals first
    diag=[p for j,p in enumerate(out) if (j//2)%2==1]; card=[p for j,p in enumerate(out) if (j//2)%2==0]
    return ''.join(diag+card)
def mark_svg(size=100, cls='mk'):
    return f'<svg class="{cls}" viewBox="0 0 100 100" width="{size}" height="{size}" aria-hidden="true" focusable="false">{star()}<circle cx="50" cy="50" r="3.2" fill="#0a1c30"/></svg>'
def favicon_svg():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">'
            '<circle cx="50" cy="50" r="49" fill="#0a1c30"/><circle cx="50" cy="50" r="44" fill="none" stroke="#d8c49a" stroke-width="4" stroke-dasharray="5 3"/>'
            + star(50,50,40,9,24).replace('var(--st1,#f4ecd9)','#f4ecd9').replace('var(--st2,#c9a35a)','#e0a64a').replace('var(--st3,#9fb6cf)','#9fc4ff').replace('var(--st4,#5f7d9c)','#3b82f6') +
            '<circle cx="50" cy="50" r="3" fill="#0a1c30"/></svg>')
def run(out):
    os.makedirs(out,exist_ok=True)
    s=favicon_svg(); open(f'{out}/favicon.svg','w').write(s)
    import cairosvg
    for n in (32,180,512):
        cairosvg.svg2png(bytestring=s.encode(),write_to=f'{out}/icon-{n}.png',output_width=n,output_height=n)
    Image.open(f'{out}/icon-32.png').save(f'{out}/favicon.ico',sizes=[(16,16),(32,32)])
    b=Image.open('/workspace/lead15/src_raw/imgs/dbbb6c_elite-marine-logo-dark-clean.png').convert('RGBA')
    for n in (640,320):
        b.resize((n,n),Image.LANCZOS).save(f'{out}/badge-{n}.webp','WEBP',quality=88)
    b.resize((512,512),Image.LANCZOS).save(f'{out}/badge-512.png')
if __name__=='__main__': run('assets/brand')

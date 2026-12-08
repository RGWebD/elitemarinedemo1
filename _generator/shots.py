import asyncio, sys
from playwright.async_api import async_playwright
BASE=sys.argv[1]; tag=sys.argv[2]; pages=sys.argv[3].split(',')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in ((1440,900),(390,844)):
            ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1)
            await ctx.add_init_script("sessionStorage.setItem('emIntro','1')")
            pg=await ctx.new_page(); errs=[]
            pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append(str(e)))
            for path in pages:
                await pg.goto(BASE+path,wait_until='load'); await pg.wait_for_timeout(900)
                y=0
                while y < await pg.evaluate('document.body.scrollHeight'):
                    y+=600; await pg.evaluate(f'window.scrollTo({{top:{y},behavior:"instant"}})'); await pg.wait_for_timeout(120)
                await pg.wait_for_timeout(1200)
                n=path.replace('/','_').replace('.html','') or 'index'
                await pg.screenshot(path=f'/workspace/lead15/qa/shots/{tag}_{n}_{w}_full.png',full_page=True)
                await pg.evaluate('window.scrollTo({top:0,behavior:"instant"})'); await pg.wait_for_timeout(700)
                await pg.screenshot(path=f'/workspace/lead15/qa/shots/{tag}_{n}_{w}_top.png')
                sw=await pg.evaluate('document.documentElement.scrollWidth')
                print(w,path,'scrollWidth',sw,'errs',errs[-3:]); errs.clear()
            await ctx.close()
        await b.close()
asyncio.run(main())

import os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))).replace('\\','/')+'/'
import asyncio
from playwright.async_api import async_playwright
import sys,pathlib
# 사용: python tools/playtest.py "사건 제목1" "사건 제목2" ...  (스크린샷은 tools/out/)
QS=sys.argv[1:]
OUT=ROOT+'tools/out/'; _os.makedirs(OUT,exist_ok=True)
async def run(pg,tag):
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(pathlib.Path(ROOT+'index.html').as_uri()); await pg.wait_for_timeout(2500)
    for q in QS:
        await pg.fill('#q',q); await pg.wait_for_timeout(300); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(1000)
        btn = pg.locator('#sheet button:has-text("지도에서 따라가기")')
        if await btn.count()==0: print(tag,q,'no story btn'); continue
        await btn.first.click(force=True); await pg.wait_for_timeout(400)
        if await pg.locator('#sStart').count(): await pg.click('#sStart',force=True); await pg.wait_for_timeout(200)
        n=0;arrows=0
        while n<20:
            lab = await pg.inner_text('#sNext'); await pg.click('#sNext',force=True); await pg.wait_for_timeout(900); n+=1
            arrows=max(arrows,await pg.evaluate("document.querySelectorAll('path.ahead').length"))
            if n==3: await pg.screenshot(path=OUT+f'{tag}_{QS.index(q)}.png')
            if '마치고' in lab: break
        print(tag,q,n,'arrows',arrows)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
    print(tag,'errs',errs[:3])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        await run(await b.new_page(viewport={'width':1600,'height':950}),'pc')
        ctx=await b.new_context(viewport={'width':852,'height':393},is_mobile=True,has_touch=True,device_scale_factor=2)
        await run(await ctx.new_page(),'m')
        await b.close()
asyncio.run(main())

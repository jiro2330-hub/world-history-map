import os as _os,pathlib
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))).replace('\\','/')+'/'
_os.makedirs(ROOT+'tools/out',exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
import sys
# 사용: python tools/mapshot.py "사건 제목" ...  (지도 스크린샷: tools/out/)
QS=sys.argv[1:]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1600,'height':950})
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(pathlib.Path(ROOT+'index.html').as_uri()); await pg.wait_for_timeout(2500)
        for k,q in enumerate(QS):
            await pg.fill('#q',q); await pg.wait_for_timeout(300); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(2500)
            n=await pg.evaluate("document.querySelectorAll('path.polity').length")
            labs=await pg.evaluate("[...document.querySelectorAll('text.plabel')].map(t=>t.textContent).slice(0,400)")
            print(q,n,[l for l in labs if any(w in l for w in ['조선','고구려','당','발해','청','대한민국','일본','류큐','하와이','미국','베트남','만주국','신라'])][:14])
            await pg.screenshot(path=ROOT+f'tools/out/map_{k}.png')
            await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        print('errs',errs[:3]); await b.close()
asyncio.run(main())

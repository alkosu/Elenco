# -*- coding: utf-8 -*-
"""Скриншоты приложения для Google Play и манифеста PWA (1080x1920) на трёх языках.
Нужен локальный сервер из корня репозитория:  python3 -m http.server 8765
Запуск:  python3 tools/store/shots.py <папка для скриншотов>"""
import sys, os, asyncio
sys.path.insert(0, os.path.dirname(__file__))
from samples import SAMPLES
from playwright.async_api import async_playwright

BASE = 'http://localhost:8765/app/'

async def prepare(b, lang):
    ctx = await b.new_context(viewport={'width': 360, 'height': 640}, device_scale_factor=3, service_workers='block')
    pg = await ctx.new_page()
    await pg.add_init_script("try{localStorage.setItem('role-memorizer-lang','%s')}catch(e){}" % lang)
    await pg.goto(BASE); await pg.wait_for_timeout(1500)
    await pg.fill('#pasteArea', SAMPLES[lang]['text'])
    await pg.click('#pasteBtn'); await pg.wait_for_timeout(1200)
    return ctx, pg

async def mode(pg, mid):
    await pg.click('#modeMenuToggle'); await pg.wait_for_timeout(250)
    await pg.click('.mode-menu-item[data-mode="%s"]' % mid); await pg.wait_for_timeout(500)

async def main(out):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang in ('en', 'es', 'ru'):
            role = SAMPLES[lang]['role']
            ctx, pg = await prepare(b, lang)
            # 2: выбор роли
            await pg.screenshot(path=os.path.join(out, lang + '-2.png'))
            await pg.click('.tape[data-role="%s"]' % role); await pg.wait_for_timeout(700)
            # 1: «По репликам», часть реплик открыта
            await mode(pg, 'seq-all')
            for _ in range(3):
                await pg.click('#stageArea', position={'x': 180, 'y': 300}); await pg.wait_for_timeout(350)
            await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(out, lang + '-1.png'))
            # 4: «Подсказка»
            await mode(pg, 'hint')
            for _ in range(2):
                await pg.click('#stageArea', position={'x': 180, 'y': 300}); await pg.wait_for_timeout(350)
            await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(out, lang + '-4.png'))
            # 3: весь текст с заметками
            await mode(pg, 'full')
            await pg.evaluate("window.scrollTo(0,0); var s=document.getElementById('stageArea'); if(s) s.scrollTop=0;")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(out, lang + '-3.png'))
            # 5: «Свои реплики», одна открыта
            await mode(pg, 'seq-own')
            masks = await pg.query_selector_all('[data-reveal]')
            if len(masks) > 1:
                await masks[1].click(); await pg.wait_for_timeout(600)
            await pg.screenshot(path=os.path.join(out, lang + '-5.png'))
            await ctx.close()
        await b.close()

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else 'shots'))

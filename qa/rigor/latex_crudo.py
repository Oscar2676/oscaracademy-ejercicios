#!/usr/bin/env python3
"""Comprueba, con la hoja dibujada en el navegador, que no queda código LaTeX a la vista (fórmula que MathJax no pudo dibujar).
Uso: python3 qa/rigor/latex_crudo.py <hoja.html> [...]   (MathJax local de taller/vendor; sin internet)"""
import asyncio, os, sys, re
from playwright.async_api import async_playwright
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MJ = R + '/taller/vendor/mathjax-3.2.2/tex-svg.js'
async def main():
    mal = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for f in sys.argv[1:]:
            pg = await b.new_page(viewport={'width': 820, 'height': 1000})
            async def ruta(r):
                u = r.request.url
                loc = os.path.join(os.path.dirname(MJ), u.split('/es5/', 1)[1]) if ('mathjax' in u and '/es5/' in u) else None
                if loc and os.path.isfile(loc): await r.fulfill(path=loc, content_type='application/javascript')
                elif u.startswith('http'): await r.abort()
                else: await r.continue_()
            await pg.route('**/*', ruta)
            await pg.goto('file://' + os.path.abspath(f)); await pg.wait_for_timeout(2500)
            await pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)"); await pg.wait_for_timeout(1200)
            t = await pg.inner_text('article'); err = await pg.evaluate("document.querySelectorAll('mjx-merror, [data-mjx-error]').length")
            hits = re.findall(r'\\(?:begin|end|dfrac|tfrac|text|vec|cdot|sqrt|operatorname|left|right)\b|\^\{|\\\[|\\\(', t)
            print(os.path.basename(f), 'LaTeX crudo:', len(hits), '· errores de MathJax:', err); mal += len(hits) + err
            await pg.close()
        await b.close()
    sys.exit(1 if mal else 0)
asyncio.run(main())

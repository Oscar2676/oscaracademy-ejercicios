# busca rótulos encimados (entre sí, fuera del lienzo, y con las flechas u y v en det2-vivo) en muchos estados, a 820 y 390 px
import asyncio, os, sys, json
from playwright.async_api import async_playwright
R = '/home/claude/oscaracademy-ejercicios'
MJ = R + '/taller/vendor/mathjax-3.2.2/tex-svg.js'
JS = r"""
() => { const out = {};
  const nombre = I => Object.keys(OA.scenes).find(k => OA.scenes[k] === I.def);
  const cajas = I => { const pr = I.cv.getBoundingClientRect(); return Object.keys(I.labels).filter(k => I.labels[k]._op === 1).map(k => { const r = I.labels[k].getBoundingClientRect(); return {k, x0: r.left - pr.left, x1: r.right - pr.left, y0: r.top - pr.top, y1: r.bottom - pr.top}; }); };
  const seg = (b, ax, ay, bx, by) => { for (let i = 0; i <= 60; i++){ const x = ax + (bx - ax)*i/60, y = ay + (by - ay)*i/60; if (x > b.x0 + 1 && x < b.x1 - 1 && y > b.y0 + 1 && y < b.y1 - 1) return true; } return false; };
  OA.insts.forEach(I => { const n = nombre(I); if (!n || n.indexOf('det2') !== 0) return; const malos = {}; let est = 0;
    const prueba = (tag) => { I.render(true); est++; const B = cajas(I), w = I.w, h = I.h;
      for (let i = 0; i < B.length; i++){ const a = B[i]; if (a.x0 < -1 || a.x1 > w + 1 || a.y0 < -1 || a.y1 > h + 1) malos['fuera:' + a.k] = (malos['fuera:' + a.k] || 0) + 1;
        for (let j = i + 1; j < B.length; j++){ const b = B[j]; if (a.x0 < b.x1 - 1 && b.x0 < a.x1 - 1 && a.y0 < b.y1 - 1 && b.y0 < a.y1 - 1){ const key = a.k + '×' + b.k; if (!malos[key]) malos[key] = [0, tag]; malos[key][0]++; } } }
      if (n === 'det2-vivo'){ const S = I.S, v = I.v, r2 = z => Math.round(z*100)/100, b = r2(+v.b), d = r2(+v.d);
        B.forEach(a => { if (/^g[xy]|^V[VXY]$|^AV$|^C[BD]$/.test(a.k)) { if (seg(a, S.X(0), S.Y(0), S.X(b), S.Y(d)) || seg(a, S.X(0), S.Y(0), S.X(3), S.Y(1))) malos['flecha×' + a.k] = (malos['flecha×' + a.k] || 0) + 1; }
          else { if (seg(a, S.X(0), S.Y(0), S.X(b), S.Y(d))) { const key = 'flecha v×' + a.k; if (!malos[key]) malos[key] = [0, tag]; malos[key][0]++; } if (seg(a, S.X(0), S.Y(0), S.X(3), S.Y(1))) { const key = 'flecha u×' + a.k; if (!malos[key]) malos[key] = [0, tag]; malos[key][0]++; } } }); } };
    I.pause();
    for (let i = 0; i <= 400; i++){ I.apply(i/400); prueba('p=' + (i/400)); }
    if (n === 'det2-vivo') for (let b = -25; b <= 25; b += 2) for (let d = -25; d <= 25; d += 2){ I.v.b = b/10; I.v.d = d/10; I.v.q = null; prueba('b=' + b/10 + ',d=' + d/10); }
    out[n] = {estados: est, malos}; I.apply(1); I.render(true); });
  return out; }
"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for w in (820, 390):
            pg = await b.new_page(viewport={'width': w, 'height': 1000})
            async def ruta(r):
                u = r.request.url
                loc = os.path.join(os.path.dirname(MJ), u.split('/es5/', 1)[1]) if ('mathjax' in u and '/es5/' in u) else None
                if loc and os.path.isfile(loc): await r.fulfill(path=loc, content_type='application/javascript')
                elif u.startswith('http'): await r.abort()
                else: await r.continue_()
            await pg.route('**/*', ruta)
            await pg.goto('file://' + R + '/taller/out/hojas/lote28/H01_determinante_de_segundo_orden.html'); await pg.wait_for_timeout(2000)
            r = await pg.evaluate(JS); print('ANCHO', w); [print('  ', k, json.dumps(v, ensure_ascii=False)[:900]) for k, v in r.items()]
        await b.close()
asyncio.run(main())

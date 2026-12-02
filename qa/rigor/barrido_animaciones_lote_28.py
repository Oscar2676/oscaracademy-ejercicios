import asyncio, json
from playwright.async_api import async_playwright
JS = r"""
() => {
  const r2 = z => Math.round(z*100)/100;
  const esp = {
    'det2-vivo': v => r2(3*r2(v.b ?? 1 ? (v.d ?? 2) : 0) - 0) ,
  };
  const det = {
    'det2-vivo': v => r2(3*r2(v.d ?? 2) - r2(v.b ?? 1)),
    'det3-vol': v => r2(v.h ?? 2),
    'prop-vivo': v => r2(3*r2(v.k ?? 1)),
    'trasp-vivo': v => r2(4 - r2(v.b ?? 1)),
    'prod-vivo': v => r2(v.k ?? 1.5),
    'cramer-vivo': v => r2(2*r2(v.m ?? 3) - 1),
    'nota-vivo': v => r2(4*r2(v.a ?? 3) - 2),
    'esc-vivo': v => r2(v.k ?? 1.5),
    'sis-vivo': v => r2(r2(v.m ?? 6) - 4)
  };
  const ceroTxt = /Determinante cero|sin corte|no tiene soluci|infinitas soluciones|misma recta|paralelas/i;
  const out = {};
  const orig = CanvasRenderingContext2D.prototype.fillText; let cap = [];
  CanvasRenderingContext2D.prototype.fillText = function(t){ cap.push(String(t)); return orig.apply(this, arguments); };
  (OA.insts || []).forEach(I => {
    const name = I.name || (I.def && I.def.name) || Object.keys(OA.scenes).find(k => OA.scenes[k] === I.def);
    if (!det[name]) return;
    let n = 0, bad = [], ceros = 0;
    for (let i = 0; i <= 4000; i++) {
      const p = i/4000; cap = [];
      try { I.apply(p); I.render && I.render(true); } catch (e) { bad.push('ERR ' + e.message); break; }
      const D = det[name](I.v), dib = cap.some(t => ceroTxt.test(t)) || (name === 'det2-vivo' && ceroTxt.test(I.cap ? I.cap.textContent : '')),   /* L28 H01 v009: la clasificación de det2-vivo va en la frase bajo el lienzo (regla H17) */ esperado = Math.abs(D) < 1e-9;
      n++; if (esperado) ceros++;
      if (dib !== esperado && bad.length < 4) bad.push({p, v: JSON.stringify(I.v).slice(0,80), D, dib, msg: cap.filter(t => t.length > 18).slice(-1)[0]});
    }
    out[name] = {n, ceros, malos: bad.length, ej: bad.slice(0,2)};
  });
  CanvasRenderingContext2D.prototype.fillText = orig;
  return {insts: (OA.insts||[]).length, nombres: (OA.insts||[]).map(I => I.name || Object.keys(OA.scenes).find(k => OA.scenes[k] === I.def)).slice(0,30), out};
}
"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width':1200,'height':900})
        await pg.goto('file:///home/claude/oscaracademy-ejercicios/taller/out/lote28.html'); await pg.wait_for_timeout(2500)
        r = await pg.evaluate(JS); print(json.dumps(r, ensure_ascii=False, indent=0)[:3000]); await b.close()
asyncio.run(main())

# Comprueba por código, en el navegador real, las cajas de todos los rótulos de prop-eps (pasos 1-7) y prop-eps-vivo (11 posiciones)
# a 820 y 390 px: ninguna caja se cruza con otra, con trazos de ancho >= 1,6 (curva, cotas, bordes de banda), con puntos ni con el borde del lienzo.
import os, asyncio, sys, json
from playwright.async_api import async_playwright
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'taller')
PAGE='file://'+os.path.abspath(ROOT)+'/out/hojas/lote30/H01_propiedades_de_limites.html'
MJ=os.path.join(ROOT,'vendor','mathjax-3.2.2','tex-svg.js')
INIT=r"""
(function(){ var P = CanvasRenderingContext2D.prototype; window.__L = null; var path = [], cur = null;
 function rec(o){ if (window.__L && this === window.__L.ctx) window.__L.items.push(o); }
 var o_ft = P.fillText; P.fillText = function(t, x, y){ if (window.__L && this === window.__L.ctx){ var w = this.measureText(t).width, fs = parseFloat(/([\d.]+)px/.exec(this.font)[1]), al = this.textAlign, l = al === 'center' ? x - w/2 : (al === 'right' || al === 'end' ? x - w : x), h = fs*0.74; window.__L.items.push({k:'t', t:String(t), b:[l, y - h/2, l + w, y + h/2]}); } return o_ft.apply(this, arguments); };
 var o_bp = P.beginPath; P.beginPath = function(){ path = []; cur = null; return o_bp.apply(this, arguments); };
 var o_mt = P.moveTo; P.moveTo = function(x, y){ cur = [x, y]; return o_mt.apply(this, arguments); };
 var o_lt = P.lineTo; P.lineTo = function(x, y){ if (cur) path.push({k:'s', a:cur.slice(), b:[x, y]}); cur = [x, y]; return o_lt.apply(this, arguments); };
 var o_arc = P.arc; P.arc = function(x, y, r){ path.push({k:'c', x:x, y:y, r:r}); return o_arc.apply(this, arguments); };
 var o_st = P.stroke; P.stroke = function(){ if (window.__L && this === window.__L.ctx){ var lw = this.lineWidth, d = this.getLineDash().length > 0, col = this.strokeStyle; path.forEach(function(p){ window.__L.items.push(Object.assign({op:'stroke', lw:lw, dash:d, col:col}, p)); }); } return o_st.apply(this, arguments); };
 var o_fi = P.fill; P.fill = function(){ if (window.__L && this === window.__L.ctx){ var col = this.fillStyle; path.forEach(function(p){ if (p.k === 'c') window.__L.items.push(Object.assign({op:'fill', col:col}, p)); }); } return o_fi.apply(this, arguments); };
 var o_sr = P.strokeRect; P.strokeRect = function(x, y, w, h){ if (window.__L && this === window.__L.ctx){ var lw = this.lineWidth; [[x,y,x+w,y],[x+w,y,x+w,y+h],[x,y+h,x+w,y+h],[x,y,x,y+h]].forEach(function(s){ window.__L.items.push({k:'s', op:'stroke', lw:lw, dash:false, col:'marco', a:[s[0],s[1]], b:[s[2],s[3]]}); }); } return o_sr.apply(this, arguments); };
})();
"""
JS=r"""([esc, sid, val]) => {
 var st = document.querySelector('.stage[data-scene="' + esc + '"]'), I = null; OA.insts.forEach(function(i){ if (st.contains(i.cv)) I = i; });
 I.pause(); I.v[sid] = val; if (sid === 'eps') I.v.q = null; if (sid === 'paso') I.v.u = 1; Object.keys(I.inputs).forEach(function(k){ I.inputs[k].value = I.v[k]; });
 window.__L = {ctx: I.cv.getContext('2d'), items: []}; I.render(true); var L = window.__L; window.__L = null;
 var cr = I.cv.getBoundingClientRect(), labs = [];
 st.querySelectorAll('.lab').forEach(function(e){ if (getComputedStyle(e).opacity !== '1' || e.style.opacity === '0') return; var s = e.querySelector('svg') || e, r = s.getBoundingClientRect(); if (!r.width) return;
   labs.push({k:'t', t:'TeX:' + (e.dataset.tex || e.textContent), b:[r.left - cr.left, r.top - cr.top, r.right - cr.left, r.bottom - cr.top]}); });
 return {w: cr.width, h: cr.height, items: L.items.concat(labs)}; }"""
CASOS=[('prop-eps','paso',k) for k in range(1,8)]+[('prop-eps-vivo','eps',round(0.1+0.05*i,2)) for i in range(11)]
def cruza(b, a, c):  # segmento a-c contra caja b
    x0,y0,x1,y1=b
    def dentro(p): return x0<p[0]<x1 and y0<p[1]<y1
    if dentro(a) or dentro(c): return True
    def inter(p,q,r,s):
        def o(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        return (o(p,q,r)*o(p,q,s)<0) and (o(r,s,p)*o(r,s,q)<0)
    E=[((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))]
    return any(inter(a,c,e0,e1) for e0,e1 in E)
avisos=[]; gaps=[]
def analiza(R, M=1.5):
    errs=[]; T=[i for i in R['items'] if i['k']=='t' and i['t'].strip()]
    G=lambda b:[b[0]-M,b[1]-M,b[2]+M,b[3]+M]
    for i in range(len(T)):
        bi=G(T[i]['b'])
        if bi[0]<0 or bi[1]<0 or bi[2]>R['w'] or bi[3]>R['h']: errs.append('cortado: '+T[i]['t'])
        for j in range(i+1,len(T)):
            bj=T[j]['b']
            if bi[0]<bj[2] and bj[0]<bi[2] and bi[1]<bj[3] and bj[1]<bi[3]: errs.append('rótulo/rótulo: «%s» × «%s»'%(T[i]['t'],T[j]['t']))
        for s in R['items']:
            if s.get('op')=='stroke' and s['k']=='s' and not s['dash'] and s['lw']>=1.2 and cruza(bi,s['a'],s['b']): errs.append('rótulo/trazo %.1f %s: «%s»'%(s['lw'],s['col'],T[i]['t']))
            if s.get('op')=='stroke' and s['k']=='s' and s['dash'] and s['lw']>=1.6 and cruza(bi,s['a'],s['b']): avisos.append('%s %s'%(s['col'],T[i]['t']))
            if s['k']=='c' and s['r']>=3:
                cx=min(max(s['x'],bi[0]),bi[2]); cy=min(max(s['y'],bi[1]),bi[3])
                if (cx-s['x'])**2+(cy-s['y'])**2 < s['r']**2: errs.append('rótulo/punto: «%s»'%T[i]['t'])
    return sorted(set(errs))
async def main():
    tot=0
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for W in (820,390):
            pg=await b.new_page(viewport={'width':W,'height':900}); await pg.add_init_script(INIT)
            async def ruta(r):
                u=r.request.url; loc=os.path.join(os.path.dirname(MJ), u.split('/es5/',1)[1]) if ('mathjax' in u and '/es5/' in u) else None
                if loc and os.path.isfile(loc): await r.fulfill(path=loc, content_type='application/javascript')
                elif u.startswith('http'): await r.abort()
                else: await r.continue_()
            await pg.route('**/*', ruta); await pg.goto(PAGE); await pg.wait_for_timeout(2500)
            for esc,sid,val in CASOS:
                await pg.evaluate("(esc)=>document.querySelector('.stage[data-scene=\"'+esc+'\"] canvas').scrollIntoView({block:'center'})", esc); await pg.wait_for_timeout(250)
                R=await pg.evaluate(JS,[esc,sid,val]); await pg.wait_for_timeout(150); R=await pg.evaluate(JS,[esc,sid,val])
                e=analiza(R); tot+=len(e)
                LL=[i['b'] for i in R['items'] if i['k']=='t' and i['t']=='TeX:L=2']
                fr=min((i['a'][0] for i in R['items'] if i.get('col')=='marco' and i['k']=='s'), default=None)
                pts=[i for i in R['items'] if i['k']=='c' and i.get('op')=='fill' and fr is not None and abs(i['x']-fr-2)<0.6 and i['r']>=3.9]
                if LL and pts and esc=='prop-eps-vivo':
                    g=min(max(p['x']-p['r']-LL[0][2], 0) if True else 0 for p in pts); gaps.append(g)
                    if g<6: e.append('L = 2 a %.1f px del punto naranjo'%g); tot+=1
                if esc=='prop-eps' and val>=4:
                    for i in R['items']:
                        if i['k']=='t' and i['t']=='TeX:2{,}25':
                            for s_ in R['items']:
                                if s_.get('op')=='stroke' and s_['k']=='s' and s_['col']=='#1f5f8a' and s_['dash'] and cruza(i['b'],s_['a'],s_['b']): e.append('cota 2,25 sobre el borde azul'); tot+=1
                if e or '-v' in sys.argv: print(W,esc,val,'(%d cajas)'%sum(1 for i in R['items'] if i['k']=='t'), *['\n   '+x for x in e])
            await pg.close()
        await b.close()
    print('L = 2 / punto naranjo: aire mínimo %.1f px'%min(gaps))
    print('CAJAS: %d choques (rótulo/rótulo, rótulo/punto, rótulo/trazo continuo, cortado); avisos (rótulo con fondo sobre línea punteada de 1,6 px o más): %d'%(tot,len(avisos)))
asyncio.run(main())

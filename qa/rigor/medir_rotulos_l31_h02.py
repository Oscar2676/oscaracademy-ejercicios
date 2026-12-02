#!/usr/bin/env python3
"""L31 H02 (v002; en v002 además: ningún rótulo queda más cerca de otro punto nombrado que del suyo), adaptado de medir_rotulos_l30_h11.py (L30 H11 v004): medición en el navegador de que ningún rótulo de las tres escenas queda a menos de 6 px de un trazo del lienzo ni de otro rótulo; que cada rótulo está a 12 px o menos de lo que nombra o tiene línea guía; y que ninguna guía cruza un trazo ni un rótulo, en todos los pasos (a mitad y al final de cada paso) y en las nueve posiciones de trig-vivo. Uso: python3 qa/rigor/medir_rotulos_l30_h11.py taller/out/hojas/lote30/H11_limites_de_funciones_trigonometricas.html 820 (y 390). Necesita Chrome y playwright. Las líneas guía no existen en v004; la variable TGMIDE solo apaga tgGuia por si se agregan."""
import asyncio, sys, os, json
from playwright.async_api import async_playwright
f, W = sys.argv[1], int(sys.argv[2]); GAP = 6; CERCA = 12
SPECS = [s for s in [('rac-idea', 8, [None]), ('rac-cuad', 5, [None]), ('rac-vivo', 5, list(range(9)))] if s[0] in os.environ.get('ESC', 'rac-idea,rac-cuad,rac-vivo')]
MJ = '/home/claude/oscaracademy-ejercicios/taller/vendor/mathjax-3.2.2/tex-svg.js'
JS = r"""(function(A){var sc=A[0],k=A[1],pos=A[2],u=A[3],GAP=A[4], CERCA=A[5]; var el=document.querySelector('.stage[data-scene="'+sc+'"]'); var I=null; OA.insts.forEach(function(i){ if(el.contains(i.cv)) I=i; });
 window.A2MIDE=true; I.pause(); I.v.paso=k; I.v.u=u; I.v.q=null; if(pos!==null) I.v.pos=pos; I.render(true);
 var cv=I.cv, cr=cv.getBoundingClientRect(), sx=cv.width/cr.width, ctx=cv.getContext('2d'), img=ctx.getImageData(0,0,cv.width,cv.height).data;
 var bg=getComputedStyle(document.documentElement).getPropertyValue('--bg').trim();
 var L=[].slice.call(el.querySelectorAll('.plot .lab')).filter(function(s){var cs=getComputedStyle(s); return s.offsetParent && cs.display!=='none' && cs.visibility!=='hidden' && cs.opacity!=='0' && s.offsetWidth>0;});
 var out=[], R=L.map(function(s){var r=s.getBoundingClientRect(); return {id:s.textContent.replace(/\s+/g,' ').slice(0,24), x:r.left-cr.left, y:r.top-cr.top, w:r.width, h:r.height};});
 R.forEach(function(r){ if(r.x<0||r.y<0||r.x+r.w>cr.width||r.y+r.h>cr.height) out.push('fuera del lienzo: '+r.id);
   var x0=Math.max(0,Math.floor((r.x-GAP)*sx)), x1=Math.min(cv.width,Math.ceil((r.x+r.w+GAP)*sx)), y0=Math.max(0,Math.floor((r.y-GAP)*sx)), y1=Math.min(cv.height,Math.ceil((r.y+r.h+GAP)*sx)), n=0;
   for(var y=y0;y<y1;y++) for(var x=x0;x<x1;x++){ var j=(y*cv.width+x)*4, a=img[j+3]; if(a<60) continue; var r_=img[j],g=img[j+1],b=img[j+2]; if(r_>235&&g>235&&b>235) continue; if (r_>200&&g>200&&b>200) continue; /* L31 H02: también los rellenos claros de las áreas (no son trazos) */ n++; }
   if(n>2) out.push('toca trazo ('+n+' px): '+r.id); });
 var esc=sc.replace('rac-',''), OB=(window.A2OBJ||{})[esc]||{}, ids=I.def.labels.map(function(l){return l[0];}), labs=[].slice.call(I.cv.parentNode.querySelectorAll('.lab'));
 ids.forEach(function(id,n){ var s=labs[n]; if(!s) return; var cs=getComputedStyle(s); if(!(s.offsetParent && cs.opacity!=='0' && s.offsetWidth>0)) return; var o=OB[id]; if(!o || o.nog) return; var r=s.getBoundingClientRect(), bx=[r.left-cr.left, r.top-cr.top, r.right-cr.left, r.bottom-cr.top];
   function dc(x0,y0){return Math.hypot(Math.max(bx[0]-x0,0,x0-bx[2]), Math.max(bx[1]-y0,0,y0-bx[3]));} var dd=dc(o.ox,o.oy); if(o.seg) for(var kk=0;kk<=40;kk++) dd=Math.min(dd, dc(o.seg[0]+(o.seg[2]-o.seg[0])*kk/40, o.seg[1]+(o.seg[3]-o.seg[1])*kk/40)); dd-=(o.r||0);
   if(dd>CERCA && !o.g) out.push('lejos de lo que nombra ('+Math.round(dd)+' px, sin guía): '+id);
   if(!o.g && !o.seg) ids.forEach(function(id2){ var o2=OB[id2]; if(/^E[XY]/.test(id2)||id2===id||!o2||o2.nog||o2.seg||!o2.r||Math.hypot(o2.ox-o.ox,o2.oy-o.oy)<1) return; var s2=labs[ids.indexOf(id2)], cs2=s2&&getComputedStyle(s2); if(!(s2&&s2.offsetParent&&cs2.opacity!=='0'&&s2.offsetWidth>0)) return; var d2=dc(o2.ox,o2.oy)-(o2.r||0); if(d2<=dd) out.push('más cerca de otro punto ('+id2+') que del suyo: '+id); });  /* v002 */
   if(o.g){ var g=o.g, L=Math.hypot(g[2]-g[0],g[3]-g[1]), k, hit=0, lab=0; for(k=0;k<=L;k+=0.7){ var gx=g[0]+(g[2]-g[0])*k/L, gy=g[1]+(g[3]-g[1])*k/L, px=Math.round(gx*sx), py=Math.round(gy*sx), j=(py*cv.width+px)*4; if(img[j+3]>60 && !(img[j]>235&&img[j+1]>235&&img[j+2]>235)) hit++; R.forEach(function(q2){ if(q2.id!==s.textContent.replace(/\s+/g,' ').slice(0,24) && gx>q2.x-1&&gx<q2.x+q2.w+1&&gy>q2.y-1&&gy<q2.y+q2.h+1) lab++; }); }
     if(hit>0) out.push('guía que cruza un trazo ('+hit+'): '+id); if(lab>0) out.push('guía que cruza un rótulo: '+id); } });
 for(var a=0;a<R.length;a++) for(var b=a+1;b<R.length;b++){ var p=R[a],q=R[b]; var ox=Math.min(p.x+p.w,q.x+q.w)-Math.max(p.x,q.x)+GAP, oy=Math.min(p.y+p.h,q.y+q.h)-Math.max(p.y,q.y)+GAP; if(ox>0&&oy>0) out.push('rótulos a menos de '+GAP+' px: '+p.id+' / '+q.id); }
 window.A2MIDE=false; I.render(true); var fsm=Math.min.apply(null,L.map(function(s){return parseFloat(getComputedStyle(s).fontSize);}).concat([99]));
 return {w:cr.width, fs:fsm, out:out};})"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':W,'height':1000}); errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        async def ruta(r):
            u = r.request.url
            loc = os.path.join(os.path.dirname(MJ), u.split('/es5/', 1)[1]) if ('mathjax' in u and '/es5/' in u) else None
            if loc and os.path.isfile(loc): await r.fulfill(path=loc, content_type='application/javascript')
            elif u.startswith('http'): await r.abort()
            else: await r.continue_()
        await pg.route('**/*', ruta)
        await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_timeout(1500)
        tot=0
        for sc, n, poss in SPECS:
            st = await pg.query_selector('.stage[data-scene="%s"]' % sc); await st.scroll_into_view_if_needed(); await pg.wait_for_timeout(400)
            for pos in poss:
                for k in range(1, n+1):
                    for u in (0.5, 1):
                        r = await pg.evaluate(JS, [sc, k, pos, u, GAP, CERCA]); await pg.wait_for_timeout(60)
                        r = await pg.evaluate(JS, [sc, k, pos, u, GAP, CERCA])
                        if r['out'] or r['fs'] < (15 if W >= 600 else 13): tot += 1; print(sc, 'pos', pos, 'paso', k, 'u', u, 'ancho %d letra %.1f' % (r['w'], r['fs']), r['out'])
            print(sc, 'ancho', r['w'])
        print('casos con fallas:', tot, 'errores js:', errs); await b.close()
asyncio.run(main())

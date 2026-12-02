#!/usr/bin/env python3
"""L28 H01 (v011), adaptado de medir_rotulos_l30_h11.py (L30 H11): mide en el navegador, en cada paso (mitad y final) de las siete escenas de H01 y en diez posiciones de det2-vivo, que ningún rótulo quede a menos de 6 px de un trazo ni de otro rótulo, que cada rótulo quede a 12 px o menos de lo que nombra o tenga línea guía, que ninguna guía cruce un trazo ni un rótulo, y la letra (15 px a 820; 13 px a 390). Los rellenos de las piezas no cuentan como trazo (H1MIDE los apaga). Uso: python3 qa/rigor/medir_rotulos_l28_h01.py taller/out/hojas/lote28/H01_determinante_de_segundo_orden.html 820 (y 390)."""
import asyncio, sys, os, json
from playwright.async_api import async_playwright
f, W = sys.argv[1], int(sys.argv[2]); GAP = 6; CERCA = 12
VIVO = [[1, 2], [-2.1, -0.7], [2.1, 0.7], [-1.5, 1.8], [0.5, -2.3], [2.3, 0.2], [-2.4, -2.4], [0, 0], [-2.3, 0.8], [1.2, -0.2], [2.3, 0.5], [0, 2.5], [-2.5, -2.5], [-2.5, 1], [-1, -2], [1.5, -2], [2.5, -2.5], [0.3, 0.1]]
TODAS = [('det2-idea', 6, [None]), ('det2-diag', 4, [None]), ('det2-area', 5, [None]), ('det2-obtuso', 3, [None]), ('det2-casos', 4, [None]), ('det2-vivo', 1, VIVO), ('det2-ej2', 4, [None]), ('det2-terreno', 4, [None])]
SPECS = [s for s in TODAS if s[0] in os.environ.get('ESC', ','.join(t[0] for t in TODAS))]
MJ = '/home/claude/oscaracademy-ejercicios/taller/vendor/mathjax-3.2.2/tex-svg.js'
JS = r"""(function(A){var sc=A[0],k=A[1],pos=A[2],u=A[3],GAP=A[4], CERCA=A[5]; var el=document.querySelector('.stage[data-scene="'+sc+'"]'); var I=null; OA.insts.forEach(function(i){ if(el.contains(i.cv)) I=i; });
 window.H1MIDE=true; I.pause(); I.v.paso=k; I.v.u=u; I.v.q=null; if(pos!==null){ I.v.b=pos[0]; I.v.d=pos[1]; } I.render(true);
 var cv=I.cv, cr=cv.getBoundingClientRect(), sx=cv.width/cr.width, ctx=cv.getContext('2d'), img=ctx.getImageData(0,0,cv.width,cv.height).data;
 var bg=getComputedStyle(document.documentElement).getPropertyValue('--bg').trim();
 var L=[].slice.call(el.querySelectorAll('.plot .lab')).filter(function(s){var cs=getComputedStyle(s); return s.offsetParent && cs.display!=='none' && cs.visibility!=='hidden' && cs.opacity!=='0' && s.offsetWidth>0;});
 var out=[], R=L.map(function(s){var r=s.getBoundingClientRect(); return {id:s.textContent.replace(/\s+/g,' ').slice(0,24), x:r.left-cr.left, y:r.top-cr.top, w:r.width, h:r.height};});
 R.forEach(function(r){ if(r.x<0||r.y<0||r.x+r.w>cr.width||r.y+r.h>cr.height) out.push('fuera del lienzo: '+r.id);
   var x0=Math.max(0,Math.floor((r.x-GAP)*sx)), x1=Math.min(cv.width,Math.ceil((r.x+r.w+GAP)*sx)), y0=Math.max(0,Math.floor((r.y-GAP)*sx)), y1=Math.min(cv.height,Math.ceil((r.y+r.h+GAP)*sx)), n=0;
   for(var y=y0;y<y1;y++) for(var x=x0;x<x1;x++){ var j=(y*cv.width+x)*4, a=img[j+3]; if(a<60) continue; var r_=img[j],g=img[j+1],b=img[j+2]; if(r_>235&&g>235&&b>235) continue; if (Math.abs(r_-g)<6&&Math.abs(g-b)<6&&r_>200) continue; n++; }
   if(n>2) out.push('toca trazo ('+n+' px): '+r.id); });
 var esc=sc.replace('det2-',''), OB=(window.H1OBJ||{})[esc]||{}, ids=I.def.labels.map(function(l){return l[0];}), labs=[].slice.call(I.cv.parentNode.querySelectorAll('.lab'));
 ids.forEach(function(id,n){ var s=labs[n]; if(!s) return; var cs=getComputedStyle(s); if(!(s.offsetParent && cs.opacity!=='0' && s.offsetWidth>0)) return; var o=OB[id]; if(!o || o.nog) return; var r=s.getBoundingClientRect(), bx=[r.left-cr.left, r.top-cr.top, r.right-cr.left, r.bottom-cr.top];
   function dc(x0,y0){return Math.hypot(Math.max(bx[0]-x0,0,x0-bx[2]), Math.max(bx[1]-y0,0,y0-bx[3]));} var dd=dc(o.ox,o.oy); if(o.seg) for(var jj=0;jj+3<o.seg.length;jj+=4) for(var kk=0;kk<=40;kk++) dd=Math.min(dd, dc(o.seg[jj]+(o.seg[jj+2]-o.seg[jj])*kk/40, o.seg[jj+1]+(o.seg[jj+3]-o.seg[jj+1])*kk/40));   /* v010: seg con varios trazos */ dd-=(o.r||0);
   if(dd>CERCA && !o.g) out.push('lejos de lo que nombra ('+Math.round(dd)+' px, sin guía): '+id);
   if(o.g){ var g=o.g, L=Math.hypot(g[2]-g[0],g[3]-g[1]), k, hit=0, lab=0; for(k=0;k<=L;k+=0.7){ var gx=g[0]+(g[2]-g[0])*k/L, gy=g[1]+(g[3]-g[1])*k/L, px=Math.round(gx*sx), py=Math.round(gy*sx), j=(py*cv.width+px)*4; if(img[j+3]>60 && !(img[j]>235&&img[j+1]>235&&img[j+2]>235) && !(img[j]>200&&Math.abs(img[j]-img[j+1])<6&&Math.abs(img[j+1]-img[j+2])<6)) hit++; R.forEach(function(q2){ if(q2.id!==s.textContent.replace(/\s+/g,' ').slice(0,24) && gx>q2.x-1&&gx<q2.x+q2.w+1&&gy>q2.y-1&&gy<q2.y+q2.h+1) lab++; }); }
     if(hit>0) out.push('guía que cruza un trazo ('+hit+'): '+id); if(lab>0) out.push('guía que cruza un rótulo: '+id); } });
 for(var a=0;a<R.length;a++) for(var b=a+1;b<R.length;b++){ var p=R[a],q=R[b]; var ox=Math.min(p.x+p.w,q.x+q.w)-Math.max(p.x,q.x)+GAP, oy=Math.min(p.y+p.h,q.y+q.h)-Math.max(p.y,q.y)+GAP; if(ox>0&&oy>0) out.push('rótulos a menos de '+GAP+' px: '+p.id+' / '+q.id); }
 window.H1MIDE=false; I.render(true); var fsm=Math.min.apply(null,L.map(function(s){return parseFloat(getComputedStyle(s).fontSize);}).concat([99]));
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
        await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_timeout(2500)
        await pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)"); await pg.wait_for_timeout(1500)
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

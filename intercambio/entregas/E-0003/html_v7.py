from pathlib import Path
from lxml import html as LH
import json,html
D=Path(__file__).parent;J=json.loads((D/'modelo_v7.json').read_text());E=json.loads((D/'ecuaciones_v7.json').read_text());esc=html.escape
css='''
:root{--wine:#8a1f2d;--blue:#1f5f8a;--green:#2e6b3e;--khaki:#a85f00;--ink:#241a1c}*{box-sizing:border-box}body{margin:0;background:#f3f0ef;color:var(--ink);font:18px/1.55 system-ui,sans-serif}a{color:var(--blue)}header,main{max-width:1200px;margin:auto;padding:24px}nav{display:flex;gap:18px;flex-wrap:wrap}article{background:white;padding:30px;margin:22px 0;border-top:7px solid var(--wine);border-radius:10px;scroll-margin-top:12px}h1,h2{font-family:Georgia,serif;line-height:1.15;color:var(--wine)}h1{font-size:2.4rem}h2{font-size:1.9rem;margin:12px 0 24px}p{margin:.3em 0 .8em}.layout{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:28px}.layout.single{display:block}.blocks{min-width:0}.step{padding:12px 16px;margin:0 0 12px;border-left:5px solid var(--blue);background:#eef4f7;border-radius:5px;transition:opacity .6s ease,transform .6s ease}.step:nth-child(3n+2){border-color:var(--green);background:#eef5ef}.step:nth-child(3n){border-color:var(--khaki);background:#faf3e8}.step:nth-child(4n){border-color:var(--wine);background:#f9eef0}.math{overflow-x:auto;padding:8px 0}.math math{font-size:1.08em}table{width:100%;border-collapse:collapse}td,th{padding:5px;text-align:center;border-bottom:1px solid #d2d2d2}td math,th math{font-size:1.02em}figure{margin:0;min-width:0}figure svg{width:100%;height:auto;max-height:520px}foreignObject{overflow:visible}foreignObject div{display:flex;justify-content:center;align-items:center;width:100%;height:100%;font:17px system-ui}foreignObject math{font-size:17px}figcaption{font-size:.83rem;color:#5c5053}footer{font-size:.78rem;border-top:1px solid #d1c8cb;margin-top:20px;padding-top:12px}button{font:600 1rem system-ui;padding:10px 18px;background:var(--wine);color:white;border:0;border-radius:4px;cursor:pointer}button:focus-visible,a:focus-visible{outline:3px solid var(--blue);outline-offset:4px}button:disabled{background:#72676a;cursor:default}.controls{display:flex;align-items:center;gap:15px;margin:20px 0}.logo{display:inline-block;width:150px;min-height:40px;border:1px dashed #a79a9d;padding:4px;font-size:12px;color:#6d5f62}.unrevealed{visibility:hidden;opacity:0;transform:translateY(8px)}.revealed{visibility:visible;opacity:1;transform:none}svg .unrevealed{transform:none}svg .revealed{transition:opacity .8s ease}details{margin-top:20px}.source{font-size:.85rem;overflow-wrap:anywhere}.access{font-size:.88rem;color:#6d5f62}@media(max-width:760px){header,main{padding:12px}article{padding:17px}h1{font-size:2rem}h2{font-size:1.5rem}.layout{display:flex;flex-direction:column;gap:12px}figure{max-width:520px}body{font-size:17px}.step{padding:12px}}@media print{body{background:white}header,main{padding:0}article{break-before:page;border:0;margin:0}.unrevealed{visibility:visible!important;opacity:1!important;transform:none!important}.controls,nav,.access,button{display:none!important}}@media(prefers-reduced-motion:reduce){*{transition:none!important;transform:none!important}}
'''
js='''
'use strict';
function showThrough(article,level){
 const total=Number(article.dataset.total);const old=Number(article.dataset.shown||1);level=Math.min(total,Math.max(old,level));article.dataset.shown=String(level);
 article.querySelectorAll('[data-step]').forEach(el=>{if(Number(el.dataset.step)<=level){el.classList.remove('unrevealed');el.classList.add('revealed');el.removeAttribute('aria-hidden');}});
 article.querySelector('.progress').textContent='Paso '+level+' de '+total;
 article.querySelector('.next').disabled=level>=total;
}
function nextStep(article){showThrough(article,Number(article.dataset.shown||1)+1);}
document.querySelectorAll('article').forEach(a=>{a.querySelector('.next').addEventListener('click',()=>nextStep(a));showThrough(a,1);});
document.getElementById('show-all').addEventListener('click',()=>document.querySelectorAll('article').forEach(a=>showThrough(a,Number(a.dataset.total))));
document.addEventListener('keydown',e=>{
 if(e.key!=='ArrowRight'||e.altKey||e.ctrlKey||e.metaKey||['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName))return;
 let a=e.target.closest('article');if(!a){a=[...document.querySelectorAll('article')].find(a=>a.getBoundingClientRect().bottom>150&&Number(a.dataset.shown)<Number(a.dataset.total));}
 if(a){e.preventDefault();nextStep(a);}
});
'''
(D/'estilo_v7.css').write_text(css);(D/'pasos_v7.js').write_text(js)
CAP={'area':'El área bajo la parábola y una tira de ancho que se afina.','right':'Rectángulos por extremos derechos y su base medida.','bounds':'Suma inferior verde y diferencia naranja hasta la suma superior.','three':'Tres alturas sobre una misma base, para comparar sus áreas.','nonuniform':'Rectángulos con anchos desiguales, tomados de los cortes reales.','convergence':'Las sumas derechas se acercan al valor exacto de la integral.','dirichlet':'Cotas superior e inferior de Dirichlet. No es una curva continua de la función.','levels':'Aproximación por niveles para ilustrar funciones simples.','disks':'Un cilindro como pila de discos, con su eje y espesor.','washers':'Un tubo como pila de arandelas, con radio exterior e interior.','work':'La fuerza del resorte y su trabajo como área.','mean':'La parábola y el rectángulo de altura media con igual área.'}
READ={'disks':'Mira el eje de giro, después el radio y la rodaja azul. Su ancho está marcado sobre el cuerpo y el eje. Lee el volumen en los pasos.','washers':'Mira ambos radios desde el mismo centro. La rodaja azul tiene espesor marcado sobre el cuerpo y el eje. Resta las áreas antes de sumar los volúmenes.','dirichlet':'Mira las dos cotas horizontales. Cada subintervalo conserva una altura inferior cero y superior uno. Lee después la diferencia entre sumas.','convergence':'Lee el índice horizontal y el valor de la suma vertical. Compara la curva naranja con el nivel burdeo de la integral.','levels':'Mira los niveles horizontales y el ancho de cada región. El dibujo ilustra la idea y no sustituye la definición formal.'}
def graphic(slide):
 if not slide['primitives']:return ''
 title=CAP[slide['graph']['kind']];read=READ.get(slide['graph']['kind'],'Mira primero los ejes y la curva verde. Después, la base azul y las alturas. Al avanzar aparecen las áreas o cotas. Compara con las fórmulas y lee el resultado.');slide['graph_caption']=title;slide['graph_read']=read
 v=['<figure><p><b>Qué muestra:</b> '+esc(title)+'</p><p class="access"><b>Cómo leer:</b> '+esc(read)+'</p><svg viewBox="0 0 500 460" role="img" aria-label="'+esc(title)+'">']
 for i,p in enumerate(slide['primitives']):
  st=p.get('step',1);at=f' class="graphic-part {"revealed" if st==1 else "unrevealed"}" data-step="{st}"'+(' aria-hidden="true"' if st>1 else '')
  if p['type']=='path':
   points=' '.join(str(round(x,4))+','+str(round(y,4)) for x,y in p['points']);v.append(f'<polyline{at} points="{points}" fill="{p.get("fill") or "none"}" stroke="{p["stroke"]}" stroke-width="{p["width"]}"'+(' stroke-dasharray="12 4 2 4"' if p.get('dash') else '')+'/>')
  elif p['type']=='rect':v.append(f'<rect{at} x="{p["x"]}" y="{p["y"]}" width="{p["w"]}" height="{max(p["h"],0)}" fill="{p["fill"]}" stroke="{p["stroke"]}" stroke-width="1"/>')
  else:v.append(f'<foreignObject{at} x="{p["x"]}" y="{p["y"]}" width="{p["w"]}" height="{p["h"]}"><div xmlns="http://www.w3.org/1999/xhtml">{E[p["math"]]["mathml"]}</div></foreignObject>')
 v.append('</svg><figcaption>'+esc(J['credit'])+'</figcaption></figure>');return ''.join(v)
def article(s):
 fig=graphic(s);out=[f'<article id="lamina-{s["id"]}" tabindex="0" data-total="{len(s["blocks"])}" data-shown="1"><span class="access">Lámina {s["id"]} de 33 · v7</span><h2>{esc(s["title"])}</h2><div class="layout'+(' single' if not fig else '')+'">'+fig+'<div class="blocks">']
 for j,b in enumerate(s['blocks'],1):
  out.append(f'<section class="step {"revealed" if j==1 else "unrevealed"}" data-step="{j}"'+(' aria-hidden="true"' if j>1 else '')+'>')
  if b['text']:out.append('<p>'+esc(b['text'])+'</p>')
  if b.get('math'):out.append('<div class="math">'+E[b['math']]['mathml']+'</div>')
  if b.get('table'):
   out.append('<div class="math"><table>')
   for row in b['table']:
    out.append('<tr>'+''.join('<td>'+E[c]['mathml']+'</td>' for c in row)+'</tr>')
   out.append('</table></div>')
  out.append('</section>')
 out+=['</div></div><div class="controls"><button class="next" type="button">Siguiente</button><span class="progress" role="status" aria-live="polite"></span></div>',f'<footer>{esc(J["credit"])} · CI-RIEMANN · v7 · Pendiente de APR</footer></article>'];return ''.join(out)
for filename,start,end in [('clase-1_v7.html',1,9),('clase-2_v7.html',10,17),('clase-3_v7.html',18,23),('clase-4_v7.html',24,33),('completa_v7.html',1,33)]:
 selected=J['slides'][start-1:end];body=''.join(article(s) for s in selected)
 navigation='<nav>'+''.join('<a href="clase-'+str(i)+'_v7.html">Clase '+str(i)+'</a>' for i in range(1,5))+'<a href="completa_v7.html">Completa</a></nav>'
 sources='<details><summary>Fuentes consultadas y alcance</summary>'+''.join('<p class="source"><b>'+esc(s['name'])+'</b> · '+esc(s['section'])+' · <a href="'+s['url']+'">Fuente</a>. '+esc(s['comparison'])+'</p>' for s in J['sources'])+'<p class="source">Los resultados enunciados sin prueba se avisan en sus láminas. Reconstrucción v7 pendiente de revisión cruzada y de prueba real en PowerPoint. Falta el archivo oficial de logotipo.</p></details>'
 text=f'<!doctype html><html lang="es-CL"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>La integral de Riemann · v7</title><link rel="stylesheet" href="estilo_v7.css"></head><body><header><span class="logo">Espacio reservado para logotipo oficial</span><h1>La integral de Riemann</h1><p>Cálculo integral · Láminas {start}–{end} · Pendiente de APR</p>{navigation}<p class="access">Avanza con Siguiente o con la tecla →. Puedes mostrar todo para buscar y seleccionar el texto. Lo revelado permanece visible.</p><button id="show-all" type="button">Mostrar todos los pasos</button>{sources}</header><main>{body}</main><script src="pasos_v7.js"></script></body></html>'
 (D/filename).write_text(text)
# Persist diagram captions so both exports receive the exact same text.
(D/'modelo_v7.json').write_text(json.dumps(J,ensure_ascii=False,indent=2))
print('5 HTML, 33 láminas, 119 pasos; MathML nativo sin CDN')

"""Enlaces internos del PowerPoint -> zonas clicables en los visores de materia.

Lee un .pptx (privado, no se copia al repo), extrae las formas con click/hipervínculo
que llevan a otra lámina (o a una URL externa) y las incrusta como JSON en
clase-N.html y completa.html del visor (materia/<curso>/<tema>/).

Uso:
  python3 sitio/herramientas/enlaces_pptx.py ARCHIVO.pptx materia/<curso>/<tema> [--solo-extraer]

Rectángulos en fracciones del ancho/alto de la lámina; considera grupos anidados
(off/ext vs chOff/chExt). Si el número de láminas del pptx no coincide con img/ del
visor, no toca nada e informa.
"""
import json, os, re, sys, zipfile
from lxml import etree

NS = {'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
RID = '{%s}id' % NS['r']
PR = 'http://schemas.openxmlformats.org/package/2006/relationships'
FORMAS = {'{%s}%s' % (NS['p'], t) for t in ('sp', 'pic', 'cxnSp', 'graphicFrame', 'grpSp')}


def _rels(z, path):
    d, b = os.path.split(path)
    rp = d + '/_rels/' + b + '.rels'
    if rp not in z.namelist():
        return {}
    x = etree.fromstring(z.read(rp))
    return {e.get('Id'): (e.get('Target'), e.get('TargetMode')) for e in x}


def _ruta(base, t):
    return t.lstrip('/') if t.startswith('/') else os.path.normpath(base + '/' + t)


def _orden(z):
    pres = etree.fromstring(z.read('ppt/presentation.xml'))
    rels = _rels(z, 'ppt/presentation.xml')
    W = int(pres.find('p:sldSz', NS).get('cx')); H = int(pres.find('p:sldSz', NS).get('cy'))
    sl = [_ruta('ppt', rels[e.get(RID)][0]) for e in pres.find('p:sldIdLst', NS)]
    return sl, W, H


def _xfrm(e):
    """xfrm propio de una forma (sp/pic/cxnSp: spPr/a:xfrm; graphicFrame: p:xfrm; grpSp: grpSpPr/a:xfrm)."""
    for q in ('p:spPr/a:xfrm', 'p:grpSpPr/a:xfrm', 'p:xfrm'):
        x = e.find(q, NS)
        if x is not None:
            return x
    return None


def _rect(e):
    """Rectángulo absoluto (EMU) de la forma e, aplicando las transformaciones de sus grupos."""
    x = _xfrm(e)
    if x is None or x.find('a:off', NS) is None:
        return None
    o, s = x.find('a:off', NS), x.find('a:ext', NS)
    X, Y, Wd, Hd = int(o.get('x')), int(o.get('y')), int(s.get('cx')), int(s.get('cy'))
    g = e.getparent()
    while g is not None and g.tag == '{%s}grpSp' % NS['p']:
        gx = g.find('p:grpSpPr/a:xfrm', NS)
        if gx is not None and gx.find('a:chOff', NS) is not None:
            go, ge = gx.find('a:off', NS), gx.find('a:ext', NS)
            co, ce = gx.find('a:chOff', NS), gx.find('a:chExt', NS)
            sx = int(ge.get('cx')) / (int(ce.get('cx')) or 1); sy = int(ge.get('cy')) / (int(ce.get('cy')) or 1)
            X = int(go.get('x')) + (X - int(co.get('x'))) * sx; Y = int(go.get('y')) + (Y - int(co.get('y'))) * sy
            Wd *= sx; Hd *= sy
        g = g.getparent()
    return X, Y, Wd, Hd


def extraer(pptx):
    z = zipfile.ZipFile(pptx)
    sl, W, H = _orden(z)
    idx = {p: k + 1 for k, p in enumerate(sl)}
    out = []
    for n, path in enumerate(sl, 1):
        x = etree.fromstring(z.read(path)); rels = _rels(z, path)
        vistos = {}
        for h in x.iter('{%s}hlinkClick' % NS['a']):
            act = h.get('action') or ''; rid = h.get(RID)
            dest = url = None
            if 'hlinksldjump' in act and rid in rels:
                dest = idx.get(_ruta(os.path.dirname(path), rels[rid][0]))
            elif act.startswith('ppaction://hlinkshowjump'):
                j = act.split('jump=')[-1]
                dest = {'firstslide': 1, 'lastslide': len(sl), 'nextslide': n + 1, 'previousslide': n - 1}.get(j)
            elif not act and rid in rels and rels[rid][1] == 'External':
                url = rels[rid][0]
            if not dest and not url:
                continue
            f = h.getparent()
            while f is not None and f.tag not in FORMAS:
                f = f.getparent()
            # hlinkClick en cNvPr del grupo -> rect del grupo; en un run -> rect de la forma que lo contiene
            r = _rect(f) if f is not None else None
            if not r or r[2] <= 0 or r[3] <= 0:
                continue
            k = (round(r[0]), round(r[1]), round(r[2]), round(r[3]), dest, url)
            if k in vistos:
                continue
            vistos[k] = 1
            e = {'o': n, 'x': round(r[0] / W, 4), 'y': round(r[1] / H, 4), 'w': round(r[2] / W, 4), 'h': round(r[3] / H, 4)}
            if dest:
                e['d'] = dest
            else:
                e['u'] = url
            out.append(e)
    # una forma contenida en otra con el mismo destino (p. ej. texto dentro de un botón): quedarse con la exterior
    def dentro(a, b):
        return a is not b and a['o'] == b['o'] and a.get('d') == b.get('d') and a.get('u') == b.get('u') and \
            a['x'] >= b['x'] - 1e-3 and a['y'] >= b['y'] - 1e-3 and a['x'] + a['w'] <= b['x'] + b['w'] + 1e-3 and a['y'] + a['h'] <= b['y'] + b['h'] + 1e-3
    out = [a for a in out if not any(dentro(a, b) for b in out)]
    return out, len(sl)


JS = r"""<script id="oa-enl-js">
(function(){var E=JSON.parse(document.getElementById('oa-enl').textContent);
var P=E.p,Z=E.z;function clase(n){for(var k=0;k<P.length;k++)if(n>=P[k][0]&&n<=P[k][1])return k+1;return 0;}
function num(f){return parseInt(f.slice(2),10);}
var ix={};L.forEach(function(x,k){ix[num(x.f)]=k;});var tt={};L.forEach(function(x){tt[num(x.f)]=x.t;});
function ir(n,cont){if(n in ix){if(cont&&cont!==vis){var g=document.querySelector('.oa-z[data-n="'+n+'"]');if(g){g.scrollIntoView({behavior:'smooth',block:'start'});return;}}i=ix[n];ver();try{history.replaceState(null,'','#l='+n);}catch(x){}vis.scrollIntoView({block:'nearest'});return;}
var k=clase(n);if(k)location.href='clase-'+k+'.html#l='+n;}
function capa(cont,n){var q=cont.querySelectorAll('a.oa-e');for(var k=0;k<q.length;k++)q[k].remove();
Z.forEach(function(z){if(z.o!==n)return;var e=document.createElement('a');e.className='oa-e';
e.style.left=z.x*100+'%';e.style.top=z.y*100+'%';e.style.width=z.w*100+'%';e.style.height=z.h*100+'%';
if(z.u){e.href=z.u;e.target='_blank';e.rel='noopener';e.setAttribute('aria-label','Abrir enlace externo: '+z.u);}
else{var k=clase(z.d),t=E.t[z.d-1]||tt[z.d]||'';e.href=(z.d in ix)?'#l='+z.d:'clase-'+k+'.html#l='+z.d;e.setAttribute('aria-label','Ir a la lámina '+z.d+(t?': '+t:''));e.dataset.d=z.d;
e.onclick=function(ev){ev.preventDefault();ev.stopPropagation();ir(z.d,cont);};}
e.addEventListener('click',function(ev){ev.stopPropagation();});cont.appendChild(e);});}
var vis=document.createElement('div');vis.className='oa-c';im.parentNode.insertBefore(vis,im);vis.appendChild(im);var v0=ver;ver=function(){v0();capa(vis,num(L[i].f));};
var mo=new MutationObserver(function(){var q=t.querySelectorAll(':scope>img');for(var k=0;k<q.length;k++){var g=q[k],n=num(g.getAttribute('src').split('/').pop());var w=document.createElement('div');w.className='oa-c oa-z';w.dataset.n=n;g.parentNode.insertBefore(w,g);w.appendChild(g);g.style.margin='0';capa(w,n);}});
mo.observe(t,{childList:true});
function hash(){var h=/l=(\d+)/.exec(location.hash);if(h){var n=+h[1];if(n in ix){i=ix[n];}}ver();}
window.addEventListener('hashchange',hash);hash();})();
</script>"""
CSS = ('<style id="oa-enl-css">.oa-c{position:relative}.oa-z{margin:0 0 14px}'
       'a.oa-e{position:absolute;display:block;cursor:pointer;border-radius:6px;outline:2px solid transparent;outline-offset:1px;background:transparent;z-index:2}'
       'a.oa-e:hover,a.oa-e:focus-visible{outline-color:#2f6b5a;box-shadow:0 0 0 4px rgba(47,107,90,.18)}</style>')


def aplicar(carpeta, Z, n):
    D = carpeta
    imgs = sorted(f for f in os.listdir(D + '/img') if re.match(r'l-\d+\.jpg$', f))
    if len(imgs) != n:
        return 'NO COINCIDE: pptx %d láminas, visor %d imágenes' % (n, len(imgs))
    # rangos de clases y títulos (desde completa.html y clase-*.html)
    P = []; T = []
    clases = sorted((int(m.group(1)), f) for f in os.listdir(D) for m in [re.match(r'clase-(\d+)\.html$', f)] if m)
    for _, f in clases:
        L = json.loads(re.search(r'var L=(\[.*?\]),i=0', open(D + '/' + f, encoding='utf-8').read(), re.S).group(1))
        ns = [int(x['f'][2:-4]) for x in L]; P.append([min(ns), max(ns)])
    Lc = json.loads(re.search(r'var L=(\[.*?\]),i=0', open(D + '/completa.html', encoding='utf-8').read(), re.S).group(1))
    T = [x['t'] for x in Lc]
    for j, f in enumerate([c[1] for c in clases] + ['completa.html']):
        a, b = P[j] if j < len(P) else (1, n)
        datos = json.dumps({'p': P, 't': T, 'z': [z for z in Z if a <= z['o'] <= b]}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
        h = open(D + '/' + f, encoding='utf-8').read()
        h = re.sub(r'<style id="oa-enl-css">.*?</style>', '', h, flags=re.S)
        h = re.sub(r'\n?<script type="application/json" id="oa-enl">.*?</script>', '', h, flags=re.S)
        h = re.sub(r'\n?<script id="oa-enl-js">.*?</script>', '', h, flags=re.S)
        if not Z:
            open(D + '/' + f, 'w', encoding='utf-8').write(h); continue
        h = h.replace('</head>', CSS + '</head>', 1)
        # el visor llama ver() al final; el bloque nuevo envuelve ver() y vuelve a pintar
        h = h.replace('</body>', '<script type="application/json" id="oa-enl">' + datos + '</script>\n' + JS + '\n</body>', 1)
        open(D + '/' + f, 'w', encoding='utf-8').write(h)
    return 'ok'


if __name__ == '__main__':
    pptx, carpeta = sys.argv[1], sys.argv[2].rstrip('/')
    Z, n = extraer(pptx)
    print('%s: %d láminas, %d zonas (%d internas, %d externas)' % (os.path.basename(pptx), n, len(Z),
          sum('d' in z for z in Z), sum('u' in z for z in Z)))
    if '--solo-extraer' in sys.argv:
        print(json.dumps(Z, ensure_ascii=False))
    else:
        print(aplicar(carpeta, Z, n))

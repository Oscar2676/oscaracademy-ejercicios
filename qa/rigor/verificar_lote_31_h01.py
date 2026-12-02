#!/usr/bin/env python3
"""L31 H01 · «Límites de funciones trigonométricas por identidades trigonométricas» (producida en el lote de prueba l91; fuentes en l31): comprobación de las cuentas.
Qué comprueba:
 1. Molde: encabezado, título, ruta, pie, escenas.
 2. verificar_tex.py sobre la hoja armada: 0 igualdades numéricas falsas (las aproximaciones trigonométricas que no evalúa las evalúa este programa).
 3. Todas las fórmulas de la hoja (\\( \\) y \\[ \\]) y de las lecturas de las tres escenas: cada lado puramente numérico (también con sen, cos, tan,
    raíces y π) se evalúa; «=» se compara exacto (fracciones) si no hay funciones trigonométricas ni raíces, y con tolerancia 1e-12 si las hay;
    «≈» se compara con el redondeo a los decimales escritos (|valor − escrito| ≤ media unidad del último decimal). En los bloques aligned,
    una fila que empieza con «=» o «≈» sigue a la anterior. Las lecturas se obtienen del código real de las escenas (node).
 4. Las afirmaciones «la calculadora da» (f, g, h, q, c) y la tabla de la hoja.
 5. Las identidades en una rejilla (pitagórica, factorizaciones, ángulo doble, diferencia de cuadrados exacta con enteros y racionales), cada
    simplificación de la hoja en su intervalo (cociente original = función simplificada), dónde vale 0 cada factor (tabla de la parte 6),
    el valor de cada límite (función simplificada en a, y valores del cociente cada vez más cerca de a).
 6. Lo que dibuja cada escena: rótulo del punto burdeo = división de los datos redondeados de la lectura; los valores por los que pasan los puntos
    son los de la lectura y simétricos; la vertical está en la x de la lectura; las frases del paso no traen expresiones (ni dígitos ni signos).
No se comprueba por código: «para todo ε» y «para todo x» de la demostración (solo su caso numérico y rejillas), que los ángulos del círculo
estén donde dice la tabla de ceros (se prueba en una rejilla fina y con los valores exactos), la redacción y que las animaciones se entiendan.
Uso: python3 qa/rigor/verificar_lote_31_h01.py   (después de armar el lote 91)."""
from fractions import Fraction as Fr
import json, math, os, pathlib, re, subprocess, sys
err = []; N = [0]
def ok(c, m):
    N[0] += 1
    if not c: err.append(m)
RAIZ = pathlib.Path(__file__).resolve().parents[2]
PARTES = RAIZ/'taller'/'src'/'l31'/'partes'
A = (PARTES/'01.art.html').read_text(encoding='utf-8'); E = (PARTES/'01.scene.js').read_text(encoding='utf-8')
HOJA = RAIZ/'taller'/'out'/'hojas'/'lote31'/'H01_limites_de_funciones_trigonometricas_por_identidades_trigonometricas.html'

# ───────── 1. molde ─────────
TIT = 'Límites de funciones trigonométricas por identidades trigonométricas'
ok(A.startswith('<!--file:H01_limites_de_funciones_trigonometricas_por_identidades_trigonometricas.html-->\n<!--title:%s-->\n<!--id:lim-trig-ident-->\n<!--tab:H01 %s-->\n<article class="sheet" id="lim-trig-ident" data-hoja="L31 H01">' % (TIT, TIT)), 'encabezado')
ok('<h1>%s</h1>' % TIT in A, 'título')
ok('<li>Cursos</li>\n      <li>Cálculo diferencial 1ª parte</li>\n      <li>Límites por manejo algebraico</li>\n      <li><b>%s</b></li>' % TIT in A, 'ruta')
ok(A.rstrip().endswith('<footer>\n  <span class="status">CD-L31-H01 · v003 · Pendiente de APR</span>\n</footer>\n</article>'), 'pie')
ESC = ['alg-idea', 'alg-doble', 'alg-conj']
ok(re.findall(r'data-scene="([^"]+)"', A) == ESC and re.findall(r"OA\.scene\('([^']+)'", E) == ESC, 'escenas')
ok('\\frac{\\operatorname{sen}x}{x}' not in A.replace('dfrac', 'frac') or 'No se usa' in A, 'sen x / x: solo nombrado como no usado')
for s in ('Se usan sin demostrar las fórmulas de la suma de ángulos', 'teorema de Pitágoras', '<b>No se usa</b> el límite de'):
    ok(s in A, 'aviso de rigor: ' + s)

# ───────── 2. verificar_tex ─────────
r = subprocess.run([sys.executable, str(RAIZ/'qa'/'rigor'/'verificar_tex.py'), str(HOJA)], capture_output=True, text=True).stdout
m = re.search(r'encontradas: (\d+) · correctas: (\d+) · FALSAS: (\d+)', r)
ok(bool(m) and int(m.group(3)) == 0 and int(m.group(2)) >= 60, 'verificar_tex: igualdades falsas o pocas [%s]' % (m.group(0) if m else r[-200:]))

# ───────── 3. evaluador de fórmulas numéricas ─────────
class V:
    """número: exacto (Fraction) mientras no aparezca seno, coseno, raíz o π; si aparece, float"""
    def __init__(s, v, ex=True): s.v, s.ex = v, ex
def nv(x): return V(Fr(x))
def fl(x): return float(x.v)
def bin_(a, b, f, ff):
    if a.ex and b.ex: return V(f(a.v, b.v))
    return V(ff(fl(a), fl(b)), False)
NUM = re.compile(r'\d+(?:\{,\}\d+)?')
class P:
    def __init__(s, t): s.t = t; s.i = 0
    def sp(s):
        while s.i < len(s.t) and s.t[s.i] in ' \t': s.i += 1
    def mira(s, w): s.sp(); return s.t.startswith(w, s.i)
    def toma(s, w):
        if s.mira(w): s.i += len(w); return True
        return False
    def expr(s):
        if s.toma('-'): v = s.neg(s.term())
        else: s.toma('+'); v = s.term()
        while True:
            if s.toma('+'): v = bin_(v, s.term(), lambda a, b: a + b, lambda a, b: a + b)
            elif s.toma('-'): v = bin_(v, s.term(), lambda a, b: a - b, lambda a, b: a - b)
            else: return v
    def neg(s, v): return V(-v.v, v.ex)
    def term(s):
        v = s.fac()
        while True:
            if s.toma('\\cdot'): v = bin_(v, s.fac(), lambda a, b: a*b, lambda a, b: a*b)
            elif s.toma('/'): v = bin_(v, s.fac(), lambda a, b: a/b, lambda a, b: a/b)
            elif s.mira('(') or s.mira('\\left(') or s.mira('\\dfrac') or s.mira('\\tfrac') or s.mira('\\frac') or s.mira('\\sqrt') or s.mira('\\pi') or s.mira('\\operatorname') or s.mira('\\cos') or s.mira('\\tan'):
                v = bin_(v, s.fac(), lambda a, b: a*b, lambda a, b: a*b)   # yuxtaposición: producto
            else: return v
    def llave(s):
        s.sp(); assert s.t[s.i] == '{', 'llave'; d = 0; j = s.i
        while True:
            if s.t[j] == '{': d += 1
            elif s.t[j] == '}':
                d -= 1
                if d == 0: c = s.t[s.i + 1:j]; s.i = j + 1; return c
            j += 1
    def pot(s, v):
        while s.toma('^'):
            e = ev(s.llave()) if s.mira('{') else nv(s.t[s.i]);
            if not s.mira('{') and False: pass
            if e.ex and e.v.denominator == 1 and v.ex: v = V(v.v ** int(e.v))
            else: v = V(fl(v) ** fl(e), False)
        return v
    def trig(s, f):
        s.sp(); e = s.toma('^'); ex = None
        if e: ex = ev(s.llave())
        a = s.arg(); r = V(f(fl(a)), False)
        # valores notables exactos (para que «=» con valores notables se compare bien)
        if ex is not None: r = V(fl(r) ** fl(ex), False)
        return r
    def arg(s):
        s.sp()
        if s.mira('('): return s.fac()
        # argumento sin paréntesis: un número (con coma), quizá con π o fracción, y yuxtapuesto (2x no aparece en lo numérico)
        if s.mira('\\dfrac') or s.mira('\\tfrac') or s.mira('\\frac'): return s.fac()
        if s.mira('-'): s.toma('-'); return s.neg(s.arg())
        v = s.fac()
        if s.mira('\\pi'): s.toma('\\pi'); v = V(fl(v)*math.pi, False)
        return v
    def fac(s):
        s.sp(); t = s.t
        if s.toma('('): v = s.expr(); assert s.toma(')'), ') ' + t; return s.pot(v)
        if s.toma('\\left('): v = s.expr(); assert s.toma('\\right)'), 'right)'; return s.pot(v)
        if s.toma('|'): v = s.expr(); assert s.toma('|'); return s.pot(V(abs(v.v), v.ex))
        for w in ('\\dfrac', '\\tfrac', '\\frac'):
            if s.toma(w): a = ev(s.llave()); b = ev(s.llave()); return s.pot(bin_(a, b, lambda x, y: x/y, lambda x, y: x/y))
        if s.toma('\\sqrt'): a = ev(s.llave()); r = math.sqrt(fl(a)); ri = round(r)
        else: ri = None
        if ri is not None:
            return s.pot(V(Fr(ri), True) if a.ex and ri*ri == a.v else V(r, False))
        if s.toma('\\pi'): return s.pot(V(math.pi, False))
        if s.toma('\\operatorname{sen}'): return s.trig(math.sin)
        if s.toma('\\cos'): return s.trig(math.cos)
        if s.toma('\\tan'): return s.trig(math.tan)
        if s.toma('{'): s.i -= 1; return s.pot(ev(s.llave()))
        m = NUM.match(t, s.i)
        if m: s.i = m.end(); return s.pot(nv(m.group(0).replace('{,}', '.')))
        raise ValueError('no numérico: ' + t[s.i:s.i + 20])
def ev(t):
    p = P(t); v = p.expr(); p.sp(); assert p.i == len(p.t), 'sobra: ' + p.t[p.i:]; return v
def limpia(t):
    t = re.sub(r'\\\\(?:\[\d+pt\])?', '§', t)   # separador de filas, antes de tocar «\ »
    t = re.sub(r'\\(?:,|;|!|quad|qquad)', ' ', t).replace('\\ ', ' ').replace('\\left|', '|').replace('\\right|', '|')
    for a_, b_ in (('lt', '<'), ('gt', '>'), ('le', '≤'), ('ge', '≥'), ('ne', '≠')): t = re.sub(r'\\' + a_ + r'(?![a-zA-Z])', b_, t)
    return t
LETRAS = re.compile(r'(?<!\\)(?<![a-zA-Z\\])[a-zA-Z](?![a-zA-Z])|\\(?:varepsilon|delta|min|lim|infty)')
def numerico(t):
    u = re.sub(r'\\(?:operatorname\{sen\}|cos|tan|dfrac|tfrac|frac|sqrt|pi|cdot|left|right)', ' ', t)
    return not re.search(r'[a-zA-Z]', u) and re.search(r'\d', u)
def decs(t):
    m = re.search(r'\{,\}(\d+)\s*$', t.strip()); return len(m.group(1)) if m else 0
REVISADAS = [0]
def cadena(lados, ops, donde):
    """lados: textos; ops: '=' o '≈' entre ellos. Compara cada par de lados numéricos consecutivos (saltando los que no lo son)."""
    prev = None; op_ac = '='
    for k, l in enumerate(lados):
        l = l.strip()
        if k > 0 and ops[k - 1] == '≈': op_ac = '≈'
        if l and (l.count('(') != l.count(')') or l.count('{') != l.count('}') or '\\dfrac{0}{0}' in l or '\\tfrac{0}{0}' in l): l = ''
        if not l or not numerico(l): prev = None if k == 0 or not l else prev; op_ac = '=' if prev is None else op_ac; continue
        try: v = ev(l)
        except Exception as e: ok(False, 'no se pudo evaluar «%s» en %s: %s' % (l, donde, e)); prev = None; continue
        if prev is not None:
            REVISADAS[0] += 1
            pl, pv = prev
            if op_ac == '=':
                if v.ex and pv.ex: ok(v.v == pv.v, 'igualdad falsa: %s = %s  (%s)' % (pl, l, donde))
                else: ok(abs(fl(v) - fl(pv)) < 1e-9, 'igualdad falsa: %s = %s  (%s)' % (pl, l, donde))
            else:   # ≈: el lado escrito con decimales es el redondeo del otro
                d = decs(l); tol = 0.5*10**-d + 1e-12
                ok(abs(fl(v) - fl(pv)) <= tol, 'aproximación falsa: %s ≈ %s  (%s; %d decimales)' % (pl, l, donde, d))
        prev = (l, v); op_ac = '='
def revisa(t, donde):
    t = limpia(t)
    t = re.sub(r'\\text\{[^{}]*\}', ' ¦ ', t)
    filas = re.sub(r'\\(?:begin|end)\{aligned\}', '', t).split('§')
    ant = None
    for f in filas:
        f = f.replace('&', ' ')
        for seg in re.split(r'¦|:|;|(?<!\{),(?!\})|≤|≥|<|>|≠|\\lim_\{[^{}]*\}', f):
            seg = seg.strip()
            if not seg: continue
            if seg[0] in '=' or seg.startswith('\\approx'):
                if ant is None: continue
                seg = ant + ' ' + seg
            partes = re.split(r'(=|\\approx)', seg)
            lados = partes[0::2]; ops = ['≈' if o == '\\approx' else '=' for o in partes[1::2]]
            cadena(lados, ops, donde)
            ant = lados[-1].strip() if lados[-1].strip() else None
FORM = re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', A, re.S)
for a, b in FORM: revisa(a or b, 'hoja')
nh = REVISADAS[0]; ok(nh >= 120, 'muy pocas comparaciones en la hoja: %d' % nh)

# ───────── lecturas reales de las escenas (node) ─────────
JS = ''.join((PARTES/f).read_text(encoding='utf-8') for f in ('_txt.js', '_det.js', '_lim.js', '_prop.js', '_alg1.js'))
stub = "var OA={s:{},scene:function(n,d){this.s[n]=d;}}; var KS={}; " + JS + "\nvar _a1E=a1Escena; a1Escena=function(K){KS[K.clave]=K; return _a1E(K);};\n" + E + \
  "\nvar out={}; Object.keys(OA.s).forEach(function(n){var d=OA.s[n], k=KS[n.replace('alg-','')]; out[n]={read:d.readout({paso:7})[0][1], steps:[1,2,3,4,5,6,7].map(function(p){return d.readout({paso:p})[0][1];}), cap:[1,2,3,4,5,6,7].map(function(p){return d.caption({paso:p});}), K:{a:k.a,L:k.L,XV:k.XV,pd:k.pd,pi:k.pi,tex:k.tex,fn:[k.fn(k.XV)],fd:[k.fd(k.XV)],fg:k.pd.map(k.fg),yt:k.yt,ytx:k.ytx||null,R:k.R,ht:k.ht,preg:k.preg,resp:k.resp}, labels:d.labels};}); console.log(JSON.stringify(out));"
res = subprocess.run(['node', '-e', stub], capture_output=True, text=True)
ok(res.returncode == 0, 'node: ' + res.stderr[-300:])
SC = json.loads(res.stdout) if res.returncode == 0 else {}
for n, d in SC.items():
    antes = REVISADAS[0]; revisa(d['read'], 'lectura ' + n); ok(REVISADAS[0] - antes >= 12, 'pocas comparaciones en ' + n)
    for c in d['cap']: ok(not re.search(r'[0-9=+/]', re.sub(r'^Paso \d\. ', '', c)), 'frase del paso con expresión en texto plano (%s): %s' % (n, c))
    for l in d['labels']: revisa(l[1], 'rótulo ' + n)
nl = REVISADAS[0] - nh

# ───────── 4. «la calculadora da» y la tabla ─────────
s, c = math.sin, math.cos
F = {'f1': lambda x: c(x)**2/(1 - s(x)), 'g': lambda x: s(2*x)/s(x), 'h': lambda x: (1 - c(x))/s(x)**2, 'q': lambda x: math.tan(x)/s(x),
     'c': lambda x: (0.8*(1 - c(x)))/(0.8*s(x)), 'fi': lambda x: s(x)**2/(1 - c(x))}
def cerca(v, t): d = decs(t); return abs(v - float(t.replace('{,}', '.'))) <= 0.5*10**-d + 1e-12
CALC = [('f1', '1{,}5', '1{,}997'), ('f1', '1{,}65', '1{,}997'), ('g', '0{,}1', '1{,}990'), ('g', '-0{,}1', '1{,}990'), ('h', '0{,}1', '0{,}501'), ('h', '-0{,}1', '0{,}501'), ('q', '0{,}1', '1{,}005'), ('c', '0{,}1', '0{,}050')]
for fn, x, y in CALC:
    ok(cerca(F[fn](float(x.replace('{,}', '.'))), y), 'calculadora: %s(%s) ≈ %s' % (fn, x, y))
for nom, x, y in (('m', '1{,}5', '1{,}997'), ('m', '1{,}65', '1{,}997'), ('d', '0{,}1', '1{,}990'), ('h', '0{,}1', '0{,}501'), ('q', '0{,}1', '1{,}005'), ('c', '0{,}1', '0{,}050')):
    ok('%s(%s)\\approx %s' % (nom, x, y) in A, 'falta en la hoja: %s(%s) ≈ %s' % (nom, x, y))
ok(cerca(s(3.1)**2/(1 + c(3.1)), '1{,}999') and '{1+\\cos 3{,}1}\\approx 1{,}999' in A, 'ejercicio A c')
ok(cerca(c(2*0.8)/(c(0.8) - s(0.8)), '1{,}414') and 'en \\(0{,}8\\): \\(\\approx 1{,}414\\)' in A, 'ejercicio B a, cociente en 0,8')
ok(cerca(s(0.2)/math.tan(0.1), '1{,}980') and 'cociente original \\(\\approx 1{,}980\\)' in A, 'ejercicio B b, cociente en 0,1')
for x, y, dd in (('1', '1{,}540', '0{,}46'), ('0{,}5', '1{,}878', '0{,}122'), ('0{,}1', '1{,}995', '0{,}005'), ('0{,}05', '1{,}999', '0{,}001')):
    xv = float(x.replace('{,}', '.'))
    fila = '<tr><td>\\(%s\\) y \\(-%s\\)</td><td>\\(\\approx %s\\)</td><td>\\(2-%s=%s\\)</td></tr>' % (x, x, y, y, dd)
    ok(fila in A, 'tabla: fila ' + x)
    ok(cerca(F['fi'](xv), y) and cerca(F['fi'](-xv), y), 'tabla: f(%s)' % x)
    ok(2 - Fr(y.replace('{,}', '.')) == Fr(dd.replace('{,}', '.')), 'tabla: distancia ' + x)

# ───────── 5. identidades, simplificaciones, ceros y límites ─────────
R = [k/97 for k in range(-700, 701)]
for x in R:
    ok(abs(s(x)**2 + c(x)**2 - 1) < 1e-12, 'pitagórica %s' % x)
    ok(abs(s(x)**2 - (1 - c(x))*(1 + c(x))) < 1e-12, 'sen² factorizado %s' % x)
    ok(abs(c(x)**2 - (1 - s(x))*(1 + s(x))) < 1e-12, 'cos² factorizado %s' % x)
    ok(abs(s(2*x) - 2*s(x)*c(x)) < 1e-12, 'sen 2x %s' % x)
    ok(abs(c(2*x) - (c(x)**2 - s(x)**2)) < 1e-12 and abs(c(2*x) - (c(x) - s(x))*(c(x) + s(x))) < 1e-12, 'cos 2x %s' % x)
    for a_ in (-1.3, 0.4, 2.2):
        ok(abs(s(a_ + x) - (s(a_)*c(x) + c(a_)*s(x))) < 1e-12 and abs(c(a_ + x) - (c(a_)*c(x) - s(a_)*s(x))) < 1e-12, 'fórmulas de la suma (solo comprobación)')
for p in range(-6, 7):
    for q in [Fr(k, 3) for k in range(-9, 10)]:
        ok((p - q)*(p + q) == p*p - q*q, 'diferencia de cuadrados')
ok((5 - 3)*(5 + 3) == 16 == 5**2 - 3**2, 'diferencia de cuadrados con números')
# simplificaciones: (función original, simplificada, a, límite, intervalo donde el factor no vale 0 salvo en a)
PI = math.pi
SIMP = [('idea', lambda x: s(x)**2/(1 - c(x)), lambda x: 1 + c(x), 0, 2, 2*PI),
        ('ej1', lambda x: c(x)**2/(1 - s(x)), lambda x: 1 + s(x), PI/2, 2, 2*PI),
        ('ej2', lambda x: s(2*x)/s(x), lambda x: 2*c(x), 0, 2, PI),
        ('ej3', lambda x: (1 - c(x))/s(x)**2, lambda x: 1/(1 + c(x)), 0, 0.5, PI),
        ('ej4', lambda x: math.tan(x)/s(x), lambda x: 1/c(x), 0, 1, PI/2),
        ('A a', lambda x: s(x)**2/(1 + c(x)), lambda x: 1 - c(x), PI, 2, 2*PI),
        ('A b', lambda x: (c(x)**2 - 1)/s(x), lambda x: -s(x), 0, 0, PI),
        ('B a', lambda x: c(2*x)/(c(x) - s(x)), lambda x: c(x) + s(x), PI/4, math.sqrt(2), PI/4),
        ('B b', lambda x: s(2*x)/math.tan(x), lambda x: 2*c(x)*c(x), 0, 2, PI/2),
        ('C', lambda x: 0.8*(1 - c(x))/(0.8*s(x)), lambda x: s(x)/(1 + c(x)), 0, 0, PI/2)]
for nom, f, g, a, L, r in SIMP:
    for k in range(1, 400):
        h = r*k/400*0.999
        for x in (a + h, a - h):
            ok(abs(f(x) - g(x)) < 1e-9*max(1, abs(g(x))), 'simplificación %s en %s' % (nom, x))
    ok(abs(g(a) - L) < 1e-12, 'límite %s: simplificada en a' % nom)
    for k in range(2, 6): ok(abs(f(a + 10**-k) - L) < 10**(1 - k) and abs(f(a - 10**-k) - L) < 10**(1 - k), 'límite %s: valores cerca' % nom)
# los factores: valen 0 en a (valores notables) y no en el intervalo de la tabla
FAC = [('1-cos', lambda x: 1 - c(x), 0, 2*PI), ('1+cos', lambda x: 1 + c(x), PI, 2*PI), ('1-sen', lambda x: 1 - s(x), PI/2, 2*PI), ('sen', s, 0, PI), ('cos-sen (0, π/2)', lambda x: c(x) - s(x), PI/4, PI/4)]
for nom, f, a, r in FAC:
    ok(abs(f(a)) < 1e-12, 'factor %s vale 0 en a' % nom)
    mn = min(abs(f(a + t*r*k/4000)) for k in range(1, 4000) for t in (1, -1))
    ok(mn > 0, 'factor %s se anula en el intervalo' % nom)
ok(min(abs(c(x)) for x in [k/1000*(PI/2)*0.9999 for k in range(-1000, 1001)]) > 0, 'cos no vale 0 si |x| < π/2')
ok(min(abs(1 + c(x)) for x in [k/1000*PI*0.9999 for k in range(-1000, 1001)]) > 0, '1 + cos no vale 0 si |x| < π')
# demostración del recuadro «funciones iguales cerca de a»: caso numérico (ε, δ1, r, δ) en una rejilla
for eps in (Fr(1, 10), Fr(1, 100), Fr(1, 1000)):
    d1 = eps/2   # |1 + cos x − 2| = 1 − cos x ≤ x²/2 < ε si |x| < √(2ε); δ1 = ε/2 ≤ √(2ε) para ε ≤ 1 (solo para la rejilla)
    rr = 2*PI; dl = min(float(d1), rr)
    ok(all(abs(F['fi'](x) - 2) < float(eps) for x in [dl*k/500 for k in range(-499, 500) if k]), 'ε-δ en rejilla, ε = %s' % eps)

# ───────── 6. lo que dibuja cada escena ─────────
def num(t): return Fr(t.replace('{,}', '.'))
for n, d in SC.items():
    K = d['K']; rd = d['read']
    ok(K['pd'] == [-z for z in K['pi']], 'puntos simétricos ' + n)
    for z in K['pd']:
        zt = ('%g' % z).replace('.', '{,}')
        ok(('x=%s:' % zt) in rd.replace('\\ ', ''), 'la lectura trae x = %s (%s)' % (zt, n))
    xv = ('%g' % K['XV']).replace('.', '{,}')
    ok(('x=%s' % xv) in rd, 'la vertical de la lectura (%s): x = %s' % (n, xv))
    mv = re.search(r'\\dfrac\{(-?[\d{},]+)\}\{(-?[\d{},]+)\}(\\approx|=)\s*(-?[\d{},]+)', K['tex']['vf'])
    ok(bool(mv), 'rótulo del punto burdeo con su división (%s)' % n)
    if mv:
        q = num(mv.group(1))/num(mv.group(2)); dd = decs(mv.group(4)); w = num(mv.group(4))
        ok(abs(q - w) <= Fr(1, 2*10**dd), 'rótulo burdeo: división (%s)' % n)
        ok(('\\dfrac{%s}{%s}' % (mv.group(1), mv.group(2))) in rd, 'rótulo burdeo con los mismos datos que la lectura (%s)' % n)
        ok(abs(float(w) - K['fn'][0]/K['fd'][0]) < 0.02, 'el punto dibujado está a la altura del rótulo (%s)' % n)
        ok(cerca(K['fn'][0], mv.group(1)) and cerca(K['fd'][0], mv.group(2)), 'datos redondeados de la vertical (%s)' % n)
    ok(abs(K['L'] - {'alg-idea': 2, 'alg-doble': 2, 'alg-conj': 0.5}[n]) < 1e-12, 'límite dibujado ' + n)
ok(len(SC) == 3, 'tres escenas leídas')

# ───────── 7. v002: defectos de la revisión de la v001 ─────────
COND = {'alg-idea': '0<|x|<2\\pi', 'alg-doble': '0<|x|<\\pi', 'alg-conj': '0<|x|<\\pi'}
for n, d in SC.items():
    K = d['K']; R5 = K['R'][4]; R6 = K['R'][5]; R7 = K['R'][6]; R4 = K['R'][3]
    ok('(x\\ne 0)' not in R5, 'R1-1..3: condición general «x ≠ 0» en el paso 5 (%s)' % n)
    ok(R5.count(COND[n]) >= 2, 'R1-1..3: condición exacta %s en el paso 5 (%s)' % (COND[n], n))
    ok(COND[n] in R7, 'paso 7: «misma función» con su intervalo (%s)' % n)
    ok('\\tfrac' not in json.dumps(d['labels']), 'R3-6: fracción chica (tfrac) en un rótulo del lienzo (%s)' % n)
    ok(all(l[1] not in ('\\lim_{x\\to 0}f(x)=2',) for l in d['labels']) and any(l[0] == 'LM' for l in d['labels']), 'R3-3: rótulo del límite LM (%s)' % n)
    ok(any(l[0] == 'VN' for l in d['labels']) and any(l[0] == 'VD' for l in d['labels']), 'R3-4: rótulos de las alturas azul y verde (%s)' % n)
    vn = re.search(r'(-?\d+\{,\}\d+)$', K['tex']['vn']).group(1); vd = re.search(r'(-?\d+\{,\}\d+)$', K['tex']['vd']).group(1)
    ok(cerca(K['fn'][0], vn) and cerca(K['fd'][0], vd), 'R3-4: rótulos de altura = valores reales redondeados (%s)' % n)
    ok(vn in R4 and vd in R4, 'R3-4: los rótulos de altura son los de la cuenta del paso 4 (%s)' % n)
    ok(K['L'] not in K['yt'], 'v003 R3-1: la altura del hueco ya no va en el eje vertical (%s)' % n)
    ok('hueco' in K['tex']['hu'] and ('2' in K['tex']['hu'] or '1/2' in K['tex']['hu']), 'v003 R3-1: el rótulo del hueco lleva sus coordenadas (%s)' % n)
    ok('\\text{suma: }1+0{,}54' not in R4 and '\\cos(-2{,}5)' not in R4, 'R2-1: nada adelantado en el paso 4 (%s)' % n)
    for z in K['pd']:
        zt = ('%g' % z).replace('.', '{,}'); ok(('x=%s:' % zt) in R6.replace('\\ ', ''), 'R3-10: el punto x = %s está en la cuenta del paso 6 (%s)' % (zt, n))
    for c in d['cap']:
        ok('origen' not in c, 'R2-7: «origen» en la frase de un paso (%s): %s' % (n, c))
    ok('vertical de x igual a' in d['cap'][3], 'R3-12: la frase del paso 4 dice qué vertical (%s)' % n)
    for st in d['steps']: ok(st.count('\\\\') + 1 <= 70, 'cuenta acumulada razonable (%s)' % n)
ok('\\text{producto: }2\\cdot 0=0' in SC['alg-doble']['K']['R'][0] and '\\operatorname{sen}(2\\cdot 0)' in SC['alg-doble']['K']['R'][0], 'R2-8: sen(2·0) = sen 0 en el paso 1 de alg-doble')
ok('\\text{menos por menos:}' in SC['alg-conj']['K']['R'][3] and '1-(-0{,}42)=1+0{,}42' in SC['alg-conj']['K']['R'][3], 'R2-9: menos por menos en el paso 4 de alg-conj')
ok('h(x)=\\dfrac{\\operatorname{sen}^{2}x}{\\operatorname{sen}^{2}x\\,(1+\\cos x)}' in SC['alg-conj']['K']['R'][4] and '1+\\cos x\\ne 0' in SC['alg-conj']['K']['R'][4], 'R2-10: amplificar con su condición y la fracción antes de simplificar (alg-conj)')
# ───────── 8. v003: defectos de la revisión de la v002 ─────────
for n, d in SC.items():
    K = d['K']; R6 = K['R'][5]; ids = [l[0] for l in d['labels']]; lab = {l[0]: l[1] for l in d['labels']}
    ok('\\text{alturas con }' in R6 and '(paso 5' in R6, 'R2-1: el paso 6 dice con qué función se calculan las alturas (%s)' % n)
    for i, z in enumerate(K['pd']):
        for lado, zz in (('HD', z), ('HI', -z)):
            if abs(zz - K['XV']) < 1e-9: ok(lado + str(i) not in ids, 'el punto en la vertical del paso 4 no repite su altura (%s)' % n); continue
            ok(lado + str(i) in ids, 'R3-2: el punto x = %s lleva su altura (%s)' % (zz, n))
            if lado + str(i) in ids:
                t = re.search(r'(-?\d+\{,\}\d+)$', lab[lado + str(i)]).group(1)
                ok(cerca(K['fg'][i], t), 'R3-2: altura rotulada = valor real redondeado, x = %s (%s)' % (zz, n))
                ok(t in R6, 'R3-2: la altura rotulada está en la cuenta del paso 6, x = %s (%s)' % (zz, n))
    ok(all(K['preg'] in c for c in d['cap']) and 'Respuesta' in d['cap'][6] and all('Respuesta' not in c for c in d['cap'][:6]), 'R3-3: pregunta en cada frase y respuesta en el paso 7 (%s)' % n)
    ok('suma: }1+(-' not in R6 and '0{,}416' not in R6, 'R2-2 / R1-6: sin «suma» para sumar un negativo y sin tercer decimal (%s)' % n)
ok('h(2)=h(-2)\\approx 1{,}71' in SC['alg-conj']['K']['R'][5], 'R1-6: en alg-conj, x = 2 toma la altura del paso 4 por reflejo')
for k, t in [('R1-1', 'Su <b>radio</b> (lo que se aleja de \\(a\\) hacia cada lado)'), ('R1-2', 'crecen sin tope en valor absoluto'), ('R1-3', 'distancia del valor redondeado a \\(2\\)'),
             ('R1-4', 'El punto burdeo está a la altura \\(\\approx -1{,}6\\)'), ('R1-5', 'que no es }0\\text{ si }0\\lt x\\lt\\tfrac{\\pi}{2}\\text{ y }x\\ne\\tfrac{\\pi}{4}'),
             ('R1-7', '\\dfrac{3}{4}-\\dfrac{1}{4}=\\dfrac{2}{4}'), ('R1-7', '\\cos\\dfrac{\\pi}{3}=\\dfrac{1}{2}'), ('R1-8', 'Dos fracciones de igual denominador se suman o se restan'),
             ('R1-9', '\\(|u|^{2}=u^{2}\\) para todo número'), ('R1-10', '\\(\\operatorname{sen}\\pi=0\\), \\(\\cos\\pi=-1\\)'),
             ('R2-4', '\\approx 1{,}54\\) (el signo \\(\\approx\\) se lee'), ('R2-5', 'un <b>intervalo abierto</b> que contiene a \\(a\\) (todos los números'),
             ('R2-6', '<b>teorema del sándwich</b> (si una función'), ('R2-7', '<b>perpendicular</b> bajada desde el borde (la recta que forma un ángulo recto'), ('R2-7', '<b>con signo</b> (positiva'),
             ('R2-8', 'un ángulo mide tantos radianes como el largo del arco'), ('R2-11', 'restar una suma es restar cada término'),
             ('R2-12', '\\text{producto: }2\\cdot\\dfrac{1}{2}=\\dfrac{2}{2}'), ('R2-12', 'Menos por menos: \\(1-(-0{,}999)=1+0{,}999\\)'), ('R2-12', '\\sqrt{2}\\cdot\\sqrt{2}=2,\\ 2\\cdot 2=4'),
             ('R2-13', 'Sea \\(m(x)='), ('R2-13', 'Sea \\(d(x)='), ('R2-14', '<li><b>Cociente:</b> \\(c(x)='), ('R3-4', '{margin-top:14px}')]:
    ok(t in A, '%s: falta en la hoja: %s' % (k, t[:70]))
ok('se toma de la figura' not in A and 'su ancho es' not in A, 'R2-9 / R1-1: frases retiradas')
ok('2-1{,}999=0{,}001' in A, 'tabla: distancia del valor redondeado')
TXTS = [
 ('R1-4', '<b>Acortamiento de la sombra:</b> \\(r(x)=0{,}8-0{,}8\\cos x'), ('R1-4', 'siempre está a \\(0{,}8\\) metros de ella'), ('R1-4 sin «retrocede»', None),
 ('R1-5', 'Se usa sin demostrar, solo en el ejercicio C,'), ('R1-6', 'que vale lo mismo para todo \\(x\\ne a\\) de un intervalo abierto que contiene a \\(a\\)'),
 ('R2-2', '<h3>La función de la animación, simplificada</h3>'), ('R2-3', '\\(x=\\dfrac{3\\pi}{2}+2k\\pi\\)'), ('R2-3 anchos', 'es la distancia de \\(a\\) al cero más cercano'),
 ('R2-4', '\\sqrt{3}\\cdot\\sqrt{3}=3'), ('R2-4 lectura', '\\(\\sqrt{3}\\), «raíz cuadrada de \\(3\\)»'), ('R2-6 B', 'cerca de \\(\\dfrac{\\pi}{4}\\approx 0{,}785\\)'),
 ('R2-6 B', 'que es el punto de \\(\\dfrac{\\pi}{4}\\)'), ('R2-6 B', '\\cos\\dfrac{\\pi}{4}+\\operatorname{sen}\\dfrac{\\pi}{4}\\\\ &\\quad\\text{sustitución directa}'),
 ('R2-11', '\\cos^{2}x-1=1-\\operatorname{sen}^{2}x-1'), ('R2-12', '\\quad\\text{cuadrado (parte 2): }\\left(\\dfrac{\\sqrt{3}}{2}\\right)^{2}=\\dfrac{3}{4}'),
 ('R2-13', 'Entonces \\(q(x)=\\dfrac{1}{\\cos x}\\) si \\(0\\lt |x|\\lt\\dfrac{\\pi}{2}\\)'), ('R2-14', 'Un <b>factor</b> es'), ('R2-14', 'o <b>amplificar</b> (multiplicar arriba y abajo'),
 ('R2-15', '\\(\\ne\\) se lee «distinto de»; \\(\\lt\\) se lee «menor que»'), ('R2-16', 'el signo \\(\\approx\\) se lee «aproximadamente igual a»: avisa'),
 ('R2-17', 'existe \\(\\delta\\gt 0\\) (\\(\\delta\\) se lee «delta»'), ('R2-18', '<b>segmentada</b> (dibujada con trazos cortados)'), ('R2-18', '<b>pie de la vertical</b> (el punto'),
 ('R2-19', '<h3>El camino, en tres pasos</h3>'), ('R2-19', '<h3>La función de la animación y la pregunta</h3>'), ('R2-21', 'Si el denominador da \\(0\\) y el numerador no, este método no sirve')]
for k, t in TXTS:
    if t: ok(t in A, '%s: falta en la hoja: %s' % (k, t[:60]))
ok('retrocede' not in A and 'todo lugar' not in A and 'el lugar es' not in A, 'R1-4 / R2-18: «retrocede» o «lugar» en la hoja')
ok('(definición del seno y del coseno con radio' not in A, 'R1-5: «definición» con radio 0,8')

print('L31 H01: %d comprobaciones (%d comparaciones de fórmulas en la hoja, %d en lecturas y rótulos de las escenas), %d errores' % (N[0], nh, nl, len(err)))
for e in err[:60]: print('  ERROR', e)
sys.exit(1 if err else 0)

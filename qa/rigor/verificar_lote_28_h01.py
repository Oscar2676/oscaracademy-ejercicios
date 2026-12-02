#!/usr/bin/env python3
"""Verificador propio de L28 H01 «Determinante de segundo orden» v011 (corrida del 2-dic-2026; v011 tras las tres revisiones nuevas de v010). Aritmética exacta (fractions; sin sympy).
Tres caminos:
 (1) cada fila de cada bloque «aligned» de la hoja y cada fórmula suelta se lee del archivo y se evalúa (evaluador de TeX con fracciones;
     las raíces no exactas y los senos de 45° con tolerancia 1e-12): cada «= …» de una fila tiene que valer lo mismo que la anterior;
     las letras se prueban en varios entornos (al azar, o los datos que el bloque declara, o los de una ecuación);
 (2) las lecturas de las ocho escenas, las frases y los rótulos se obtienen ejecutando las escenas con node, en cada paso y en una rejilla
     de posiciones de det2-vivo (y en 2001 instantes de su reproducción), y se evalúan igual;
 (3) las mismas cuentas, rehechas a mano aquí por otro camino (fórmula del cordón para las áreas, producto punto y proyección, rejillas de enteros).
Uso: python3 qa/rigor/verificar_lote_28_h01.py   (0 errores: código de salida 0)."""
import re, os, sys, json, math, random, itertools, subprocess
from fractions import Fraction as Fr
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
P = R + '/taller/src/l28/partes/'
H = open(os.environ.get('H01_ART', P + '01.art.html'), encoding='utf-8').read()   # H01_ART: otra copia, para la prueba de errores sembrados
S = open(P + '01.scene.js', encoding='utf-8').read()
ERR = []; N = [0, 0, 0]   # comprobaciones, igualdades leídas, filas que no se pudieron evaluar
def ok(c, m):
    N[0] += 1
    if not c: ERR.append(m)

# ---------- (1) evaluador de TeX ----------
class NoEv(Exception): pass
SEN = {0: Fr(0), 90: Fr(1), 180: Fr(0), 45: 1/math.sqrt(2), 135: 1/math.sqrt(2)}
COS = {0: Fr(1), 90: Fr(0), 180: Fr(-1), 45: 1/math.sqrt(2), 135: -1/math.sqrt(2)}
def raiz(x):
    if isinstance(x, Fr) and x >= 0:
        n, d = math.isqrt(x.numerator), math.isqrt(x.denominator)
        if n*n == x.numerator and d*d == x.denominator: return Fr(n, d)
    if x < 0: raise NoEv()
    return math.sqrt(float(x))
def igual(a, b):
    if isinstance(a, tuple) or isinstance(b, tuple):
        return isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and all(igual(x, y) for x, y in zip(a, b))
    if isinstance(a, Fr) and isinstance(b, Fr): return a == b
    return abs(float(a) - float(b)) < 1e-9
def ev(s, env):
    s = s.replace('✓', ' ')
    for q in ('\\left', '\\right', '\\big', '\\Big', '\\,', '\\;', '\\!', '\\qquad', '\\quad', '\\small', '\\displaystyle'): s = s.replace(q, ' ')
    s = s.replace('\\ ', ' ').replace('{,}', '.').strip()
    s = re.sub(r'\{(-[0-9.]+)\}', r'(\1)', s)   # v011: «{-0,70}» (menos pegado al número)
    s = re.sub(r'\\text\{\s*m\}\^\{2\}', '', s)   # unidad «m²»
    if not s: raise NoEv()
    # pares ordenados (x, y): se evalúan coordenada a coordenada
    m = re.fullmatch(r'\((.*)\)', s)
    if m and ',' in m.group(1):
        prof, partes, cur = 0, [], ''
        for ch in m.group(1):
            if ch in '({': prof += 1
            if ch in ')}': prof -= 1
            if ch == ',' and prof == 0: partes.append(cur); cur = ''
            else: cur += ch
        partes.append(cur)
        if len(partes) == 2: return tuple(ev(p, env) for p in partes)
    val = []
    def g(x): val.append(x); return ' §%d§ ' % (len(val) - 1)
    def mat(mm):
        f = [[ev(c, env) for c in fi.split('&')] for fi in mm.group(1).split('\\\\')]
        if len(f) == 2 and all(len(x) == 2 for x in f): return g(f[0][0]*f[1][1] - f[0][1]*f[1][0])
        raise NoEv()
    s = re.sub(r'\\begin\{vmatrix\}(.*?)\\end\{vmatrix\}', mat, s)
    # v010: raíces y fracciones, de afuera hacia adentro (el argumento se evalúa entero, así una raíz dentro de una fracción, o una fracción dentro de una raíz, se evalúa bien)
    AN = r'((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)'
    def rf(mm):
        if mm.group(1) is not None: return g(raiz(ev(mm.group(1), env)))
        return g(div(ev(mm.group(2), env), ev(mm.group(3), env)))
    for _ in range(4):
        s = re.sub(r'\\sqrt\{' + AN + r'\}|\\[dt]?frac\{' + AN + r'\}\{' + AN + r'\}', rf, s)
    s = re.sub(r'\\operatorname\{sen\}\s*\(?(\d+)\^\\circ\)?', lambda mm: g(SEN[int(mm.group(1))]), s)
    s = re.sub(r'\\cos\s*(\d+)\^\\circ', lambda mm: g(COS[int(mm.group(1))]), s)
    s = s.replace('^\\circ', '')
    s = re.sub(r'\|([^|]+)\|', lambda mm: g(abs(ev(mm.group(1), env))), s)
    s = s.replace('\\cdot', '*').replace(':', '/')
    s = re.sub(r'\^\{(\d+)\}', r' ^\1 ', s); s = re.sub(r'\^(\d)', r' ^\1 ', s)
    if '\\' in s or '{' in s or '}' in s or '&' in s: raise NoEv()
    tok = re.findall(r'§\d+§|\^\d+|\d+(?:\.\d+)?|[a-z]|[-+*/()]', s)
    if ''.join(tok) != s.replace(' ', ''): raise NoEv()
    out = []; prev = None
    for tk in tok:
        if tk[0] == '§': cur = 'V'; py = '_v[%s]' % tk[1:-1]
        elif tk[0] == '^': cur = 'P'; py = '**%s' % tk[1:]
        elif tk[0].isdigit(): cur = 'V'; py = "Fr('%s')" % tk
        elif tk.isalpha():
            if tk not in env: raise NoEv()
            cur = 'V'; py = "_e['%s']" % tk
        else: cur = tk if tk in '()' else 'O'; py = tk
        if prev in ('V', ')', 'P') and cur in ('V', '('): out.append('*')
        out.append(py); prev = cur
    try: return eval(''.join(out), {'Fr': Fr, '_v': val, '_e': env, '__builtins__': {}})
    except NoEv: raise
    except Exception: raise NoEv()
def div(a, b):
    if (isinstance(b, Fr) and b == 0) or (not isinstance(b, Fr) and abs(b) < 1e-15): raise NoEv()
    return a/b

random.seed(2812)
RAND = [dict((ch, Fr(random.choice([-7, -5, -3, -2, 2, 3, 5, 7, 11]), random.choice([1, 2, 3]))) for ch in 'abcdkmpqx') for _ in range(4)]
def con(**kw): return [dict(RAND[0], **{k: Fr(v) for k, v in kw.items()})]
CAND = [('azar', RAND), ('encabezado', con(a=3, b=1, c=1, d=2)), ('diagonales', con(a=3, b=5, c=2, d=4)),
        ('ad=bc, a≠0', con(a=2, b=3, c=4, d=6, k=Fr(3, 2))), ('a=0, c≠0', con(a=0, b=0, c=2, d=5, k=Fr(5, 2))),
        ('v=ku', con(a=2, c=3, k=5, b=10, d=15)), ('u=kv', con(b=2, d=3, k=5, a=10, c=15)), ('v=(−1,3)', con(a=3, b=-1, c=1, d=3)), ('v=(−2,1)', con(a=3, b=-2, c=1, d=1)), ('v=(6,2)', con(a=3, b=6, c=1, d=2)), ('v=(−3,−1)', con(a=3, b=-3, c=1, d=-1)), ('v=(0,0)', con(a=3, b=0, c=1, d=0)),
        ('detención 1', con(b=Fr(-21, 10), d=Fr(-7, 10))), ('detención 2', con(b=Fr(21, 10), d=Fr(7, 10))), ('ejemplo 3', con(a=6, b=9, c=4, d=6, k=Fr(3, 2))), ('x=3', con(x=3)), ('x=−2', con(x=-2)), ('k=6', con(k=6)), ('k=−6', con(k=-6)), ('m=6', con(m=6)), ('m=−6', con(m=-6)), ('p=−3, q=2', con(p=-3, q=2))]

def cadena(txt, envs, cur):
    """txt: «A = B = C» (puede empezar con «=»); devuelve los valores finales o None; cuenta las desigualdades en fallas[0]"""
    fallas = 0; leidas = 0
    partes = txt.split('=')
    for i, pz in enumerate(partes):
        if i == 0 and not pz.strip(): continue
        pz = re.sub(r'(\\ )?\\text\{\s*m\}\^\{2\}', '', pz)   # unidad «m²»
        pz = re.sub(r'\\text\{[^{}]*\}\s*(?=\S)', '', pz) if re.sub(r'\\text\{[^{}]*\}', '', pz).strip() else pz   # «\text{queda: } 12-7»: se evalúa lo que sigue al texto
        try: vs = [ev(pz, e) for e in envs]
        except NoEv: cur = None; continue
        if cur is not None:
            leidas += 1
            if not all(igual(a, b) for a, b in zip(vs, cur)): fallas += 1
        cur = vs
    return cur, fallas, leidas
def notas(t):
    """igualdades dentro de las notas (fuera de \\text{…})"""
    t = t.strip(); m_ = re.match(r'^&?\s*(?:\\ \\ )?\{\\small(.*)\}$', t, re.S)   # v010: se quita el envoltorio «{\small …}» de la nota, para que también se evalúen las fórmulas que van después de un texto
    if m_: t = m_.group(1)
    t = re.sub(r'\\text\{[^{}]*\}', ' ; ', t)
    return [p for p in t.split(';') if '=' in p]
def filas_de_bloque(b):
    """filas principales y notas de un bloque «aligned» de la hoja"""
    out = []
    for f in [x for y in b.split('\\\\[6pt]') for x in re.split(r'\\\\\s+(?=\\text\{)', y)]:   # filas separadas por «\\[6pt]» o por «\\» seguido de un nombre
        sub = f.split('\\\\[-2pt]')
        out.append((sub[0], [s_.strip() for s_ in sub[1:]]))
    return out
def limpia(t): return re.sub(r'\\\\\s*', ' ', t).replace('&', ' ')
DEP = os.environ.get('DEP')
CD = dict(CAND)
DISPARA = [('encabezado', r'a=3\\?,?\\? ?b=1|ad&=3\\cdot 2'), ('diagonales', r'b=5'), ('a=0, c≠0', r'0\\cdot d&=bc|k&=\\dfrac\{d\}\{c\}|k\\,\(0,c\)'), ('ad=bc, a≠0', r'^ad-bc&=0|^k&=\\dfrac\{b\}\{a\}|^ad&=bc\\\\'),
    ('v=ku', r'kac|\(ka,kc\)'), ('v=(−2,1)', r'b=-2'), ('u=kv', r'kbd'), ('v=(−1,3)', r'b=-1'), ('v=(6,2)', r'b=6'), ('v=(−3,−1)', r'b=-3'), ('v=(0,0)', r'b=0,'), ('detención 1', r'-0\{,\}7'), ('detención 2', r'3\\cdot 0\{,\}7'), ('ejemplo 3', r'\\dfrac\{9\}\{6\}'),
    ('x=3', r'^x-3&=0'), ('x=−2', r'^x\+2&=0'), ('k=6', r'^k\^\{2\}-36&=0|^k-6&=0'), ('k=−6', r'^k\+6&=0'), ('m=6', r'^m\^\{2\}-36&=0|^m-6&=0'), ('m=−6', r'^m\+6&=0'), ('p=−3, q=2', r'^x\+p&=x\+\(-3\)')]   # v010: despejes de ecuaciones escritos como cuentas alineadas
def cands_de(texto):
    """los datos al azar y, además, los entornos que el bloque declara (datos reemplazados, ecuación que se despeja)"""
    return [CAND[0]] + [(n, CD[n]) for n, rx in DISPARA if re.search(rx, texto)]
def prueba_bloque(filas, donde):
    """prueba el bloque con los datos al azar y con los que el bloque declara; vale el primero sin fallas"""
    for nombre, envs in cands_de(donde):
        cur = None; f_tot = 0; l_tot = 0; nev = 0
        for ppal, nts in filas:
            t = limpia(ppal).strip()
            if not t.startswith('='):
                izq = t.split('=')[0]; cur = None
            r_, f_, l_ = cadena(t, envs, cur); cur = r_; f_tot += f_; l_tot += l_
            if r_ is None and '=' in t: nev += 1
            for nt in nts:
                for pz in notas(nt):
                    r2, f2, l2 = cadena(pz, envs, None); f_tot += f2; l_tot += l2
        if f_tot == 0: return nombre, l_tot, nev
    return None, l_tot, nev

bloques = re.findall(r'\\\[\\begin\{aligned\}(.*?)\\end\{aligned\}\\\]', H, re.S)
usados = {}
for b in bloques:
    nombre, l_, nev = prueba_bloque(filas_de_bloque(b), b)
    N[1] += l_; N[2] += nev
    ok(nombre is not None, 'hoja: bloque con una cuenta que no calza: ' + b[:90])
    usados[nombre] = usados.get(nombre, 0) + 1
# fórmulas sueltas con números (sin letras)
sin_bloq = re.sub(r'\\\[.*?\\\]', ' ', H, flags=re.S)
for f in re.findall(r'\\\((.*?)\\\)', sin_bloq, re.S):
    if '=' not in f: continue
    lim = re.sub(r'\\[a-zA-Z]+', '', re.sub(r'\\text\{[^{}]*\}', '', f))
    if re.search(r'[a-zA-Z]', lim): continue
    for pz in notas(f):
        r_, f_, l_ = cadena(pz, [{}], None); N[1] += l_
        ok(f_ == 0, 'hoja: fórmula suelta que no calza: ' + f[:80])
# fórmulas bien cerradas
for m in re.finditer(r'\\\[(.*?)\\\]|\\\((.*?)\\\)', H, re.S):
    b = m.group(1) or m.group(2) or ''; n = 0; bad = False
    for ch in b:
        n += (ch == '{') - (ch == '}'); bad = bad or n < 0
    ok(n == 0 and not bad and b.count('\\begin{') == b.count('\\end{') and b.count('\\left') == b.count('\\right'), 'hoja: fórmula con llaves o entornos sin cerrar: ' + b[:60])
ok(H.count('\\(') == H.count('\\)'), 'hoja: \\( y \\) desparejados')

# ---------- (2) las escenas, ejecutadas con node ----------
JS = r'''
var defs = {}; global.OA = {scene:function(n, d){ defs[n] = d; }, num:function(v, d){ var s = v.toFixed(d); if (Number(s) === 0) s = (0).toFixed(d); return s.replace('.', '{,}'); }};
''' + ''.join(open(P + f, encoding='utf-8').read() + '\n' for f in ('_txt.js', '_det.js', '_h01.js', '01.scene.js')) + r'''
var out = {};
Object.keys(defs).forEach(function(n){ var d = defs[n], o = {labels:d.labels, pasos:[], run:d.anim.run};
  if (d.sliders[0].id === 'paso'){ var Nn = d.sliders[0].max; for (var k = 1; k <= Nn; k++){ o.pasos.push({ro:d.readout({paso:k}), cap:d.caption({paso:k})}); }
    var ks = []; for (var i = 0; i <= 2000; i++){ var v = {}; d.anim.apply(i/2000, v); ks.push(v.paso); } o.rec = ks; }
  else { var gr = []; for (var b = -25; b <= 25; b += 1) for (var dd = -25; dd <= 25; dd += 1){ var v = {b:b/10, d:dd/10}; gr.push({b:v.b, d:v.d, ro:d.readout(v), cap:d.caption(v)}); }
    var an = []; for (var i = 0; i <= 2000; i++){ var v = {}; d.anim.apply(i/2000, v); an.push({b:v.b, d:v.d, ro:d.readout(v), cap:d.caption(v)}); } o.rejilla = gr; o.anim = an; }
  out[n] = o; });
process.stdout.write(JSON.stringify(out));
'''
E = json.loads(subprocess.run(['node', '-e', JS], capture_output=True, text=True, check=True).stdout)
ESC = {'det2-idea': 6, 'det2-diag': 4, 'det2-area': 5, 'det2-obtuso': 3, 'det2-casos': 4, 'det2-vivo': None, 'det2-ej2': 4, 'det2-terreno': 4}
ok(sorted(E) == sorted(ESC), 'escenas: ' + ','.join(sorted(E)))
ok(H.count('data-scene=') == 8 and all('data-scene="%s"' % n in H for n in ESC), 'hoja: ocho animaciones (v011: el área, con θ agudo y con θ obtuso, en dos)')
def lineas_lectura(ro):
    """líneas de una lectura (dtPasos): por paso, la frase y las filas «expresión / nota»"""
    t = ro[0][1]; ok(t.startswith('\\begin{aligned}') and t.endswith('\\end{aligned}'), 'lectura sin «aligned»')
    t = t[len('\\begin{aligned}'):-len('\\end{aligned}')]
    pasos = re.split(r'\\\\\[5pt\]', t); res = []
    for p in pasos:
        filas = []
        for ln in re.split(r'\\\\(?:\[-?\d+pt\])?', p):
            ln = re.sub(r'^&\\textbf\{\d+\.\}\\ \\ ', '', ln.strip()); ln = re.sub(r'^&\\qquad\s*', '', ln).strip()
            filas.append(ln)
        res.append(filas)
    return res
def prueba_lectura(filas_paso, donde, cands):
    junta = []   # una fila que sigue en el renglón de abajo («\\quad−2bc…») se junta con la suya
    for ln in filas_paso:
        if ln.startswith('\\quad'):
            for j in range(len(junta) - 1, -1, -1):
                if not junta[j].startswith('{\\small'): junta[j] += ' ' + ln[len('\\quad'):]; break
        else: junta.append(ln)
    filas_paso = junta
    for nombre, envs in cands:
        cur = None; f_tot = 0; l_tot = 0
        for ln in filas_paso:
            if ln.startswith('{\\small'):
                for pz in notas(ln): r2, f2, l2 = cadena(pz, envs, None); f_tot += f2; l_tot += l2
                continue
            if ln.startswith('\\text{') and '=' not in re.sub(r'\\text\{[^{}]*\}', '', ln): continue   # frase del paso
            t = ln
            if not t.startswith('='): cur = None
            r_, f_, l_ = cadena(t, envs, cur); cur = r_; f_tot += f_; l_tot += l_
        if f_tot == 0: return nombre, l_tot
    return None, l_tot
def largo(ln):
    """letras visibles de una línea de la lectura (para el ancho de 390 px)"""
    t = re.sub(r'\\text\{([^{}]*)\}', r'\1', ln); t = re.sub(r'\\(dfrac|frac)\{([^{}]*)\}\{([^{}]*)\}', r'\2', t)
    t = re.sub(r'\\(operatorname\{sen\})', 'sen', t); t = re.sub(r'\\[a-zA-Z]+', 'x', t); t = re.sub(r'[{}&\s]|\^', '', t)
    return len(t)
for n, Np in ESC.items():
    o = E[n]
    if Np:
        ok(len(o['pasos']) == Np, n + ': pasos')
        rec = o['rec']; ok(rec[0] == 1 and rec[-1] == Np and all(rec[i] <= rec[i + 1] <= rec[i] + 1 for i in range(2000)) and set(rec) == set(range(1, Np + 1)), n + ': la reproducción recorre los pasos 1 a %d, en orden, sin saltarse ninguno' % Np)
        prev = None
        for k, ps in enumerate(o['pasos'], 1):
            L = lineas_lectura(ps['ro'])
            ok(len(L) == k, n + ': la lectura del paso %d trae los %d bloques anteriores (nada se borra)' % (k, k))
            if prev is not None: ok(ps['ro'][0][1].startswith(prev[0][1][:-len('\\end{aligned}')]), n + ': la lectura del paso %d empieza con la del paso %d' % (k, k - 1))
            prev = ps['ro']
            ok(ps['cap'].startswith('Paso %d de %d. ' % (k, Np)), n + ': frase del paso %d' % k)
        for j, filas in enumerate(lineas_lectura(o['pasos'][-1]['ro']), 1):
            cands = [CAND[0]] + [(m_, CD[m_]) for m_ in (['encabezado'] if n == 'det2-idea' else ['diagonales'] if n == 'det2-diag' else [['v=(−1,3)'], ['v=(6,2)'], ['v=(−3,−1)'], ['v=(0,0)']][j - 1] if n == 'det2-casos' else [])]
            nombre, l_ = prueba_lectura(filas, n, cands); N[1] += l_
            ok(nombre is not None, n + ': lectura, bloque %d, una cuenta no calza' % j)
            for ln in filas:
                ok(largo(ln) <= 32, n + ': línea de la lectura de %d letras (a 390 px no cabe): %s' % (largo(ln), ln[:60]))
                if not ln.startswith('{\\small') and not ln.startswith('\\text{') and ln.startswith('='): pass
            # cada fila con «=» lleva su nota (una operación nombrada por línea)
            for i, ln in enumerate(filas):
                if i and not ln.startswith('{\\small') and '=' in ln and not ln.startswith('\\quad'):
                    ok(i + 1 < len(filas) and filas[i + 1].startswith('{\\small'), n + ': fila sin nombre de operación: ' + ln[:60])
    # rótulos con cuentas
    envr = {'det2-idea': dict(a=Fr(3), b=Fr(1), c=Fr(1), d=Fr(2))}.get(n, {})
    for l in o['labels']:
        tx = l[1]
        if '=' in re.sub(r'\\text\{[^{}]*\}', '', tx):
            r_, f_, l_ = cadena(re.sub(r'\\text\{[^{}]*\}', ' ', tx), [envr] if envr else [{}], None); N[1] += l_
            ok(f_ == 0, n + ': rótulo que no calza: ' + tx)
        ok('\\text{' not in tx or tx.count('{') == tx.count('}'), n + ': rótulo mal cerrado: ' + tx)
# det2-vivo: dibujo, clasificación y lectura usan el mismo valor redondeado; las detenciones llegan a determinante 0
V = E['det2-vivo']; cero = 0
for it in V['rejilla'] + V['anim']:
    b = Fr(round(it['b']*100), 100); d = Fr(round(it['d']*100), 100); D = 3*d - b*1
    filas = lineas_lectura(it['ro'])[0] if False else [re.sub(r'^&\\qquad\s*|^&\\textbf\{\d+\.\}\\ \\ ', '', x.strip()) for x in re.split(r'\\\\\[5pt\]|\\\\\[-3pt\]', it['ro'][0][1][len('\\begin{aligned}'):-len('\\end{aligned}')])]
    env = [dict(b=b, d=d)]
    cur = None; f_tot = 0
    for ln in filas:
        if ln.startswith('{\\small'):
            for pz in notas(ln): r2, f2, l2 = cadena(pz, env, None); f_tot += f2; N[1] += l2
            continue
        nuevo = ln.startswith('\\text{')
        t = re.sub(r'\\text\{[^{}]*\}', '', ln) if nuevo else ln
        t = t.replace('\\det A', 'D').replace('\\det', 'D')
        if nuevo or not t.startswith('='): cur = None
        if t.startswith('D='): cur = [D]; t = t[1:]
        if t.startswith('\\vec'): cur = None; continue
        r_, f_, l_ = cadena(t, [dict(b=b, d=d, D=D)], cur); cur = r_; f_tot += f_; N[1] += l_
    ok(f_tot == 0, 'det2-vivo: lectura que no calza con b = %s, d = %s' % (b, d))
    num = OAnum = lambda z: ('%.2f' % float(z)).replace('.', '{,}').replace('-0{,}00', '0{,}00')
    ok(('\\text{área}=\\left|' + num(D) + '\\right|') in it['ro'][0][1] or ('\\text{área}=\\left|' + num(D).replace('-', '') + '\\right|') in it['ro'][0][1], 'det2-vivo: el área de la lectura es |D| con D = %s' % D)
    clas = 'cero' if D == 0 else ('positivo' if D > 0 else 'negativo')
    ok(('Determinante ' + clas) in it['cap'], 'det2-vivo: la frase clasifica distinto que la cuenta con b = %s, d = %s' % (b, d))
    ok(('\\text{determinante }0' in it['ro'][0][1]) == (D == 0) and (('\\text{signo }+' in it['ro'][0][1]) == (D > 0)), 'det2-vivo: el signo de la lectura no calza con D = %s' % D)
    if D == 0: cero += 1
ok(sum(1 for it in V['anim'] if round(3*it['d'] - it['b'], 2) == 0) >= 150, 'det2-vivo: la reproducción se detiene en determinante 0 (instantes con D = 0: %d)' % sum(1 for it in V['anim'] if round(3*it['d'] - it['b'], 2) == 0))
ok(any(abs(it['b'] + 2.1) < 1e-12 and abs(it['d'] + 0.7) < 1e-12 for it in V['anim']) and any(abs(it['b'] - 2.1) < 1e-12 and abs(it['d'] - 0.7) < 1e-12 for it in V['anim']), 'det2-vivo: llega exactamente a (−2,1; −0,7) y a (2,1; 0,7)')

# ---------- (3) a mano, por otro camino ----------
def det2(a, b, c, d): return a*d - b*c
def cordon(P_): return abs(sum(P_[i][0]*P_[(i + 1) % len(P_)][1] - P_[(i + 1) % len(P_)][0]*P_[i][1] for i in range(len(P_))))/Fr(2)
def para(u, v): return cordon([(0, 0), u, (u[0] + v[0], u[1] + v[1]), v])
for u, v, D in (((3, 1), (1, 2), 5), ((4, 1), (1, 2), 7), ((3, 1), (-2, 1), 5), ((3, 1), (-1, 3), 10), ((3, 1), (6, 2), 0), ((3, 1), (-3, -1), 0), ((3, 1), (0, 0), 0), ((-2, 4), (3, -1), -10), ((30, 10), (10, 40), 1100)):
    ok(det2(u[0], v[0], u[1], v[1]) == D and para(u, v) == abs(D), 'a mano: det y área (cordón) de %s, %s' % (u, v))
    ok(Fr(u[0]**2 + u[1]**2)*(v[0]**2 + v[1]**2) - (u[0]*v[0] + u[1]*v[1])**2 == D*D, 'a mano: |u|²|v|² − (u·v)² = (ad − bc)² en %s, %s' % (u, v))
# encabezado: rectángulo menos piezas, otra vez con el cordón de cada pieza
for a, b, c, d in ((3, 1, 1, 2), (4, 1, 1, 2)):
    rect = (a + b)*(c + d); verdes = 2*b*c; tri = 2*cordon([(0, 0), (a, 0), (a, c)]) + 2*cordon([(0, 0), (0, d), (b, d)])
    ok(rect - verdes - tri == det2(a, b, c, d) == para((a, c), (b, d)), 'a mano: rectángulo menos piezas = ad − bc (%d, %d, %d, %d)' % (a, b, c, d))
# altura y ángulo: pie de la perpendicular, h², cos² con fracciones
for v, cos2, h2, sg in (((1, 2), Fr(1, 2), Fr(5, 2), 1), ((-2, 1), Fr(1, 2), Fr(5, 2), -1), ((-1, 3), 0, 10, 0), ((6, 2), 1, 0, 1), ((-3, -1), 1, 0, -1)):
    u = (3, 1); pu = u[0]*v[0] + u[1]*v[1]; k = Fr(pu, 10); pie = (k*3, k*1); hh = (v[0] - pie[0])**2 + (v[1] - pie[1])**2
    ok(hh == h2 and (Fr(pu*pu, 10*(v[0]**2 + v[1]**2)) == cos2) and (pu > 0) - (pu < 0) == sg and (v[0] - pie[0])*3 + (v[1] - pie[1])*1 == 0, 'a mano: altura² = %s y cos²θ = %s con v = %s' % (h2, cos2, v))
ok(abs(math.degrees(math.acos(5/math.sqrt(50))) - 45) < 1e-9 and abs(math.degrees(math.acos(-5/math.sqrt(50))) - 135) < 1e-9 and round(math.sqrt(10), 2) == 3.16 and round(math.sqrt(2.5), 2) == 1.58, 'a mano: 45°, 135°, √10 ≈ 3,16 y √2,5 ≈ 1,58 (coma flotante)')
ok(Fr(10)*Fr(5, 2) == 25 and 10*5 == 50 == 25*2 and 10*40 == 400 == 20*20, 'a mano: productos bajo las raíces')
# demostraciones en rejilla de enteros
G = range(-3, 4)
for a, b, c, d in itertools.product(G, repeat=4):
    ok((a*a + c*c)*(b*b + d*d) - (a*b + c*d)**2 == (a*d - b*c)**2 and (a + b)*(c + d) - 2*b*c - (a*c + b*d) == a*d - b*c, 'a mano: identidades del área en (%d, %d, %d, %d)' % (a, b, c, d))
    if a*d - b*c == 0:
        if a != 0: k = Fr(b, a); ok((k*a, k*c) == (b, d), 'a mano: det 0 y a ≠ 0 ⇒ v = (b/a)·u')
        elif c != 0: k = Fr(d, c); ok(b == 0 and (k*a, k*c) == (b, d), 'a mano: det 0, a = 0, c ≠ 0 ⇒ v = (d/c)·u')
        else: ok((0*b, 0*d) == (a, c), 'a mano: u = 0·v')
for a, c, k in itertools.product(G, G, (Fr(-1, 2), 0, 3)): ok(det2(a, k*a, c, k*c) == 0 and det2(k*a, a, k*c, c) == 0, 'a mano: columna múltiplo ⇒ det 0')
ok([x for x in range(-60, 61) if det2(x, 2, 3, x - 1) == 0] == [-2, 3] and [k for k in range(-60, 61) if det2(k, 4, 9, k) == 0] == [-6, 6], 'a mano: ejemplo 4 y ejercicio B: soluciones enteras')
ok(det2(3, 5, 2, 4) == 2 and det2(-2, 3, 4, -1) == -10 and det2(6, 9, 4, 6) == 0 and det2(5, -2, 3, 4) == 26 and det2(1, 2, 3, 4) == -2 and det2(30, 10, 10, 40) == 1100, 'a mano: ejemplos y ejercicios')
ok(Fr(3, 2)*6 == 9 and Fr(3, 2)*4 == 6 and -Fr(3, 2)*(-6) == 9 and -Fr(3, 2)*4 == -6, 'a mano: múltiplos de los ejemplos')
# ---------- molde de la hoja (H17, preguntas 25–28 y lo pedido en esta corrida) ----------
ok('AL-L28-H01 · v011 · Pendiente de APR' in H, 'pie v011 · Pendiente de APR')
ok(H.count('<p class="qm"><b>Qué muestra la animación:') == 8 and H.count('Cómo leer la animación:') == 8, 'cada animación con «Qué muestra» y «Cómo leer la animación»')
ok('dtQue(' not in S and 'oaRegF(' not in S and 'oaReg(' not in S and 'fillText' not in S.split("OA.scene('det2-idea'")[1], 'lienzos sin franja, sin registro y sin texto plano (regla H17 y pregunta 19)')
ok(all(('H1ANCHO' in S.split("OA.scene('%s'" % n)[1].split('OA.scene(')[0]) or n == 'det2-vivo' or ('h1Para(' in S.split("OA.scene('%s'" % n)[1][:20]) or ('h1AreaEsc(' in S.split("OA.scene('%s'" % n)[1][:20]) for n in ESC), 'escenas con ventana para pantalla ancha y teléfono')
for t in ('Sumar dos flechas', 'Cómo se leen los signos de esta hoja', 'Fuentes consultadas', 'Para tener en cuenta', 'Se usó sin demostrarlo en esta hoja', 'De la vida cotidiana', '<b>Definición.</b>', 'Demostración: el determinante es \\(0\\) exactamente'):
    ok(t in H, 'hoja: falta «%s»' % t)
ok(H.index('Cómo se leen los signos de esta hoja') < H.index('De dónde sale la fórmula') and H.index('Sumar dos flechas') < H.index('data-scene="det2-idea"'), 'los signos se leen y la suma de flechas se define antes de usarse')
for pal in ('incógnita', 'ecuación', 'binomio', 'factoriza', 'opuesto', 'agudo', 'obtuso', 'perpendicular', 'producto', 'factor', 'sumando'):
    ok(re.search(r'<b>' + pal, H) is not None, 'término explicado en negrita al primer uso: ' + pal)
ok(not re.search(r'aprobad|\bAPR de', H, re.I), 'la hoja no declara aprobación')
print('L28 H01 v011: %d comprobaciones; %d igualdades leídas de la hoja, las escenas y los rótulos; %d filas con letras sin evaluar (despejes con θ, vectores); %d errores' % (N[0], N[1], N[2], len(set(ERR))))
print('entornos usados por los bloques de la hoja:', usados)
for m in sorted(set(ERR))[:60]: print('   ·', m)
sys.exit(1 if ERR else 0)

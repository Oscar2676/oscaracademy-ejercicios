#!/usr/bin/env python3
"""Tablero de Oscar Academy: de dónde vengo, dónde estoy y adónde voy.

Lee el repositorio (hojas publicadas y su estado), sitio/enlaces.json (qué títulos del sitio abren cada hoja),
sitio/arbol-sitio.json (cuántos títulos tiene cada página) y los CSV editables a mano de sitio/datos/
(plan.csv, presentaciones.csv, presentaciones-pendientes.csv, fuentes.csv). Si plan.csv no existe, usa sitio/plan.json.
Cada panel muestra de qué archivo se alimenta, con enlaces para verlo y editarlo en GitHub.
Escribe sitio/tablero.html. No necesita a Claude: GitHub lo ejecuta junto con enlaces.py.
"""
import re, csv, json, html, pathlib, datetime, collections, subprocess, urllib.parse
AQUI = pathlib.Path(__file__).resolve().parent; REPO = AQUI.parent
BASE = 'https://oscar2676.github.io/oscaracademy-ejercicios/'
MES = {'ene':1,'feb':2,'mar':3,'abr':4,'may':5,'jun':6,'jul':7,'ago':8,'sep':9,'oct':10,'nov':11,'dic':12}
TEMA = {'calculo-diferencial':'Cálculo diferencial','calculo-integral':'Cálculo integral','trigonometria':'Trigonometría','geometria-analitica':'Geometría analítica',
        'cuerpos-redondos':'Cuerpos redondos','geometria':'Geometría','demostraciones':'Demostraciones','numeros-racionales':'Números racionales','potencias':'Potencias',
        'crecimiento-y-decrecimiento':'Crecimiento y decrecimiento','potencias-y-raices':'Potencias y raíces','funcion-exponencial':'Función exponencial','funcion-logaritmica':'Función logarítmica','limites':'Límites'}
e = lambda s: html.escape(str(s), quote=True)

def leer_hojas():
    hojas = []
    for f in sorted(REPO.glob('*/lote*/*.html')):
        if f.name == 'index.html' or '_anterior' in f.name: continue
        s = f.read_text(encoding='utf-8', errors='replace')
        if len(s) < 2000: continue                      # redirecciones
        m = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S); nombre = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
        if not nombre:
            m = re.search(r'<title>(.*?)</title>', s, re.S); nombre = html.unescape(m.group(1)).split('|')[0].split('·')[0].strip() if m else f.stem
        m = re.search(r'class=["\']status["\'][^>]*>(.*?)<', s, re.S); estado = html.unescape(m.group(1)).strip() if m else ''
        m = re.search(r'APR de Óscar,\s*(\d{1,2})-([a-z]{3})-(\d{4})', s); apr = datetime.date(int(m.group(3)), MES[m.group(2)], int(m.group(1))) if m else None
        rel = f.relative_to(REPO).as_posix(); carpeta, lote = rel.split('/')[0], rel.split('/')[1]
        hn = re.match(r'(H\d+|demostracion_T\d+)', f.name); ver = re.search(r'_v(\d+)\.html$', f.name)
        hojas.append({'archivo': rel, 'nombre': re.sub(r'\s+', ' ', nombre), 'estado': estado, 'apr': apr, 'tema': TEMA.get(carpeta, carpeta.replace('-', ' ').capitalize()), 'lote': int(re.sub(r'\D', '', lote)),
                      'h': hn.group(1) if hn else f.stem, 'ver': int(ver.group(1)) if ver else 999})
    mayor = collections.defaultdict(int)
    for h in hojas: mayor[(h['archivo'].rsplit('/', 1)[0], h['h'])] = max(mayor[(h['archivo'].rsplit('/', 1)[0], h['h'])], h['ver'])
    return [h for h in hojas if h['ver'] == mayor[(h['archivo'].rsplit('/', 1)[0], h['h'])]]   # solo la versión vigente

GH = 'https://github.com/Oscar2676/oscaracademy-ejercicios/'
DATOS = AQUI / 'datos'

def leer_csv(nombre, columnas):
    """Lee sitio/datos/<nombre> (UTF-8 con o sin BOM, separador «;»). Devuelve (filas, error); nunca se cae."""
    f = DATOS / nombre
    if not f.is_file(): return [], f'el archivo no existe ({f.relative_to(REPO).as_posix()})'
    try:
        texto = f.read_text(encoding='utf-8-sig')
    except UnicodeDecodeError:
        try: texto = f.read_text(encoding='cp1252')
        except Exception as x: return [], f'no se pudo leer el texto ({x})'
    try:
        lineas = [l for l in texto.splitlines() if l.strip()]
        if not lineas: return [], 'está vacío'
        sep = ';' if lineas[0].count(';') >= lineas[0].count(',') else ','
        r = list(csv.reader(lineas, delimiter=sep))
        cab = [c.strip() for c in r[0]]
        falta = [c for c in columnas if c not in cab]
        if falta: return [], 'faltan las columnas ' + ', '.join(f'«{c}»' for c in falta) + ' en la primera fila'
        filas = []
        for i, fila in enumerate(r[1:], start=2):
            if len(fila) > len(cab) and any(x.strip() for x in fila[len(cab):]): return [], f'la fila {i} tiene más columnas que los encabezados (¿un «;» de más?)'
            filas.append({c: (fila[k].strip() if k < len(fila) else '') for k, c in enumerate(cab)})
        return filas, None
    except Exception as x:
        return [], f'formato no válido ({x})'

_fechas = {}
def fecha_git(ruta):
    """Fecha del último commit que tocó la ruta (hora de Chile); si no hay historia, la del archivo."""
    if ruta in _fechas: return _fechas[ruta]
    v = ''
    try:
        out = subprocess.run(['git', '-C', str(REPO), 'log', '-1', '--format=%ct', '--', ruta], capture_output=True, text=True, timeout=30).stdout.strip()
        if out: v = (datetime.datetime.fromtimestamp(int(out), datetime.timezone.utc) - datetime.timedelta(hours=3)).strftime('%d-%m-%Y %H:%M')
    except Exception: pass
    if not v:
        f = REPO / ruta
        if f.exists(): v = (datetime.datetime.fromtimestamp(f.stat().st_mtime, datetime.timezone.utc) - datetime.timedelta(hours=3)).strftime('%d-%m-%Y %H:%M')
    _fechas[ruta] = v or '—'; return _fechas[ruta]

def fuente(*rutas, fechas=None):
    """Línea «Se alimenta de: archivo · actualizado fecha · ver / editar» para cada archivo de un panel."""
    fechas = fechas or {}; partes = []
    for r in rutas:
        if r == 'HOJAS':
            fl = fecha_git(':(glob)*/lote*/**'); partes.append(f'las carpetas de hojas (<code>*/lote*/</code>) · se lee el estado de cada hoja · actualizado {e(fl)} · <a href="{GH}tree/main" target="_blank" rel="noopener">ver</a>')
            continue
        f = fechas.get(r) or fecha_git(r)
        ed = ' · <span class="noed">se rehace solo, no editar a mano</span>' if r.endswith('enlaces.json') else (' · <span class="noed">lo regenera Claude desde el editor de Wix</span>' if r.endswith('arbol-sitio.json') else f' / <a href="{GH}edit/main/{e(r)}" target="_blank" rel="noopener">editar</a>')
        partes.append(f'<code>{e(r)}</code> · actualizado {e(f)} · <a href="{GH}blob/main/{e(r)}" target="_blank" rel="noopener">ver</a>{ed}')
    return '<p class="fuente"><b>Se alimenta de:</b> ' + ''.join(f'<span class="f1">{x}</span>' for x in partes) + '</p>'

def aviso(nombre, err): return f'<p class="error">No pude leer <code>{e(nombre)}</code>: {e(err)}. El resto del tablero sigue funcionando; corrige el archivo y se rehace solo.</p>'

def leer_plan():
    """Plan desde sitio/datos/plan.csv (si existe) o sitio/plan.json. Devuelve (plan, ruta, error)."""
    if (DATOS / 'plan.csv').is_file():
        filas, err = leer_csv('plan.csv', ['Sección', 'Título', 'Detalle'])
        if not err:
            plan = {'en_curso': [], 'proximo': [], 'apr_manual': {}}
            for x in filas:
                s = x['Sección'].lower()
                if s.startswith('en curso'): plan['en_curso'].append({'t': x['Título'], 'd': x['Detalle']})
                elif s.startswith('lo que sigue'): plan['proximo'].append({'t': x['Título'], 'd': x['Detalle']})
                elif s.startswith('apr'): plan['apr_manual'][x['Título']] = x['Detalle']
                elif s.startswith('ajuste'):
                    try: v = float(x['Detalle'].replace(',', '.'))
                    except ValueError: continue
                    if 'corridas' in x['Título'].lower(): plan['corridas_cada_horas'] = v
                    elif 'techo' in x['Título'].lower(): plan['techo_hojas_semana'] = int(v)
            return plan, 'sitio/datos/plan.csv', None
        ruta_err = err
    else: ruta_err = None
    try: plan = json.loads((AQUI / 'plan.json').read_text(encoding='utf-8'))
    except Exception: plan = {'en_curso': [], 'proximo': []}
    return plan, ('sitio/datos/plan.csv' if ruta_err else 'sitio/plan.json'), ruta_err

def norm(u): return urllib.parse.unquote(u or '').rstrip('/').lower().replace('http://', 'https://')

MESES = {'ene':1,'feb':2,'mar':3,'abr':4,'may':5,'jun':6,'jul':7,'ago':8,'sep':9,'oct':10,'nov':11,'dic':12}
def produccion():
    """Lee el registro de corridas de la tarea programada (líneas «- Corrida …» del estado del pedido)."""
    f = REPO / 'taller' / 'pedidos' / 'ESTADO-pedido-20-nov.md'
    if not f.is_file(): return None
    R = []
    for l in f.read_text(encoding='utf-8').splitlines():
        if not l.startswith('- Corrida '): continue
        m = re.match(r'- Corrida (\d{1,2})-(\w{3})-(\d{4})', l)
        if not m or m.group(2) not in MESES: continue
        dia = datetime.datetime(int(m.group(3)), MESES[m.group(2)], int(m.group(1)))
        t = re.search(r'(\d{1,2}):(\d{2})[–-](\d{1,2}):(\d{2}) UTC', l); h = re.search(r'hasta las (\d{1,2}):(\d{2}) UTC', l)
        ini = fin = None
        if t:
            ini = dia + datetime.timedelta(hours=int(t.group(1)), minutes=int(t.group(2))); fin = dia + datetime.timedelta(hours=int(t.group(3)), minutes=int(t.group(4)))
            if fin < ini: fin += datetime.timedelta(days=1)
        elif h: fin = dia + datetime.timedelta(hours=int(h.group(1)), minutes=int(h.group(2)))
        k = re.search(r'(\d+) hojas nuevas', l) or re.search(r'\. (\d+) hojas[;.]', l)
        nuevas = int(k.group(1)) if k else 0
        corr = l.split('0 hojas nuevas')[0].count('«') if nuevas == 0 else 0
        R.append({'ini': ini, 'fin': fin, 'nuevas': nuevas, 'corr': corr})
    if not R: return None
    N = [r for r in R if r['nuevas']]; C = [r for r in R if r['corr']]
    mins = lambda r: (r['fin'] - r['ini']).total_seconds() / 60
    Nd = [r for r in N if r['ini']]; Cd = [r for r in C if r['ini']]
    fines = sorted(r['fin'] for r in R if r['fin']); inis = sorted(r['ini'] for r in R if r['ini'])
    cl = lambda d: (d - datetime.timedelta(hours=3)).strftime('%d-%m %H:%M')
    # ritmo actual: separación entre los finales de las últimas corridas
    ult = fines[-4:]; sep = [(b - a).total_seconds() / 3600 for a, b in zip(ult, ult[1:])]
    return {
        'corridas': len(N), 'hojas': sum(r['nuevas'] for r in N),
        'min_corrida': (sum(map(mins, Nd)) / len(Nd)) if Nd else 0, 'min_min': min(map(mins, Nd)) if Nd else 0, 'min_max': max(map(mins, Nd)) if Nd else 0,
        'min_hoja': (sum(map(mins, Nd)) / sum(r['nuevas'] for r in Nd)) if Nd else 0,
        'corr_corridas': len(C), 'corr_hojas': sum(r['corr'] for r in C), 'min_corr': (sum(map(mins, Cd)) / sum(r['corr'] for r in Cd)) if Cd else 0,
        'horas_reloj': ((fines[-1] - inis[0]).total_seconds() / 3600) if fines and inis else 0,
        'desde': cl(inis[0]) if inis else '—', 'hasta': cl(fines[-1]) if fines else '—',
        'sep_h': (sum(sep) / len(sep)) if sep else 0, 'hojas_corrida': (sum(r['nuevas'] for r in N) / len(N)) if N else 0,
    }

def main():
    hojas = leer_hojas()
    en = json.loads((AQUI / 'enlaces.json').read_text(encoding='utf-8')) if (AQUI / 'enlaces.json').is_file() else {'hojas': [], 'actualizado': '—'}
    enl = {h['archivo']: h for h in en['hojas']}
    plan, plan_ruta, plan_err = leer_plan()
    arbol = json.loads((AQUI / 'arbol-sitio.json').read_text(encoding='utf-8')) if (AQUI / 'arbol-sitio.json').is_file() else None
    # redirecciones: una dirección antigua que lleva a la hoja vigente cuenta como enlace de esa hoja
    redir = collections.defaultdict(list)
    for arch, d in enl.items():
        f = REPO / arch
        if f.is_file() and f.stat().st_size < 2000:
            m = re.search(r'http-equiv=["\']refresh["\'][^>]*url=([^"\'>]+)', f.read_text(encoding='utf-8', errors='replace'))
            if m: redir[(f.parent / m.group(1)).resolve().relative_to(REPO).as_posix()] += d.get('titulos', [])
    man = plan.get('apr_manual', {})
    for h in hojas:
        h['tit'] = enl.get(h['archivo'], {}).get('titulos', []) + redir.get(h['archivo'], [])
        if not h['apr']:
            for pref, f in man.items():
                try:
                    if h['archivo'].startswith(pref): d, m_, y = f.split('-'); h['apr'] = datetime.date(int(y), int(m_), int(d))
                except ValueError: pass
    n = len(hojas); con_apr = sum(1 for h in hojas if h['apr']); enlaz = sum(1 for h in hojas if h['tit']); sin = [h for h in hojas if not h['tit']]
    # cobertura del sitio
    por_pag = collections.defaultdict(set); hoj_pag = collections.defaultdict(set)
    for h in en['hojas']:
        for t in h.get('titulos', []): por_pag[norm(t.get('url_pagina'))].add(t.get('titulo')); hoj_pag[norm(t.get('url_pagina'))].add(h['archivo'])
    cob = []; tot_tit = 0
    if arbol:
        for p in arbol['paginas']:
            tt = sum(len(c['titulos']) for m in p.get('menu', []) for c in m['cajas']) + sum(len(c['titulos']) for c in p.get('cajasSinEntradaDeMenu', []) if isinstance(c, dict) and 'titulos' in c)
            tot_tit += tt; k = len(por_pag.get(norm(p.get('url')), ()))
            if tt: cob.append((p['titulo'].strip(), k, tt, p.get('url', '')))
    tit_con = sum(len(v) for v in por_pag.values())
    # por día
    dias = collections.Counter(h['apr'] for h in hojas if h['apr']); dmax = max(dias.values()) if dias else 1
    # por tema
    temas = collections.OrderedDict()
    for h in sorted(hojas, key=lambda x: (x['lote'], x['archivo'])):
        t = temas.setdefault(h['tema'], {'n': 0, 'e': 0, 'lotes': set(), 'ult': None}); t['n'] += 1; t['e'] += bool(h['tit']); t['lotes'].add(h['lote'])
        if h['apr'] and (t['ult'] is None or h['apr'] > t['ult']): t['ult'] = h['apr']
    fch = lambda d: d.strftime('%d-%m-%Y') if d else '—'
    ult = sorted([h for h in hojas if h['apr']], key=lambda x: (x['apr'], x['lote'], x['archivo']), reverse=True)[:7]
    ahora = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=3)).strftime('%d-%m-%Y %H:%M')
    pct = lambda a, b: (100 * a / b) if b else 0
    def tile(v, lab, sub=''): return f'<div class="tile"><div class="v">{e(v)}</div><div class="l">{e(lab)}</div>' + (f'<div class="s">{e(sub)}</div>' if sub else '') + '</div>'
    def item(t, d='', url=''): return '<li><b>' + (f'<a href="{e(url)}" target="_blank" rel="noopener">{e(t)}</a>' if url else e(t)) + '</b>' + (f'<span>{e(d)}</span>' if d else '') + '</li>'
    def meter(a, b): return f'<div class="meter" role="img" aria-label="{a} de {b}"><i style="width:{pct(a, b):.1f}%"></i></div>'
    col1 = ''.join(item(h['nombre'], f"Lote {h['lote']:02d} · {h['tema']} · APR {fch(h['apr'])}", BASE + h['archivo']) for h in ult)
    col2 = ''.join(item(x['t'], x.get('d', '')) for x in plan.get('en_curso', []))
    col2 += ''.join(item('Sin enlazar: ' + h['nombre'], f"Lote {h['lote']:02d} · {h['tema']}", BASE + h['archivo']) for h in sin)
    col3 = ''.join(item(x['t'], x.get('d', '')) for x in plan.get('proximo', []))
    barras = ''.join(f'<div class="bar" tabindex="0" data-tip="{fch(d)}: {c} hoja{"s" if c != 1 else ""} aprobada{"s" if c != 1 else ""}"><b>{c}</b><i style="height:{max(4, 150 * c / dmax):.0f}px"></i><span>{d.day:02d}-{d.month:02d}</span></div>' for d, c in sorted(dias.items()))
    filas_t = ''.join(f"<tr><td>{e(k)}</td><td class='num'>{', '.join(f'{x:02d}' for x in sorted(v['lotes']))}</td><td class='num'>{v['n']}</td><td class='num'>{v['e']}</td><td>{meter(v['e'], v['n'])}</td><td class='num'>{fch(v['ult'])}</td></tr>" for k, v in temas.items())
    cob_top = sorted([c for c in cob if c[1]], key=lambda c: (-c[1], c[0]))
    filas_c = ''.join(f"<tr><td><a href='{e(u)}' target='_blank' rel='noopener'>{e(t)}</a></td><td class='num'>{k}</td><td class='num'>{tt}</td><td>{meter(k, tt)}</td><td class='num'>{pct(k, tt):.1f} %</td></tr>" for t, k, tt, u in cob_top)
    filas_h = ''.join(f"<tr><td class='num'>{h['lote']:02d}</td><td><a href='{BASE}{e(h['archivo'])}' target='_blank' rel='noopener'>{e(h['nombre'])}</a></td><td>{e(h['tema'])}</td><td class='num'>{fch(h['apr'])}</td><td>{'✓ ' + str(len(h['tit'])) + (' título' if len(h['tit']) == 1 else ' títulos') if h['tit'] else '✗ sin enlazar'}</td></tr>" for h in sorted(hojas, key=lambda x: (x['lote'], x['archivo'])))
    sin_pag = len([c for c in cob if not c[1]])
    # páginas de cursos: avance y hojas estimadas que faltan
    import statistics
    tph_l = sorted(len(set((t.get('url_pagina'), t.get('titulo')) for t in h.get('titulos', []))) for h in en['hojas'] if h.get('titulos'))
    t_med = statistics.median(tph_l) if tph_l else 0; t_prom = (sum(tph_l) / len(tph_l)) if tph_l else 0
    nmc = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',')
    est = lambda falt: (f'{falt / t_prom:.0f} a {falt / t_med:.0f}' if falt and t_med and t_prom else '0')
    r_in = (sum(c[1] for c in cob) / sum(len(hoj_pag.get(norm(c[3]), ())) for c in cob)) if any(hoj_pag.get(norm(c[3])) for c in cob) else 1
    completas = [c for c in cob if c[1] >= c[2]]; avance = [c for c in cob if 0 < c[1] < c[2]]; cero = [c for c in cob if not c[1]]
    def fila_p(c):
        t, k, tt, u = c; hp = len(hoj_pag.get(norm(u), ())); falt = max(0, tt - k)
        return f"<tr><td><a href='{e(u)}' target='_blank' rel='noopener'>{e(t)}</a></td><td class='num'>{tt}</td><td class='num'>{k}</td><td class='num'>{falt}</td><td class='num'>{hp}</td><td class='num'>{falt / r_in:.0f}</td><td>{meter(k, tt)}</td><td class='num'>{pct(k, tt):.1f} %</td></tr>"
    cab_p = '<thead><tr><th>Página de curso</th><th>Títulos</th><th>Con hoja</th><th>Faltan</th><th>Hojas enlazadas</th><th>Hojas que faltan en la página (estimado)</th><th>Avance</th><th>%</th></tr></thead>'
    falt_tot = tot_tit - tit_con
    cursos = '<h2>Páginas de cursos: avance y hojas que faltan</h2>\n<div class="tiles">' + tile(len(cob), 'Páginas de cursos', 'las que tienen títulos en el sitio') + tile(len(completas), 'Páginas completas', 'todos sus títulos abren una hoja') + tile(len(avance), 'Páginas en avance', 'al menos un título con hoja') + tile(len(cero), 'Páginas sin empezar', 'ningún título con hoja') + tile(len(cob) - len(completas), 'Páginas por rebajar', 'baja en 1 cada vez que una página se completa') + tile(est(falt_tot), 'Hojas que faltan en el sitio (estimado)', f'{nmc(t_prom, 2)} títulos por hoja en promedio; mediana {nmc(t_med, 0)}') + '</div>\n'
    cursos += f'<div class="scroll"><table>{cab_p}<tbody>' + ''.join(fila_p(c) for c in sorted(completas + avance, key=lambda c: (-pct(c[1], c[2]), c[0]))) + '</tbody></table></div>\n'
    cursos += f'<details><summary>Páginas sin empezar ({len(cero)})</summary><div class="scroll"><table>{cab_p}<tbody>' + ''.join(fila_p(c) for c in sorted(cero, key=lambda c: (-c[2], c[0]))) + '</tbody></table></div></details>\n'
    cursos += f'<p class="sub">Por página: títulos sin hoja divididos por {nmc(r_in, 2)}, que es lo que hoy abre una hoja dentro de una misma página. Para el sitio: una hoja suele servir a varias páginas, y en total abre {nmc(t_prom, 2)} títulos en promedio (mediana {nmc(t_med, 0)}); por eso el total del sitio es menor que la suma de las páginas. Los totales por página vienen de la copia del árbol del 13-nov.</p>\n' + fuente('sitio/arbol-sitio.json', 'sitio/enlaces.json') + '\n'
    # página Cursos: qué títulos están marcados (raya, dos rayas, punteada)
    TITULOS_CURSOS = 86   # títulos de la página Cursos
    mc, err_m = leer_csv('marcas-cursos.csv', ['Título en la página Cursos', 'Títulos enlazados a hojas', 'Tiene PPT', 'Marca'])
    marcas_html = '<section class="marcas"><h2>Página Cursos: qué títulos están marcados</h2>\n'
    if err_m: marcas_html += aviso('sitio/datos/marcas-cursos.csv', err_m)
    else:
        def clase(m):
            m = m.lower()
            return 'p' if 'puntead' in m else ('d' if 'dos raya' in m else ('u' if 'raya' in m else ''))
        k = collections.Counter(clase(x['Marca']) for x in mc); marc = k['u'] + k['d'] + k['p']
        marcas_html += '<div class="tiles">' + tile(k['u'], 'una raya (hojas)', 'títulos con hojas enlazadas') + tile(k['d'], 'dos rayas (hojas y PPT)', 'hojas y presentación') + tile(k['p'], 'raya punteada (solo PPT)', 'solo presentación') + tile(max(0, TITULOS_CURSOS - marc), 'sin marca', f'{TITULOS_CURSOS} títulos de la página menos {marc} marcados') + '</div>\n'
        icono = {'u': '<span class="mk mu" aria-hidden="true"></span>', 'd': '<span class="mk md" aria-hidden="true"></span>', 'p': '<span class="mk mp" aria-hidden="true"></span>', '': ''}
        marcas_html += '<div class="scroll" style="margin-top:12px"><table class="orden"><thead><tr><th><button type="button" data-c="0">Título en la página Cursos</button></th><th><button type="button" data-c="1" data-n="1">Títulos enlazados a hojas</button></th><th><button type="button" data-c="2">Tiene PPT</button></th><th><button type="button" data-c="3">Marca</button></th></tr></thead><tbody>' + ''.join(
            f"<tr><td data-l='Título en la página Cursos'><b>{e(x['Título en la página Cursos'])}</b></td><td class='num' data-l='Títulos enlazados a hojas'>{e(x['Títulos enlazados a hojas'])}</td><td data-l='Tiene PPT'>{e(x['Tiene PPT'])}</td><td data-l='Marca'>{icono[clase(x['Marca'])]}{e(x['Marca'])}</td></tr>"
            for x in sorted(mc, key=lambda x: x['Título en la página Cursos'].lower())) + '</tbody></table></div>\n<p class="sub" style="margin:6px 0 0">Pulsa un encabezado para ordenar; vuelve a pulsarlo para invertir el orden.</p>\n'
    marcas_html += fuente('sitio/datos/marcas-cursos.csv') + '</section>\n'
    # presentaciones publicadas y avance de presentaciones
    pres, err_p = leer_csv('presentaciones.csv', ['Presentación', 'Página de curso', 'Dirección de la página', 'Presentación completa (URL)', 'PDF (URL)', 'Versión', 'Publicada (fecha)'])
    pres_html = '<h2>Presentaciones publicadas</h2>\n'
    if err_p: pres_html += aviso('sitio/datos/presentaciones.csv', err_p)
    else:
        pres_html += '<div class="tiles">' + tile(len(pres), 'Publicadas', 'presentaciones en el sitio') + tile(len({x['Página de curso'] for x in pres}), 'Páginas de curso con presentación', 'donde están publicadas') + tile(sum(int(x.get('Clases (número)', '0') or 0) for x in pres if (x.get('Clases (número)', '') or '0').isdigit()), 'Clases en total', 'suma de las presentaciones publicadas') + '</div>\n'
        lk = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>' if u else '—'
        pres_html += '<div class="scroll"><table class="apil" style="margin-top:12px"><thead><tr><th>Presentación</th><th>Dónde está publicada</th><th>Clases</th><th>Ver</th><th>Versión</th><th>Publicada</th></tr></thead><tbody>' + ''.join(
            f"<tr><td data-l='Presentación'><b>{e(x['Presentación'])}</b></td><td data-l='Dónde está publicada'>{lk(x['Dirección de la página'], x['Página de curso'])}<span class='det'>{e(x.get('Caja en la página', ''))}</span></td><td class='num' data-l='Clases'>{e(x.get('Clases (número)', ''))}</td><td class='num' data-l='Ver'>{lk(x['Presentación completa (URL)'], 'Presentación')} · {lk(x['PDF (URL)'], 'PDF')}</td><td class='num' data-l='Versión'>{e(x['Versión'])}</td><td class='num' data-l='Publicada'>{e(x['Publicada (fecha)'])}</td></tr>"
            for x in pres) + '</tbody></table></div>\n'
    pres_html += fuente('sitio/datos/presentaciones.csv')
    pend, err_q = leer_csv('presentaciones-pendientes.csv', ['Página de curso', '¿Tiene presentación?', 'Archivo', 'Publicada en el sitio (sí/no)'])
    pres_html += '<h2>Avance de presentaciones por página de curso</h2>\n'
    if err_q: pres_html += aviso('sitio/datos/presentaciones-pendientes.csv', err_q)
    else:
        si = lambda v: v.strip().lower() in ('sí', 'si', 's', 'x', '✓', 'yes')
        tot_p = len(pend); hechas = [x for x in pend if si(x['¿Tiene presentación?'])]; publ = [x for x in pend if si(x['Publicada en el sitio (sí/no)'])]
        pres_html += '<div class="tiles">' + tile(tot_p, 'Páginas de curso', 'una fila por página') + tile(len(hechas), 'Con presentación hecha', f'{pct(len(hechas), tot_p):.0f} % de las páginas') + tile(len(publ), 'Publicadas en el sitio', 'con su caja «MATERIA» en la página') + tile(tot_p - len(hechas), 'Faltan por hacer', 'páginas sin presentación') + tile(len(hechas) - len([x for x in publ if si(x['¿Tiene presentación?'])]), 'Hechas sin publicar', 'listas en el Mac, falta subirlas') + '</div>\n'
        pres_html += f'<div class="scroll" style="margin-top:12px"><table><thead><tr><th>Avance</th><th></th><th>%</th></tr></thead><tbody><tr><td>Hechas</td><td>{meter(len(hechas), tot_p)}</td><td class="num">{pct(len(hechas), tot_p):.0f} %</td></tr><tr><td>Publicadas</td><td>{meter(len(publ), tot_p)}</td><td class="num">{pct(len(publ), tot_p):.0f} %</td></tr></tbody></table></div>\n'
        est = lambda x: '✓ publicada' if si(x['Publicada en el sitio (sí/no)']) else ('hecha, sin publicar' if si(x['¿Tiene presentación?']) else '✗ falta')
        pres_html += f'<details><summary>Las {tot_p} páginas de curso</summary><div class="scroll"><table class="apil"><thead><tr><th>N</th><th>Página de curso</th><th>Estado</th><th>Archivo</th><th>Observación</th></tr></thead><tbody>' + ''.join(
            f"<tr><td class='num' data-l='N'>{e(x.get('N', ''))}</td><td data-l='Página de curso'><b>{e(x['Página de curso'])}</b></td><td data-l='Estado'>{est(x)}</td><td class='arch' data-l='Archivo'>{e(x['Archivo']) or '—'}</td><td data-l='Observación'>{e(x.get('Observación', '')) or '—'}</td></tr>" for x in pend) + '</tbody></table></div></details>\n'
    pres_html += fuente('sitio/datos/presentaciones-pendientes.csv')
    # de dónde sale este tablero
    fu, err_f = leer_csv('fuentes.csv', ['Archivo', 'Qué contiene', 'Quién lo actualiza', 'Cómo editarlo', 'Última actualización'])
    fuentes_html = '<h2 id="fuentes">De dónde sale este tablero</h2>\n<ol class="como"><li>En la tabla, abre «editar» del archivo que quieres cambiar (GitHub pide entrar con tu cuenta).</li><li>Cambia, agrega o borra la fila; en los CSV las columnas se separan con «;». También puedes bajarlo, abrirlo en Excel y volver a subirlo.</li><li>Pulsa «Commit changes». El tablero se rehace solo en 1 a 2 minutos.</li></ol>\n'
    if err_f: fuentes_html += aviso('sitio/datos/fuentes.csv', err_f)
    else:
        def celda_ed(x):
            c = x['Cómo editarlo']; a = x['Archivo']
            if c.startswith('http'): return f'<a href="{e(c)}" target="_blank" rel="noopener">editar</a> · <a href="{GH}blob/main/{e(a)}" target="_blank" rel="noopener">ver</a>'
            return e(c) + (f' · <a href="{GH}blob/main/{e(a)}" target="_blank" rel="noopener">ver</a>' if (REPO / a).is_file() else '')
        def ult(x):
            a = x['Archivo']; return fecha_git(a) if (REPO / a).is_file() else (fecha_git(':(glob)*/lote*/**') if 'lote' in a else x['Última actualización'])
        fuentes_html += '<div class="scroll"><table class="apil"><thead><tr><th>Archivo</th><th>Qué contiene</th><th>Quién lo actualiza</th><th>Cómo editarlo</th><th>Última actualización</th></tr></thead><tbody>' + ''.join(
            f"<tr><td class='arch' data-l='Archivo'><code>{e(x['Archivo'])}</code></td><td data-l='Qué contiene'>{e(x['Qué contiene'])}</td><td data-l='Quién lo actualiza'>{e(x['Quién lo actualiza'])}</td><td data-l='Cómo editarlo'>{celda_ed(x)}</td><td class='num' data-l='Última actualización'>{e(ult(x))}</td></tr>" for x in fu) + '</tbody></table></div>\n'
    fuentes_html += fuente('sitio/datos/fuentes.csv')
    # producción programada
    pr = produccion(); prod = ''
    if pr and pr['hojas']:
        nm = lambda x, d=1: f'{x:.{d}f}'.replace('.', ',')
        tph = (tit_con / enlaz) if enlaz else 0
        ocup_h = 60 / pr['min_hoja'] if pr['min_hoja'] else 0
        cada = plan.get('corridas_cada_horas') or pr['sep_h']; cor_dia = 24 / cada if cada else 0; hoj_dia = cor_dia * pr['hojas_corrida']
        techo = plan.get('techo_hojas_semana', 150); pend = n - con_apr
        falta = tot_tit - tit_con; dias_sitio = falta / (hoj_dia * tph) if hoj_dia and tph else 0
        fp = lambda a, b: f"<tr><td>{e(a)}</td><td class='num'><b>{e(b)}</b></td></tr>"
        prod = '<h2>Producción programada</h2>\n<div class="tiles">' + tile(pr['hojas'], 'Hojas nuevas por tarea programada', f"{pr['corridas']} corridas · {pr['desde']} a {pr['hasta']}") + tile(nm(pr['min_hoja'], 0) + ' min', 'Tiempo ocupado por hoja', f"corrida de {nm(pr['hojas_corrida'], 0)} hojas: {nm(pr['min_corrida'], 0)} min (de {nm(pr['min_min'], 0)} a {nm(pr['min_max'], 0)})") + tile(nm(hoj_dia, 0), 'Hojas por día al ritmo actual', f"una corrida cada {nm(cada, 0) if cada == int(cada) else nm(cada)} h, {nm(pr['hojas_corrida'], 0)} hojas por corrida") + tile(nm(hoj_dia * tph, 0), 'Títulos por día (estimado)', f"{nm(tph, 2)} títulos por hoja enlazada, histórico") + tile(pend, 'Hojas esperando APR', 'la revisión de Óscar marca el ritmo real') + '</div>\n'
        prod += '<div class="scroll"><table><thead><tr><th>Indicador</th><th>Valor</th></tr></thead><tbody>' + fp('Hojas por hora de trabajo del modelo (tiempo ocupado)', nm(ocup_h)) + fp('Títulos por hora de trabajo del modelo (estimado)', nm(ocup_h * tph)) + fp('Hojas por hora de reloj al ritmo actual (tiempo continuo)', nm(hoj_dia / 24, 2)) + fp('Títulos por hora de reloj al ritmo actual (estimado)', nm(hoj_dia * tph / 24, 2)) + fp('Hojas por semana al ritmo actual', nm(hoj_dia * 7, 0)) + fp('Techo semanal por cuota del plan (medido: cerca de 1 % semanal por 3 hojas)', f'{techo} hojas') + fp('Correcciones tras rechazo: hojas corregidas · minutos por hoja', f"{pr['corr_hojas']} · {nm(pr['min_corr'])}") + fp('Horas de reloj desde la primera corrida registrada', nm(pr['horas_reloj'])) + fp('Días para cubrir los ' + f'{falta:,}'.replace(',', '.') + ' títulos que faltan, a este ritmo (estimado)', nm(dias_sitio, 0)) + '</tbody></table></div>\n<p class="sub">Tiempo ocupado: lo que el modelo trabaja. Tiempo continuo: lo que pasa en el reloj, con las esperas entre corridas. Los títulos son una estimación: se confirman cuando la hoja se enlaza después del APR. </p>\n' + fuente('taller/pedidos/ESTADO-pedido-20-nov.md', plan_ruta)
    doc = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tablero · Oscar Academy</title>
<style>
:root{{--brand:#8a1f2d;--soft:#f3e3e5;--verde:#2e6b3e;--azul:#1f5f8a;--ocre:#a85f00;--ink:#241a1c;--muted:#6d5f62;--bg:#ffffff;--card:#f7f3f4;--line:#e4d9db}}
@media (prefers-color-scheme:dark){{:root{{--brand:#e58a96;--soft:#3a2327;--verde:#8fd3a0;--azul:#7cc0ea;--ocre:#f0b45a;--ink:#f3ecee;--muted:#b9aaae;--bg:#171214;--card:#211a1c;--line:#3a2f32}}}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",Arial,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:22px 18px 60px}} h1{{color:var(--brand);font-size:1.7rem;margin:0}} .sub{{color:var(--muted);margin:2px 0 18px;font-size:.92rem}}
h2{{font-size:1.1rem;margin:30px 0 10px}} a{{color:var(--brand)}} a:focus-visible,.bar:focus-visible{{outline:3px solid var(--azul);outline-offset:2px}}
.tiles{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}}
.tile{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px 16px}} .tile .v{{font-size:2rem;font-weight:700;line-height:1.1;font-variant-numeric:tabular-nums}} .tile .l{{font-weight:600;font-size:.92rem}} .tile .s{{color:var(--muted);font-size:.8rem}}
.cols{{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin-top:18px}}
.col{{border-radius:12px;padding:14px 16px;border-left:6px solid var(--k);background:color-mix(in srgb,var(--k) 8%,transparent)}} .col h2{{margin:0 0 8px;font-size:1.05rem}} .col .tag{{color:var(--muted);font-weight:400;font-size:.85rem}}
.col ul{{list-style:none;margin:0;padding:0}} .col li{{padding:7px 0;border-top:1px solid var(--line)}} .col li:first-child{{border-top:0}} .col li span{{display:block;color:var(--muted);font-size:.84rem}}
.c1{{--k:var(--verde)}} .c2{{--k:var(--ocre)}} .c3{{--k:var(--azul)}}
.chart{{display:flex;align-items:flex-end;gap:10px;height:215px;padding:10px 12px 0;border-bottom:1px solid var(--line);position:relative}}
.bar{{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;width:44px;position:relative}} .bar i{{display:block;width:22px;background:var(--brand);border-radius:4px 4px 0 0}} .bar b{{font-size:.8rem;font-variant-numeric:tabular-nums}} .bar span{{font-size:.72rem;color:var(--muted);margin-top:4px;position:absolute;bottom:-22px}}
.bar:hover i,.bar:focus i{{opacity:.75}} .bar:hover::after,.bar:focus::after{{content:attr(data-tip);position:absolute;bottom:100%;left:50%;transform:translateX(-50%);background:var(--ink);color:var(--bg);font-size:.78rem;padding:4px 8px;border-radius:6px;white-space:nowrap;z-index:2}}
.chartwrap{{padding-bottom:28px;overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:.9rem}} th,td{{text-align:left;padding:7px 9px;border-bottom:1px solid var(--line);vertical-align:middle}} th{{color:var(--muted);font-weight:600;font-size:.8rem}} .num{{font-variant-numeric:tabular-nums;white-space:nowrap}}
.meter{{height:8px;background:var(--line);border-radius:4px;min-width:90px;overflow:hidden}} .meter i{{display:block;height:100%;background:var(--brand);border-radius:4px}}
.fuente{{font-size:.84rem;color:var(--muted);margin:8px 0 0;padding:6px 10px;border-left:3px solid var(--line);background:var(--card);border-radius:0 6px 6px 0;overflow-wrap:anywhere}} .fuente code{{color:var(--ink)}}
.noed{{font-style:italic}} .error{{color:#fff;background:#a0281e;padding:8px 12px;border-radius:8px;font-size:.9rem}} .det{{display:block;color:var(--muted);font-size:.8rem}} .arch{{overflow-wrap:anywhere;min-width:160px}}
.fuente .f1{{display:block}} .fuente .f1::before{{content:"· "}}
@media (max-width:640px){{table.apil thead{{display:none}} table.apil tr{{display:block;border-bottom:2px solid var(--line);padding:6px 0}} table.apil td{{display:block;border:0;padding:3px 4px;white-space:normal}} table.apil td::before{{content:attr(data-l);display:block;color:var(--muted);font-size:.74rem;font-weight:600}} table.apil td.arch{{min-width:0}}}}
.marcas{{border:2px solid var(--brand);border-radius:14px;padding:4px 16px 14px;margin:14px 0 8px}} .marcas h2{{margin:14px 0 10px;font-size:1.25rem;color:var(--brand)}} .marcas .tile .v{{font-size:2.6rem}}
.orden th button{{all:unset;cursor:pointer;color:var(--muted);font-weight:600;font-size:.8rem}} .orden th button:focus-visible{{outline:3px solid var(--azul)}} .orden th button::after{{content:" ↕";opacity:.5}} .orden th button[data-s="1"]::after{{content:" ▲";opacity:1}} .orden th button[data-s="-1"]::after{{content:" ▼";opacity:1}}
@media (max-width:640px){{.marcas{{padding:2px 10px 12px}} .marcas .tiles{{grid-template-columns:1fr 1fr;gap:8px}} .marcas .tile{{padding:10px 12px}} .marcas .tile .v{{font-size:2.1rem}} .orden th,.orden td{{padding:6px 5px}} .orden .mk{{display:block;margin:0 0 5px}}}}
.mk{{display:inline-block;width:26px;margin-right:8px;vertical-align:middle;border-top:3px solid var(--brand)}} .mk.md{{height:7px;border-bottom:3px solid var(--brand)}} .mk.mp{{border-top-style:dashed}}
.como{{margin:0 0 12px;padding-left:22px}} .como li{{margin:2px 0}}
details{{margin-top:8px}} summary{{cursor:pointer;font-weight:600;padding:6px 0}} .scroll{{overflow-x:auto}} .pie{{color:var(--muted);font-size:.82rem;margin-top:26px}}
</style></head><body><main>
<h1>Tablero de Oscar Academy</h1>
<p class="sub"><a href="selector.html"><b>Elegir qué producir →</b></a> · <a href="#fuentes"><b>De dónde sale este tablero</b></a></p>
<p class="sub">De dónde vengo · dónde estoy · adónde voy. Actualizado el {ahora} (hora de Chile). Enlaces del sitio leídos el {e(en.get('actualizado', '—'))}.</p>
{marcas_html}<div class="tiles">
{tile(n, 'Hojas publicadas', 'versión vigente de cada una')}
{tile(con_apr, 'Con APR de Óscar', f'{pct(con_apr, n):.0f} % de las publicadas')}
{tile(enlaz, 'Enlazadas en el sitio', 'al menos un título las abre')}
{tile(len(sin), 'Sin enlazar', 'publicadas, pero ningún título las abre')}
{tile(f'{tit_con} de {tot_tit:,}'.replace(',', '.'), 'Títulos del sitio con hoja', f'{pct(tit_con, tot_tit):.1f} % del sitio · árbol del 13-nov') if arbol else ''}
</div>
{fuente('HOJAS', 'sitio/enlaces.json', 'sitio/arbol-sitio.json')}
<div class="cols">
<section class="col c1"><h2>✓ De dónde vengo <span class="tag">· últimas aprobadas</span></h2><ul>{col1}</ul>{fuente('HOJAS')}</section>
<section class="col c2"><h2>◐ Dónde estoy <span class="tag">· en curso y pendiente</span></h2>{aviso(plan_ruta, plan_err) if plan_err else ''}<ul>{col2}</ul>{fuente(plan_ruta, 'sitio/enlaces.json')}</section>
<section class="col c3"><h2>→ Adónde voy <span class="tag">· lo que sigue</span></h2>{aviso(plan_ruta, plan_err) if plan_err else ''}<ul>{col3}</ul>{fuente(plan_ruta)}</section>
</div>
{prod}<h2>Hojas aprobadas por día</h2>
<div class="chartwrap"><div class="chart" role="img" aria-label="Hojas aprobadas por día; el detalle está en la tabla de todas las hojas">{barras}</div></div>
{fuente('HOJAS', plan_ruta)}
<h2>Avance por tema</h2>
<div class="scroll"><table><thead><tr><th>Tema</th><th>Lotes</th><th>Hojas</th><th>Enlazadas</th><th>Enlazadas / publicadas</th><th>Última APR</th></tr></thead><tbody>{filas_t}</tbody></table></div>
{fuente('HOJAS', 'sitio/enlaces.json')}
{cursos}<details><summary>Todas las hojas ({n})</summary><div class="scroll"><table><thead><tr><th>Lote</th><th>Hoja</th><th>Tema</th><th>APR</th><th>En el sitio</th></tr></thead><tbody>{filas_h}</tbody></table></div></details>
{fuente('HOJAS', 'sitio/enlaces.json')}
{pres_html}{fuentes_html}
<p class="pie">Se arma solo con <code>sitio/tablero.py</code> a partir del repositorio, de la <a href="enlaces.html">vista de enlaces</a>, del <a href="index.html">árbol del sitio</a> y de los archivos de <code>sitio/datos/</code>. Ver <a href="#fuentes">De dónde sale este tablero</a>.</p>
<script>
document.querySelectorAll('table.orden').forEach(function(t){{t.querySelectorAll('th button').forEach(function(b){{b.addEventListener('click',function(){{
var c=+b.dataset.c,n=b.dataset.n,s=b.dataset.s==='1'?-1:1,tb=t.tBodies[0];t.querySelectorAll('th button').forEach(function(x){{delete x.dataset.s}});b.dataset.s=s;
var f=Array.from(tb.rows);f.sort(function(a,z){{var x=a.cells[c].textContent.trim(),y=z.cells[c].textContent.trim();return s*(n?(parseFloat(x)||0)-(parseFloat(y)||0):x.localeCompare(y,'es',{{sensitivity:'base'}}))}});f.forEach(function(r){{tb.appendChild(r)}})}})}})}});
document.querySelectorAll('table.orden th button[data-c="0"]').forEach(function(b){{b.dataset.s=1}});
</script>
</main></body></html>'''
    (AQUI / 'tablero.html').write_text(doc, encoding='utf-8')
    # copia para guardar en el computador: enlaces completos y aviso de dónde está la versión al día
    W = BASE + 'sitio/'
    local = doc.replace('href="enlaces.html"', f'href="{W}enlaces.html"').replace('href="selector.html"', f'href="{W}selector.html"').replace('href="index.html"', f'href="{W}index.html"')
    local = local.replace('<p class="sub">De dónde vengo', f'<p class="sub"><b>Copia guardada el {ahora}.</b> La versión al día está en <a href="{W}tablero.html">{W}tablero.html</a>.</p>\n<p class="sub">De dónde vengo', 1)
    (AQUI / 'Tablero_OA_copia_local.html').write_text(local, encoding='utf-8')
    print(f'tablero: {n} hojas, {con_apr} con APR, {enlaz} enlazadas, {len(sin)} sin enlazar, {tit_con}/{tot_tit} títulos')

if __name__ == '__main__': main()

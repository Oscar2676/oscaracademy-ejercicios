"""Valida el catálogo documental; no revisa ni modifica piezas de alumnos.
Uso: python intercambio/entregas/E-0058/validar.py
Solo biblioteca estándar. No escribe archivos.
"""
import collections
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parent
catalogo = json.loads((root / 'catalogo.json').read_text())
evidencia = json.loads((root / 'evidencias.json').read_text())
md = (root / 'catalogo.md').read_text()
informes = evidencia['informes']
hallazgos = evidencia['hallazgos']
apartados = evidencia['verificaciones_pendientes_sin_defecto_probado']
matematicos = evidencia['errores_matematicos']

assert len(informes) == 54
assert len({x['pieza'] for x in informes}) == 54
assert sum(x['pieza'].startswith('E-0014-') for x in informes) == 43
assert sum(x['pieza'].startswith('E-0002-') for x in informes) == 10
assert sum(x['pieza'] == 'E-0001' for x in informes) == 1
assert len({x['id'] for x in hallazgos + apartados}) == len(hallazgos + apartados)
by_id = {x['id']: x for x in hallazgos}
types = {x['tipo_interno'] for x in catalogo}
assert all(x['tipos'] and set(x['tipos']) <= types for x in hallazgos)
assert not set(x['id'] for x in apartados) & set(by_id)
assert {x['pieza'] for x in hallazgos} == {x['pieza'] for x in informes}

agregados = 0
for i, c in enumerate(catalogo, 1):
    occurrences = [x for x in hallazgos if c['tipo_interno'] in x['tipos']]
    assert c['codigo'] == f'D-{i:03}'
    assert c['top10'] == (i <= 10)
    assert c['frecuencia_total'] == len(occurrences)
    assert c['frecuencia_piezas'] == len(set(x['pieza'] for x in occurrences))
    assert c['puntuacion'] == c['frecuencia_piezas'] * c['peso_gravedad']
    assert set(x['evidencia'] for x in c['ocurrencias']) == set(x['id'] for x in occurrences)
    assert len(c['ocurrencias']) == len(set(x['evidencia'] for x in c['ocurrencias']))
    assert len(c['ejemplos']) == min(3, c['frecuencia_piezas'])
    assert c['reglas'] and c['regla_nueva'] is None
    for e in c['ejemplos']:
        assert e['evidencia'] in {x['id'] for x in occurrences}
    row = f"| {'TOP10' if c['top10'] else '—'} | {c['codigo']} | {c['nombre']} | {c['frecuencia_piezas']} | {c['frecuencia_total']} | {c['gravedad']} | {c['puntuacion']} |"
    assert row in md
    assert c['verificacion_previa'] in md
    for e in c['ocurrencias']:
        assert e['url'] in md and e['evidencia'] in md
    agregados += 3

order = lambda c: (-c['puntuacion'], -c['frecuencia_piezas'], -c['frecuencia_total'], c['tipo_interno'])
assert catalogo == sorted(catalogo, key=order)
assert len(matematicos) == 28
assert len({(m['pieza'], m['hallazgo']) for m in matematicos}) == 28
assert len({m['pieza'] for m in matematicos}) == 9
math_in_catalog = {m['id']: m for c in catalogo for m in c['errores_matematicos']}
assert math_in_catalog == {m['id']: m for m in matematicos}
for m in matematicos:
    assert m['evidencia'] in by_id
    assert m['estado'] == 'pendiente'
    assert m['id'] in md and m['hallazgo'].replace('|', '\\|') in md
for source in informes:
    assert re.fullmatch('[0-9a-f]{40}', source['ref'])
    assert re.fullmatch('[0-9a-f]{64}', source['sha256'])
    assert source['url'] in md and source['sha256'] in md
for q in [str(x) for x in range(1, 29)] + [f'P{x}' for x in range(1, 5)]:
    assert re.search(r'^\| ' + q + r' \| (sí|no|no aplica) \| .+ \|$', md, re.M)

print(json.dumps({
    'informes': len(informes), 'hallazgos_clasificados': len(hallazgos),
    'observaciones_apartadas': len(apartados), 'tipos': len(catalogo),
    'agregados_rehechos': agregados, 'agregados_coinciden': agregados,
    'diferencias': 0, 'errores_matematicos_unicos': len(matematicos),
    'piezas_con_error_matematico': 9, 'controles_con_evidencia': 32,
    'nota': 'Valida coherencia documental. No certifica la clasificación humana ni los originales.'
}, ensure_ascii=False, indent=2))

# PEDIDO P-0014 · para ChatGPT · 2-dic-2026

**Tipo:** revisar (rol de revisor, P-0010). Imágenes autorizadas por Óscar el 2-dic-2026; los `.pptx` no se suben.

**Piezas:** 43 presentaciones de materia hechas antes (con GPT), última versión de cada una, en `intercambio/fuentes/laminas/<carpeta>/l-NNN.jpg`. Una entrega por presentación, en el orden de la tabla, sin acumular.

| N° | Carpeta | Láminas |
|---|---|---|
| 1 | `algebra-2a-parte-tomo-01-rev01` | 95 |
| 2 | `algebra-2a-parte-tomo-02-rev01` | 86 |
| 3 | `algebra-2a-parte-tomo-03-rev01` | 65 |
| 4 | `algebra-2a-parte-tomo-04-rev01` | 82 |
| 5 | `algebra-2a-parte-tomo-05-rev01` | 70 |
| 6 | `algebra-2a-parte-tomo-06-rev01` | 38 |
| 7 | `algebra-i-2a-parte-tomo-01-rev01` | 58 |
| 8 | `algebra-i-2a-parte-tomo-02-rev01` | 81 |
| 9 | `algebra-i-2a-parte-tomo-03-rev01` | 38 |
| 10 | `algebra-i-2a-parte-tomo-04-rev01` | 90 |
| 11 | `algebra-i-2a-parte-tomo-05-rev01` | 86 |
| 12 | `algebra-i-2a-parte-tomo-06-rev01` | 37 |
| 13 | `algebra-i-2a-parte-tomo-07-rev01` | 99 |
| 14 | `algebra-i-parte-01-rev02` | 77 |
| 15 | `algebra-i-parte-02-rev02` | 59 |
| 16 | `algebra-i-parte-03-rev02` | 54 |
| 17 | `algebra-i-parte-04-rev02` | 57 |
| 18 | `algebra-i-parte-05-rev02` | 73 |
| 19 | `algebra-parte-01-rev02` | 76 |
| 20 | `algebra-parte-02-rev02` | 90 |
| 21 | `algebra-parte-03-rev02` | 62 |
| 22 | `algebra-parte-04-rev02` | 89 |
| 23 | `algebra-parte-05-rev02` | 65 |
| 24 | `algebra-parte-06-rev02` | 97 |
| 25 | `binomio-de-newton-rev03-publicada` | 99 |
| 26 | `de-la-sumatoria-a-la-integral-v4` | 21 |
| 27 | `ecuaciones-diferenciales-ii-rev02` | 33 |
| 28 | `ecuaciones-diferenciales-integrada-rev01` | 23 |
| 29 | `ed01-campos-de-pendientes-alternativa-b-rev03` | 53 |
| 30 | `ed02-tipos-de-soluciones-rev01` | 46 |
| 31 | `ed03-modelos-exponenciales-rev01` | 50 |
| 32 | `ed04-ecuaciones-primer-orden-rev01` | 53 |
| 33 | `ed05-exactas-y-factores-integracion-rev02` | 60 |
| 34 | `ed06-modelo-logistico-rev02` | 103 |
| 35 | `estadistica-integral-rev05` | 61 |
| 36 | `estadistica-prototipo-rev04` | 23 |
| 37 | `factorial-rev03-publicada` | 118 |
| 38 | `funciones-rev01` | 168 |
| 39 | `geometria-analitica-v5` | 31 |
| 40 | `integral-de-riemann-v6` | 33 |
| 41 | `numeros-combinatorios-rev02` | 37 |
| 42 | `numeros-complejos-v001` | 41 |
| 43 | `propiedades-de-los-logaritmos-v4-publicada` | 21 |

**Qué revisar en cada una (prompt maestro v2, Partes 5 y 6):** el mismo método de P-0011.
- R1 matemática: rehaz cada cuenta y cada paso con código; restricciones y dominios; ningún paso saltado; definiciones contrastadas con dos fuentes académicas, con enlace exacto.
- R2 alumno: dónde se pierde un alumno que la ve por primera vez; símbolos sin presentar; explicaciones que no dicen qué operación se hizo.
- R3 dibujo: rótulos que tapan curvas, figuras que no coinciden con los números, letra ilegible, texto superpuesto.

Además, por cada una: cuántas láminas podrían fundirse según la regla O10 (láminas seguidas que solo agregan un paso), sin achicar la letra bajo el 80 %.

**Qué devolver:** `intercambio/entregas/E-0014-NN/informe.md` (NN = número de la tabla), rama `entrega/E-0014-NN`, con lista numerada de defectos (lámina, qué dice, qué debería decir, por qué, gravedad: error matemático / paso faltante / confunde / menor) y veredicto «pasa» o «vuelve a producción». Prioriza los errores matemáticos: si encuentras uno, déjalo arriba del informe.

**Qué no hacer:** no publicar; no editar las láminas; no tocar nada fuera de `intercambio/entregas/`; no fusionar a producción.

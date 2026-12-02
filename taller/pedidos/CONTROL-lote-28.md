# Control del prompt maestro · Lote 28 · Determinantes

Fecha: 25-nov-2026 (última corrida: 1-dic-2026 08:21 UTC). Estado: **en curso**. Ninguna hoja tiene APR. Ninguna hoja tiene 24 de 24. Último control independiente: H01 v008, 12 de 24; H02 v007, 14 de 24; 0 errores de cálculo en las dos (fichas al final). Sigue: corregir los «no» de H01 y H02 y volver a revisarlas completas; después H03.

## Resultado del primer control (3 revisores independientes)

- Errores matemáticos: **0** en las 11 hojas.
- Hojas con 24 de 24: **0 de 11**.

| Hoja | Versión antes | Puntaje antes | Versión ahora |
|---|---|---|---|
| H01 Determinante de segundo orden | v004 | 15/24 | v005 |
| H02 Determinante de tercer orden | v004 | 16/24 | v005 |
| H03 Regla de Sarrus | v004 | 19/24 | v005 |
| H04 Propiedades | v005 | 13/24 | v006 |
| H05 Traspuesta | v004 | 17/24 | v005 |
| H06 Producto | v004 | 17/24 | v005 |
| H07 Filas y columnas | v004 | 18/24 | v005 |
| H08 Cramer | v004 | 15/24 | v005 |
| H09 Sistemas | v003 | 15/24 | v004 |
| H10 Notación | v003 | 15/24 | v004 |
| H11 Escala de áreas | v003 | 14/24 | v004 |

El puntaje «ahora» **no está medido**: falta el segundo control independiente.

## Corregido en esta ronda

- Textos: términos explicados antes de usarse, casos límite avisados, productos escritos, igualdades apiladas (H01–H11).
- Leyendas bajo cada animación: números redondeados primero y expresiones en notación matemática.
- H02: mini-matrices que quedan en cada paso (fila y columna tapadas, menor en azul).
- H08: Δ, Δx y Δy quedan armados en la lista hasta el final.
- H09: punto de corte con sus coordenadas numéricas y guías a los ejes.
- H10: área escrita sobre el paralelogramo.
- H11: punto (0; k) con su número.
- Rótulos que se pisaban: H01, H06, H08, H10, H11.

## Pendiente (hallazgos de los revisores aún sin corregir)

- H01: figura con ángulo, base y altura en el recuadro del área.
- H02: coordenadas de u, v, w y «base: área 4» en la segunda animación.
- H03: segunda animación numérica; producto escrito sobre cada banda.
- H04: prueba o aviso de la triangular inferior; base y altura dibujadas; saltos entre pasos; rótulos de mini-figuras.
- H05: las otras tres propiedades por columnas; diagonales dibujadas con su signo; coordenadas en las puntas.
- H06: flechas de factor ×|B| y ×|A|; coordenadas en las puntas.
- H07: diagonal secundaria dibujada; lectura que se adelanta a la celda.
- H08: dígitos que viajan cruzando rótulos.
- H10: términos de la entradilla.
- H11: imágenes de las esquinas; rótulos de semiejes y radio.
- Segundo control independiente de las 11 hojas.

## Fuentes leídas para el contraste

- Math Insight, determinantes y área: https://cse-docker-mathinsight-prd-01.cse.umn.edu/relationship_determinants_area_volume
- OpenStax Calculus 3 §2.4: https://openstax.org/books/calculus-volume-3/pages/2-4-the-cross-product
- LibreTexts Nicholson 3.1: https://math.libretexts.org/Bookshelves/Linear_Algebra/Linear_Algebra_with_Applications_(Nicholson)/03%3A_Determinants_and_Diagonalization/3.01%3A_The_Cofactor_Expansion
- GeoGebra, Sarrus: https://www.geogebra.org/m/ud2reec5
- LibreTexts Kuttler 3.2: https://math.libretexts.org/Bookshelves/Linear_Algebra/A_First_Course_in_Linear_Algebra_(Kuttler)/03%3A_Determinants/3.02%3A_Properties_of_Determinants
- OpenStax Algebra & Trig 2e 11.5 y 11.8: https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-8-solving-systems-with-cramers-rule
- OpenStax Intermediate Algebra 4.6: https://openstax.org/books/intermediate-algebra/pages/4-6-solve-systems-of-equations-using-determinants
- LibreTexts Hartman 3.3: https://math.libretexts.org/Bookshelves/Linear_Algebra/Fundamentals_of_Matrix_Algebra_(Hartman)/03%3A_Operations_on_Matrices/3.03%3A_The_Determinant
- LibreTexts Margalit–Rabinoff 4.3: https://math.libretexts.org/Bookshelves/Linear_Algebra/Interactive_Linear_Algebra_(Margalit_and_Rabinoff)/04%3A_Determinants/4.03%3A_Determinants_and_Volumes

## Revisión cruzada de ChatGPT (30-nov-2026)

- **H09 · entrega E-0001** (`intercambio/entregas/E-0001-de-chatgpt.md`): 15 de 15 cuentas y 2 de 2 familias paramétricas coinciden; 24 preguntas: 2 sí, 3 no aplica, 19 no. Dictamen: devolver a producción.
- Corregido en **H09 v005**: clasificación contradictoria cerca de determinante cero en la segunda animación (bloqueante); dominio de precios en el ejercicio C.
- Pendiente en H09: caso a = 0 de la demostración; dominios declarados; rótulos x e y en los ejes; pasos de una sola operación; números del lienzo como fórmula; lista de fuentes; logotipo.
- H01–H08, H10 y H11: pedidas a ChatGPT en P-0002, sin entrega todavía.
- **H01–H08, H10, H11 · entrega E-0002** (10 fichas en `intercambio/entregas/`): 157 de 157 cuentas coinciden. Dictamen en las diez: devolver a producción.
- Defecto común hallado por ChatGPT y **corregido** (30-nov): en las animaciones de deslizador de H01, H02, H04, H05, H06, H08, H10 y H11 el lienzo declaraba «determinante cero» por un umbral (0,02 o 0,05) mientras la lectura mostraba un valor distinto de cero. Ahora dibujo, clasificación y lectura usan el mismo valor redondeado a 2 decimales y «cero» solo cuando ese valor es 0. Versiones nuevas: H01 v006, H02 v006, H04 v007, H05 v006, H06 v006, H08 v006, H09 v005, H10 v005, H11 v005. Verificador: 0 errores.
- Sigue pendiente, por hoja, lo que cada ficha E-0002 lista: figuras con base, altura y cotas; coordenadas en las puntas; pasos de una sola operación; dominios declarados; diagonal secundaria (H07); segunda animación numérica (H03); fuentes en la ficha; logotipo.

## Ficha de control · H01 «Determinante de segundo orden» · v007 (corrida del 1-dic-2026)

Archivo: `determinantes/lote28/H01_determinante_de_segundo_orden.html` · código AL-L28-H01 · v007 · Pendiente de APR.

**Estado: NO pasa la puerta. No está lista para Óscar.** Tres revisores independientes (agentes que no vieron la producción), en dos corridas del 1-dic:

| Vuelta | Puntaje | Errores de cálculo |
|---|---|---|
| Primera | 12 de 24 | 0 (81 comprobaciones rehechas) |
| Segunda | 17 de 24 | 0 (unas 130 líneas rehechas) |
| Tercera (segunda corrida) | 14 de 24 | 0 (37 306 comprobaciones exactas) |

**Por qué bajó en la tercera vuelta:** al corregir, el productor dejó dos fórmulas con una llave sin cerrar (el «Otro caso» del encabezado y el paso 4 de la demostración) y se veían como código en vez de fórmula. El revisor lo encontró; eso solo costó las preguntas 5, 7, 8 y 20. Está corregido, y desde ahora lo comprueban dos pruebas automáticas (llaves balanceadas en `verificar_lote_28.py`; `qa/rigor/latex_crudo.py` con la hoja dibujada). **La versión corregida después de la tercera vuelta no ha sido revisada de nuevo: su puntaje no está medido.**

### Tercera vuelta: qué se corrigió después y qué queda (actualizado 01-dic-2026 05:53 UTC)

| Pregunta | Hallazgo de la tercera vuelta | Estado |
|---|---|---|
| 5, 7, 8, 20 | Dos fórmulas rotas (llave sin cerrar) | Corregido; 0 nodos con LaTeX crudo a 820 y 390 px |
| 7 | Cuatro despejes comentados y no hechos | Corregido (línea intermedia escrita) |
| 5 | Referencias al recuadro equivocado; «a la derecha» por «debajo»; alturas iguales sin decir |v| = √5 | Corregido |
| 10 | «identidad», «opuesto» sin explicar | Corregido. Falta «unidades cuadradas» |
| 20 | «Se usó sin demostrarlo» como párrafo de 18 renglones | Corregido: ahora es una lista |
| 18 | Rótulos encimados en `det2-vivo` y `det2-area`; «y» bajo la franja en teléfono | Corregido; prueba `qa/rigor/solapes_rotulos_lote_28_h01.py`: 0 solapes en 2 280 estados, a 820 y 390 px |
| 14 | (de la segunda vuelta) frases del lienzo que se reemplazaban | Corregido: cada paso deja su frase y su expresión en el registro; el tercer revisor dio «sí» |
| 22 | Logotipo | **Pendiente**: no hay archivo oficial en el repositorio |
| 15 | Ritmo: 7 s por paso (2,8 s de movimiento, 4,2 s quieto); en `det2-area` hay pasos con 3 líneas de lectura; detenciones de 3 s en `det2-vivo` | **Pendiente**: no se vio en movimiento; falta alargar los pasos con más lectura |
| 12 | `det2-area` dibuja 2 de los 5 casos de la altura (faltan 90°, 0° o 180°, flecha nula) | **Pendiente** |
| 6 | Líneas con más de una operación: «√5 · 1/√2 = √2,5» en registro y lectura de `det2-area`; «(1·2)/2 = 2/2 = 1» y «(4·1)/2 = 4/2 = 2» en el encabezado; «3/2 · 6 = 18/2 = 9» en el ejemplo 3 | **Pendiente** |

En teléfono (390 px): 0 fórmulas cortadas y 0 desbordes (medido con la hoja dibujada).

### Qué se corrigió respecto de v006 (primer control, entrega E-0002-H01 de ChatGPT y las dos vueltas de esta corrida)

| Hallazgo | Qué se hizo |
|---|---|
| Falta la figura con el ángulo, la base, la altura y el triángulo rectángulo; caso del ángulo obtuso | Animación nueva `det2-area` (8 pasos): ángulo agudo y ángulo obtuso, con arco, base acotada, catetos 3 y 1 de Pitágoras, altura con marca de ángulo recto, triángulo, prolongación de la base y arco de 180° − θ. |
| Las diagonales se nombran y no se dibujan | Animación nueva `det2-diag` (4 pasos), con letras y con números. |
| Pasos con más de una operación | Encabezado, cuentas del área, demostraciones, ejemplo 4 y ejercicios A, B y C reescritos con una operación por línea y la nota de lo que se hizo. |
| Despejes comentados y no hechos | Hechos línea por línea: cos θ, h, b = ka, d = kc. |
| No se declara el dominio; casos omitidos | Entradas reales. Altura para θ agudo, obtuso, 90°, 0°, 180° y flecha nula. Ida del «múltiplo» en las dos direcciones. «Sin su signo» en la frase del encabezado. |
| Números del lienzo como texto plano; coordenadas y giro sin marcar | En `det2-vivo`: graduaciones, coordenadas, área y sentido de giro como fórmulas y trazos dibujados; ejes x, y, O rotulados. |
| La reproducción de `det2-vivo` nunca mostraba el determinante 0 | Ahora llega exactamente a (−2,1; −0,7) y a (2,1; 0,7), donde vale 0, y se detiene 3 segundos en cada uno. |
| Usado sin demostrar, sin avisar | Aviso ampliado (lista abajo); (p + q)², (p − q)² y (pq)² derivados en la hoja. |
| Símbolos sin lectura, términos sin explicar | Recuadro «Símbolos de esta hoja y cómo se leen»; términos explicados donde aparecen (también «cota»). |
| Texto largo sin recuadros | Encabezado en tres recuadros; «Las letras» como lista; la demostración en su propio recuadro. |
| Fórmulas cortadas a lo ancho | En escritorio (820 px): 0 cortadas. En teléfono: quedan 5 (abajo). |
| **Afirmación falsa introducida en esta corrida** («el triángulo queda dentro del paralelogramo»), hallada por el segundo revisor | Quitada. La fórmula de la altura no dependía de ella. |

### Comprobación por código

- `qa/rigor/verificar_lote_28.py`, bloque «H01 v007»: 0 errores. Cubre el encabezado operación por operación, el segundo caso, las diagonales, los dos casos de base y altura (cos²θ = 1/2, h² = 2,5, Área² = 25, pie de la altura perpendicular), el método con números, binomios, factorizaciones, comprobaciones del ejemplo 4, múltiplos, ejercicios, las dos detenciones de `det2-vivo` y la demostración «determinante 0 ⇔ columna múltiplo» en rejilla de enteros.
- `qa/rigor/barrido_animaciones_lote_28.py`: `det2-vivo`, 4 001 estados, 854 con determinante 0, 0 discrepancias entre dibujo, clasificación y lectura.
- `qa/rigor/latex_crudo.py` (nuevo): 0 fórmulas sin dibujar. `qa/rigor/solapes_rotulos_lote_28_h01.py` (nuevo): 0 rótulos encimados o fuera del lienzo.
- No es exacto (coma flotante): que los ángulos sean 45° y 135°, y los redondeos √10 ≈ 3,16 y √2,5 ≈ 1,58.

### Fuentes

Leídas en corridas anteriores para este lote (lista completa en «Fuentes leídas para el contraste», más arriba); las que tocan esta hoja:

- Math Insight, «The relationship between determinants and area or volume» · https://cse-docker-mathinsight-prd-01.cse.umn.edu/relationship_determinants_area_volume · se comparó: el área del paralelogramo es el valor absoluto del determinante 2×2 y el signo va con la orientación.
- OpenStax, Calculus Volume 3, §2.4 · https://openstax.org/books/calculus-volume-3/pages/2-4-the-cross-product · se comparó: área del paralelogramo como producto de los largos por el seno del ángulo.
- OpenStax, Algebra and Trigonometry 2e, §11.8 · https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-8-solving-systems-with-cramers-rule · se comparó: definición del determinante 2×2 como ad − bc.

**En las dos corridas del 1-dic no se pudo leer ninguna fuente:** la lectura de páginas web no estuvo disponible (se intentó con Math Insight, OpenStax Calculus 3 §2.4 y OpenStax College Algebra 2e §7.8; ninguna cargó). Lo agregado en v007 (figura de base y altura, ángulo obtuso, ángulos de 45° y 135°, casos de 90°, 0° y 180°) **no está contrastado con una fuente leída**; está comprobado solo por código y por los dos revisores. Los revisores tampoco pudieron abrir los enlaces.

### Usado sin demostrar (avisado en la hoja)

Áreas del rectángulo, del triángulo y del paralelogramo; teorema de Pitágoras; definición del seno en el triángulo rectángulo y de seno y coseno entre 90° y 180°; seno no negativo y unicidad del ángulo entre 0° y 180°; u·v = |u||v| cos θ; sen²θ + cos²θ = 1; sen(180° − θ) = sen θ; sen 0° = sen 180° = 0, sen 90° = 1, cos 45° = sen 45° = 1/√2, cos 135° = −1/√2; producto y cociente de raíces; propiedad del producto nulo; relación entre el signo del determinante y el sentido del giro. Sin aviso todavía: las reglas de signos («negativo por negativo da positivo»).

### No se pudo comprobar

- El movimiento en tiempo real (fluidez y ritmo): solo capturas en 12 instantes por animación, con las fórmulas dibujadas, y cálculo de la trayectoria.
- El contraste con fuentes de lo agregado en v007.
- La última versión (posterior a la segunda vuelta) con un revisor independiente.
- Lector de pantalla, modo oscuro y otros navegadores.

### Dudas para Óscar

1. D2 pide demostrar toda propiedad que aparece; K4 pide cada materia en su hoja. Esta hoja usa Pitágoras, el producto punto y las identidades trigonométricas con aviso (B3), sin demostrarlas aquí. ¿Basta el aviso con remisión, o se demuestran dentro de esta hoja?
2. G-2: en H01 la frase de cada paso ahora queda escrita en el registro (ayudante `oaRegF`). Las demás hojas del taller todavía reemplazan la frase en cada paso: ¿se cambian todas así?
4. F7 y F8: ¿hay que dibujar también el producto punto (es un número, sin figura propia)?
3. Falta el archivo oficial del logotipo; sin él ninguna hoja puede llegar a 24 de 24.

### Para las demás hojas del lote (H02–H11)

Lo aprendido en H01 que se repite: pasar `qa/rigor/latex_crudo.py` después de cada cambio; registro con frases (`oaRegF`); graduaciones en un marco, fuera del alcance de las flechas; notas de cada línea bajo la línea (no a la derecha) para que no se corten; `dtDin` en `_det.js` para valores del lienzo como fórmula; la reproducción de las animaciones de deslizador debe pasar exactamente por el caso cero y detenerse; recuadro de símbolos; casos límite en cada demostración.

## Ficha de control · H01 «Determinante de segundo orden» · v008 (corrida del 1-dic-2026 08:21 UTC)

Archivo: `determinantes/lote28/H01_determinante_de_segundo_orden.html` · AL-L28-H01 · v008 · Pendiente de APR.

**Estado: NO pasa la puerta (12 de 24, cuarto revisor independiente). No está lista para Óscar.** Errores de cálculo: 0 (472 igualdades rehechas por el revisor, más 2 601 posiciones y 3 001 instantes de `det2-vivo`).

Hecho en v008 (pendientes de la tercera vuelta): cadenas separadas en una operación por línea en toda la hoja y en las lecturas; animación nueva `det2-casos` (θ = 90°, 0°, 180° y flecha nula); duración de cada paso según lo que hay que leer (`dtRitmo`, `dtDur` en `_det.js`: 4 s + 2,5 s por línea nueva; totales 66,5 s, 38,5 s, 117 s, 128,5 s; `det2-vivo` 30 s); «unidades cuadradas» explicada.

Comprobación por código: `verificar_lote_28.py` sin errores (bloque «H01 v008»); `latex_crudo.py` 0; `solapes_rotulos_lote_28_h01.py` 0 malos (incluye `det2-casos`); `barrido_animaciones_lote_28.py` 0 discrepancias (lo informó el productor).

| Pregunta | Resultado | Qué falta (según el revisor) |
|---|---|---|
| 1, 2, 5, 7, 8, 9, 14, 15, 21 | sí | 15 solo por código: no se vio en movimiento |
| 3, 16, 17 | no aplica | sin recurrencias, diferenciales ni ejes de giro |
| 4 | no | Ejercicio C paso 2: «la cuarta esquina es u + v, coordenada a coordenada» sin definir ni avisar |
| 6 | no | Dos operaciones por línea: «3² + 1² → 9 + 1», «3·1 + 1·2 → 3 + 2», «(−2)² + 1² → 4 + 1», «3·(−2) + 1·1 → −6 + 1»; «se distribuye» del paso 4 de la demostración. Líneas sin nombre: paso 2 (primera línea), lectura de `det2-diag` l. 8, de `det2-casos` l. 7, 12, 20, 24 |
| 10 | no | «ángulo agudo» usado antes de definirse; «opuesto» definido recién en el ejercicio A; «binomio», «incógnita», «ecuación» sin explicar; «·» y «²» sin decir cómo se leen |
| 11 | no | `det2-vivo`: la lista no lleva el título «Cómo leer la animación». A 390 px se salen de su caja lecturas de `det2-diag` (l. 3 y 7), `det2-casos` (l. 11 y parecidas) y `det2-idea` (l. 10) |
| 12 | no | Sin dibujo: producto punto y cos θ; los dos casos numéricos del encabezado (la animación va con letras); paralelogramo del ejemplo 2; terreno del ejercicio C |
| 13 | no | «Demostración: el área es \|ad − bc\|» sin animación; Área² = \|u\|²\|v\|² − (u·v)² no se ve en una figura |
| 18 | no | `det2-area`: «O» tapa la marca inicial de la cota de la base y «u = (3,1)» pisa el borde del paralelogramo. `det2-casos` a 390 px: pregunta encimada con la franja; «sin ángulo y sin altura» encimada con «O»; «h = 0» sin línea guía. `det2-idea`: ac/2 y bd/2 casi ilegibles. (La prueba automática de solapes no los detecta: hay que ampliarla.) |
| 19 | no | Texto plano en el lienzo: «0 grados, 180 grados» en la franja de `det2-casos`; contadores «paso k de N» |
| 20 | no | Entradilla de 12 líneas; primer recuadro de 9; viñeta de Pitágoras y paso 5 de `det2-vivo` muy densos; la demostración «determinante 0 ⇔ múltiplo» comparte recuadro; falta «Para tener en cuenta» |
| 22 | no | Logotipo: no hay archivo oficial en el repositorio |
| 23, 24 | no | La hoja no trae fuentes ni lo no contrastado (están solo en esta ficha) |

Fuentes: **ninguna leída en esta corrida.** La lectura web se intentó con las cinco de la lista de arriba (OpenStax Calculus 3 §2.4, OpenStax Algebra and Trigonometry 2e §11.8, LibreTexts Nicholson 3.1, LibreTexts Margalit–Rabinoff 4.3, Math Insight) y las cinco fueron rechazadas por permiso. `det2-casos` y lo demás de v007 y v008 no está contrastado con una fuente leída.

No se pudo comprobar: movimiento en tiempo real; fuentes; tipografía institucional; anchos distintos de 820 y 390 px (a 360 px el revisor midió 16 fórmulas más anchas que su caja); lector de pantalla y modo oscuro. A medias en `det2-casos`: θ = 0° sin marca de ángulo.

## Ficha de control · H02 «Determinante de tercer orden» · v007 (corrida del 1-dic-2026 08:21 UTC)

Archivo: `determinantes/lote28/H02_determinante_de_tercer_orden.html` · AL-L28-H02 · v007 · Pendiente de APR.

**Estado: NO pasa la puerta (14 de 24, revisor independiente). No está lista para Óscar.** Errores de cálculo: 0 (unas 900 comprobaciones rehechas por el revisor).

Hecho en v007 (entrega E-0002-H02 de ChatGPT y pendientes del primer control): hoja rehecha con entradas reales declaradas, origen de la fórmula en tres casos, una operación por línea, recuadros «Símbolos» y «Se usó sin demostrarlo», triangular demostrada con letras, ejemplo 4 despejado y comprobado, A, B y C completos; `det3-idea` con registro de frases; animación nueva `det3-num` (con números); `det3-vol` rehecha (ejes, coordenadas de u, v y w, «base: área 4», cota de altura, coordenada h y altura |h|, detención de 6,2 s en h = 0). Duraciones: 52,5 s, 82,5 s y 26 s.

De E-0002-H02: corregido el umbral «determinante cero» (ya en v006; ahora comprobado en 1 047 estados), cota que se perdía, ejes y coordenadas, operaciones agrupadas, raíces del ejemplo 4, «largo h» con h negativo, números como texto plano. No corregido: logotipo (no hay archivo) y fuentes (no se pudo leer ninguna).

Comprobación por código: bloque «H02 v007» de `verificar_lote_28.py`: 89 121 comprobaciones (29 093 igualdades leídas de la hoja y de las escenas), 0 errores; `latex_crudo.py` 0.

| Pregunta | Resultado | Qué falta (según el revisor) |
|---|---|---|
| 1, 2, 5, 7, 8, 9, 11, 15, 19, 20, 21 | sí | 15 solo por código |
| 3, 16, 17 | no aplica | |
| 4 | no | Sin avisar: «sumar un negativo es restar su opuesto», «sumar o restar 0 no cambia nada», x·1 = x |
| 6 | no | Ejemplo 3 paso 6 (ei − 0, 0 − 0, aei − 0 + 0); ejemplo 4 pasos 4 y 5; comprobación del ejercicio C (40·30 − 10·0 → 1200 − 0) |
| 10 | no | Paréntesis grandes frente a barras y «:» como división, sin lectura; «incógnita», «factor», «sumando», «término», «ecuación» sin explicar |
| 12 | no | `det3-vol`: el plano gris sin rótulo «suelo». Diagonal principal y la otra, sin dibujo. Sin figura: caja 2·3·4, cuerpo plano del recuadro del signo, propiedad triangular, ejemplos 2 y 4 |
| 13 | no | ei − fh y 4·6 − 5·0 sin las diagonales del menor marcadas; la forma de seis productos sin gráfica |
| 14 | no | `det3-idea` y `det3-num`: la franja de columna y las casillas azules de la matriz grande se reemplazan de un paso al otro y en el paso 5 desaparecen (queda la matriz chica de cada aporte) |
| 18 | no | `det3-vol`: la marca de la cota toca la letra h («-h»); con |h| ≤ 0,3 se amontonan «altura |h|», h y O; ejes x e y sin escala |
| 22 | no | Logotipo |
| 23, 24 | no | La hoja no trae fuentes ni lo no contrastado |

**Dos imprecisiones que el revisor halló (se corrigen primero en la próxima corrida):** en la comprobación del ejercicio C, el área se escribe como el determinante sin valor absoluto; y «el signo dice de qué lado del suelo quedó el cuerpo» vale solo para esa base.

Fuentes: **ninguna leída** (mismo rechazo de permiso). No se pudo comprobar: movimiento en tiempo real; fuentes; modo oscuro e impresión; a 390 px el productor miró solo parte de la página. A medias: en `det3-vol`, degradado simple y aristas ocultas de trazos (H9, H4).

### Dudas para Óscar (se suman a las de arriba)

5. Pregunta 14 en H02: cuando el resaltado pasa de una columna a la siguiente en la matriz grande, ¿basta con que quede la matriz chica de cada aporte, o el resaltado debe quedar también en la grande?
6. Preguntas 23 y 24: ¿las fuentes y lo no contrastado van también dentro de la hoja publicada, o basta la ficha de control? Dos revisores las contaron como «no» por no estar en la hoja.
7. La lectura de páginas web está bloqueada en las corridas programadas: ninguna hoja puede cumplir M1 y M2 con fuentes leídas mientras no se permitan esos dominios (openstax.org, math.libretexts.org, es.khanacademy.org y los demás de la Parte 7).


## Ficha de control · H02 «Determinante de tercer orden» · v008 (corrida del 1-dic-2026, 20:25–23:40 UTC)

Archivo: `determinantes/lote28/H02_determinante_de_tercer_orden.html` · AL-L28-H02 · v008 · Pendiente de APR · sin enlazar.

**Estado: LISTA PARA APR** (régimen del 1-dic: 0 errores matemáticos y preguntas 1 a 10 en «sí» o «no aplica»).

Puntaje del revisor independiente (cuarta vuelta, preguntas 1 a 10): 1 sí · 2 sí · 3 no aplica · 4 sí · 5 sí · 6 sí · 7 sí · 8 sí · 9 sí · 10 sí. Errores matemáticos: 0. Su única imprecisión («cambiar de lugar dos columnas cambia siempre el signo», que no vale con determinante 0) se corrigió en cinco lugares («el determinante pasa a su opuesto; si vale 0, sigue en 0»), y un quinto revisor independiente revisó solo esos cambios: 0 errores; señaló una imprecisión nueva («solo quedan dos direcciones distintas») y dos puntos leves (porqué de «el opuesto de 0 es 0»; «términos centrales»). **Letra chica:** esos tres ajustes de redacción los aplicó el coordinador con la redacción que propuso el revisor y no volvieron a un revisor. Preguntas 11 a 24 (segunda vuelta): 11, 13, 15, 18, 19, 20, 21 sí; 12 y 14 no; 16 y 17 no aplica; 22, 23 y 24 no (no bloquean).

Vueltas en esta corrida: cinco revisores independientes distintos. Primera: 3 imprecisiones y «no» en 4 y 10. Segunda: 1 error (el signo «cambia con cualquier otro orden»: falso, corregido con los seis órdenes calculados), 4 imprecisiones y «no» en 6. Tercera: 3 imprecisiones y «no» en 5 y 10. Cuarta: 0 «no».

Las dos imprecisiones de la ficha anterior quedaron corregidas: el área de la base del ejercicio C va con valor absoluto, y la frase del signo quedó atada al orden u, v, w, con un recuadro nuevo «Para tener en cuenta: el signo depende del orden de las columnas».

Comprobación por código: bloque «H02 v008» de `verificar_lote_28.py`, 103 072 comprobaciones (29 313 igualdades leídas de la hoja y de las escenas), 0 errores; `latex_crudo.py` 0. Cuentas rehechas aparte por cada revisor (120 a 650): todas coinciden.

### Observaciones (para que Óscar decida)
- Pregunta 14: en `det3-idea` y `det3-num` las franjas grises y las casillas azules de la matriz grande se quitan al pasar de paso; queda su copia en la matriz chica de cada aporte, el registro y la lectura (duda 5 de la ficha anterior).
- Pregunta 12: «diagonal principal» y «la otra diagonal» no están dibujadas; «cara opuesta» y «paralelepípedo» no llevan rótulo en `det3-vol`; sin figura propia la caja 2·3·4, el cuerpo plano, la triangular y los ejemplos 2 y 4.
- Pregunta 18 (`det3-vol`): con h < 0 los números del eje x y «u = (2,0,0)» quedan sobre aristas del cuerpo; con h > 0 las marcas 1, 2 y la «y» quedan dentro del cuerpo; arreglarlo pide cambiar la proyección. Las coordenadas de w van bajo la figura, no junto a su punta.
- El recuadro «Para tener en cuenta» adelanta la propiedad del intercambio de columnas, que es de H04 (aquí comprobada en los seis órdenes con h = 2 y avisada).
- El ejercicio C idealiza la jardinera (capacidad = volumen del cuerpo, sin espesor de paredes) y lo dice.

### Fuentes realmente leídas (a través del resumen de la herramienta web)
- OpenStax, Calculus Volume 3, §2.4 «The Cross Product» · https://openstax.org/books/calculus-volume-3/pages/2-4-the-cross-product · desarrollo 3×3 por la primera fila; teorema 2.10 (volumen = valor absoluto del producto triple); intercambiar filas cambia el signo; ejemplo 2.42 (volumen 0 ⇒ coplanares). Coincide. Leída por tramos, no entera.
- LibreTexts, Nicholson, 3.1 «The Cofactor Expansion» · https://math.libretexts.org/Bookshelves/Linear_Algebra/Linear_Algebra_with_Applications_(Nicholson)/03%3A_Determinants_and_Diagonalization/3.01%3A_The_Cofactor_Expansion · signos +, −, +; triangular = producto de la diagonal; intercambio de columnas. Coincide.
- Margalit y Rabinoff, Interactive Linear Algebra, §4.2 · https://textbooks.math.gatech.edu/ila/1553/determinants-cofactors.html · menor, cofactor y fórmula de seis productos. Coincide.

### No se pudo comprobar
Las animaciones en movimiento; modo oscuro e impresión; que las hojas citadas demuestren lo que se les atribuye. Sin logotipo y sin lista de fuentes dentro de la hoja.

### Dudas para Óscar (nuevas)
8. ¿Está bien que H02 adelante «intercambiar columnas cambia el signo» (de H04), comprobado en casos?
9. ¿«Diagonal principal» necesita dibujo propio en esta hoja, o basta el de H01?

## Ficha de control · H01 «Determinante de segundo orden» · v011 (corrida del 2-dic-2026, 07:20–13:10 UTC)

Fuentes: `taller/src/l28/partes/01.art.html`, `01.scene.js`, `_h01.js` (armado nuevo: `cat _txt.js _det.js _h01.js 01.scene.js` → `../01-det.html`). AL-L28-H01 · v011 · Pendiente de APR · **solo en taller**: `determinantes/lote28/` sigue con la v008. Ocho escenas: `det2-idea`, `det2-diag`, `det2-area`, `det2-obtuso` (nueva, sale de partir `det2-area`), `det2-casos`, `det2-vivo`, `det2-ej2` (nueva), `det2-terreno` (nueva). Lienzos solo con el gráfico, a todo el ancho (regla H17); ninguna animación se borró.

**Estado: NO se presenta.** Método de las tres revisiones, tres vueltas con revisores nuevos cada vez (informes en `taller/pedidos/revisiones-2026-12-02/l28h01-*`). Errores matemáticos: 0 en las tres (R1 rehízo 220, 133 y 132 cuentas; todas coinciden; 6 602 estados de `det2-vivo` sin diferencias).

| Vuelta | Versión | R1 (1–4, 25) | R2 (5–10, 20, 21, 26) | R3 (11–19, 27, 28) | Defectos |
|---|---|---|---|---|---|
| 1 | v009 | todo sí (8 ajustes) | no: 5, 6, 10, 26 | no: 11, 12, 13, 18 | 39 |
| 2 | v010 | todo sí (4 ajustes) | no: 5, 6, 8, 10, 20, 26 | no: 11, 12, 18, 28 | 35 |
| 3 | v011 | no: 2, 4 | no: 5, 6, 8, 10 | no: 12, 13, 18, 19 | 21 |

Lo pendiente del 1-dic (preguntas 4, 6 y 10; línea cortada a 390 px) quedó corregido en v009.

### Lo que falta (tercera vuelta, sobre v011)
- R1 (5): condición de √p·√q (basta q ≥ 0); avisar dónde se definen sen y cos de 0°; nombre de la matriz en «Para tener en cuenta»; texto alternativo de `det2-vivo`; una frase de «Cómo leer».
- R2 (10): los dos casos de «La regularidad» tienen b = c = 1 (hace falta uno con bc ≠ 1); «número por fracción» sin porqué; «antihorario/horario» usados antes de explicarse; un reemplazo sin nombre en `det2-area` paso 5; origen de (m − 6)(m + 6) en el ejercicio B; cuatro ajustes de redacción.
- R3 (6): catetos de v sin dibujar en `det2-area` y `det2-obtuso`; h = |v| sen(180° − θ) = |v| sen θ no está escrito en el lienzo; tres rótulos partidos en dos renglones (dos a 390 px, uno a 820 px); «h = 0» sin guía a 390 px.
- Después: vuelta completa de R1, R2 y R3 con revisores nuevos.

### Comprobación por código
`qa/rigor/verificar_lote_28_h01.py`: 23 306 comprobaciones, 0 errores. `latex_crudo.py`: 0; `verificar_tex.py`: 0 falsas. `medir_rotulos_l28_h01.py`: 0 fallas a 820 px; a 390 px, 3 casos del rótulo «180° − θ». `verificar_lote_28.py`: bloque H01 sin errores; marca 2 errores de molde en H02 (espera «v008 · Pendiente de APR» y H02 ya tiene APR): falta poner al día ese bloque.

### Fuentes realmente leídas (a través del resumen de la herramienta web)
- Encyclopedia of Mathematics, «Determinant» · https://encyclopediaofmath.org/wiki/Determinant · caso n = 2, cambio de signo al intercambiar filas, det = 0 ⇔ dependencia lineal (productor y dos R1).
- MIT OCW 18.013A §4.1 · https://ocw.mit.edu/ans7870/18/18.013a/textbook/HTML/chapter04/section01.html · «ad − bc» y área = valor absoluto (la imagen de la fórmula no cargó).
- LibreTexts (Lebl y Trench), A.6 «Determinant» · https://math.libretexts.org/Courses/Lake_Tahoe_Community_College/MAT-204%3A_Differential_Equations_for_Science_(Lebl_and_Trench)/11%3A_Appendix_A-_Linear_Algebra/11.06%3A_A.6-_Determinant · ad − bc, área = |det A|, signo como orientación.
- No contrastado con fuente: la deducción «rectángulo menos lo que sobra», la demostración por sen² + cos² y los casos de 0°, 90° y 180°. OpenStax Algebra and Trigonometry §11.8 y Margalit–Rabinoff §4.3: lectura bloqueada por permiso.

### No se pudo comprobar
Animaciones en movimiento y ritmo (ahora más largas: `det2-idea` 264 s); modo oscuro.

### Dudas para Óscar
1. ¿Basta el aviso para el producto punto u·v = |u||v| cos θ, o hay que dibujarlo?
2. ¿Están bien esas duraciones?

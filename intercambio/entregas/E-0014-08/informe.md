ENTREGA E-0014-08 · de ChatGPT · 2026-12-02 21:13 UTC
Responde al pedido: P-0014, pieza8 de43; marco P-0010.

Qué hice:
Leí las81 láminas de «Álgebra I ·2ª parte ·Tomo2 de7» REV01 completas, sin editarlas.
Rehíce manualmente cuentas, dominios, signos, demostraciones e interpolaciones, con138 comprobaciones reproducibles; abrí fuentes de Rice/OpenStax y Lamar.
Revisé lectura y dibujos y estimé O10, sin inferir reproducción o edición desde JPG.

Resultado: informe.md, recalcular.py, cuentas.json, O10.md e insumos.json en intercambio/entregas/E-0014-08/.

**Dictamen: vuelve a producción. Prioridad matemática: restricción incompleta de h enL39–41 (defecto1).** Las138 comprobaciones de cuentas coinciden;0 discrepancias aritméticas. El dominio declarado de g limita h, aunque el texto diga «cualquier separación h≠0». No declara aprobación ni sustituye tres revisiones por agentes distintos.

## Control

24 preguntas originales,25–28 vigentes y cuatro de presentaciones. No comprobable se responde no, sin presentarlo como fallo técnico demostrado. O11 admite imágenes de fórmulas antiguas.

| # | Respuesta | Evidencia |
|---|---|---|
| 1 | sí |138 comprobaciones coinciden y81 láminas leídas. Incluye identidades, conjuntos exactos, límites y signos parametrizados. Restricción defectuosa se separa en2. |
| 2 | no |L39–41 dice cualquier h≠0 para g definida en[-3,3]; falta h∈[-3,3] y basta0<|h|<3 al tomar límite. D1. Otros dominios y extremos correctos. |
| 3 | no aplica |No hay recurrencias. |
| 4 | sí |L9 avisa cuadrado no negativo como propiedad de orden previa;L38 declara derivada y reglas de límites como prerrequisitos cuya teoría general no demuestra. Interpolación lineal/modelos ilustrativos declarados L54/60–61/68/77. |
| 5 | no |L23 introduce candidatos sin desigualdades desarrolladas; L42 da cociente sin sustitución completa;L79 cambia a magnitudes sin operación de signo explícita. D2. |
| 6 | no |Mayoría de cuentas sí separadas. L29 distribuye y simplifica potencias en el mismo paso;L42 sustituye dos valores implícitos;D2. |
| 7 | no |q(h)−q(0) y razón porh no se escriben antes deh³/h L42;D2. |
| 8 | no |Cota x²≤9 L13 razonada verbalmente pero no desarrollada desde−3≤x≤3; demostración deL23 necesita puentes. D2. |
| 9 | sí |Pruebas anuncian objetivo y método: máximo/minimo L9/13, no extremos L23, diferencia de cuadrados L28, crecimiento L30. No confunde un ejemplo con prueba universal L7. |
| 10 | no |∈,intervalos,≤,≥,⇔,⇒ y∪ aparecen sin lectura inicial en este tomo; prima sí se lee L38; límite L41 se explica pero no se lee la notación completa. D3. |
| 11 | no |Franjas genéricas en la mayoría;L5/62 sí dan guía de lectura. Faltan guías específicas de comparación y secante. D5. Movimiento no recibido. |
| 12 | no |Sin dibujo de los candidatos deL23, factores(a−b),(a+b) L28–36 ni tangentes laterales de esquina L44–45;D4. Las funciones principales sí tienen gráfica. |
| 13 | no |Faltan diferencias verticales g(b)−g(a), comparación de dos entradas arbitrarias y magnitudes de enfriamiento sobre figura;D4. |
| 14 | no |JPG no prueban clics ni permanencia; promesa L2 no es prueba. |
| 15 | no |Imágenes fijas no permiten comprobar movimiento/ritmo. |
| 16 | no aplica |No se usa diferencial. h es separación finita, no diferencial. |
| 17 | no aplica |No hay giro. Ejes de simetría sí se indican en gráficas; no se confunden con rotación. |
| 18 | no |Datos y coordenadas recibidos coinciden; faltan Δx=h yΔy=−h² en secante, y cotas de diferencias en temperatura. D4. Tamaños pequeños sin certificar. |
| 19 | sí |Expresiones renderizadas sin LaTeX crudo; no prueba edición ni que no sean imágenes permitidas porO11. |
| 20 | sí |Tarjetas de color, figuras y textos breves. |
| 21 | no |Dos bloques A/B/C con pista y solución, C cotidiano. Pasos/dibujos pendientes D2/D4; mantenerlos, sin reemplazar ejercicios por otros. |
| 22 | no |Código,REV01,estado y crédito visibles; literal de crédito distinto deK7. Oficialidad del logo no comprobable. D7. Solo logo no bloqueante. |
| 23 | no |L80 remite notas/ficha no recibidas. Este informe sí aporta fuentes abiertas; no bloqueante según régimen. |
| 24 | no |L80 remite límites a ficha no recibida. Propios declarados abajo; no bloqueante. |
| 25 | sí |Extremo absoluto compara todo dominio L8; local compara entorno interior L21; coinciden con OpenStax4.3 y Lamar4.3, incluida convención bilateral explícita. Crítico L38 distingue derivada nula/no existente y pertenencia al dominio; ejemplo x³ no implica extremo. |
| 26 | no |Lecturas al primer uso no completas D3; no se infiere del tomo anterior una lectura presente en este archivo. |
| 27 | sí |Extremos/crecimiento con parábola, derivada con secante sobre curva; cúbica y esquina como contraejemplos. Rectas de interpolación legítimas y avisadas, no reemplazan el concepto general de derivada. |
| 28 | no |Sin HTML820/390px no se verifican ancho ni fuentes. Gráficas pequeñas junto a tarjetas enJPG;D5. |
| P1 | no |PPTX privado no recibido: edición de textos/cajas/figuras no comprobable. O11 admite fórmulas antiguas como imágenes. |
| P2 | no |Fuente de fórmulas no recibida; puede existir en notas privadas. Script de recálculo no la sustituye. |
| P3 | sí |L81:«Fin» y«Muchas gracias». |
| P4 | no |Sin HTML/PPTX no se compara contenido y pasos entre formatos. |

## Defectos numerados

1. **Láminas39–41 · error matemático (restricción incompleta).** Qué dice: «La figura muestra h=1; la deducción utiliza cualquier separación h≠0». Qué debería decir: Para g:[−3,3]→ℝ y punto0, exigir h∈[−3,3]\{0}; al tomar límite basta0<|h|<3. Por qué: g(h) no existe en el dominio declarado si h=4, por ejemplo. La simplificación−h y el límite0 son correctos para incrementos admisibles; no extender el dominio sin avisar. Completar la condición, no cambiar el resultado.

2. **Láminas13,23,29–36,42–43,53,79 · paso faltante.** Qué dice: Cotas y comparaciones verdaderas con transiciones comprimidas. Qué debería verse: De−3≤x≤3 separar x≥0/x<0 para obtener0≤x²≤9 sin elevar una desigualdad de signo mixto; enL23 derivar x/2>0 y x−x/2=x/2>0; ((x+1)/2)−x=(1−x)/2>0 y1−(x+1)/2=(1−x)/2>0. EnL29 separar distribuir de calcular a·a=a² y b·b=b². EnL32/35 probar los signos con a<b y las cotas, y enL33/36 sumar g(a) a ambos miembros antes de cancelar. EnL42 escribir(q(h)−q(0))/h=(h³−0)/h antes de cancelar. EnL53 escribir a−2<b−2 tras restar2 a ambos miembros. EnL79 pasar de−20 y−10 a magnitudes20 y10 explícitamente (sin introducir valor absoluto sin leerlo). Por qué: No hay resultado aritmético falso; falta una operación nombrada por transición.

3. **Láminas4,8–9,13,25–26,39–43 · confunde.** Qué dice: Condiciones y símbolos matemáticos sin lectura inicial completa. Qué debería verse: Leer∈ «pertenece», cada intervalo con extremos,≤/≥,⇔ «si y solo si»,⇒ «implica»,∪ «unión»,≠ «distinto de» y lim h→0 «límite cuando h tiende a cero» antes de usarlos. Por qué: La explicación conceptual no reemplaza pronunciación del símbolo. f′(c) sí se lee enL38; conservarlo. No repetir glosarios completos en cada lámina, sí presentar cada símbolo al primer uso del tomo.

4. **Láminas23,28–36,39–45,65–67,77–79 · confunde.** Qué muestra: Curvas correctas, sin todas las cantidades de la prueba rotuladas. Qué debería verse: Candidatos x/2,x,(x+1)/2 sobre y=x; a,b y g(a),g(b) con diferencias verticales y signo; en secante P=(0,4),Q=(h,4−h²), Δx=h yΔy=−h² con caso numérico h=1 conservado. Dibujar tangentes laterales de pendientes−1 y1 en la esquina y tangente horizontal y=0 en x³. En temperatura marcar alturas finales/iniciales y diferencias4,−6; en bebida mostrar descensos20 y10 con mismo intervalo de5min. Por qué: F7/F8 yH6: cada expresión debe poder señalarse; no limitar figura al estado final. No hace falta derivar teoría de límites ya declarada como prerrequisito.

5. **Láminas4–79 con figura · confunde.** Qué muestra: Franjas«Curvas y puntos rotulados», figura pequeña junto a cuentas. Qué debería verse: Guía específica de qué eje/punto/diferencia mirar, figura y letra ampliadas y prueba H17 enHTML820/390px. Por qué: No basta título genérico. L62 sí explica proyectar tiempo→gráfico→temperatura yL5 orienta lectura; conservarlos. No se encontró una superposición inequívoca: no se inventa. Una imagen no certifica tamaño tipográfico ni teléfono.

6. **Pares de O10.md · menor.** Qué muestra: Secuencias de dos pasos por lámina con figura idéntica o sin figura. Qué debería verse:27 pares candidatos,81→54, letra≥80% solo donde ahorra páginas, un clic por paso y permanencia. Por qué: O10. No ejecutado y condicionado a cabida; completar dibujos/pasos puede cambiar total. No unir páginas donde cambia figura.

7. **Láminas1–81 · menor.** Qué dice:«creado por Óscar Morales León con asistencia IA». Qué debería verse:«Creado por Oscar Morales León asistido por IA.» segúnK7 en copia corregida. Por qué: Literal del contrato; código,versión y estado sí existen. No se redibuja logo oficial. L80 remite fuentes/límites a notas/ficha no recibidas; no se afirma su ausencia en original.

## Cuentas rehechas

138 comprobaciones:138 coinciden,0 discrepancias de cuentas. No son138 ejercicios: incluyen identidades, extremos, conjuntos solución, límites, signos universales y datos de figuras. Reproducir con Python3+SymPy: `python intercambio/entregas/E-0014-08/recalcular.py`; solo escribe cuentas.json junto al script.

Rehechos: g(x)=4−x² en[−3,3], recorrido[−5,4], máximo4 en0 y mínimo−5 en±3; cuentas de0,1,±3; acotación y multiplicación por−1 con cambio de orden; entorno local(−1,1); identidad f(x)=x en(0,1) sin extremos mediante dos candidatos interiores. Signos positivo(−2,2), negativo[−3,−2)∪(2,3], ceros±2; identidad diferencia de cuadrados y diferencia g(b)−g(a). Para CUALQUIER par izquierdo se parametrizó b=−v,a=−v−u con u>0,v≥0 y para el derecho a=v,b=v+u: el producto tiene signo correspondiente. No se usa muestreo como prueba universal.

También x−3 en[0,2] tiene recorrido[−3,−1]; cociente incremental−h y límite0, secante h=1 por(0,4),(1,3) con pendiente−1; q=x³ con derivada0 en0 y signos opuestos alrededor; |x| con pendientes laterales−1/1 y mínimo0. p=3−(x−1)², máximo3 en1; r=x−2 positiva en(2,4] y creciente en todo[−1,4]; V=9−(t−3)² en[0,6],0≤V≤9 litros y máximo en3min.

Temperatura: datos(0,8),(2,12),(4,12),(6,6); diferencias0,+4,−6; interpolantes8+2t,12,24−3t con tiempos en horas; T(1)=10°C. Altura H=4−(t−2)² en[0,4], valores0,3,4,3,0m; ceros0/4s y misma altura3m en1/3s. Bebida80→60→50°C con intervalos de5min: diferencias−20/−10, magnitudes20>10; pendientes adicionales−4/−2°C por minuto. Modelos declarados ilustrativos, no se certifica física real ni se extrapola fuera del dominio.

La restricción D1 es textual/de dominio, no un desacuerdo numérico del script. Valores de curvas y proyecciones coinciden; no se certifica cada píxel ni reproducción.

## Fuentes leídas

Abiertas realmente el2-dic-2026; comparación propia, sin copiar:

- OpenStax/Rice · Calculus Volume1 §4.3, Maxima and Minima, Absolute Extrema/Local Extrema/Critical Points · https://openstax.org/books/calculus-volume-1/pages/4-3-maxima-and-minima · contrastéL8–23 y38–45: comparación en todo dominio frente a entorno, extremo como valor alcanzado, crítico no suficiente y posible falta de derivada. Coinciden ejemplos x³ y esquina. D1 exige respetar dominio al evaluar incrementos.
- Paul Dawkins/Lamar · CalculusI §4.3, Minimum and Maximum Values, definición y ejemplos1–5 · https://tutorial.math.lamar.edu/Classes/CalcI/MinMaxValues.aspx · segunda fuente de máximo/mínimo absoluto y relativo. ComparéL8/20/21/22/43; convención de extremos locales interiores/bilaterales explícita y coherente conL21. No se marca como error que los bordes se revisen aparte para extremos absolutos.
- OpenStax/Rice · College Algebra2e §3.3, Rates of Change and Behavior of Graphs · https://openstax.org/books/college-algebra-2e/pages/3-3-rates-of-change-and-behavior-of-graphs · comparéL26–37 y61–79: crecimiento compara entradas/salidas, signo compara con cero; cambio total conserva orden final−inicial y difiere de tasa. El material no divide los cambios por tiempo: no confundir4°C con4°C/h. Interpolación y unidades del modelo sí se declaran.

## No pude comprobar

81 JPG854×480 leídos en contactos identificados; L34 inspeccionada además a resolución original para descartar una aparente numeración cortada de la vista reducida: su1/2 son correctos. No recibidos PPTX privado,HTML,notas/ficha ni fuente de fórmulas. Sin comprobación de clics,permanencia,ritmo,móvil,teclado,edición,equivalencia,fuentes tipográficas,80% o cabida final deO10. No se pide subir original privado ni se afirma que formatos/notas no existan allí. No se certifica logo oficial desde marca de texto. Revisión de contenido de81 imágenes completa; reproducción técnica sin certificar.

## Usado sin demostrar (y avisado en la pieza)

L9: cuadrado no negativo como propiedad de orden previa. L38: derivada y reglas elementales de límites, sin demostrar teoría general. L61/77: interpolación lineal adoptada para unir datos. Modelos de depósito/pelota ilustrativos L54/68, con dominio y límites explícitos. Los puentes algebraicos deD2 se solicitan aunque los fundamentos estén avisados; no se inventan demostraciones en el original.

## Dudas para Óscar

Ninguna. Aviso directo para Claude en repositorio; Óscar no necesita transportar mensajes.

## Continuación y duplicados

Main9cea64a sin cambios de instrucciones ni acuses desde última entrega; archivos vigentes leídos en corridas previas se mantienen idénticos. PRabiertos1–14 y ramas01–07 comprobados, sin pieza08. P-0011 enPR6/7 tiene acuse; P-0014 01–07 enPR8–14 y avisosP-0015–21, no se repiten. P-0005/6/7 cerrados porP-0010 aunque ESTADO conserve filas antiguas. Sin correcciones posteriores deEC/FA recibidas. Esta entrega cubre08:8 de43 revisadas;09–43 pendientes con imágenes disponibles. Próxima:algebra-i-2a-parte-tomo-03-rev01,38 láminas. Entrega parcial no cierra pedido.

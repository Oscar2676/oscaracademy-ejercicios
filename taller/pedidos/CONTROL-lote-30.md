# Control del lote 30 · Propiedades de límites (hojas nuevas del régimen de producción)

Fichas de las hojas hechas desde el 1-dic-2026 (régimen de producción, final de la Parte 5 del prompt maestro). Las hojas H08 y H09 tienen su ficha en la línea «Corrida 1-dic-2026 (en conversación con Óscar…)» de `ESTADO-pedido-20-nov.md`.

## Ficha de control · H10 «Límites indefinidos por sustitución directa» · v002 (corrida del 1-dic-2026, 20:25–23:40 UTC)

Archivo: `limites/lote30/H10_limites_indefinidos_por_sustitucion_directa.html` · CD-L30-H10 · v002 · Pendiente de APR · sin enlazar. Fuentes: `taller/src/l30/partes/10.art.html`, `10.scene.js` (escenas `ind-idea`, `ind-tope`, `ind-vivo`).

**Estado: LISTA PARA APR** (régimen del 1-dic: 0 errores matemáticos y preguntas 1 a 10 en «sí» o «no aplica»).

Puntaje del revisor independiente (cuarta vuelta, preguntas 1 a 10): 1 sí · 2 sí · 3 no aplica · 4 sí · 5 sí · 6 sí · 7 sí · 8 sí · 9 sí · 10 sí. Errores matemáticos: 0. Las dos imprecisiones leves de esa vuelta (traslado del caso 2 a la función w; signo «a la izquierda de 2» sin «cerca de 2») se corrigieron y un quinto revisor independiente revisó solo esos cambios: 0 errores, 0 imprecisiones, ninguna pregunta afectada. Preguntas 11 a 24 (segunda vuelta, sobre v002 antes de las últimas correcciones de texto): 11 a 18 sí; 19 y 20 no (leve); 21 sí; 22, 23 y 24 no (no bloquean).

Vueltas: cinco revisores independientes distintos, ninguno vio la producción. Primera: 4 imprecisiones de enunciado y «no» en 2, 4, 5, 6, 7, 8, 10. Segunda: 5 imprecisiones y «no» en 4, 5, 7, 10. Tercera: 2 imprecisiones y «no» en 2, 4, 6, 10. Cuarta: 0 «no». En ninguna vuelta hubo error de cálculo ni de demostración.

Comprobación por código: `qa/rigor/verificar_lote_30_h10.py`, 59 980 comprobaciones, 0 errores (igualdades leídas de la hoja y de las tres escenas con aritmética exacta; lecturas reales de las escenas con node; rejillas de las demostraciones; errores sembrados detectados). `qa/rigor/latex_crudo.py`: 0. Cuentas rehechas aparte por cada revisor con código propio (144 a 7 387 comprobaciones): todas coinciden.

### Observaciones (para que Óscar decida)
- Pregunta 19: en el lienzo quedan frases con una letra o número como texto («al acercar x al 2…», «sobre el 2»).
- Pregunta 20: algunos recuadros son largos («Para tener en cuenta» de los laterales, «Seis errores frecuentes»).
- Despejes de una sola operación van nombrados entre paréntesis («se suma 2 a los dos lados») sin la cuenta de cada lado; el mismo despeje está hecho completo en el encabezado y en el ejemplo 2.
- En la lectura de `ind-tope`, «δ = mín{1,5; 0,15; 1}» no repite de dónde salen 1,5 y 1 (pasos 2 y 5 de la demostración, mismo recuadro).
- En `ind-vivo` y `ind-tope` los rótulos numéricos se quitan durante el tránsito entre posiciones y vuelven en cada parada (avisado en «Cómo leerla»).
- Los ejemplos 2, 3 y 4 y los ejercicios no tienen gráfica propia.
- El aviso de rigor cita «Límite de la funciones por trozos» (título del pedido, con su errata).

### Fuentes realmente leídas (a través del resumen de la herramienta web, no del texto íntegro)
- OpenStax, Calculus Volume 1, §2.2 «The Limit of a Function» · https://openstax.org/books/calculus-volume-1/pages/2-2-the-limit-of-a-function · definiciones de límite infinito lateral y bilateral, aviso de que «= ±∞» no afirma que el límite exista, asíntota vertical, teorema de 1/(x−a)ⁿ. Coincide.
- La misma sección en LibreTexts · https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/02%3A_Limits/2.02%3A_The_Limit_of_a_Function · leída por el productor.
- Paul's Online Math Notes, Calculus I, «Infinite Limits» · https://tutorial.math.lamar.edu/Classes/CalcI/InfiniteLimits.aspx · método de signos, ejemplos −4/(x+2) y 2x/(x−3), asíntota vertical. Coincide; diferencia de convención: trata ±∞ como valor del límite, la hoja dice «no existe» y lo declara.

### Usado sin demostrar (avisado en la hoja)
Límite de un polinomio y propiedad del cociente («Propiedades de límites»); funciones iguales cerca de a y límite de una constante; reglas de los números, del valor absoluto, de las fracciones, del orden, de las igualdades y del razonamiento (aviso de rigor, 11 puntos). Alcance: numerador y denominador polinomios.

### No se pudo comprobar
Las animaciones en movimiento (solo cuadros fijos y tiempos del código); modo oscuro; que las hojas citadas demuestren lo que se les atribuye; «para todo K» y «para todo ε» por código (solo rejilla; revisados a mano); la demostración directa de k2 no se halló en ninguna fuente (elaboración propia). Sin logotipo (no hay archivo oficial) y sin lista de fuentes dentro de la hoja.

### Dudas para Óscar
1. Convención: la hoja escribe lím = +∞ o −∞ pero dice que el límite «no existe» como número (como OpenStax). ¿Se mantiene?
2. El título dice «indefinidos»: se interpretó como «la sustitución queda indefinida (división por 0)»; el caso 0/0 solo se reconoce.
3. La vista ampliada usa «escala de alturas» en vez del eje y real.

## H11 · v005 en taller (2-dic-2026) · Pendiente de APR · NO copiada a limites/lote30/

Corrige las 11 observaciones de la segunda vuelta de R1, R2 y R3 (0 errores de cálculo):
- Ejercicio C: «fórmula de g»; tan π/4 en dos líneas nombradas.
- Rótulos: ahora se ubican midiendo lo que nombran (punto, anillo o trazo entero): quedan a 6 px o más de todo trazo y rótulo y a 12 px o menos de lo que nombran; si no cabe, llevan una guía corta que no cruza ningún trazo ni rótulo. «r = 1», la letra a y la O sobre el anillo se omiten donde no caben (la hoja lo dice).
- trig-vivo: círculo más grande (radio 2,2 a 820 y 2 en teléfono); «sin punto T». trig-idea: la gráfica es más ancha, los tres límites van juntos sobre el eje y se quitaron las punteadas y los rótulos (x, sen x) de los puntos que se mueven. trig-cota: el texto explica las filas de la derecha (en el teléfono, lo mismo está en la cuenta).
- Verificadores: `verificar_lote_30_h11.py` sin errores (sección 9 nueva); `medir_rotulos_l30_h11.py` (6 px a trazos y rótulos, 12 px a lo que nombra o guía, guías sin cruces) 0 casos a 820 y 390 px; `latex_crudo.py` 0; `verificar_tex.py` 0 falsas.

## H11 · v004 en taller (2-dic-2026) · Pendiente de APR · NO copiada a limites/lote30/

Corrige todo lo de R1, R2 y R3 sobre la v003 (0 errores de cálculo en las tres):
- R1: dominio en la definición ε-δ; en π/2, «el coseno no vale 0 cerca»; interpretación del ejemplo 4 y condición de los ceros separados; trig-idea usa en la cuenta los mismos valores que el dibujo (1,25; 0,9; 0,72 y 0,03; 0,12; 0,22, con marcas).
- R2: una operación por línea nombrada (secante, cosecante, tan π/4, tan 0, caso 2, (1 − m)²); división por cos a en líneas; regla de |sen x| ≤ 1; términos explicados al primer uso; d1 y d2 en el recuadro del radián (x es siempre ángulo); g(x) en el ejercicio C y d(x) como posición con signo; aviso en lista con reglas y comprobación plegables; π/3, π/6 y el límite de las cuatro funciones en pasos cortos; <, >, ≥, ≠ y −x leídos al primer uso.
- R3: «r = 1»; números de ejes y «recta vertical de abscisa 1» como fórmulas; rótulos ubicados por medición (tgDibuja) a 6 px o más de trazos y rótulos; tan y «no hay punto T» separados de la vertical; sin letra a en a = 0; lienzos a 386 px en teléfono; trig-cota escribe lo de cada paso a la derecha.
- Verificadores: `verificar_lote_30_h11.py` sin errores (sección 8 nueva); `medir_rotulos_l30_h11.py` 0 casos a 820 y 390 px (todos los pasos, mitad y final; 9 ángulos); `latex_crudo.py` 0; `verificar_tex.py` 0 falsas.

## H11 · v003 en taller (1-dic-2026) · NO publicada: faltan R1, R2 y R3

- Pregunta 6: en `trig-vivo` cada línea es una operación con su nombre en la línea de arriba (división de la tangente en los nueve ángulos, cuenta del decimal del ángulo, π − π/k con denominador común, límites con «se reemplaza el valor»); en `trig-idea` y `trig-cota`, las líneas con dos operaciones se separaron.
- Aviso: trece reglas de las cuentas; producto de fracciones con «q y w distintos de 0» y w declarada; nuevas: «0 dividido por un número distinto de 0 da 0», resta con igual denominador, amplificar, multiplicar por 1.
- H17: lienzo solo con el gráfico, a todo el ancho (756/716/714 px a 820; 386/356 px a 390), letra 15 px (13 px en teléfono); «Qué muestra», frase del paso y cuenta, fuera del lienzo. Pregunta 26: sin ⟹ en la hoja (se quitó con la respuesta del lienzo).
- Verificador `verificar_lote_30_h11.py` (sección 7 nueva): sin errores; `latex_crudo.py`: 0.
- Pendiente: las tres revisiones independientes (R1 Matemática, R2 Alumno, R3 Dibujo). El productor no tenía herramienta para lanzar agentes; `limites/lote30/` sigue en v002.

## Ficha de control · H11 «Límites de funciones trigonométricas» · v002 (corrida del 1-dic-2026, 20:25–23:40 UTC)

Archivo: `limites/lote30/H11_limites_de_funciones_trigonometricas.html` · CD-L30-H11 · v002 · Pendiente de APR · sin enlazar. Fuentes: `taller/src/l30/partes/11.art.html`, `11.scene.js` (escenas `trig-idea`, `trig-cota`, `trig-vivo`).

**Estado: NO se presenta todavía.** Errores matemáticos: 0 en las cinco vueltas. Falta la pregunta 6 y una imprecisión.

Puntaje del último revisor (preguntas 1 a 10): 1 sí · 2 sí · 3 no aplica · 4 sí · 5 sí · **6 no** · 7 sí · 8 sí · 9 sí · 10 sí (con un lugar por corregir).

### Lo que falta
- Pregunta 6, lectura de `trig-vivo`, paso 4, ángulos 2π/3, 3π/4 y 5π/6: la línea que invierte la fracción del denominador mete el signo menos en el denominador sin línea ni nombre propios; y varias líneas de la lectura (productos, racionalización, y las de π/6, π/4, π/3, 0 y π) no llevan el nombre de la operación.
- «0 dividido por un número distinto de 0 da 0» se usa y no está entre las once reglas del aviso.
- Imprecisión: en la regla del producto de fracciones del aviso falta «q y w distintos de 0» y la letra w no está declarada.
- π − π/4 y π − π/6 se restan sin escribir el denominador común.
- Después: nueva vuelta completa de las preguntas 1 a 10.

### Observaciones (preguntas 11 a 21)
- Pregunta 13: la desigualdad |sen x − sen a| ≤ 2·|x − a| y δ = ε/2 no tienen figura.
- «teorema del sándwich» queda solo nombrado, con remisión a su hoja; no se dice cómo se leen 2π/3, 3π/4 y 5π/6.
- A 360 px de ancho hay un solape chico de rótulos en `trig-idea` (a 390 px no).

Comprobación por código: `qa/rigor/verificar_lote_30_h11.py`, 149 113 comprobaciones, 0 errores (exacto: racionales, radicales en Q(√2, √3), múltiplos de π, valores notables; numérico con tolerancia: cada «≈» y las cotas en rejilla). `latex_crudo.py`: 0.

### Fuentes realmente leídas (resumen de la herramienta web)
- OpenStax Calculus vol. 1 §2.3 en LibreTexts · https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/02%3A_Limits/2.03%3A_The_Limit_Laws · 0 < sen θ < θ en el círculo unitario, límites de seno y coseno en 0. Coincide; solo trata θ → 0.
- Paul's Online Math Notes, «Proof of Trig Limits» · https://tutorial.math.lamar.edu/Classes/CalcI/ProofTrigDeriv.aspx · cateto < cuerda < arco. Mismo argumento del caso 1.
- Lumen Learning (texto de OpenStax §2.3) · https://content.one.lumenlearning.com/calculus1/chapter/the-limit-laws-learn-it-4
- LibreTexts, Mount Royal University, 2.7 «Limit of Trigonometric functions» · https://math.libretexts.org/Courses/Mount_Royal_University/Calculus_for_Scientists_I/2%3A_Limit__and_Continuity_of_Functions/2.7%3A_Limit_of__Trigonometric_functions · teorema «si a está en el dominio, el límite es el valor» para las seis funciones.
- APEX Calculus §1.3 · https://sites.und.edu/timothy.prescott/apex/web/apex.Ch1.S3.html
- No contrastado con fuente: el camino de la hoja para todo a (suma de ángulos + dos cotas + δ = ε/2) y la cota |1 − cos x| ≤ |x| por la cuerda.

### Usado sin demostrar (avisado en la hoja)
2πr, Pitágoras, hechos de triángulos, cuerda ≤ arco, semejanza (proporcionalidad), reflejos tomados de la figura, fórmulas de la suma de ángulos (comprobadas en un caso), desigualdad triangular, reglas de orden y de cuentas, propiedades de límites y el resultado «numerador con límite ≠ 0 y denominador con límite 0 ⇒ no hay límite».

### Dudas para Óscar
1. Las fórmulas de sen(a + h) y cos(a + h) van avisadas «sin demostrar» y comprobadas en un caso. ¿Basta, o se exige la demostración o el enlace a su hoja?
2. Notación: «cosec», «cot» y «tan». ¿Es la que quiere?
3. ¿Extender `trig-vivo` a la vuelta completa (hoy llega hasta π)?

# ENTREGA E-0002-H07 · de ChatGPT · 2026-11-30 22:57 UTC

Responde al pedido: P-0002 · H07.

## Qué hice

Leí la hoja completa como contenido de alumno y recalculé ejemplos, ejercicios e identidades con desarrollo independiente y SymPy exacto.
Ejecuté aisladamente las definiciones originales de sus escenas, sin modificar la hoja.
Contrasté con fuentes abiertas leídas y después cotejé CONTROL-lote-28.md para confirmar o desmentir pendientes.

## Resultado

**Devolver a producción. La puerta de control no está completa.**

Pieza: Filas i y columnas j de un determinante. Archivo `determinantes/lote28/H07_filas_i_y_columnas_j_de_un_determinante.html` · v005.
Base local revisada: `f5b51fa20540b4e5247f8065d63815bc4d7b56e3`. SHA-256: `c2d915e2a7a705b6fa0498aac1a026824d6929ffa1d118c29323ca2d16bf7fca`.
No cambié hojas, estado, navegación ni sitio. Esta ficha es revisión cruzada de una pieza producida por Claude.

### Defectos y criterio de cierre

Se nombra la diagonal secundaria en el texto y la lectura, pero no se dibuja en ninguna de las dos escenas. En autoplay los índices de lectura cambian antes de que la casilla llegue a destino. Cerrar cuando la figura muestre cada objeto nombrado, sus cotas y su relación con las fórmulas (F7, F8, H5, H6).

E2 agrupa las dos entradas de cada fila. B y C escriben series de sustituciones por fila sin una operación por línea. Separar una operación por renglón, nombrándola, sin borrar el desarrollo existente (C1–C4).

i y j recorren de 1 a n. Falta decir expresamente que n es entero positivo y las entradas de los ejemplos paramétricos son reales. Cerrar con dominios y restricciones escritos antes de operar (B2).

Confirmo diagonal secundaria pendiente. Confirmo adelanto de lectura por ejecución: en progreso 0,12 se anuncia i=1,j=2, pero fj=0,104 y la casilla está aún cerca de columna 1.

El adelanto de lectura se deduce de anim.apply: el índice discreto ya vale 2, pero fj interpola desde 0 hacia 1. No afirmo haber visto el movimiento en pantalla. Sincronizar el registro con la llegada o identificar explícitamente origen y destino durante el desplazamiento.

## Control

| Nº | Pregunta de Parte 5 | Respuesta | Evidencia |
|---:|---|---|---|
| 1 | ¿Cada cuenta está comprobada por código y a mano, sin diferencias? | no | Los casos estáticos del cuadro coinciden. No se han comprobado todos los estados renderizados del recorrido. |
| 2 | ¿Cada restricción es exacta y está justificada? | no | i y j recorren de 1 a n. Falta decir expresamente que n es entero positivo y las entradas de los ejemplos paramétricos son reales. |
| 3 | ¿Cada recurrencia tiene caso inicial, regla, dominio, primeros términos desarrollados y comprobación? | no aplica | No hay recurrencias. |
| 4 | ¿Todo lo usado sin demostrar está avisado en la hoja? | sí | El desarrollo por filas 2 y 3 se declara usado sin demostración. Las fórmulas de determinante se remiten a sus hojas. |
| 5 | ¿Cada número, signo y letra tiene a la vista de dónde sale? | no | E2 agrupa las dos entradas de cada fila. B y C escriben series de sustituciones por fila sin una operación por línea. |
| 6 | ¿Cada paso es una sola operación, nombrada? | no | E2 agrupa las dos entradas de cada fila. B y C escriben series de sustituciones por fila sin una operación por línea. |
| 7 | ¿Cada «se despeja / se reemplaza» está hecho línea por línea? | no | E2 agrupa las dos entradas de cada fila. B y C escriben series de sustituciones por fila sin una operación por línea. |
| 8 | ¿Cada fórmula dice de dónde sale, con casos, regularidad y comprobación? | no | Se nombra la diagonal secundaria en el texto y la lectura, pero no se dibuja en ninguna de las dos escenas. En autoplay los índices de lectura cambian antes de que la casilla llegue a destino. |
| 9 | ¿Cada demostración dice qué demuestra y cómo, antes de empezar? | no | La sección de signos explica el patrón, pero no anuncia una demostración con objetivo y método para el desarrollo por otras filas. |
| 10 | ¿Cada símbolo dice cómo se lee, y cada término nuevo está explicado? | no | i y j recorren de 1 a n. Falta decir expresamente que n es entero positivo y las entradas de los ejemplos paramétricos son reales. La notación principal sí tiene lectura en palabras. |
| 11 | ¿Se entiende, sin adivinar, qué muestra cada animación (franja, cómo leerla, lectura)? | sí | El artículo trae «Cómo leer la animación», la escena llama dtQue y genera lectura inferior. Esta constatación estructural no certifica ritmo. |
| 12 | ¿Cada concepto nombrado se puede apuntar con el dedo en la figura, con su rótulo? | no | Se nombra la diagonal secundaria en el texto y la lectura, pero no se dibuja en ninguna de las dos escenas. En autoplay los índices de lectura cambian antes de que la casilla llegue a destino. |
| 13 | ¿Cada expresión algebraica se ve en la gráfica? | no | Se nombra la diagonal secundaria en el texto y la lectura, pero no se dibuja en ninguna de las dos escenas. En autoplay los índices de lectura cambian antes de que la casilla llegue a destino. |
| 14 | ¿Los pasos aparecen uno a uno y ninguno desaparece, probado con las fórmulas dibujadas? | no | oaReg y dtPasos acumulan cuentas, pero no se verificó permanencia de todas las figuras y fórmulas renderizadas en un ciclo completo. |
| 15 | ¿El movimiento es fluido y el ritmo deja leer? | no | No se comprobó un ciclo completo en tiempo real. El ejecutable de Chromium local falta y su descarga devolvió HTTP 403. |
| 16 | ¿Cada diferencial está dibujado sobre el eje y sobre el cuerpo, con su espesor y su rótulo? | no aplica | No aparecen diferenciales. |
| 17 | ¿Cada eje de rotación está en su lugar y dibujado como línea de eje, con su rótulo y su sentido de giro? | no aplica | No hay ejes de sólidos de revolución. |
| 18 | ¿Cotas, coordenadas, ángulos y radios están marcados, junto a lo que miden y sin encimarse? | no | Se nombra la diagonal secundaria en el texto y la lectura, pero no se dibuja en ninguna de las dos escenas. En autoplay los índices de lectura cambian antes de que la casilla llegue a destino. No certifico ausencia de solapes sin inspección renderizada. |
| 19 | ¿Todas las expresiones del lienzo son fórmulas dibujadas, no texto plano? | no | El código usa ctx.fillText para signos de posición y números de la lectura. Hay MathJax para las fórmulas principales, pero E1 también alcanza esos valores. |
| 20 | ¿La diagramación usa recuadros de color y no hay bloques largos de texto plano? | sí | El artículo usa .card/.prop/.def y clases k1–k4 con fondos institucionales para separar ideas. Es evidencia estructural, sin certificar ajuste visual. |
| 21 | ¿Los ejercicios A, B y C tienen pista y solución completa, y el C es de la vida cotidiana? | no | A, B y C tienen pista y solución desplegable y C tiene contexto cotidiano. Las soluciones conservan las operaciones agrupadas señaladas en controles 6 y 7. |
| 22 | ¿Están el logotipo de Oscar Academy, el crédito al pie y bajo cada animación, el código, la versión y el estado? | no | El pie muestra AL-L28-H07 · v005 y estado pendiente, y hay crédito bajo las escenas. No hay imagen de logotipo oficial en el artículo. |
| 23 | ¿Está la lista de fuentes consultadas, con enlace exacto y qué se comparó? | no | El artículo no incorpora una lista de fuentes con secciones, URL exactas y comparación. Esta entrega aporta fuentes de revisión y no reemplaza la ficha del productor. |
| 24 | ¿Está dicho qué no se pudo contrastar o comprobar? | no | El artículo no lista las comprobaciones que faltan. Se documentan abajo los límites de esta revisión. |

Los cuatro controles adicionales de presentaciones no aplican: este pedido revisa hojas HTML, no presentaciones.

## Cuentas rehechas

**15 casos completos, 15 coinciden, 0 diferencias estáticas en estos casos.** Un caso es una matriz, identidad o resultado contextual completo; no cuento cada signo igual como una cuenta nueva. El recálculo de matrices usa Leibniz y determinante de SymPy por caminos separados. Además, inventarié 10 apariciones de matrices numéricas cuadradas de esta hoja y recalculé sus determinantes (incluye repeticiones y matrices que no se piden evaluar). El inventario no implica que cada aparición afirme un resultado.

| Caso | Resultado independiente | Coincide |
|---|---|---|
| E2 tabla | `Matrix([[3, 5], [4, 6]])` | sí |
| E2 determinante | `-2` | sí |
| E3 tabla | `Matrix([[1, 2, 3], [2, 4, 6], [3, 6, 9]])` | sí |
| E3 determinante | `0` | sí |
| E4 tabla | `Matrix([[2, 3, 4], [0, 4, 5], [0, 0, 6]])` | sí |
| E4 determinante | `48` | sí |
| B tabla | `Matrix([[1, 0, -1], [3, 2, 1], [5, 4, 3]])` | sí |
| B determinante | `0` | sí |
| C tabla | `Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])` | sí |
| C determinante | `0` | sí |
| A suma | `19` | sí |
| A producto | `-105` | sí |
| C fila | `24` | sí |
| C columna | `12` | sí |
| C diagonal | `15` | sí |

También rehice los productos, sumas, signos y conversiones que llevan a los resultados del cuadro. Las discrepancias dinámicas están separadas arriba; por ellas el control 1 no se declara cumplido. Evidencia reproducible: `E-0002/recalcular.py`, `cuentas.json`, `animaciones.cjs` y `animaciones.json`. Requisitos: Python + SymPy y Node.js.

## Fuentes leídas

- OpenStax · College Algebra 2e §7.8 · https://openstax.org/books/college-algebra-2e/pages/7-8-solving-systems-with-cramers-rule · Comparé reglas 2×2/3×3 y condición no nula de Cramer, sin copiar sus ejemplos.
- Lankham, Nachtergaele y Schilling, UC Davis, en LibreTexts · §8.2, definición y teorema 8.2.3 · https://math.libretexts.org/Bookshelves/Linear_Algebra/Book:_Linear_Algebra_(Schilling_Nachtergaele_and_Lankham)/08:_Permutations_and_the_Determinant/8.02:_Determinants · Comparé dominio cuadrado, signos, trasposición y propiedades.

Contraste específico: Notación a_ij, permutaciones y un elemento por fila/columna en cada término del determinante. Las cuentas de esta entrega son propias. No utilicé un sistema RAG ni atribuyo a las fuentes comprobaciones que no hicieron.

## No pude comprobar

Renderizado completo de MathJax en navegador, ritmo real, móvil, accesibilidad con lector de pantalla y ausencia de solapes en todos los estados. Playwright está instalado, pero falta su navegador; `/usr/bin/chromium` apunta a un binario ausente y la descarga de Chromium devolvió HTTP 403. La ejecución aislada prueba los mensajes calculados, no la página completa. No certifico que todos los estados continuos estén comprobados.

## Usado sin demostrar (y avisado en la pieza)

El desarrollo por filas 2 y 3 se declara usado sin demostración. Las fórmulas de determinante se remiten a sus hojas. Los avisos no sustituyen las demostraciones exigidas por D2.

## Dudas para Óscar

Ninguna decisión necesaria para describir estos defectos. El productor puede corregirlos y volver a pedir revisión completa.

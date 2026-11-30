# ENTREGA E-0002-H01 · de ChatGPT · 2026-11-30 22:57 UTC

Responde al pedido: P-0002 · H01.

## Qué hice

Leí la hoja completa como contenido de alumno y recalculé ejemplos, ejercicios e identidades con desarrollo independiente y SymPy exacto.
Ejecuté aisladamente las definiciones originales de sus escenas, sin modificar la hoja.
Contrasté con fuentes abiertas leídas y después cotejé CONTROL-lote-28.md para confirmar o desmentir pendientes.

## Resultado

**Devolver a producción. La puerta de control no está completa.**

Pieza: Determinante de segundo orden. Archivo `determinantes/lote28/H01_determinante_de_segundo_orden.html` · v005.
Base local revisada: `f5b51fa20540b4e5247f8065d63815bc4d7b56e3`. SHA-256: `be9e229953ba9b7afea25c4df9259facf183e60a343c1450ffa939719338b4a2`.
No cambié hojas, estado, navegación ni sitio. Esta ficha es revisión cruzada de una pieza producida por Claude.

### Defectos y criterio de cierre

1. **Clasificación matemática falsa:** En det2-vivo se usa |D|<0,05 para escribir «cero» y otro umbral para dibujar el área. En reproducción automática, progreso 0,377: b≈−2,177995100975055 y d≈−0,7391463590715023. El determinante real es aproximadamente −0,039444 y la lectura redondeada muestra −0,04, pero el lienzo afirma «flechas alineadas, sin área». Es un estado alcanzable mediante anim.apply(0.377), no una entrada artificial fuera de la interfaz. Usar un estado matemático común para figura, clasificación y lectura. El productor debe volver a probar el recorrido completo, preservando la diferencia entre aproximación y cero exacto (B1, B2, B5, C10, F1).

En «El determinante y el área» no hay figura con θ, base, altura y triángulo rectángulo. Para θ obtuso, la altura es el cateto opuesto al ángulo suplementario, no al ángulo obtuso del triángulo rectángulo. Resolver con las dos figuras y rótulos. Cerrar cuando la figura muestre cada objeto nombrado, sus cotas y su relación con las fórmulas (F7, F8, H5, H6).

«El determinante y el área», primer ejemplo: una línea calcula cuadrados, suma y producto. Ejemplo 4 termina con x=3 o x=−2 sin escribir las dos operaciones inversas. Separar una operación por renglón, nombrándola, sin borrar el desarrollo existente (C1–C4).

No se declara que las entradas y parámetros son reales; el caso del vector nulo sí está resuelto en la demostración. Cerrar con dominios y restricciones escritos antes de operar (B2).

Confirmo pendiente de CONTROL: falta la figura del ángulo, base y altura. El caso a=c=0 ya está escrito: no lo marco como omitido.

## Control

| Nº | Pregunta de Parte 5 | Respuesta | Evidencia |
|---:|---|---|---|
| 1 | ¿Cada cuenta está comprobada por código y a mano, sin diferencias? | no | Los casos estáticos del cuadro coinciden. El lienzo contradice una cuenta en el estado reproducido. |
| 2 | ¿Cada restricción es exacta y está justificada? | no | No se declara que las entradas y parámetros son reales; el caso del vector nulo sí está resuelto en la demostración. |
| 3 | ¿Cada recurrencia tiene caso inicial, regla, dominio, primeros términos desarrollados y comprobación? | no aplica | No hay recurrencias. |
| 4 | ¿Todo lo usado sin demostrar está avisado en la hoja? | no | Producto punto en función del coseno, identidad pitagórica y relación signo/orientación: avisados en el recuadro. Pitágoras y fórmulas elementales de áreas se citan sin desarrollarlas. |
| 5 | ¿Cada número, signo y letra tiene a la vista de dónde sale? | no | «El determinante y el área», primer ejemplo: una línea calcula cuadrados, suma y producto. Ejemplo 4 termina con x=3 o x=−2 sin escribir las dos operaciones inversas. |
| 6 | ¿Cada paso es una sola operación, nombrada? | no | «El determinante y el área», primer ejemplo: una línea calcula cuadrados, suma y producto. Ejemplo 4 termina con x=3 o x=−2 sin escribir las dos operaciones inversas. |
| 7 | ¿Cada «se despeja / se reemplaza» está hecho línea por línea? | no | «El determinante y el área», primer ejemplo: una línea calcula cuadrados, suma y producto. Ejemplo 4 termina con x=3 o x=−2 sin escribir las dos operaciones inversas. |
| 8 | ¿Cada fórmula dice de dónde sale, con casos, regularidad y comprobación? | no | En «El determinante y el área» no hay figura con θ, base, altura y triángulo rectángulo. Para θ obtuso, la altura es el cateto opuesto al ángulo suplementario, no al ángulo obtuso del triángulo rectángulo. Resolver con las dos figuras y rótulos. |
| 9 | ¿Cada demostración dice qué demuestra y cómo, antes de empezar? | sí | El recuadro «Demostración» o «De dónde sale» anuncia el objetivo y explica el método antes del álgebra. |
| 10 | ¿Cada símbolo dice cómo se lee, y cada término nuevo está explicado? | no | No se declara que las entradas y parámetros son reales; el caso del vector nulo sí está resuelto en la demostración. La notación principal sí tiene lectura en palabras. |
| 11 | ¿Se entiende, sin adivinar, qué muestra cada animación (franja, cómo leerla, lectura)? | no | Hay lista de lectura, dtQue y lectura inferior; el mensaje de caso cero es falso. |
| 12 | ¿Cada concepto nombrado se puede apuntar con el dedo en la figura, con su rótulo? | no | En «El determinante y el área» no hay figura con θ, base, altura y triángulo rectángulo. Para θ obtuso, la altura es el cateto opuesto al ángulo suplementario, no al ángulo obtuso del triángulo rectángulo. Resolver con las dos figuras y rótulos. |
| 13 | ¿Cada expresión algebraica se ve en la gráfica? | no | En «El determinante y el área» no hay figura con θ, base, altura y triángulo rectángulo. Para θ obtuso, la altura es el cateto opuesto al ángulo suplementario, no al ángulo obtuso del triángulo rectángulo. Resolver con las dos figuras y rótulos. |
| 14 | ¿Los pasos aparecen uno a uno y ninguno desaparece, probado con las fórmulas dibujadas? | no | oaReg y dtPasos acumulan cuentas, pero no se verificó permanencia de todas las figuras y fórmulas renderizadas en un ciclo completo. |
| 15 | ¿El movimiento es fluido y el ritmo deja leer? | no | No se comprobó un ciclo completo en tiempo real. El ejecutable de Chromium local falta y su descarga devolvió HTTP 403. |
| 16 | ¿Cada diferencial está dibujado sobre el eje y sobre el cuerpo, con su espesor y su rótulo? | no aplica | No aparecen diferenciales. |
| 17 | ¿Cada eje de rotación está en su lugar y dibujado como línea de eje, con su rótulo y su sentido de giro? | no aplica | No hay ejes de sólidos de revolución. |
| 18 | ¿Cotas, coordenadas, ángulos y radios están marcados, junto a lo que miden y sin encimarse? | no | En «El determinante y el área» no hay figura con θ, base, altura y triángulo rectángulo. Para θ obtuso, la altura es el cateto opuesto al ángulo suplementario, no al ángulo obtuso del triángulo rectángulo. Resolver con las dos figuras y rótulos. No certifico ausencia de solapes sin inspección renderizada. |
| 19 | ¿Todas las expresiones del lienzo son fórmulas dibujadas, no texto plano? | no | El código usa ctx.fillText para graduaciones, coordenadas, números de paso o valores matemáticos. Hay MathJax para las fórmulas principales, pero E1 también alcanza esos valores. |
| 20 | ¿La diagramación usa recuadros de color y no hay bloques largos de texto plano? | sí | El artículo usa .card/.prop/.def y clases k1–k4 con fondos institucionales para separar ideas. Es evidencia estructural, sin certificar ajuste visual. |
| 21 | ¿Los ejercicios A, B y C tienen pista y solución completa, y el C es de la vida cotidiana? | no | A, B y C tienen pista y solución desplegable y C tiene contexto cotidiano. Las soluciones conservan las operaciones agrupadas señaladas en controles 6 y 7. |
| 22 | ¿Están el logotipo de Oscar Academy, el crédito al pie y bajo cada animación, el código, la versión y el estado? | no | El pie muestra AL-L28-H01 · v005 y estado pendiente, y hay crédito bajo las escenas. No hay imagen de logotipo oficial en el artículo. |
| 23 | ¿Está la lista de fuentes consultadas, con enlace exacto y qué se comparó? | no | El artículo no incorpora una lista de fuentes con secciones, URL exactas y comparación. Esta entrega aporta fuentes de revisión y no reemplaza la ficha del productor. |
| 24 | ¿Está dicho qué no se pudo contrastar o comprobar? | no | El artículo no lista las comprobaciones que faltan. Se documentan abajo los límites de esta revisión. |

Los cuatro controles adicionales de presentaciones no aplican: este pedido revisa hojas HTML, no presentaciones.

## Cuentas rehechas

**12 casos completos, 12 coinciden, 0 diferencias estáticas en estos casos.** Un caso es una matriz, identidad o resultado contextual completo; no cuento cada signo igual como una cuenta nueva. El recálculo de matrices usa Leibniz y determinante de SymPy por caminos separados. Además, inventarié 11 apariciones de matrices numéricas cuadradas de esta hoja y recalculé sus determinantes (incluye repeticiones y matrices que no se piden evaluar). El inventario no implica que cada aparición afirme un resultado.

| Caso | Resultado independiente | Coincide |
|---|---|---|
| encabezado | `5` | sí |
| E1 | `2` | sí |
| E2 | `-10` | sí |
| E3 | `0` | sí |
| E4 | `x**2 - x - 6` | sí |
| A | `26` | sí |
| B | `k**2 - 36` | sí |
| C | `1100` | sí |
| resta geométrica | `-a*c - 2*b*c - b*d + (a + b)*(c + d)` | sí |
| identidad de Gram | `(a**2 + c**2)*(b**2 + d**2) - (a*b + c*d)**2` | sí |
| raíces E4 | `(x - 3)*(x + 2)` | sí |
| raíces B | `(k - 6)*(k + 6)` | sí |

También rehice los productos, sumas, signos y conversiones que llevan a los resultados del cuadro. Las discrepancias dinámicas están separadas arriba; por ellas el control 1 no se declara cumplido. Evidencia reproducible: `E-0002/recalcular.py`, `cuentas.json`, `animaciones.cjs` y `animaciones.json`. Requisitos: Python + SymPy y Node.js.

## Fuentes leídas

- OpenStax · College Algebra 2e §7.8 · https://openstax.org/books/college-algebra-2e/pages/7-8-solving-systems-with-cramers-rule · Comparé reglas 2×2/3×3 y condición no nula de Cramer, sin copiar sus ejemplos.
- Lankham, Nachtergaele y Schilling, UC Davis, en LibreTexts · §8.2, definición y teorema 8.2.3 · https://math.libretexts.org/Bookshelves/Linear_Algebra/Book:_Linear_Algebra_(Schilling_Nachtergaele_and_Lankham)/08:_Permutations_and_the_Determinant/8.02:_Determinants · Comparé dominio cuadrado, signos, trasposición y propiedades.
- David Austin, Understanding Linear Algebra, en LibreTexts · §3.4, definición de orientación y determinantes · https://math.libretexts.org/Bookshelves/Linear_Algebra/Understanding_Linear_Algebra_(Austin)/03:_Invertibility_bases_and_coordinate_systems/3.04:_Determinants · Comparé interpretación geométrica, área absoluta y degeneración.

Contraste específico: Definición 2×2 y diferencia entre determinante con signo y área. Las cuentas de esta entrega son propias. No utilicé un sistema RAG ni atribuyo a las fuentes comprobaciones que no hicieron.

## No pude comprobar

Renderizado completo de MathJax en navegador, ritmo real, móvil, accesibilidad con lector de pantalla y ausencia de solapes en todos los estados. Playwright está instalado, pero falta su navegador; `/usr/bin/chromium` apunta a un binario ausente y la descarga de Chromium devolvió HTTP 403. La ejecución aislada prueba los mensajes calculados, no la página completa. No certifico que todos los estados continuos estén comprobados.

## Usado sin demostrar (y avisado en la pieza)

Producto punto en función del coseno, identidad pitagórica y relación signo/orientación: avisados en el recuadro. Pitágoras y fórmulas elementales de áreas se citan sin desarrollarlas. Los avisos no sustituyen las demostraciones exigidas por D2.

## Dudas para Óscar

Ninguna decisión necesaria para describir estos defectos. El productor puede corregirlos y volver a pedir revisión completa.

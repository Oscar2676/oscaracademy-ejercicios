# ENTREGA E-0002-H11 · de ChatGPT · 2026-11-30 22:57 UTC

Responde al pedido: P-0002 · H11.

## Qué hice

Leí la hoja completa como contenido de alumno y recalculé ejemplos, ejercicios e identidades con desarrollo independiente y SymPy exacto.
Ejecuté aisladamente las definiciones originales de sus escenas, sin modificar la hoja.
Contrasté con fuentes abiertas leídas y después cotejé CONTROL-lote-28.md para confirmar o desmentir pendientes.

## Resultado

**Devolver a producción. La puerta de control no está completa.**

Pieza: Determinante como factor de escala de áreas. Archivo `determinantes/lote28/H11_determinante_como_factor_de_escala_de_areas.html` · v004.
Base local revisada: `f5b51fa20540b4e5247f8065d63815bc4d7b56e3`. SHA-256: `bcabbd82b7485704e22efceeb242a716558abe9b5635b7a0bc9a081e186645f4`.
No cambié hojas, estado, navegación ni sitio. Esta ficha es revisión cruzada de una pieza producida por Claude.

### Defectos y criterio de cierre

1. **Clasificación matemática falsa:** En esc-vivo con k=0,01: D=2k=0,02 y área de la imagen=0,02π>0. El lienzo afirma «el círculo se aplasta» como caso cero. Usar un estado matemático común para figura, clasificación y lectura. El productor debe volver a probar el recorrido completo, preservando la diferencia entre aproximación y cero exacto (B1, B2, B5, C10, F1).

Faltan radio y semiejes con cotas y rótulos. El punto (0,k) tiene coordenadas con fillText. No se rotulan todas las imágenes de esquinas de la L. Cerrar cuando la figura muestre cada objeto nombrado, sus cotas y su relación con las fórmulas (F7, F8, H5, H6).

E2 pasa de (4·3)/2 a 6 sin renglón del producto. B no comprueba por sustitución los cuatro valores conservadores de área ni k=−2 en el caso cero. Separar una operación por renglón, nombrándola, sin borrar el desarrollo existente (C1–C4).

La regla universal «cualquier figura» necesita alcance: regiones con área definida y finita y transformación lineal real. Para figuras arbitrarias no medibles no corresponde afirmar un área. Cerrar con dominios y restricciones escritos antes de operar (B2).

Confirmo radio/semiejes e imágenes de esquinas pendientes. El rótulo numérico del punto existe, pero como texto de canvas, no fórmula.

## Control

| Nº | Pregunta de Parte 5 | Respuesta | Evidencia |
|---:|---|---|---|
| 1 | ¿Cada cuenta está comprobada por código y a mano, sin diferencias? | no | Los casos estáticos del cuadro coinciden. El lienzo contradice una cuenta en el estado reproducido. |
| 2 | ¿Cada restricción es exacta y está justificada? | no | La regla universal «cualquier figura» necesita alcance: regiones con área definida y finita y transformación lineal real. Para figuras arbitrarias no medibles no corresponde afirmar un área. |
| 3 | ¿Cada recurrencia tiene caso inicial, regla, dominio, primeros términos desarrollados y comprobación? | no aplica | No hay recurrencias. |
| 4 | ¿Todo lo usado sin demostrar está avisado en la hoja? | sí | Avisados: extensión a bordes curvos y reversión de orientación. La prueba usa det(AB)=det A·det B remitiendo a H06, correcta para los paralelogramos. |
| 5 | ¿Cada número, signo y letra tiene a la vista de dónde sale? | no | E2 pasa de (4·3)/2 a 6 sin renglón del producto. B no comprueba por sustitución los cuatro valores conservadores de área ni k=−2 en el caso cero. |
| 6 | ¿Cada paso es una sola operación, nombrada? | no | E2 pasa de (4·3)/2 a 6 sin renglón del producto. B no comprueba por sustitución los cuatro valores conservadores de área ni k=−2 en el caso cero. |
| 7 | ¿Cada «se despeja / se reemplaza» está hecho línea por línea? | no | E2 pasa de (4·3)/2 a 6 sin renglón del producto. B no comprueba por sustitución los cuatro valores conservadores de área ni k=−2 en el caso cero. |
| 8 | ¿Cada fórmula dice de dónde sale, con casos, regularidad y comprobación? | no | Faltan radio y semiejes con cotas y rótulos. El punto (0,k) tiene coordenadas con fillText. No se rotulan todas las imágenes de esquinas de la L. |
| 9 | ¿Cada demostración dice qué demuestra y cómo, antes de empezar? | sí | El recuadro «Demostración» o «De dónde sale» anuncia el objetivo y explica el método antes del álgebra. |
| 10 | ¿Cada símbolo dice cómo se lee, y cada término nuevo está explicado? | no | La regla universal «cualquier figura» necesita alcance: regiones con área definida y finita y transformación lineal real. Para figuras arbitrarias no medibles no corresponde afirmar un área. La notación principal sí tiene lectura en palabras. |
| 11 | ¿Se entiende, sin adivinar, qué muestra cada animación (franja, cómo leerla, lectura)? | no | Hay lista de lectura, dtQue y lectura inferior; el mensaje de caso cero es falso. |
| 12 | ¿Cada concepto nombrado se puede apuntar con el dedo en la figura, con su rótulo? | no | Faltan radio y semiejes con cotas y rótulos. El punto (0,k) tiene coordenadas con fillText. No se rotulan todas las imágenes de esquinas de la L. |
| 13 | ¿Cada expresión algebraica se ve en la gráfica? | no | Faltan radio y semiejes con cotas y rótulos. El punto (0,k) tiene coordenadas con fillText. No se rotulan todas las imágenes de esquinas de la L. |
| 14 | ¿Los pasos aparecen uno a uno y ninguno desaparece, probado con las fórmulas dibujadas? | no | oaReg y dtPasos acumulan cuentas, pero no se verificó permanencia de todas las figuras y fórmulas renderizadas en un ciclo completo. |
| 15 | ¿El movimiento es fluido y el ritmo deja leer? | no | No se comprobó un ciclo completo en tiempo real. El ejecutable de Chromium local falta y su descarga devolvió HTTP 403. |
| 16 | ¿Cada diferencial está dibujado sobre el eje y sobre el cuerpo, con su espesor y su rótulo? | no aplica | No aparecen diferenciales. |
| 17 | ¿Cada eje de rotación está en su lugar y dibujado como línea de eje, con su rótulo y su sentido de giro? | no aplica | No hay ejes de sólidos de revolución. |
| 18 | ¿Cotas, coordenadas, ángulos y radios están marcados, junto a lo que miden y sin encimarse? | no | Faltan radio y semiejes con cotas y rótulos. El punto (0,k) tiene coordenadas con fillText. No se rotulan todas las imágenes de esquinas de la L. No certifico ausencia de solapes sin inspección renderizada. |
| 19 | ¿Todas las expresiones del lienzo son fórmulas dibujadas, no texto plano? | no | El código usa ctx.fillText para graduaciones, coordenadas, números de paso o valores matemáticos. Hay MathJax para las fórmulas principales, pero E1 también alcanza esos valores. |
| 20 | ¿La diagramación usa recuadros de color y no hay bloques largos de texto plano? | sí | El artículo usa .card/.prop/.def y clases k1–k4 con fondos institucionales para separar ideas. Es evidencia estructural, sin certificar ajuste visual. |
| 21 | ¿Los ejercicios A, B y C tienen pista y solución completa, y el C es de la vida cotidiana? | no | A, B y C tienen pista y solución desplegable y C tiene contexto cotidiano. Las soluciones conservan las operaciones agrupadas señaladas en controles 6 y 7. |
| 22 | ¿Están el logotipo de Oscar Academy, el crédito al pie y bajo cada animación, el código, la versión y el estado? | no | El pie muestra AL-L28-H11 · v004 y estado pendiente, y hay crédito bajo las escenas. No hay imagen de logotipo oficial en el artículo. |
| 23 | ¿Está la lista de fuentes consultadas, con enlace exacto y qué se comparó? | no | El artículo no incorpora una lista de fuentes con secciones, URL exactas y comparación. Esta entrega aporta fuentes de revisión y no reemplaza la ficha del productor. |
| 24 | ¿Está dicho qué no se pudo contrastar o comprobar? | no | El artículo no lista las comprobaciones que faltan. Se documentan abajo los límites de esta revisión. |

Los cuatro controles adicionales de presentaciones no aplican: este pedido revisa hojas HTML, no presentaciones.

## Cuentas rehechas

**18 casos completos, 18 coinciden, 0 diferencias estáticas en estos casos.** Un caso es una matriz, identidad o resultado contextual completo; no cuento cada signo igual como una cuenta nueva. El recálculo de matrices usa Leibniz y determinante de SymPy por caminos separados. Además, inventarié 23 apariciones de matrices numéricas cuadradas de esta hoja y recalculé sus determinantes (incluye repeticiones y matrices que no se piden evaluar). El inventario no implica que cada aparición afirme un resultado.

| Caso | Resultado independiente | Coincide |
|---|---|---|
| encabezado | `2` | sí |
| otro caso | `6` | sí |
| E1 | `5` | sí |
| E2 | `3` | sí |
| E2 imagen | `36` | sí |
| E3 | `-5` | sí |
| E3 imagen | `-30` | sí |
| E4 | `0` | sí |
| A | `10` | sí |
| B | `k**2 - 4` | sí |
| C | `9/5` | sí |
| Cii | `9/5` | sí |
| C área | `270` | sí |
| A área | `40` | sí |
| B raiz5 | `1` | sí |
| B menosraiz5 | `1` | sí |
| B raiz3 | `1` | sí |
| B menosraiz3 | `1` | sí |

También rehice los productos, sumas, signos y conversiones que llevan a los resultados del cuadro. Las discrepancias dinámicas están separadas arriba; por ellas el control 1 no se declara cumplido. Evidencia reproducible: `E-0002/recalcular.py`, `cuentas.json`, `animaciones.cjs` y `animaciones.json`. Requisitos: Python + SymPy y Node.js.

## Fuentes leídas

- OpenStax · College Algebra 2e §7.8 · https://openstax.org/books/college-algebra-2e/pages/7-8-solving-systems-with-cramers-rule · Comparé reglas 2×2/3×3 y condición no nula de Cramer, sin copiar sus ejemplos.
- Lankham, Nachtergaele y Schilling, UC Davis, en LibreTexts · §8.2, definición y teorema 8.2.3 · https://math.libretexts.org/Bookshelves/Linear_Algebra/Book:_Linear_Algebra_(Schilling_Nachtergaele_and_Lankham)/08:_Permutations_and_the_Determinant/8.02:_Determinants · Comparé dominio cuadrado, signos, trasposición y propiedades.
- David Austin, Understanding Linear Algebra, en LibreTexts · §3.4, definición de orientación y determinantes · https://math.libretexts.org/Bookshelves/Linear_Algebra/Understanding_Linear_Algebra_(Austin)/03:_Invertibility_bases_and_coordinate_systems/3.04:_Determinants · Comparé interpretación geométrica, área absoluta y degeneración.

Contraste específico: Determinante como factor absoluto de escala, triángulos y orientación de pares de vectores. Las cuentas de esta entrega son propias. No utilicé un sistema RAG ni atribuyo a las fuentes comprobaciones que no hicieron.

## No pude comprobar

Renderizado completo de MathJax en navegador, ritmo real, móvil, accesibilidad con lector de pantalla y ausencia de solapes en todos los estados. Playwright está instalado, pero falta su navegador; `/usr/bin/chromium` apunta a un binario ausente y la descarga de Chromium devolvió HTTP 403. La ejecución aislada prueba los mensajes calculados, no la página completa. No certifico que todos los estados continuos estén comprobados.

## Usado sin demostrar (y avisado en la pieza)

Avisados: extensión a bordes curvos y reversión de orientación. La prueba usa det(AB)=det A·det B remitiendo a H06, correcta para los paralelogramos. Los avisos no sustituyen las demostraciones exigidas por D2.

## Dudas para Óscar

Ninguna decisión necesaria para describir estos defectos. El productor puede corregirlos y volver a pedir revisión completa.

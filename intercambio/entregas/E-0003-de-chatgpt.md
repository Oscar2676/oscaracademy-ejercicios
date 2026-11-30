# ENTREGA E-0003 · de ChatGPT · 2026-11-30 23:18 UTC

Responde al pedido: P-0003.

## Qué hice

Leí las instrucciones v2 y las 33 láminas de referencia, el PDF y el PPTX v6 recuperado.
Construí una fuente común nueva para generar HTML accesible y PPTX con Office Math editable, sin obtener el HTML por conversión del PPTX.
Recalculé las tablas y aplicaciones, y comprobé estructura, correspondencia de contenido y lógica de avance.
Este es el ensayo del productor previsto en Parte 3, no una revisión cruzada ni una declaración de pieza terminada.

## Resultado

**Entrega de un borrador reconstruido v7. No pasó la puerta completa. P-0003 no queda satisfecho en su exigencia de fidelidad exacta a v6.**

Hay tres piezas utilizables para revisión: cinco páginas HTML (las cuatro clases y la completa), PPTX editable y fuente LaTeX. Las dos salidas **v7** comparten 33 láminas, 119 pasos y 363 apariciones de fórmulas; el mapa registra los objetos por paso.

La fuente generadora de **v6** no apareció ni en el repositorio ni en dos búsquedas de archivos. Por eso **no afirmo que v7 conserve todos los clics, curvas, valores y desarrollos de v6**. Se reconstruyó la secuencia temática y se fijaron ejemplos reproducibles con una función explícita. Los cambios están detallados en LEEME_v7.md. Se necesita recuperar el generador original para una migración estrictamente fiel, o tratar esta v7 como una nueva edición pendiente de revisión.

No publiqué, fusioné ni modifiqué materia/, hojas, navegación, estado ni archivos ajenos a intercambio/entregas/.

### Archivos principales, en E-0003/

- Integral_de_Riemann_v7_editable.pptx.
- clase-1_v7.html (1–9), clase-2_v7.html (10–17), clase-3_v7.html (18–23), clase-4_v7.html (24–33), completa_v7.html.
- estilo_v7.css y pasos_v7.js: rutas relativas, sin conexión ni CDN.
- formulas_v7.tex: las 184 fórmulas únicas, incluidas las de diagramas.
- fuente_v7.json, crear_fuente.py, preparar.py, html_v7.py, pptx_v7.mjs y terminar_pptx.py: fuente y regeneración de ambas salidas.
- mapa_equivalencia_v7.json, validar.py, verificacion_v7.json, probar_pasos.cjs y prueba_pasos_v7.json.
- LEEME_v7.md: apertura, regeneración, diferencias y pendientes.

Los diagramas se construyen desde primitivas compartidas: SVG con MathML en HTML y objetos editables en PPTX. No se rasterizan fórmulas. La fuente LaTeX se convierte con Pandoc a MathML y Office Math; el PPTX no es entrada del generador HTML.

## Control · ensayo del productor

«No» identifica trabajo pendiente, no necesariamente un error aritmético. Esta lista no sustituye la revisión de Claude.

| Nº | Pregunta de Parte 5 | Respuesta | Evidencia |
|---:|---|---|---|
| 1 | ¿Cada cuenta está comprobada por código y a mano, sin diferencias? | sí | 47 casos numéricos e identidades coinciden por recálculo manual y código exacto; validar.py incluye sumas directas, identidad de error, inducción y comprobaciones de las aplicaciones. Esto no prueba los teoremas generales avisados sin demostrar. |
| 2 | ¿Cada restricción es exacta y está justificada? | no | Láminas 11, 16 y 25 declaran las condiciones generales. En 30 hay que repetir explícitamente continuidad de ambos radios, y los dominios de algunos coeficientes en 24 merecen una línea algebraica propia. |
| 3 | ¿Cada recurrencia tiene caso inicial, regla, dominio, primeros términos desarrollados y comprobación? | no aplica | No se introduce una sucesión mediante recurrencia. La fórmula de suma de cuadrados tiene base e inducción en 21 y se comprueba por código. |
| 4 | ¿Todo lo usado sin demostrar está avisado en la hoja? | no | Se avisan los teoremas de integrabilidad, densidad, medida nula y reglas de límites. Algunas reglas elementales de álgebra y derivación se usan sin desarrollarse ni inventariarse exhaustivamente. |
| 5 | ¿Cada número, signo y letra tiene a la vista de dónde sale? | no | Los datos de las tablas tienen función y partición explícitas; faltan desarrollar algunas sustituciones intermedias, por ejemplo las cuatro comprobaciones de la fórmula de cuadrados en 21. |
| 6 | ¿Cada paso es una sola operación, nombrada? | no | Láminas 21, 22, 29 y 30 conservan varias operaciones dentro de una misma aparición. Se requiere desagregar para cumplir C3 estrictamente. |
| 7 | ¿Cada «se despeja / se reemplaza» está hecho línea por línea? | no | Hay cadenas de sustitución en 19–23, pero simplificaciones y las aplicaciones 29–32 todavía agrupan operaciones. |
| 8 | ¿Cada fórmula dice de dónde sale, con casos, regularidad y comprobación? | no | La suma de cuadrados tiene casos, regularidad e inducción. Darboux, integrabilidad y las extensiones se declaran sin prueba general; eso no satisface la exigencia más fuerte D2. |
| 9 | ¿Cada demostración dice qué demuestra y cómo, antes de empezar? | no | La inducción 21 anuncia objetivo y método. Las propiedades 24 y el teorema 25 dan argumentos breves; falta anunciar y desarrollar cada prueba completa por separado. |
| 10 | ¿Cada símbolo dice cómo se lee, y cada término nuevo está explicado? | no | Se explican partición, malla, sumatoria, ínfimo, supremo y variables mudas. Falta lectura oral completa de toda la notación de 24–30 y varios conceptos avanzados solo se orientan. |
| 11 | ¿Se entiende, sin adivinar, qué muestra cada animación (franja, cómo leerla, lectura)? | sí | Cada diagrama tiene «Qué muestra», «Cómo leer» y pasos asociados en ambas salidas, tomados de modelo_v7.json. |
| 12 | ¿Cada concepto nombrado se puede apuntar con el dedo en la figura, con su rótulo? | no | Los diagramas concretos rotulan curva, base y altura, pero los teoremas generales y los temas afines 16, 24 y 26 no tienen todos una figura propia. |
| 13 | ¿Cada expresión algebraica se ve en la gráfica? | no | La parábola permite ver los términos de sus sumas. No todas las expresiones generales de propiedades y teoría de medida tienen representación geométrica específica. |
| 14 | ¿Los pasos aparecen uno a uno y ninguno desaparece, probado con las fórmulas dibujadas? | no | El controlador de HTML pasa pruebas lógicas de permanencia, y el PPTX tiene entradas con fill=hold. Falta probar el resultado con las fórmulas renderizadas en navegador y PowerPoint reales. |
| 15 | ¿El movimiento es fluido y el ritmo deja leer? | no | Las transiciones declaradas duran 600–800 ms y el avance es manual. No se verificó fluidez real en escritorio ni móvil. |
| 16 | ¿Cada diferencial está dibujado sobre el eje y sobre el cuerpo, con su espesor y su rótulo? | no | Hay tiras de ancho rotulado en eje y cuerpo en áreas, trabajo, discos y arandelas. La representación debe refinarse y comprobarse para todos los diferenciales, especialmente la variable muda del acumulado en 25. |
| 17 | ¿Cada eje de rotación está en su lugar y dibujado como línea de eje, con su rótulo y su sentido de giro? | sí | Diagramas de 29 y 30: eje horizontal en el centro de las elipses, trazo y punto, extensión fuera del cuerpo, rótulo y arco con flecha de giro, construidos como objetos nativos. |
| 18 | ¿Cotas, coordenadas, ángulos y radios están marcados, junto a lo que miden y sin encimarse? | no | Hay cotas de radio y espesor. No se certificó posición final de todos los rótulos después de insertar OMML ni ajuste a pantallas móviles. |
| 19 | ¿Todas las expresiones del lienzo son fórmulas dibujadas, no texto plano? | sí | 363 apariciones matemáticas están en MathML y Office Math; no se insertan imágenes de ecuaciones ni texto matemático plano en los diagramas. Validar.py compara las cantidades por lámina. |
| 20 | ¿La diagramación usa recuadros de color y no hay bloques largos de texto plano? | sí | Recuadros de colores verdoso, azulino, caqui/naranjo y burdeo en las cinco páginas HTML y 33 láminas nativas. |
| 21 | ¿Los ejercicios A, B y C tienen pista y solución completa, y el C es de la vida cotidiana? | no | A en 29, B en 30 y C de la vida cotidiana en 31 incluyen pistas y soluciones. Pista y solución comparten aparición y las soluciones aún agrupan operaciones. |
| 22 | ¿Están el logotipo de Oscar Academy, el crédito al pie y bajo cada animación, el código, la versión y el estado? | no | Crédito, código, v7 y estado pendiente en todas las láminas; crédito bajo figuras. Falta logotipo oficial: se dejó el espacio conforme a la excepción expresa del pedido. |
| 23 | ¿Está la lista de fuentes consultadas, con enlace exacto y qué se comparó? | sí | Fuentes exactas y contraste en la cabecera desplegable HTML, notas de cada lámina, fuente_v7.json y esta ficha. |
| 24 | ¿Está dicho qué no se pudo contrastar o comprobar? | sí | LEEME_v7.md y esta ficha declaran ausencia del generador v6, falta de prueba real, logotipo pendiente y revisión cruzada pendiente. |

### Cuatro controles adicionales de presentaciones

| Pregunta | Respuesta | Evidencia |
|---|---|---|
| ¿Es editable y trae las fórmulas como ecuaciones? | sí, estructuralmente | El paquete contiene 363 elementos m:oMath, texto nativo y diagramas de formas. No hay imágenes de ecuaciones. La edición real en PowerPoint queda pendiente. |
| ¿Trae la fuente de las fórmulas? | sí | formulas_v7.tex, fuente_v7.json y generadores. |
| ¿Termina con «Fin» y «Muchas gracias»? | sí | Lámina 33, último paso en ambos formatos. |
| ¿HTML muestra lo mismo que PPTX, lámina por lámina y paso por paso? | sí para los datos v7; no certificado visualmente y no para una réplica exacta v6 | validar.py compara texto, número de pasos y ecuaciones por lámina; mapa_equivalencia_v7.json identifica grupos de objetos. Falta ensayo en aplicaciones reales y el generador de v6. |

## Cuentas rehechas

**47 casos exactos, 47 coinciden, 0 diferencias entre esos cálculos.** Incluyen:

- Fórmula de suma de cuadrados y paso de inducción, por simplificación simbólica independiente.
- Sumas derechas para 14 valores de la cantidad de subintervalos, por suma directa y fórmula cerrada.
- Diferencias entre sumas superior e inferior para esos mismos 14 valores.
- Cinco mallas no uniformes y cinco sumas centrales de esas particiones; segunda comprobación mediante la identidad exacta del error de punto medio para una cuadrática.
- Integral de la parábola, suma central de cuatro rectángulos, volumen de discos, volumen de arandelas, trabajo por integral y por área triangular y valor medio.

Las tablas se calculan como fracciones y solo después se redondean. Una cifra aproximada de error cero no se presenta como error exactamente nulo. Los límites y teoremas generales no quedan demostrados por estas 47 comprobaciones.

## Fuentes leídas

- OpenStax, Calculus Volume 1 · 5.2, definición y ejemplo 5.7 · https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral · Notación, malla, sumas y definición. El ejemplo de la parábola ya estaba en la referencia del usuario.
- Paul’s Online Math Notes, Lamar University · Calculus I, §5.6 · https://tutorial.math.lamar.edu/Classes/CalcI/DefnOfDefiniteIntegral.aspx · Puntos de muestra y propiedades del límite de sumas.
- OpenStax, Calculus Volume 1 · 5.3, teoremas 5.4 y 5.5 · https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus · Hipótesis de continuidad, acumulado y diferencia de primitivas.
- OpenStax, Calculus Volume 1 · 6.2, discos y arandelas · https://openstax.org/books/calculus-volume-1/pages/6-2-determining-volumes-by-slicing · Sección transversal, radio interior/exterior y espesor.
- MIT OpenCourseWare, Analysis I · Continuous Almost Everywhere, definición 1, lema 2, teorema 3 · https://www.ocw.mit.edu/courses/18-100b-analysis-i-fall-2010/0fd469d484daa1477141879ef252dba4_MIT18_100BF10_RiemannInte.pdf · Acotación, medida nula y criterio de integrabilidad por discontinuidades.

La fuente original v6 y sus imágenes se usaron como referencia aportada por Óscar. No utilicé RAG. No se atribuyen a las fuentes mis ejemplos ni mis verificaciones.

## No pude comprobar

- Fidelidad exacta respecto de todos los clics y dibujos de v6: falta su generador original. El PPTX recuperado tiene ecuaciones como imágenes y no permite reconstruir automáticamente esa fuente.
- Renderizado y reproducción reales en PowerPoint. Se comprobó la estructura OOXML de las animaciones y las referencias a objetos existentes, no mediante una presentación ejecutada.
- Renderizado de MathML, legibilidad y fluidez en navegador real, incluyendo iPhone. Playwright estaba instalado sin su navegador. El lanzador local de Chromium apuntaba a un binario ausente; la descarga de reemplazo devolvió HTTP 403. La lógica de clic y tecla derecha sí se probó con un DOM mínimo.
- No se obtuvo un archivo oficial del logotipo. Se reservó el espacio, como permite P-0003.
- No hay revisión cruzada de Claude. No se presenta este borrador a Óscar como listo para decidir.

## Usado sin demostrar (y avisado en la pieza)

Lámina 5: extremos de funciones continuas. Láminas 11 y 13: equivalencia de criterios de Darboux y Riemann. Lámina 12: propiedad arquimediana. Lámina 16: teoremas generales de integrabilidad. Lámina 17: densidad de racionales e irracionales. Lámina 23: leyes generales de límites. Lámina 25: derivada nula implica constancia. Lámina 27: teoría de la medida, medida nula de los racionales e integración de funciones simples. Lámina 29: área del círculo. Los métodos afines de 26 son orientación, no se desarrollan.

## Dudas para Óscar

No se solicita confirmación para subir este borrador ni continuar el trabajo autorizado. La alternativa entre una migración exacta v6 y una edición nueva v7 solo requiere decisión si no se recupera el generador original. Hasta resolverlo, v7 permanece como reconstrucción temática, sin integración ni publicación.

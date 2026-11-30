# ENTREGA E-0001 · de ChatGPT · 2026-11-30 22:21 UTC

Responde al pedido: **P-0001**.

## Qué hice

Leí completo el prompt maestro vigente y revisé independientemente H09 v004, producida por Claude.
Recalculé sus cuentas y demostraciones por desarrollo algebraico y código exacto; inspeccioné fórmulas renderizadas, figuras y soluciones desplegadas en la página.
Contrasté el contenido con dos fuentes académicas de la Parte 5 y ejecuté aisladamente la definición original de la animación para reproducir las discrepancias.
No corregí ni modifiqué H09, el sitio, el estado del pedido ni ningún archivo fuera de `intercambio/entregas/`.

## Resultado

**Dictamen técnico: devolver a producción; no está lista para APR.** Las cuentas estáticas comprobadas coinciden. La animación contiene una clasificación falsa cerca de determinante cero. También faltan casos de demostración, precisiones didácticas y requisitos de entrega. Este dictamen no concede ni retira APR.

Referencia revisada: `determinantes/lote28/H09_resolucion_de_sistemas_de_ecuaciones_lineales_por_determinantes.html`, pie **AL-L28-H09 · v004 · Pendiente de APR**. La revisión inicial se realizó sobre `9804f5e`. Antes de subirla leí completo el prompt maestro **versión 2**, ya vigente en `6ab0ad9`, y adapté esta entrega al contrato de su Parte 4. Las 24 preguntas y las reglas de fondo se conservan; H09 no cambió entre esas dos bases. Las líneas citadas corresponden al archivo revisado.

### 1. Bloqueante: dibujo y lectura dan respuestas incompatibles

En `sis-vivo`, línea 692, `caso(m,f)` trata como cero cualquier diferencia menor que `0.02`. El dibujo utiliza esa tolerancia; el texto inferior redondea a dos decimales y compara con cero mediante otra regla (líneas 720–731). El reproductor genera valores continuos, por lo que el problema aparece durante la reproducción normal, aunque los deslizadores manuales tengan pasos mayores.

| Estado alcanzable en autoplay | Sistema real | Mensaje del dibujo | Lectura inferior |
|---|---|---|---|
| Progreso 0,48: m=4,009344; f=10 | Δ=0,009344 ≠ 0: solución única | «Rectas paralelas: el sistema no tiene solución» | Con m redondeado a 4,01: solución única |
| Progreso 0,98: m=4; f=8,009344 | Δ=0; Δy=0,009344 ≠ 0: ninguna solución | «La misma recta: infinitas soluciones» | Con f redondeado a 8,01: ninguna solución |

La discrepancia no se dedujo solo de una lectura visual: `animacion.cjs` ejecuta la definición original y comprueba ambos mensajes contradictorios. No ejecuta la página completa ni modifica sus funciones. Con aritmética racional, 0,009344 = 146/15625; en el primer estado la solución exacta es x=−30958/73, y=15625/73. En el segundo estado, Δx=−292/15625 y Δy=146/15625: no son cero.

**Corrección que debe realizar el productor:** definir un único estado matemático para dibujo, clasificación y cuentas; aproximar la presentación sin transformar un valor no nulo en un caso singular. Un punto fuera de la ventana sigue siendo una solución única. Volver a probar las transiciones completas, especialmente los instantes anteriores a m=4 y f=8.

### 2. Demostración incompleta y dominio sin declarar

- La demostración del caso de infinitas soluciones prueba solamente **a≠0**. La línea 238 reconoce que para **a=0 y otro coeficiente no nulo** el argumento «aquí no se escribe». No es un error en lo demostrado, pero deja sin demostrar parte del caso que se acaba de enunciar. Desarrollar los pivotes restantes o justificar explícitamente la permutación de ecuaciones/incógnitas y devolver la solución a sus variables originales.
- Para los cuatro coeficientes nulos se indica cuándo existe solución, pero conviene cerrar la clasificación: si e=f=0, todos los pares son soluciones; si alguno no es cero, no existe solución.
- Declarar x,y y los parámetros como reales, así como el dominio del parámetro libre. Las exclusiones **k≠±2** y **m≠±4** están correctamente obtenidas antes de cancelar factores.
- Ejercicio C: «infinitas soluciones» es correcto para precios reales positivos; no para precios enteros positivos en pesos. En ese segundo modelo hay **1149** pares: p=2t, c=3450−3t, t=1,…,1149. El enunciado debe elegir el modelo antes de clasificar. Los dos pares de precios mostrados y la incompatibilidad con $14 000 son correctos.

### 3. Claridad y requisitos de presentación

- Los ejes de ambas figuras tienen graduaciones pero carecen de los rótulos **x** e **y**. Completar su lectura, y explicar la notación Δ, Δx y Δy al introducirla.
- Hay buenos colores, correspondencias entre rectas y fórmulas, y un registro acumulativo en la primera animación. Sin embargo, el encabezado y la demostración son bloques extensos de lectura; los ejemplos agrupan varias operaciones en un mismo paso. Separar operación, nombre y resultado con revelado progresivo.
- Las fórmulas principales renderizan correctamente: no observé `mjx-merror`. Parte de la matemática del lienzo sigue usando `fillText` (graduaciones, coordenadas y números de las glosas), incumpliendo la exigencia de expresiones renderizadas.
- Falta el **logotipo oficial**. El crédito y el código/versión/estado sí aparecen. La inspección DOM encontró cero imágenes y cero enlaces; el código no incorpora un logotipo oficial por otro mecanismo.
- No hay lista de fuentes con enlaces y comparación ni ficha de limitaciones. La referencia a la otra hoja de Cramer tampoco ofrece navegación para consultarla.

Reglas afectadas y cierre exigido: **B1/B5/B6, F1/F8 y G-10** para la contradicción dinámica (una clasificación única coherente y prueba de las transiciones); **B2, C1/C3/C4 y D2/D9/D11** para dominios y casos (todos los pivotes y pasos escritos); **D6, E1, F7, H6/H14/H16 y K2/K9/M2/M3** para notación, figuras y ficha (rótulos, logo, fuentes y limitaciones presentes y verificables). Los puntos de ritmo y ausencia de solapes quedan sin certificar hasta observar el recorrido completo; no se atribuye un defecto visual que no se observó.

### 4. Registro del recálculo independiente

Orden de cada fila: coeficientes de las ecuaciones tal como están en esa ubicación. El signo cambia al permutar filas; por eso el encabezado 1 y el ejemplo 1 tienen determinantes opuestos y la misma solución. Se incluyen algunos determinantes auxiliares no escritos en la hoja como verificación adicional, no como omisiones exigibles.

| Ubicación | Δ | Δx | Δy | Resultado del recálculo |
|---|---:|---:|---:|---|
| Encabezado 1: x+2y=4; 3x−y=5 | −7 | −14 | −7 | Coincide: (2,1) |
| Encabezado 2 / primera animación, antes del cambio | 0 | 4 | −2 | Coincide: ninguna |
| Encabezado 3 / primera animación, después del cambio | 0 | 0 | 0 | Coincide: infinitas; x=4−2t, y=t |
| Ejemplo 1: 3x−y=5; x+2y=4 | 7 | 14 | 7 | Coincide: (2,1); ambas sustituciones |
| Ejemplo 2 | 0 | 21 | 14 | Coincide: contradicción −2=5 |
| Ejemplo 3 | 0 | 0 | 0 | Coincide: x=(1+3t)/2, y=t; ambas ecuaciones |
| Ejemplo 4, k general | 4−k² | 4−2k | 2−k | Coinciden factoración, cancelación y x=2/(2+k), y=1/(2+k), para k≠±2; verifiqué ambas ecuaciones |
| Ejemplo 4, k=2 | 0 | 0 | 0 | Coincide: infinitas |
| Ejemplo 4, k=−2 | 0 | 8 | 4 | Coincide: ninguna |
| Ejercicio A | 0 | 0 | 0 | Coincide: x=(5−2t)/3, y=t; ambas ecuaciones |
| Ejercicio B, m general | 16−m² | 32−8m | 16−4m | Coinciden factoración, cancelación, x=8/(4+m), y=4/(4+m) y comprobaciones, para m≠±4 |
| Ejercicio B, m=4 | 0 | 0 | 0 | Coincide: infinitas |
| Ejercicio B, m=−4 | 0 | 64 | 32 | Coincide: ninguna |
| Ejercicio C, segunda boleta 13 800 | 0 | 0 | 0 | Cuentas coinciden; clasificación depende del dominio de precios |
| Ejercicio C, segunda boleta 14 000 | 0 | −600 | 400 | Coincide: ninguna |
| Segunda animación: m=6, f=10 | 2 | 4 | 2 | Coincide: (2,1) |
| Segunda animación: m=4, f=10 | 0 | −4 | 2 | Coincide en ese estado exacto: ninguna |
| Segunda animación: m=4, f=8 | 0 | 0 | 0 | Coincide en ese estado exacto: infinitas |

También coinciden los productos y restas de cada determinante, los dos procesos de eliminación de la demostración, la sustitución d=bc/a y f=ec/a, y la parametrización x=(e−bt)/a. Los pares (4,0), (2,1), (0,2), (1500,1300) y (1800,1100) satisfacen sus sistemas. La segunda boleta 13 800 es exactamente el doble de 6900.

El contraejemplo 3×3 de la hoja es correcto: con tres filas (1,1,1) y términos independientes (1,2,3), los cuatro determinantes son cero, pero rango(A)=1 y rango(A|b)=2; no hay solución. Es acertado advertir que los determinantes de Cramer nulos no bastan para decidir el caso singular general de tres incógnitas.

Como comprobación adicional de la regla 2×2, contrasté **729 sistemas** de coeficientes y términos independientes en {−1,0,1} con rangos calculados exactamente, incluyendo la matriz de coeficientes nula. No sustituye las pruebas generales ni las pruebas visuales.

Archivos de apoyo en `E-0001/`:

- `recalcular.py`: recálculo exacto, identidades y clasificación por rangos; requiere Python y SymPy 1.14.0.
- `cuentas.json`: resultados y SHA-256 de la hoja revisada.
- `animacion.cjs`: reproducción aislada de dos estados del código original; requiere Node.js.
- `animacion.json`: valores, mensajes y lecturas obtenidos.

## Control · las 24 preguntas

«No» indica incumplimiento o verificación aún incompleta; no equivale siempre a error numérico. Los tres «no aplica» se justifican expresamente.

| Nº | Pregunta del prompt maestro | Respuesta | Evidencia |
|---:|---|---|---|
| 1 | ¿Cada cuenta está comprobada por código y a mano, sin diferencias? | **No** | Cuentas estáticas e identidades coinciden; la clasificación del dibujo contradice sus determinantes en los dos estados reproducidos. |
| 2 | ¿Cada restricción es exacta y está justificada? | **No** | k≠±2 y m≠±4 están bien; faltan dominio real general y dominio de precios en C. |
| 3 | ¿Cada recurrencia tiene caso inicial, regla, dominio, primeros términos desarrollados y comprobación? | **No aplica** | No se presentan recurrencias. |
| 4 | ¿Todo lo usado sin demostrar está avisado en la hoja? | **Sí** | Se remite el caso 1 a la hoja de Cramer; se declara lo no demostrado para tres incógnitas y el caso a=0 omitido. El aviso no reemplaza la demostración faltante. |
| 5 | ¿Cada número, signo y letra tiene a la vista de dónde sale? | **No** | No se declara el dominio de parámetros y la lectura de la notación es incompleta; los ejes no identifican x e y. |
| 6 | ¿Cada paso es una sola operación, nombrada? | **No** | Ejemplo 1, paso 4 calcula x e y juntos; ejemplo 4, paso 1 reúne determinante, factoración y solución de dos ecuaciones. |
| 7 | ¿Cada «se despeja / se reemplaza» está hecho línea por línea? | **No** | Caso a=0 remitido a «se razona igual»; ejemplo 4 y B juntan cancelaciones y ambos cocientes en una línea. |
| 8 | ¿Cada fórmula dice de dónde sale, con casos, regularidad y comprobación? | **No** | Demostración del caso 3 limitada a a≠0; el modelo de precios requiere dominio. Las fórmulas verificadas son correctas en sus condiciones. |
| 9 | ¿Cada demostración dice qué demuestra y cómo, antes de empezar? | **Sí** | La tarjeta «Demostración» anuncia los casos 2 y 3 y explica contradicción y proporcionalidad antes del desarrollo. |
| 10 | ¿Cada símbolo dice cómo se lee, y cada término nuevo está explicado? | **No** | Se explican varios términos de clasificación, pero no se explicita cómo leer toda la notación Δ/Δx/Δy ni los dominios. |
| 11 | ¿Se entiende, sin adivinar, qué muestra cada animación (franja, cómo leerla, lectura)? | **No** | Hay leyendas y lecturas; el segundo dibujo afirma paralelismo/coincidencia en estados que la lectura clasifica de otra forma. |
| 12 | ¿Cada concepto nombrado se puede apuntar con el dedo en la figura, con su rótulo? | **No** | Ejes sin nombres; la clasificación falsa impide identificar correctamente el concepto cerca del límite singular. |
| 13 | ¿Cada expresión algebraica se ve en la gráfica? | **No** | Las figuras explican sistemas concretos 2×2, no el contraejemplo 3×3 ni cada familia de ejemplos; además hay discrepancia en la segunda escena. |
| 14 | ¿Los pasos aparecen uno a uno y ninguno desaparece, probado con las fórmulas dibujadas? | **No** | La primera escena acumula pasos 3 y 5 observados; los ejemplos completos se muestran estáticos y no se verificó todo el recorrido temporal de ambas escenas. |
| 15 | ¿El movimiento es fluido y el ritmo deja leer? | **No** | No quedó comprobado un ciclo completo en tiempo real ni en móvil; los estados manuales observados no bastan para certificar este punto. |
| 16 | ¿Cada diferencial está dibujado sobre el eje y sobre el cuerpo, con su espesor y su rótulo? | **No aplica** | No hay diferenciales. |
| 17 | ¿Cada eje de rotación está en su lugar y dibujado como línea de eje, con su rótulo y su sentido de giro? | **No aplica** | No hay sólidos ni ejes de rotación. |
| 18 | ¿Cotas, coordenadas, ángulos y radios están marcados, junto a lo que miden y sin encimarse? | **No** | Se observaron graduaciones y coordenadas del punto inicial; falta comprobar legibilidad y ausencia de solapes en todos los estados y tamaños. No afirmo un solape observado. |
| 19 | ¿Todas las expresiones del lienzo son fórmulas dibujadas, no texto plano? | **No** | Las fórmulas principales usan MathJax; las graduaciones y coordenadas numéricas se dibujan con `fillText` (líneas 645–676 y 703–715). |
| 20 | ¿La diagramación usa recuadros de color y no hay bloques largos de texto plano? | **No** | Sí hay tarjetas de color, pero encabezado y demostración exigen bloques largos de lectura. |
| 21 | ¿Los ejercicios A, B y C tienen pista y solución completa, y el C es de la vida cotidiana? | **No** | Los tres tienen pista y solución desplegable y C es cotidiano; la clasificación completa de C exige aclarar el dominio de precios. |
| 22 | ¿Están el logotipo de Oscar Academy, el crédito al pie y bajo cada animación, el código, la versión y el estado? | **No** | Crédito y pie v004/Pendiente de APR presentes; falta el logotipo oficial. |
| 23 | ¿Está la lista de fuentes consultadas, con enlace exacto y qué se comparó? | **No** | La hoja no contiene lista de fuentes ni enlaces. Esta revisión aporta las dos fuentes leídas abajo. |
| 24 | ¿Está dicho qué no se pudo contrastar o comprobar? | **No** | Se declaran demostraciones omitidas, pero no se presenta la ficha de limitaciones del control y contraste. |

## Cuentas rehechas

**15 casos numéricos del programa: 15 coinciden; 2 familias paramétricas: 2 coinciden**, incluidas las sustituciones, cancelaciones y condiciones descritas en el registro. También coinciden las identidades de las demostraciones y el contraejemplo 3×3. El control adicional por rangos coincide en 729 de 729 sistemas. **No coinciden 2 clasificaciones del dibujo durante autoplay** con el sistema correspondiente; se detallan y reproducen en el hallazgo 1.

## Usado sin demostrar (y avisado en la pieza)

- Regla de Cramer para solución única: remitida a su otra hoja, que esta revisión no verificó.
- Extensión a tres incógnitas: expresamente enunciada sin demostración; sí se verificó el contraejemplo singular.
- Caso de infinitas soluciones con a=0 y otro coeficiente no nulo: se avisa que el desarrollo no se escribe. Ese aviso satisface la declaración, pero no completa los casos exigidos.

## Fuentes leídas

1. **OpenStax, College Algebra 2e · §7.8, Solving Systems with Cramer’s Rule** · [página exacta](https://openstax.org/books/college-algebra-2e/pages/7-8-solving-systems-with-cramers-rule). Leí la construcción de determinantes y sustitución de columnas, los ejemplos de sistemas singulares y la advertencia de usar otro método cuando el determinante 3×3 es cero. Comparé la regla para Δ≠0 y la distinción entre ninguna e infinitas soluciones. H09 acierta al no generalizar el criterio singular 2×2 a tres incógnitas.

2. **Stitz y Zeager, Precalculus · §8.5.2, Cramer’s Rule, dentro de 8.5 Determinants and Cramer’s Rule** · [página exacta](https://math.libretexts.org/Bookshelves/Precalculus/Precalculus_(Stitz-Zeager)/08:_Systems_of_Equations_and_Matrices/8.05:_Determinants_and_Cramers_Rule). Leí el teorema de solución única para determinante no nulo, la sustitución de la columna correspondiente y su ejemplo desarrollado. Comparé las hipótesis, los signos y las fórmulas de Cramer. No respalda aplicar el cociente con determinante cero.

Las dos fuentes pertenecen al repertorio abierto de la Parte 7 de la versión 2 (Parte 5 de la versión 1). El recálculo de los ejemplos particulares y el diagnóstico de la animación son comprobaciones propias, no resultados atribuidos a esas fuentes.

## No pude comprobar

- Un ciclo completo continuo de reproducción en tiempo real y su ritmo de lectura; sí inspeccioné estados manuales con fórmulas renderizadas y reproduje por código dos instantes de autoplay.
- Funcionamiento en móvil, otros anchos, otros navegadores y tecnologías de asistencia. La inspección visual fue en Chrome a 1363 píxeles de ancho.
- Ausencia de solapes en todos los estados. No registré un solape confirmado en los estados inspeccionados.
- La hoja externa de Cramer a la que se remite la prueba; H09 no ofrece su enlace.
- Integración o publicación de eventuales correcciones: no se solicitaron ni se realizaron.

## Dudas para Óscar

Ninguna para emitir este dictamen. El productor puede resolver los puntos señalados con las reglas vigentes y devolver una revisión nueva para control independiente.

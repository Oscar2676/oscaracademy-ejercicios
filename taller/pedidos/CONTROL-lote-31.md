# Control del prompt maestro · Lote 31 · Límites por manejo algebraico

Abierto el 2-dic-2026 (corrida programada, 07:20–13:10 UTC). Método de las tres revisiones (R1 matemática, R2 alumno, R3 dibujo), cada vuelta con tres revisores nuevos que no vieron la producción ni los informes anteriores. Informes completos: `taller/pedidos/revisiones-2026-12-02/` (`-v1` = primera vuelta, `-v2`, `-v3`).

**Ninguna hoja del lote está lista para APR. No se copiaron a `limites/lote31/` ni se publicó tarjeta: Óscar solo ve hojas terminadas.**

## H01 «Límites de funciones trigonométricas por identidades trigonométricas» · CD-L31-H01 · v003 · Pendiente de APR · solo en taller

Fuentes: `taller/src/l31/partes/01.art.html`, `01.scene.js`, `_alg1.js` (armado: `cat _txt.js _det.js _lim.js _prop.js _alg1.js 01.scene.js` → `../01-alg.html`). Escenas (7 pasos cada una): `alg-idea` (sen²x/(1 − cos x) → 2), `alg-doble` (sen 2x/sen x → 2), `alg-conj` ((1 − cos x)/sen²x → 1/2).

**Estado: NO se presenta.** Errores matemáticos: 0 en las tres vueltas (R1 rehízo 178, 155 y 136 cuentas; todas coinciden).

| Vuelta | Versión | R1 (1–4, 25) | R2 (5–10, 20, 21, 26) | R3 (11–19, 27, 28) | Defectos |
|---|---|---|---|---|---|
| 1 | v001 | no: 2, 4 | no: 5, 6, 7, 10, 20, 26 | no: 12, 13, 18, 28 | 39 |
| 2 | v002 | no: 4 | no: 5, 6, 10, 20, 26 | no: 18 | 28 |
| 3 | v003 | todo sí (6 ajustes) | no: 5, 6, 7, 10, 26 | no: 12, 18 | 25 |

### Lo que falta (tercera vuelta, sobre v003; detalle en `revisiones-2026-12-02/l31h01-R?-v3.md`)
- R1 (6): la altura del hueco se adelanta antes del paso 7; condicionar «la sustitución directa da el límite»; avisar «denominador 0 y numerador ≠ 0 ⇒ no hay límite»; hipótesis de existencia en «La regla»; las dos direcciones de «sen²x = 0 ⇔ sen x = 0»; «número sin parte decimal».
- R2 (14): reemplazos sin línea propia en las cuentas 5 y 7 de las escenas; falta la última línea de la demostración (|f(x) − L| < ε); «≤» leído después de usarse; «reflejo» y «múltiplo constante» sin explicar; L sin presentar; dos frases de «Cómo leerla» que no calzan con la figura; una fórmula partida en dos; reglas de signo sin nombrar en `alg-doble`; frase del ejercicio C c); conmutativa sin nombrar en el ejercicio A b).
- R3 (5): la altura burdeo del paso 4 sin trazo desde el eje; «límite: 1/2» apilado sobre «y = h(x)» a 820 px; fracciones del lienzo con barra inclinada; una guía que llega junto a un punto ajeno; salvedad del productor: a 390 px, en `alg-conj`, el hueco se rotula solo «hueco».
- Después: vuelta completa de R1, R2 y R3 con revisores nuevos.

### Comprobación por código
`qa/rigor/verificar_lote_31_h01.py`: 20 048 comprobaciones, 0 errores. `latex_crudo.py`: 0. `verificar_tex.py`: 0 falsas. `medir_rotulos_l31_h01.py`: 0 fallas a 820 y 390 px (medición del productor, en el lote de prueba).

### Fuentes realmente leídas (a través del resumen de la herramienta web)
- Paul's Online Math Notes, «Computing Limits» · https://tutorial.math.lamar.edu/classes/calci/ComputingLimits.aspx · cancelar vale porque las dos expresiones coinciden para x ≠ a; 0/0; conjugado (productor).
- OpenStax Calculus vol. 1 §2.3 en LibreTexts · https://math.libretexts.org/Bookshelves/Calculus/Book:_Calculus_(OpenStax)/02:_Limits/2.3:_The_Limit_Laws · «f = g para x ≠ a en un intervalo abierto ⇒ mismo límite» y estrategia para 0/0 (productor y R1).
- OpenStax Cálculo vol. 1 §2.5 (definición ε–δ) y Paul's Notes «The Definition of the Limit»: leídas por los tres R1 para la pregunta 25; el enlace exacto de cada uno está en sus informes.
- No contrastado con fuente: el orden de la hoja (pitagórica → diferencia de cuadrados → simplificar) como «método en cinco pasos»; el ejercicio C (puerta y sombra).

### Usado sin demostrar (avisado en la hoja)
Fórmulas de la suma de ángulos (comprobadas en un caso), Pitágoras, valores notables y reflejos leídos en el círculo, límites de sen y cos (L30 H11), propiedades de límites (L30 H01), reglas de cuentas y de orden, semejanza (solo ejercicio C). sen x / x no se usa.

### No se pudo comprobar
Animaciones en movimiento y ritmo; modo oscuro; «para todo ε / para todo x» (solo rejillas).

## H02 «Límites por medio de racionalización» · CD-L31-H02 · v003 · Pendiente de APR · solo en taller

Fuentes: `taller/src/l31/partes/02.art.html`, `02.scene.js`, `_alg2.js` (armado: `cat _txt.js _det.js _lim.js _prop.js _alg2.js 02.scene.js` → `../02-alg.html`). Escenas: `rac-idea` (8 pasos; (√x − 2)/(x − 4) → 1/4), `rac-cuad` (5 pasos; diferencia de cuadrados con áreas), `rac-vivo` (5 pasos y deslizador; (x − 9)/(√x − 3) → 6).

**Estado: NO se presenta.** Errores matemáticos: 0 en las tres vueltas (R1: 219 y 207 comprobaciones en las dos últimas; todas coinciden).

| Vuelta | Versión | R1 | R2 | R3 | Defectos |
|---|---|---|---|---|---|
| 1 | v001 | no: 4 | no: 5, 6, 7, 10, 20, 26 | no: 11, 12, 14, 18, 28 | 39 |
| 2 | v002 | todo sí (4 ajustes) | no: 5, 6, 10, 26 | no: 12, 14, 18 | 27 |
| 3 | v003 | no: 2 | no: 5, 7, 10, 20, 26 | no: 12, 14, 18 | 25 |

### Lo que falta (tercera vuelta, sobre v003; detalle en `revisiones-2026-12-02/l31h02-R?-v3.md`)
- R1 (4): justificar «el conjugado no vale 0» en los ejercicios A a, A b, B a y C; «sin llegar a él» ambiguo en la entradilla; regla 6 del aviso en afirmativo; unidad en el ejercicio C c).
- R2 (14): letras c, r, N, D, K, g(x), h(x) sin presentar o leer en su primer uso; «=» sin lado izquierdo en dos registros; «opuesto» definido después de usarse; despejes de B a) y B b) sin hacer línea por línea; doble desigualdad sin lectura; dos párrafos largos por partir en lista; «(9; 6)» frente a «(4, 0)»; «naranja/naranjo»; origen de cuatro raíces en `rac-idea`.
- R3 (7): en `rac-cuad`, el hueco del rectángulo que giró no se distingue (pregunta 14); en `rac-vivo` a 390 px una marca queda tapada y el bloque «Con el deslizador» aparece y desaparece al reproducir; abscisas de las paradas en `rac-idea`; notación de puntos unificada.
- Después: vuelta completa de R1, R2 y R3 con revisores nuevos.

### Comprobación por código
`qa/rigor/verificar_lote_31_h02.py`: 32 838 comprobaciones, 0 errores. `latex_crudo.py`: 0. `verificar_tex.py`: 0 falsas. `medir_rotulos_l31_h02.py`: 0 fallas a 820 y 390 px en `rac-idea` y `rac-vivo`; en `rac-cuad`, un cuadro a mitad del giro (el trozo pasa bajo dos rótulos).

### Fuentes realmente leídas (a través del resumen de la herramienta web)
- OpenStax Calculus vol. 1 §2.3 en LibreTexts · https://math.libretexts.org/Bookshelves/Calculus/Calculus_(OpenStax)/02:_Limits/2.03:_The_Limit_Laws · funciones iguales salvo en a, estrategia del conjugado, ley de la raíz.
- OpenStax Precalculus 2e §12.2 · https://openstax.org/books/precalculus-2e/pages/12-2-finding-limits-properties-of-limits · procedimiento con conjugado (no justifica la simplificación; la hoja sí).
- OpenStax Cálculo vol. 1 §2.5 · https://openstax.org/books/c%C3%A1lculo-volumen-1/pages/2-5-la-definicion-precisa-de-un-limite · definición ε–δ.
- No contrastado con fuente: la figura de áreas de la diferencia de cuadrados; el ejercicio C (huerto).

### Usado sin demostrar (avisado en la hoja)
Existencia y unicidad de √u para u ≥ 0, propiedades de límites, áreas (solo en la figura), reglas de cuentas y de orden, decimales de calculadora.

### Dudas para Óscar
1. Puntos con decimales: ¿«(8,41; 5,9)» con punto y coma en toda la hoja?
2. La hoja trata solo raíces cuadradas (no cúbicas).

## Cola del lote 31

Caja «Límites por manejo algebraico» (árbol del sitio): «Límites por medio de factorización» ya está enlazada (`calculo-diferencial/lote01/H01`); «Límites de funciones trigonométricas» → enlazar a L30 H11 (APR 2-dic), no se hace hoja nueva. **Faltan**: «Límites por artificios (manejo algebraico)» · «Límitesde funciones exponenciales» · «Introducción a los límites al infinito» · «Límites al infinito de cuocientes con raíz cuadrada» · «Límites al infinito y asíntotas horizontales» · «Límites al infinito de funciones cuadráticas» · «Límites al infinito de funciones exponenciales» · «Límites al infinito y asíntotas verticales» · «Límites al infinito de funciones trigonométricas»; después las cajas «Teorema del sándwich» y «Límites en infinito».

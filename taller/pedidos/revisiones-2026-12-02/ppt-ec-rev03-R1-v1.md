# Revisión R1 · MATEMÁTICA · PPT de materia EC01 «Ecuaciones cuadráticas» · REV03 (136 láminas)

Revisor independiente (no produjo la presentación). Fecha: 2-dic-2026.
Pieza revisada: `/home/claude/repaso/ec/rev03.pptx` y `rev03.pdf`, leída en las imágenes `/home/claude/repaso/ec/img/l-001.jpg` … `l-136.jpg`.

## Veredicto

**Vuelve a producción.**

No encontré ningún error matemático: las 209 comprobaciones rehechas coinciden. Vuelve por pasos que faltan (regla C1, C2 y C3, preguntas 5 a 8), un aviso que falta (pregunta 4) y dos restricciones mal cerradas (pregunta 2). Hay 18 defectos: 0 errores matemáticos, 9 pasos faltantes, 3 restricciones o avisos faltantes y 6 menores.

## Qué hice

- Leí las 136 láminas una por una, en orden, como imagen. Amplié a 150 ppp las láminas 65, 92, 106, 110 y 123 para mirar las figuras.
- La lámina 110 es una animación (`OA_quadratic_roots.gif`, 31 cuadros). La imagen fija la muestra vacía, así que saqué 7 cuadros del archivo y miré 3 de ellos (inicio, mitad y final).
- Rehíce cada cuenta y cada paso algebraico dos veces: a mano, al leer cada lámina, y con un script propio de aritmética exacta (`fractions`; sympy no está instalado y no instalé nada). Script: `/tmp/r1ec/cuentas.py`.
  - Las identidades con letras las comprobé en una rejilla de racionales de −3 a 3 con paso 1/2.
  - La fórmula general la comprobé sustituyendo sus dos raíces en la ecuación original en 424 ternas enteras (a, b, c) de −6 a 6 con discriminante cuadrado perfecto.
  - El caso complejo lo comprobé con una clase propia de complejos racionales en las 84 ternas con discriminante −m².
- Comparé cada figura con los números del texto: cortes, vértice, eje, ordenada en el origen, extremos de la ventana y escala de los ejes.
- Revisé la numeración de pasos de las 49 secuencias con un script y a la vista.
- Contrasté las definiciones centrales con fuentes académicas leídas en la web (detalle abajo).

## Control pregunta por pregunta (R1: 1 a 4 y 25)

| # | Respuesta | Evidencia |
|---|---|---|
| 1. Cada cuenta comprobada por código y a mano, sin diferencias | **sí** | 209 comprobaciones, coinciden las 209. |
| 2. Cada restricción exacta y justificada | **no** | Defectos 10 y 11. El resto está bien: a ≠ 0 (láminas 6, 58, 62, 75, 101, 109), división por u ≠ 0 (14), por 3 (37), raíz principal (3, 23), casos k > 0, k = 0 y k < 0 (21 a 24), x > 0 (40, 44), t ≥ 0 (92, 96), 0 < x < 10 (122). |
| 3. Recurrencias | **no aplica** | La pieza no tiene recurrencias. |
| 4. Todo lo usado sin demostrar está avisado | **no** | Defecto 12. Sí están avisados: reglas de ℝ, existencia de la raíz principal y área del rectángulo (3), √2 irracional (70), cuerpo complejo y distributivas (71). |
| 25. Definición central igual a dos fuentes académicas, forma clásica, sin metáforas | **sí**, con el defecto menor 13 | Ver «Definiciones contrastadas». |

## Cuentas rehechas

**209 comprobaciones, coinciden 209, no coincide ninguna.** Por bloque:

- **Láminas 4 a 18 (x² − 5x + 6):** sustitución de x = 2 paso a paso (4, 10, −6, 0); ordenación de 2x² + 3 = 7x; producto nulo en toda la rejilla; (x − 2)(x − 3); raíces {2, 3}. Figura: f(0) = 6, f(5) = 6, mínimo en (5/2, −1/4), cortes en 2 y 3.
- **Láminas 19 a 29:** x(x − 4) = 0; diferencia de cuadrados; u² = k con sus nueve pasos para cinco valores de s; casos cero y negativo; 2x² − 8x = 2x(x − 4), raíces {0, 4}.
- **Ejercicios A, B y C de la parte 1 (30 a 45):** x² − 7x + 12, raíces {3, 4} y las dos comprobaciones; 3x² − 12, raíces {−2, 2}; x(x + 3) = 40, raíces −8 y 5, lados 5 y 8, área 40.
- **Láminas 47 a 57:** (u + v)²; figura 1, 3, 3, 9 con total 16; x² + 6x = 7 completando el cuadrado, raíces 1 y −7, y las dos comprobaciones (7 = 7).
- **Láminas 58 a 64:** cada paso de la deducción; la equivalencia f(x) = 0 ⇔ (2ax + b)² = Δ en 2058 casos; la fórmula en 424 ternas; el orden de x₁ y x₂ según el signo de a.
- **Láminas 65 a 70:** Δ = 16 − 12 = 4; cortes 1 y 3 y vértice (2, −1) de la figura; x² − 4x + 4 = (x − 2)²; x² − 4x + 5 = (x − 2)² + 1 > 0, vértice (2, 1); (x − √2)² tiene Δ = 0.
- **Láminas 71 a 76:** i² = −1; (is)² = −d; u² + d = (u − is)(u + is); solo dos soluciones; fórmula compleja sustituida en la ecuación original.
- **Ejercicios A, B y C de la parte 2 (77 a 99):** Δ = 25, raíces 3 y 1/2 con sus dos comprobaciones; x = −1 ± 2i, comprobado además en la ecuación original x² + 2x + 5 = 0; Δ = 64, t = −1 y t = 7, h(7) = 0; figura (0, 7), (3, 16), (7, 0).
- **Láminas 101 a 109:** los 11 pasos hasta f(x) = a(x − h)² + k; k = f(h); mínimo o máximo; simetría f(h − d) = f(h + d); cortes (x − h)² = −k/a; figura V = (5/2, −1/4).
- **Lámina 110 (animación):** f(0) = 3, f(1) = 0, f(2) = −1, f(3) = 0, f(4) = 3; V = (2, −1); y = 0 en x = 1 o x = 3. Curva y puntos coinciden con el registro.
- **Ejercicios A, B y C de la parte 3 (112 a 131):** −(x − 1)² + 4, raíces 3 y −1, V = (1, 4), leyenda −x² + 2x + 3 equivalente; x² − 2, raíces ±√2; jardín: x(10 − x) = 21, raíces 3 y 7, área 21, perímetro 20, eje x = 5.
- **Láminas 132 a 134:** |u| por casos, √(u²) = |u|, separación de la fracción de la fórmula.

## Numeración de pasos (punto 5 del pedido)

Las 49 secuencias son correlativas: no falta ni se repite ningún número dentro de ninguna. Las fusionadas quedaron así: 21 a 23 (1–4, 5–8, 9), 30 a 36 (1 a 19), 37 a 39 (1 a 8), 40 a 45 (1 a 13), 49 a 52 (1 a 9), 58 a 60 (1 a 8), 62 y 63 (1 a 6), 65 a 67 (1 a 7), 72 y 73 (1 a 5), 74 a 76 (1 a 7), 77 a 84 (1 a 23), 85 a 91 (1 a 13), 92 a 99 (1 a 17), 101 a 104 (1 a 11), 106 y 107 (1 a 5), 108 y 109 (1 a 6), 112 a 117 (1 a 16), 118 a 120 (1 a 6), 121 a 131 (1 a 26).

Hay una sola rareza, anotada como defecto 14: la lámina 53 trae el paso 10 de la secuencia anterior bajo otro título.

## Defectos

### Pasos faltantes (9)

1. **Lámina 101 · «De la identidad al vértice · 1», paso 2.**
   - Dice: 4a f(x) = (2ax + b)² − Δ, «Aplicamos la identidad general demostrada al deducir la fórmula».
   - Por qué: esa identidad no se demostró. En las láminas 58 a 60 se transformó la ecuación 4a(ax² + bx + c) = 0, siempre con «= 0»; nunca se escribió 4a f(x) para un x cualquiera.
   - Debería decir: 4a f(x) = 4a²x² + 4abx + 4ac → sumar y restar b² → (2ax + b)² − b² + 4ac → (2ax + b)² − (b² − 4ac) → (2ax + b)² − Δ, un paso por línea.

2. **Lámina 73 · «Por qué una raíz negativa lleva la unidad imaginaria · 2», paso 5.**
   - Dice: de (is)² = −d pasa directo a «u = is o u = −is».
   - Por qué: el mismo resultado en los reales ocupó nueve pasos (21 a 23). Aquí la factorización u² + d = (u − is)(u + is) va solo como frase al pie, sin desarrollar.
   - Debería decir: u² = −d → u² + d = 0 → (u − is)(u + is) = 0, con la distribución escrita → producto nulo → los dos despejes.

3. **Láminas 68 y 69 · «Caso 2» y «Caso 3».**
   - Dice: da los ejemplos x² − 4x + 4 y x² − 4x + 5 sin calcular su discriminante.
   - Por qué: el alumno no ve que el ejemplo pertenece al caso. En la 69, además, x² − 4x + 5 = (x − 2)² + 1 aparece sin pasos.
   - Debería decir: Δ = 16 − 16 = 0 y Δ = 16 − 20 = −4, con sustitución, potencia, producto y resta como en el Caso 1; y x² − 4x + 4 + 1 antes de (x − 2)² + 1.

4. **Láminas 65 a 67 · «Caso 1».**
   - Dice: la figura marca (1, 0), (3, 0) y (2, −1); el desarrollo termina en Δ = 4.
   - Por qué: las raíces 1 y 3 y el vértice no se calculan en ninguna parte (regla C2, ninguna cifra sin respaldo).
   - Debería decir: x = (4 ± 2)/2 → 3 y 1, paso a paso; y el vértice se calcula o se deja para la parte 3.

5. **Láminas 106 y 107 · «Por qué hay un eje de simetría».**
   - Dice: la figura marca V = (5/2, −1/4) y x = 5/2.
   - Por qué: h = −b/(2a) y k = −Δ/(4a) no se aplican con números en ninguna lámina de la presentación.
   - Debería decir: h = −(−5)/(2·1) = 5/2; Δ = 25 − 24 = 1; k = −1/4.

6. **Láminas 112 a 117 · Ejercicio A «Leer y resolver desde el vértice».**
   - Dice: el enunciado pide «reconoce vértice»; V = (1, 4) aparece solo en el resultado final. La leyenda usa y = −x² + 2x + 3 sin mostrar que es la misma función.
   - Debería decir: un paso que compare −(x − 1)² + 4 con a(x − h)² + k y lea a = −1, h = 1, k = 4; y el desarrollo de la leyenda o la leyenda en la forma del enunciado.

7. **Láminas 42 y 126 · Ejercicios C (cubierta y jardín).**
   - Dice: (x + 8)(x − 5) = 0 y (x − 3)(x − 7) = 0 aparecen ya factorizados; la comprobación queda en x² − 5x + 8x − 40 y x² − 7x − 3x + 21, sin reunir términos.
   - Por qué: en el Ejercicio A (lámina 30) sí se buscan los dos números y se reúnen los términos.
   - Debería decir: 8·(−5) = −40 y 8 − 5 = 3; (−3)(−7) = 21 y −3 − 7 = −10; después distribuir y reunir.

8. **Láminas 38, 51, 87 y 113 · aplicación de la regla del cuadrado.**
   - Dice: de x² = 4, (x + 3)² = 16, (x + 1)² = −4 y (x − 1)² = 4 pasa a ±2, ±4, ±2i y ±2.
   - Por qué: se salta la raíz (√4 = 2, √16 = 4). En la 38 y la 87 la explicación es «tienen cuadrado cuatro», que no descarta otros valores.
   - Debería decir: x = ±√4 por la regla demostrada, y luego √4 = 2 como paso aparte. La regla se nombra de cuatro maneras distintas (láminas 51, 62, 113 y 119): conviene un solo nombre.

9. **Lámina 105 · «Por qué ese punto es el extremo», paso 2.**
   - Dice: de (x − h)² ≥ 0 pasa a «a > 0 ⇒ f(x) ≥ k; a < 0 ⇒ f(x) ≤ k» en un paso.
   - Por qué: son dos operaciones (multiplicar por a y sumar k) y dos casos.
   - Debería decir: a(x − h)² ≥ 0, luego a(x − h)² + k ≥ k, luego f(x) ≥ k; y lo mismo con ≤ para a < 0.

### Restricciones y avisos faltantes (3)

10. **Lámina 109 · «Relacionar cortes y altura del vértice · 2», texto al pie.**
    - Dice: «Positivo: dos cortes; cero: un contacto; negativo: ningún corte real».
    - Por qué: no dice qué cantidad es positiva. Es −k/a. Con ese título el alumno puede leer «k positivo», y para a > 0 eso da lo contrario (ningún corte).
    - Debería decir: «Si −k/a es positivo…», y conviene agregar −k/a = Δ/(4a²) para unirlo con el discriminante.

11. **Láminas 122 y 129 · Ejercicio C «un jardín».**
    - Dice: el paso 6 fija 0 < x < 10; al obtener x = 3 o x = 7 nadie comprueba la restricción.
    - Debería decir: un paso «3 y 7 están entre 0 y 10: ambas se aceptan», como se hace con x > 0 en la lámina 44 y con t ≥ 0 en la 96.

12. **Láminas 71 y 73 · producto nulo en los complejos.**
    - Dice: «el producto nulo complejo excluye otros valores».
    - Por qué: el producto nulo se demostró solo para reales (lámina 13: «un producto real»). El aviso de la 71 nombra la construcción del cuerpo complejo y las distributivas, no el producto nulo ni la conmutatividad que usa la 72.
    - Debería decir: o se avisa en la 71 que también se usan sin demostrar la conmutatividad y el producto nulo en ℂ, o se dice que la demostración de las láminas 13 y 14 vale igual porque en ℂ se puede dividir por todo número distinto de cero.

### Menores (6)

13. **Lámina 6 · «La forma que permite reconocerla».** La forma ax² + bx + c = 0 con a, b, c ∈ ℝ y a ≠ 0 es correcta, pero no hay una frase de definición en recuadro («Una ecuación cuadrática o de segundo grado es toda ecuación que puede escribirse…»), como pide la regla D13.

14. **Lámina 53 · «Lectura del modelo ya resuelto».** Trae el paso 10 de «Completar con números antes que con letras» bajo otro título. Algo parecido pasa en 26 a 29: una sola resolución repartida en tres títulos, con la numeración reiniciada dos veces.

15. **Lámina 64 · «Qué significan los dos signos».** «No garantizan que x₁ sea mayor, especialmente si a < 0» es impreciso. Lo exacto: con Δ > 0, x₁ > x₂ si a > 0 y x₁ < x₂ si a < 0.

16. **Láminas 89 a 91 · Ejercicio B complejo.** La comprobación se hace en la forma equivalente (x + 1)² + 4 = 0, no en la ecuación original, contra lo que la propia lámina 134 recomienda. El resultado es correcto (lo comprobé en x² + 2x + 5 = 0).

17. **Pie de las 136 láminas.** Dice «EC01 · REV02»; la pieza es la REV03 (pregunta 22: versión).

18. **Notas del orador de las láminas fusionadas.** Quedaron con el reparto de la REV01 y no corresponden a lo que la lámina muestra. Ejemplo: la lámina 31 muestra los pasos 4, 5 y 6 y su nota trae los pasos 3 y 4; la lámina 36 muestra el paso 19 y su nota trae los pasos 13 y 14. El LaTeX de los pasos 15 a 19 del Ejercicio A no está en ninguna nota. Afecta a la pregunta «¿trae la fuente de las fórmulas?».

### Observaciones fuera de mi revisión (para R2 y R3)

- **Dibujo:** en las figuras de las láminas 92 a 99, 106, 107 y 123 a 131 los recuadros de los rótulos tapan trozos de la curva, que se ve cortada.
- **Términos antes de su definición:** «vértice» se usa en la 67 y se define en la 104; las figuras de 65 a 69 y 85 a 99 traen eje de simetría y vértice antes de la parte 3.
- **Símbolos sin lectura al primer uso:** ⟺ (12), ⟹ (24), ℚ (70), ℂ (85).
- **Pasos con dos operaciones:** «Cancelamos opuestos y calculamos» (17, 37), «Calculamos cada numerador» (80, 95), «Restamos las fracciones» (84: 1/2 − 7/2 = −6/2 = −3).
- **Lámina 134:** el título anuncia errores y la lámina muestra solo las formas correctas.

## Definiciones contrastadas (pregunta 25)

Tuve búsqueda web. Leí estas páginas:

1. **OpenStax, College Algebra 2e, 2.5 Quadratic Equations:** https://openstax.org/books/college-algebra-2e/pages/2-5-quadratic-equations
   - Forma estándar con a, b, c reales y a ≠ 0: coincide con la lámina 6.
   - Propiedad del producto cero: coincide con 13 y 14.
   - Propiedad de la raíz cuadrada x = ±√k: coincide con 21 a 23.
   - Fórmula general con a ≠ 0: coincide con 63.
   - Discriminante b² − 4ac y tabla de casos: coincide con 61 y 65 a 69. La tabla de OpenStax dice «una solución racional» para Δ = 0; la lámina 70 lo precisa bien (solo con coeficientes racionales).
2. **Encyclopedia of Mathematics, «Quadratic equation»:** https://encyclopediaofmath.org/wiki/Quadratic_equation
   - Ecuación de segundo grado con a ≠ 0, fórmula, discriminante, raíces reales distintas, raíz doble −b/2a y raíces complejas conjugadas: coincide con 6, 61, 63, 68 y 76.
3. **OpenStax, College Algebra 2e, 5.1 Quadratic Functions:** https://openstax.org/books/college-algebra-2e/pages/5-1-quadratic-functions
   - Vértice como punto extremo, eje de simetría como recta vertical por el vértice, forma a(x − h)² + k, h = −b/(2a), k = f(h): coincide con 104, 105 y 107. Comprobé por código que −Δ/(4a) = f(h).
4. **Encyclopedia of Mathematics, «Complex number»:** https://encyclopediaofmath.org/wiki/Complex_number
   - Unidad imaginaria como número cuyo cuadrado es −1; z = x + iy con parte real e imaginaria: coincide con 71.
5. **Paul's Online Math Notes, «Complex Numbers»:** https://tutorial.math.lamar.edu/classes/alg/complexnumbers.aspx
   - Forma a + bi, parte real e imaginaria: coincide con 71.
6. **Encyclopedia of Mathematics, «Absolute value»:** https://encyclopediaofmath.org/wiki/Absolute_value
   - |a| = a si a ≥ 0 y −a si a < 0: coincide con 132.
7. **Paul's Online Math Notes, «Absolute Value Equations»:** https://tutorial.math.lamar.edu/classes/alg/solveabsvalueeqns.aspx
   - Distancia al origen y definición por casos: coincide con 132.

Las siete definiciones pedidas están en su forma clásica y son correctas.

## Lo que no pude comprobar y por qué

- **Las fuentes que cita la presentación.** Las notas citan OpenStax «Algebra and Trigonometry 2e» (2.5, 5.1, 2.4) y una página de la U. de Chile. Esas direcciones exactas no se pudieron abrir desde esta sesión; leí las secciones equivalentes de «College Algebra 2e» del mismo editor. No verifiqué que el texto de ambas ediciones sea idéntico, ni leí la página de la U. de Chile.
- **√(u²) = |u| en una fuente.** Ninguna de las páginas leídas la enuncia tal cual; la demostración por casos de la lámina 133 es correcta.
- **Los 31 cuadros de la animación de la lámina 110.** Miré 3 (inicio, mitad y final). No comprobé el ritmo ni cada cuadro intermedio; eso es de R3.
- **Aparición de los pasos uno a uno en PowerPoint.** Solo vi el estado final de cada lámina (imagen fija).
- **La versión HTML.** No estaba en el pedido y no la miré.
- **Irracionalidad de √2.** La presentación la avisa como usada sin demostrar. Por código solo descarté fracciones con denominador hasta 200, que no es una demostración.
- **Las identidades con letras.** Comprobadas en rejilla finita de racionales y además a mano; el código no las demuestra de forma simbólica porque no hay sympy.
- **Proyecto.** No puedo leer ni cambiar los documentos del proyecto desde aquí; este informe queda solo en el repositorio local, sin commit ni push.

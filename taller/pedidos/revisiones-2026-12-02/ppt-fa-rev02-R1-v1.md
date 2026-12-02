# Revisión R1 · MATEMÁTICA · Presentación «Factorización» · FAC01 · REV02 (134 láminas)

Revisor independiente (no produjo la pieza ni la fusionó). Fecha: 2-dic-2026.
Pieza revisada: `/home/claude/repaso/fa/rev02.pptx` (y `rev02.pdf`, imágenes `img/l-001.jpg` … `l-134.jpg`). No edité la presentación ni ningún otro archivo.

**Veredicto: vuelve a producción.** No encontré ningún error matemático: las 242 comprobaciones coinciden. Vuelve por la pregunta 4 (cosas usadas sin demostrar y sin aviso), por pasos que juntan dos operaciones o no muestran de dónde sale un número, y porque la fusión dejó las notas (fuente de las fórmulas) incompletas.

## Qué hice

- Leí las 134 láminas una por una como imagen, en orden, y transcribí a mano cada fórmula y cada paso.
- Leí el texto no matemático y las notas con `slide_text.py`.
- Rehíce todas las cuentas dos veces: a mano al leer, y con un script propio de aritmética exacta (`fractions`; sympy no está instalado y no instalé nada). Las identidades con letras las comprobé como polinomios en una rejilla de 12 valores racionales por letra (enteros de −4 a 4, 1/2, −3/2 y 7/3). Las cuentas con √2 las hice con números exactos de la forma p + q√2. Script: `/tmp/fa_r1/cuentas.py`.
- Cada cadena «expresión = …» la comprobé paso por paso: cada miembro derecho vale lo mismo que la expresión inicial, así que cada paso se sigue del anterior.
- Comparé REV02 con REV01 (`orig.pptx`, 162 láminas) por programa: títulos, números de paso y textos de cada paso.
- Abrí los 21 cuadros del GIF de la lámina 62 (`OA_factor_rectangle.gif`) y revisé sus números.
- Contrasté las definiciones centrales con cuatro páginas académicas leídas en la web (abajo).

## Control pregunta por pregunta

| # | Respuesta | Evidencia |
|---|---|---|
| 1. Cada cuenta comprobada por código y a mano, sin diferencias | **sí** | 242 comprobaciones, coinciden las 242. Toda factorización se comprobó desarrollando el producto. Las 50 fórmulas que ya no están en las notas de REV02 las leí de la imagen y coinciden con el LaTeX de REV01. |
| 2. Cada restricción exacta y justificada | **sí, con una observación** | a ≠ 0 antes de dividir (L64, L103, L107–108); r ≠ 0 (L114); x ≠ 3 y x ≠ 5 declarados antes de cancelar y conservados después (L116–118, L123–124); x ≠ 0 (L119); x > 0 y descarte de x = −6 (L125–131); p, q ∈ {0, 1, 2, …} (L24); n ∈ {2, 3, …} con el borde n = 2 (L92, L97); conjunto de coeficientes declarado (L102, L105, L106, L115, L122). Observación: la definición de «irreducible» (D9). |
| 3. Recurrencias | **no aplica** | No hay recurrencias. |
| 4. Todo lo usado sin demostrar está avisado | **no** | Ver D1, D2 y D3. Sí están avisados: propiedades de los reales (L3), potencias y grado del producto (L5), distributividad (L9), operaciones racionales (L114), irracionalidad de √2 (L115). |
| 25. Definición central igual a la de dos fuentes académicas leídas, forma clásica, sin metáforas | **sí** | L6 «Factorizar es escribir una expresión como producto de factores»; identidades de L31, L39, L41, L80, L87; producto nulo L110; irreducible L105. Coinciden con las fuentes de abajo. No hay metáforas. La lista de fuentes de la propia pieza (L133 y notas) trae un solo libro con definiciones (OpenStax) y un programa de curso de la UC, que no define nada: ver D12. |

## Cuentas rehechas

**242 comprobaciones; coinciden 242; no coincide ninguna.** Por bloque:

- **Factor común (L7–24):** 18 + 30 en sus 5 pasos; a(b + c); área 3(2 + 4) = 3·2 + 3·4 = 18; 12x² + 18x = 6x(2x + 3) ida y vuelta; 12 = 2·2·3, 18 = 2·3·3, mcd 6; −8x² + 12x = −4x(2x − 3); xy + 4x + 2y + 8 = (x + 2)(y + 4); 15x + 25 = 5(3x + 5); −10x³ − 15x² = −5x²(2x + 3); 1500p + 1500q = 1500(p + q).
- **Cuadrados (L26–49):** (7 − 3)(7 + 3) = 40 = 7² − 3² en 8 pasos; (a − b)(a + b) = a² − b² en 8 pasos; x² − 36; (3 + 2)² = 25 y piezas 9 + 6 + 6 + 4 = 25; (a + b)² en 9 pasos; (a − b)² en 3 pasos; 25x² − 20x + 4 = (5x − 2)²; 9x² − 49 = (3x − 7)(3x + 7); x² + 12x + 36 = (x + 6)²; x² + 4x + 4 = (x + 2)², A(3) = 25 m².
- **Trinomios (L51–74):** x² + 9x + 20 = (x + 5)(x + 4); (x + p)(x + q) en 7 pasos; 6·12 = 72 = 8·9, 8 + 9 = 17; 6x² + 17x + 12 = (2x + 3)(3x + 4); escena L62 (12, 9, 21, 3·7, 2x + 3 = 7); derivación general L64–66 en 9 pasos con a ≠ 0, y su caso a = 6, m = 8, n = 9; x² − x − 12 = (x − 4)(x + 3); 4x² − 4x − 15 = (2x − 5)(2x + 3); x² + 12x + 35 = (x + 5)(x + 7), A(2) = 63 m², figura 18 + 45 = 63.
- **Cubos (L76–97):** 3³ + 2³ = 35; a³ + b³ en 7 pasos; (3 + 2)(9 − 6 + 4) = 35 en 7 pasos; (−b)³ = −b³; a³ − b³ en 5 pasos; x³ + 343 = (x + 7)(x² − 7x + 49); 27x³ − 8y³ = (3x − 2y)(9x² + 6xy + 4y²); n³ − 8 = (n − 2)(n² + 2n + 4), R(3) = 19 en 7 pasos, R(2) = 0.
- **Elegir (L99–132):** 2x⁴ − 32x² = 2x²(x − 4)(x + 4); AB + AC + DB + DC = (A + D)(B + C); a(−b/a) + b = 0; x² + 1 ≥ 1 > 0 y discriminante −4; x² − 2 = (x − √2)(x + √2); producto nulo en toda la rejilla; ceros ±√2 y ninguna raíz racional entre ±1, ±2; (x² − 9)/(x − 3) = x + 3 con x ≠ 3; (1 + 3)/1 = 4 ≠ 3; 2x³ − 18x = 2x(x − 3)(x + 3); (x² − 25)/(x − 5) = x + 5 con x ≠ 5; mesa: x² + 2x − 24 = (x + 6)(x − 4), soluciones −6 y 4, largo 6, 4·6 = 24, figura 16 + 8 = 24; (a + b)² − (a² + b²) = 2ab y (a + b)³ − (a³ + b³) = 3ab(a + b), que no son 0 en general.

**Figuras de áreas:** en L10, L34 (y su repetición en L35–39 y L46–49), L62, L74 y L131 los números de la figura coinciden con el texto y las proporciones dibujadas son las correctas (2:4, 3:2, 4:3, 2:5, 4:2).

**Numeración tras la fusión (punto 5):** 72 secuencias, 36 de ellas de varias láminas. En todas, las partes «· 1, · 2, …» son correlativas y los pasos van de 1 a N sin saltos ni repeticiones (la más larga, la mesa, de 1 a 19 en 7 láminas). Contra REV01: mismo orden de títulos, mismos números de paso y mismos textos de paso en las 72. La fusión no perdió ni duplicó pasos en las láminas. Sí los perdió en las notas (D11).

## Defectos

Ningún **error matemático**.

**Avisos faltantes (dejan la pregunta 4 en «no»)**

1. **L109 «Producto igual a cero: separar casos · 3» y L103 «Por qué un factor lineal da un cero».** Dice: «Recíprocamente, si cualquiera de los dos factores es cero, el producto es cero» y «Cero dividido por un número no nulo es cero»; L103 concluye «un factor lineal real da un cero real del producto». Debería: demostrar 0·b = 0 en una línea (0·b = (0 + 0)·b = 0·b + 0·b, y se resta 0·b) o decir «lo admitimos». Por qué: el «si y solo si» de L110 y el cero del producto de L103 se apoyan en ese hecho, que no está demostrado ni avisado (reglas B3 y D2). Gravedad: **restricción faltante** (aviso).
2. **L18, L31, L40–41, L84 (regla de los signos).** Dice: (−4x)(−3) = 12x, −(ab + b²) = −ab − b², 2a(−b) = −2ab, (−b)² = b², (−b)(−b) = b². Debería: avisar en L3 o L5 que se admite la regla de los signos, o demostrarla. Por qué: se usa en cuatro demostraciones y no figura entre lo admitido. Gravedad: **restricción faltante** (aviso).
3. **Otros hechos usados sin aviso.** L104: «Un cuadrado real es no negativo». L106: que √2 existe como número real y que (√2)² = 2. L111–112, L116, L123, L126, L128–129: sumar o restar lo mismo en ambos miembros de «=» y de «≠». L14–15: el factor común numérico se obtiene de la descomposición en primos. L10, L34, L62, L74, L131: área del rectángulo = base por altura y el área total es la suma de las piezas. Debería: una línea «admitimos…» en L3 o al primer uso. Gravedad: **menor**.

**Pasos faltantes**

4. **L51 «Primero un trinomio concreto · 1».** Dice: 4·5 = 20 «producen el término independiente» y 4 + 5 = 9 «el coeficiente central». Debería: mostrar antes el trinomio x² + 9x + 20, que recién aparece en L52. Por qué: 20 y 9 no tienen a la vista de dónde salen. Gravedad: **paso faltante**.
5. **L103 «Por qué un factor lineal da un cero».** Dice: parte de a(−b/a) + b = −b + b. Debería: escribir el factor ax + b como fórmula y el reemplazo x = −b/a antes de calcular. Por qué: el factor solo está descrito en palabras y la sustitución no se ve. Gravedad: **paso faltante**.
6. **L68 paso 5, L72 paso 3 y L127 paso 9 (aplicar suma y producto).** Dice: x² + (−4 + 3)x + (−4)3 = (x − 4)(x + 3); x² + 12x + 35 = (x + 5)(x + 7); x² + 2x − 24 = 0 pasa a (x + 6)(x − 4) = 0. Debería: en L68, primero (x + (−4))(x + 3) y después (x − 4)(x + 3); en L72 y L127, reescribir como x² + (p + q)x + pq antes de aplicar el patrón, igual que en L67–68. Por qué: dos operaciones en un paso. Gravedad: **paso faltante**.
7. **L40 paso 1 y L86 paso 1.** Dice: (a − b)² = a² + 2a(−b) + (−b)²; a³ − b³ = a³ + (−b)³. Debería: primero (a − b)² = (a + (−b))²; y a³ − b³ = a³ + (−b³) antes de usar −b³ = (−b)³. Por qué: la sustitución de −b solo es legítima después de escribir la resta como suma del opuesto. Gravedad: **paso faltante**.
8. **Extraer factor sin mostrar cada término como producto.** L99 paso 2 (2x⁴ − 32x² = 2x²(x² − 16)), L122 paso 1 (2x(x² − 9)), L52 pasos 5–6, L59 pasos 3–4, L70 paso 6, L71 paso 7, L79 pasos 4–6 y L65 paso 8 (nx + mn/a = (n/a)(ax + m)). Debería: una línea previa como en L11, L18, L22 y L23 (2x²·x² − 2x²·16). Por qué: el 16, el 9, el 3x + 4 y el n/a aparecen sin la cuenta que los produce (regla C2). También L118 paso 1 y L124 paso 5: falta 9 = 3² y 25 = 5², que L32, L100 y L122 sí muestran. Gravedad: **paso faltante** (menor).

**Restricción**

9. **L105 «Factores irreducibles · 2».** Dice: «Irreducible: no es producto de polinomios de grado positivo menor». Debería: «un polinomio no constante es irreducible sobre un conjunto de coeficientes si no es producto de dos polinomios de grado positivo con coeficientes en ese conjunto». Por qué: es la forma clásica (Encyclopedia of Mathematics); la frase actual no dice que el polinomio no es constante ni dónde están los coeficientes de los factores, que es justo lo que L106–115 hace cambiar. Gravedad: **restricción faltante**.

**Menores**

10. **L73 paso 4.** Aparece A(2) sin haber definido A(x) = x² + 12x + 35 en este ejercicio (en L46 sí se explica A(t)). **L65 paso 6:** el miembro izquierdo cambia de «ax² + bx + c» a «ax² + (m + n)x + mn/a» a mitad de cadena. **L61:** la fórmula «u/v, v ≠ 0» no trae u, v ∈ ℤ (L102 sí) y el racional queda definido dos veces. **L31:** «conjugados: solo cambia un signo» debería decir «el signo que une los dos términos». Gravedad: **menor**.
11. **Notas desfasadas tras la fusión (46 láminas).** Las notas de cada lámina fusionada siguen con las dos fórmulas de REV01: 50 fórmulas LaTeX y 52 textos de paso que REV01 tenía en notas ya no están en ninguna nota de REV02 (ejemplos: L7 pasos 3–4, L28, L31, L65, L129–130), y en las demás la nota no corresponde a lo que la lámina muestra (L27 muestra los pasos 4–6 y su nota trae 3–4). Debería: notas con todas las fórmulas de la lámina, en orden. Por qué: en el archivo las fórmulas son imágenes; las notas son su fuente. Gravedad: **menor** para la matemática; deja en «no» la pregunta «¿trae la fuente de las fórmulas?».
12. **L133 «Fuentes de consulta».** Fuentes de definición: solo OpenStax (seis secciones del mismo libro); el enlace de la UC es un programa de curso. La regla M6 pide dos fuentes académicas de la Parte 7. No bloquea (preguntas 23–24). Gravedad: **menor**.

Para R2 y R3, vistas de paso y no evaluadas: L62 está en el capítulo de trinomios aunque trata factor común y su imagen fija solo muestra el primer cuadro; en L10 y L74 las flechas de cota cruzan los rótulos «a = 2» y «a = x = 2»; ∈ y ≥ no dicen cómo se leen al primer uso (L3, L104).

## Fuentes leídas

1. **OpenStax, Intermediate Algebra, 6.1** — https://openstax.org/books/intermediate-algebra/pages/6-1-greatest-common-factor-and-factor-by-grouping. Comparé: definición de factorizar («Splitting a product into factors is called factoring»), máximo factor común, agrupación en cuatro pasos con comprobación por producto, factor negativo. Coincide con L6, L13–15, L20–21, L18–19. Es la 1.ª edición: la página de la 2.ª edición que cita la pieza no se pudo abrir desde aquí.
2. **OpenStax, Intermediate Algebra 2e, 6.3** — https://openstax.org/books/intermediate-algebra-2e/pages/6-3-factor-special-products. Comparé: trinomio cuadrado perfecto, diferencia de cuadrados como producto de conjugados, suma de cuadrados que no se factoriza en binomios, suma y diferencia de cubos con sus signos. Coincide con L31, L32, L39, L41, L80, L87.
3. **OpenStax, Intermediate Algebra 2e, 6.5** — https://openstax.org/books/intermediate-algebra-2e/pages/6-5-polynomial-equations. Comparé: propiedad del producto cero («If a·b = 0, then either a = 0 or b = 0 or both»). Coincide con L110; la pieza la da además como «si y solo si». Lectura parcial: primeros 100 000 caracteres de la página.
4. **Paul's Online Math Notes (Lamar University), Factoring Polynomials** — https://tutorial.math.lamar.edu/Classes/Alg/Factoring.aspx. Comparé: qué es factorizar y «completamente factorizado», factor común como distributiva al revés, las cinco formas especiales, x² + bx + c con dos números de producto c y suma b. Coincide. Para ax² + bx + c esta fuente usa tanteo; el método del producto a·c de la pieza lo comprobé yo por álgebra (L64–66).
5. **Encyclopedia of Mathematics, Irreducible polynomial** — https://encyclopediaofmath.org/wiki/Irreducible_polynomial. Comparé: definición (no es producto gh con g y h no constantes y coeficientes en el cuerpo) y que sobre ℝ un cuadrático es irreducible si y solo si su discriminante es negativo. Coincide con el uso en L105 y L115; la redacción de L105 es más corta (D9).

## No pude comprobar

- Que las fórmulas del `.pptx` sean exactamente las de las imágenes que leí: son imágenes sin texto alternativo; las comparé con las notas donde las hay y con el LaTeX de REV01 donde REV02 lo perdió.
- La animación en presentación (orden de aparición de los pasos, reproducción del GIF de L62) y la versión HTML: no las ejecuté; es tarea de R3.
- Los enlaces de navegación del mapa tras la fusión: no los probé.
- La irracionalidad de √2 y la clausura de ℚ: la pieza las admite con aviso; no las demostré.
- La página 6.1 de OpenStax 2e y las secciones 6.2, 6.4 y 7.1 que cita la pieza: no las leí.

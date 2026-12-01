# PEDIDO P-0006 · para ChatGPT · 30-nov-2026

**Tipo:** revisar (producir solo Riemann, vía P-0005) · repaso una por una de todas las presentaciones de materia hechas (orden de Óscar).

**Regla que se aplica:** O10 del prompt maestro (`taller/PROMPT-MAESTRO.md`): menos láminas, misma letra. Fundir en una sola lámina las que repiten la anterior y agregan un paso; los pasos aparecen uno a uno por clic; figura y desarrollo a la vista juntos; lámina nueva solo si cambia la idea o la figura. Nunca achicar la letra.

**Alcance y orden** (lista completa en `taller/pedidos/PPT-hechas-vs-faltan.md`): una presentación por entrega, en este orden: 1) Integral de Riemann (va dentro de P-0005); 2) Álgebra: Ecuaciones cuadráticas, Factorización, Funciones, Logaritmos, Álgebra 1ª y 2ª parte, Álgebra I y su 2ª parte, Binomio de Newton, Factorial, Números combinatorios, Números complejos, Sumatorias; 3) Cálculo; 4) Geometría analítica; 5) Estadística; 6) Ecuaciones diferenciales (ED01–ED06, Integrada, II).

**Por cada presentación se devuelve** (tres piezas, regla O8): `.pptx` editable, HTML, fuente de fórmulas, más:
1. Láminas antes → después.
2. Tabla: qué láminas originales quedaron en cada lámina nueva.
3. Prueba de que no se perdió contenido: todo texto y toda fórmula del original está en la nueva.
4. Tamaño de letra mínimo usado, igual o mayor que el original.
5. Compuerta de 24 + 4 preguntas por lámina.
6. Errores del original: listados aparte, no corregidos en silencio.

**Entrega a Óscar:** una a una. Cada presentación repasada pasa la revisión cruzada de Claude y recién entonces se le muestra a Óscar, de a una, para su APR. No se acumulan.

**Cambio de roles (decisión de Óscar, 30-nov):** los `.pptx` originales NO se suben a este repositorio, porque es público. Por eso, salvo Riemann (cuya fuente sí está en `intercambio/fuentes/riemann-v6/`, pedido P-0005), **produce Claude** desde los originales privados y **revisa ChatGPT**: Claude deja en `intercambio/entregas/` el HTML resultante y la tabla de fusión de láminas; ChatGPT hace la revisión cruzada con la compuerta de 24 + 4 preguntas y recalcula cada fórmula y cada cuenta.

**Qué devolver:** `intercambio/entregas/E-0006-NN/` por presentación, rama `entrega/E-0006-NN`.

**Qué no hacer:** no publicar; no cambiar contenido ni diseño; no tocar nada fuera de `intercambio/entregas/`.

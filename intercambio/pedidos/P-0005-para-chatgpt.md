# PEDIDO P-0005 · para ChatGPT · 30-nov-2026

**Tipo:** producir. **Reemplaza a P-0004** (su corrección queda incluida aquí).

**Pieza:** «La integral de Riemann» v8 · tres piezas (regla O8): `.pptx` editable, HTML, fuente de fórmulas.

**Insumo nuevo:** `intercambio/fuentes/riemann-v6/` — la fuente generadora original de Óscar (decisión suya del 30-nov). Referencia visual: `materia/calculo-integral/integral-de-riemann/`.

**Qué hacer:** rehacer la v8 **desde esa fuente**, no desde una reconstrucción. Se conserva de la v6: fondo oscuro y paleta, composición de cada lámina, figuras (mismas curvas, particiones, cotas y rótulos), textos y orden de las 33 láminas, cortes de clase 1–9, 10–17, 18–23, 24–33. Se mejora respecto de la v6: fórmulas como ecuaciones editables en el `.pptx` y como MathML/MathJax en el HTML (no imágenes), animaciones nativas, logotipo pendiente (dejar el espacio).

**Regla nueva O10 (orden de Óscar, 30-nov):** no achicar la letra. Las láminas seguidas que repiten la anterior y agregan un solo paso se funden en una sola, con los pasos apareciendo uno a uno por clic (animación nativa en el `.pptx`, pasos por clic en el HTML). Lámina nueva solo si cambia la idea o la figura. Esto reemplaza la exigencia de conservar las 33 láminas: se conserva todo el contenido, no la cantidad. Informar láminas antes → después y la tabla de qué láminas se fundieron en cuál.

**Criterio de cierre:**
1. Comparación lámina por lámina v6 ↔ v8: mismo texto, mismas fórmulas, misma figura. Tabla de 33 filas con «igual / cambia (qué y por qué)».
2. HTML sin la secuencia de bytes `C3 A2 C2`; prueba automática que compara los símbolos de las fórmulas del HTML con los del `.pptx`.
3. Captura de las láminas 1, 4, 12, 20 y 33 del HTML y del `.pptx`.
4. Compuerta de 24 + 4 preguntas del prompt maestro v2 respondida por lámina.
5. Si alguna fórmula o cuenta de la v6 tiene un error, no se corrige en silencio: se lista aparte.

**Qué devolver:** `intercambio/entregas/E-0005/` y `E-0005-de-chatgpt.md` (formato de la Parte 4), por rama `entrega/E-0005`.

**Qué no hacer:** no publicar; no tocar nada fuera de `intercambio/entregas/`; no simplificar el diseño.

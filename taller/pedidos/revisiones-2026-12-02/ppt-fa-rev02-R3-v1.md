# R3 · DIBUJO Y FORMA · Presentación «Factorización» (FAC01, REV02, 134 láminas)

ENTREGA · de revisor R3 (Claude) · 2026-12-02
Pieza: `/home/claude/repaso/fa/rev02.pptx` · comparada con REV01 `orig.pptx` (162 láminas)

## Veredicto

**Vuelve a producción.** 1 defecto que bloquea, 6 visibles, 9 menores. La fusión en sí está limpia (nada se monta ni se sale, un clic por paso, contenido de las láminas idéntico), pero las notas no se fusionaron y la regla O10 quedó aplicada a medias. Varios defectos vienen heredados de la REV01 y los marco como tales.

## Qué hice

- Leí PROMPT-MAESTRO.md (Partes 4, 5 y 6: F, G, H, O; en especial O7, O10, O11) y el informe de ejemplo l31h01-R3-v1.
- Miré con Read las 134 imágenes `l-001` … `l-134`, una por una. Amplié a 200–400 ppp las láminas 10, 22, 24, 34, 49, 64, 74, 92, 101, 107, 116, 124 y 131.
- Escribí mis propios scripts (en `/tmp/r3`, no quedan en el repositorio):
  - `dump.py`: todas las formas de cada lámina, con los grupos resueltos a coordenadas de lámina, y los clics de la animación.
  - `meas.py`: caja real de cada texto, tomada del PDF con `pdftotext -bbox` (1 964 textos, todos emparejados con su forma). Arial y Courier New salen en el PDF como Liberation, de igual métrica.
  - `ana.py`: formas fuera del área 10 × 5,625 in; texto que supera su caja o su tarjeta; imagen que supera su tarjeta; cruces entre textos reales, imágenes y tarjetas.
  - `anim.py`, `chk.py`, `cmp.py`, `notes.py`: clics, contador, títulos «· k», tamaños de letra, proporción y resolución de las imágenes, enlaces, huecos, comparación completa con la REV01 y notas.
- Comparación con la REV01: además de las 15 láminas al azar, comparé por código **todos** los pasos.

## Lo que está bien (con su evidencia)

| Punto | Resultado |
|---|---|
| Formas fuera del área 10 × 5,625 in | 0 en las 134 láminas |
| Fórmula que cruza su texto o sale de su tarjeta | 0. Margen derecho mínimo fórmula–tarjeta: 0,073 in |
| Tarjetas `paso_*` que se montan entre sí | 0. Separación constante de 0,05 in |
| Imágenes deformadas (proporción distinta de la del archivo) | 0 |
| Contador «N/134» y «REV02» en el pie | correcto en las 134 |
| Crédito | presente en las 134 (ver defecto 16 por la redacción) |
| Títulos «· k» | correlativos en las 36 secuencias de más de una lámina; ninguna lámina suelta lleva «· 1» |
| Tarjetas doradas y normales | se conserva el patrón de la REV01 (paso impar normal, paso par dorado en las demostraciones): 29–31, 54–55, 64–65, 78–79, 86, 111–112 |
| Clics | en las 78 láminas con grupos `paso_*`: un clic por paso, en orden, numeración corrida; después «respuesta» y «lectura», cada una con su clic. Ningún objetivo repetido ni inexistente |
| Láminas con más de 8 clics | **ninguna**. El máximo es 5 (22, 23, 44, 45, 91, 122, 124: tres pasos + respuesta + lectura) |
| Figura | aparece completa con el primer clic, junto al paso 1 (10, 11, 24, 34–38, 46–48, 92–96, 101) |
| Enlaces del menú | 0 rotos. MAPA → 2; COMÚN → 6; CUADRADOS → 25; TRINOMIOS → 50; CUBOS → 75; ELEGIR → 98 |
| Editabilidad | los 1 964 textos son cuadros de texto; 206 grupos `paso_*` con sus 5 piezas; el archivo abre con python-pptx y con LibreOffice |
| Cierre | lámina 134: «Fin» y «Muchas gracias» |

**Tamaño de letra por lámina**
- Al 80 % (19 láminas): 7, 22, 23, 44, 45, 52, 59, 64, 65, 86, 90, 91, 104, 111, 112, 116, 122, 123, 124.
- Al 90 %: ninguna.
- Al 100 %: las otras 115.

**Comparación con la REV01**
- Por código, todo el mazo: 275 pasos en ambas versiones, mismo orden, mismo número de paso, misma imagen de fórmula (hash idéntico) y mismo texto: 0 diferencias. Las 72 secuencias en el mismo orden. Preguntas, pistas, respuestas, lecturas y piezas de las figuras: mismos conjuntos y misma geometría: 0 diferencias.
- A la vista, 15 láminas al azar (semilla 20261202), lado a lado con su origen: 4 (REV01 4), 8 (9), 20 (21), 26 (29–30), 35 (40), 43 (48), 44 (49–50), 67 (79–80), 71 (85), 77 (92), 79 (94–95), 86 (103–104), 102 (121), 121 (144), 124 (148–149). En las 15 el contenido es el mismo; solo cambian tamaño, posición y el «· k».

## DEFECTOS

### Bloquea

1. **Láminas fusionadas · notas del orador sin fusionar.** Cada lámina fusionada conservó solo la nota de su primera lámina de origen. Las notas son donde está la fuente LaTeX de las fórmulas y el texto de cada paso.
   - Se perdieron 28 notas (las de las láminas 8, 24, 26, 32, 36, 50, 52, 60, 64, 69, 76, 77, 81, 85, 88, 95, 99, 104, 110, 124, 133, 134, 139, 146, 149, 156, 157 y 158 de la REV01): 100 líneas, de ellas **50 fórmulas en LaTeX** y 50 textos.
   - En 44 láminas la nota no trae todos los pasos que la lámina muestra: 7, 22, 23, 26–31, 44, 45, 52, 54, 55, 59, 64, 65, 67–73, 78, 79, 81, 82, 86, 90, 91, 104, 111, 112, 116, 122–130. Ejemplo: la 7 muestra 4 pasos y su nota trae 2.
   - En 20 láminas la nota describe pasos que están en otra lámina: 27, 28, 30, 31, 55, 65, 68, 70, 71, 73, 79, 82, 91, 112, 124, 126–130.
   - Regla: Parte 4 («se entrega además la fuente de las fórmulas») y el encargo («no cambió el contenido»). Como las fórmulas son imágenes (O11), esa fuente es lo único editable de ellas.
   - Propongo: al fusionar, armar la nota de cada lámina con los pasos que realmente muestra, en orden. Resuelto cuando las 275 fórmulas LaTeX de la REV01 estén en la nota de la lámina que las muestra.

### Visible

2. **Varias secuencias · O10 aplicada a medias.** O10 pide lámina nueva solo cuando cambia la idea o la figura, con figura y desarrollo juntos. Quedan sin fundir:
   - Misma figura repetida: 35–39 «El cuadrado de un binomio: derivación» (5 láminas, 9 pasos); 46–49 «Ejercicio C · Ampliar un cuadrado» (4 láminas, 7 pasos); 92–97 «Ejercicio C · Un inventario por capas» (6 láminas, 11 pasos, misma tabla); 11–12 (2 láminas, 3 pasos).
   - Tres pasos en dos láminas que caben en una al 100 % (tres tarjetas terminan en 4,75 in y la lectura parte en 4,94, como en la 26 y la 28): 16–17, 18–19, 40–41, 76–77, 84–85.
   - Siete pasos en tres láminas que caben en dos al 80 %: 54–56, 78–80, 81–83. También 107–109 (5 pasos) y 119–121 (6 pasos).
   - En 72–74 y 125–131 la figura aparece solo en la última lámina, separada del desarrollo.
   - Ahorro estimado: unas 16 láminas más (a confirmar al producir). El programa parece no tocar las láminas con figura ni la lámina final de «foco».

3. **Lámina 74 · «Ejercicio C · Dimensiones de un panel · 3» · rótulo sobre la cota vecina (heredado).** El rótulo «a = x = 2» es mucho más ancho que su cota y queda encima de la cota de b; la línea guía de «b = 5» nace justo bajo el «2». No se distingue qué mide cada uno (H5, H16). Propongo acortar a «a = 2» o sacarlo con línea guía a la izquierda.

4. **Láminas 10 y 131 · rótulos de área tapan el borde de la figura (heredado).** En la 10, el fondo negro de «ha = 3·2» y «hb = 3·4» empieza en x = 3,312 in y el rectángulo termina en 3,346 in: tapa 0,034 in del borde derecho y el rótulo queda pegado. En la 131 pasa igual con «4·4 = 16» y «4·2 = 8». Propongo correr los rótulos 0,15 in a la derecha (H16).

5. **38 láminas · enunciados como imagen, no editables (heredado).** El enunciado completo, con sus palabras, es una imagen (`question`) en 22–24, 44–49, 62, 67–74, 88–97, 122–131. La respuesta es imagen en 15 láminas (22, 23, 24, 44, 45, 49, 68, 71, 74, 89, 91, 97, 122, 124, 131) y la lectura en la 56. O11 permite fórmulas como imagen, pero pide textos editables. Propongo texto con la fórmula como imagen en línea, o avisarle a Óscar que esas frases no se pueden editar.

6. **Láminas 8, 51, 57, 58, 77, 105, 109, 117 · fórmulas borrosas (heredado).** Son las láminas de una sola fórmula grande: la imagen está ampliada a 1,7–2,0 veces la escala mediana y queda en 64–87 ppp. Se ve difusa ya en la imagen de 800 px. Propongo regenerar esas imágenes al doble de resolución.

7. **Láminas 116 (paso 1) y 124 (pasos 5 y 6) · fracciones muy chicas al 80 %.** La fracción se ajusta al alto de la tarjeta (0,367–0,40 in) y queda a 0,54–0,60 de la escala mediana: cifras de unos 12 pt y exponentes de unos 8 pt, al lado de «x ≠ 5» a más del doble. Pasa algo parecido, menos marcado, en 64 y 65. Propongo dar más alto a la tarjeta que lleva fracción o dejar esas dos láminas al 100 % repartiendo los pasos.

### Menor

8. **19 láminas al «80 %» · letra un poco bajo el 80 %.** El texto de las tarjetas está en 12,5 pt frente a 15,75 pt (79,4 %) y el número del paso en 10,75 frente a 13,5 (79,6 %). O10 dice «nunca bajo el 80 %». Propongo 12,6 pt y 10,8 pt.

9. **Láminas 90 y 123 · achicadas sin que haga falta.** Tienen tres tarjetas y nada más; tres tarjetas caben al 100 % con pregunta y pista (67, 69, 72, 125). Quedaron al 80 % por ir con la 91 y la 124. O10 permite achicar «solo en las láminas donde eso ahorra láminas».

10. **Salto de tamaño dentro de una secuencia.** La lámina de pasos va al 80 % y la siguiente, de una sola fórmula, a casi el doble de la escala normal: 7→8, 52→53, 59→60, 65→66, 86→87, 104→105, 112→113, 116→117. Se resuelve junto con el defecto 2.

11. **Láminas 28 y 31 · hueco grande.** Dos tarjetas arriba (terminan en 3,77 in) y la lectura abajo (4,96 in): 1,19 in vacíos. Propongo repartir 3 + 3 + 2 de otro modo o subir la lectura.

12. **Pista y pregunta de dos líneas superan su caja (heredado).** La pista sobrepasa su cuadro en 0,092 in en 24, 74, 92–97 y 131, y queda a 0,033 in de la tarjeta. La pregunta lo sobrepasa en 0,041 in en 64–66, 86–87, 107–109 y 133, y queda a 0,032 in. No se montan, pero no hay aire.

13. **Texto pegado al borde inferior de su tarjeta (heredado).** Margen de 0,025 in en 24, 46, 49, 74, 92, 96 y 131 (tarjetas angostas junto a la figura, texto de dos líneas).

14. **Respuesta pegada a la lectura (heredado).** La imagen de la respuesta entra 0,013 in en la caja de la lectura en 22, 23, 24, 44, 45, 49, 68, 71, 74, 89, 91, 97, 122, 124 y 131. Las letras no se tocan, salvo en la 74, donde casi se rozan.

15. **Figuras 34–39 y 46–49 · rótulos desparejos (heredado).** En la cota izquierda la «a» va al doble de tamaño que la «b», y arriba dice «a = 3», «b = 2» mientras a la izquierda solo «a», «b». En 46–49 el ejercicio habla de x y de 2, la figura de a y b, y recién la lectura de la 49 lo explica. En la 101, «AB + AC + DB + DC» mide 0,163 in de alto (unos 7 pt) frente a 0,446 in de «G(A + B)».

16. **134 láminas · redacción del crédito y logotipo.** Dice «creado por Óscar Morales León con asistencia IA»; la regla dice «Creado por Oscar Morales León asistido por IA.». No hay logotipo en ninguna lámina (pregunta 22: no bloquea, queda como pendiente general).

## Lo que no pude revisar

- **PowerPoint real.** Solo vi el PDF de LibreOffice y el XML. No comprobé en PowerPoint ni en Keynote que los grupos `paso_*` aparezcan con el clic, que se puedan mover y desagrupar, ni cómo se ve el panel de animación.
- Dos puntos del XML que conviene probar ahí: los hijos de cada grupo llevan el bloqueo `noGrp="1"`; y en las láminas no fusionadas todos los efectos de un mismo clic están marcados `clickEffect` (viene de la REV01).
- El GIF de la lámina 62 (`OA_factor_rectangle.gif`): vi solo su primer cuadro.
- La versión HTML (O8) y la fuente de fórmulas como archivo aparte: no estaban en el encargo.
- Matemática y redacción: son de R1 y R2. Solo comprobé que las medidas de las figuras calzan con lo dibujado: 10 (2 : 4 : 3), 34 (3 y 2), 62 (4 × 3 y 3 × 3), 74 (2 : 5 : 9), 131 (4 : 2 : 4), todas a escala.

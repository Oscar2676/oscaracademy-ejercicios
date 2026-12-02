# R3 · DIBUJO Y FORMA · Presentación «Ecuaciones cuadráticas» (EC01, REV03, 136 láminas)

ENTREGA · de revisor R3 (Claude) · 2026-12-02
Pieza: `/home/claude/repaso/ec/rev03.pptx` (y su PDF). Origen: `orig.pptx` (REV01, 162 láminas).
No edité la presentación ni otro archivo. No leí informes de otros revisores.

## Veredicto

**Vuelve a producción.** 21 defectos: 3 bloquean, 12 visibles, 6 menores.
Lo que sí está bien: el contenido no cambió (295 pasos idénticos y en el mismo orden), nada se sale del área, ningún texto supera su tarjeta, las 9 curvas corresponden a su función, el contador y los títulos «· k» están correctos y la última lámina es «Fin / Muchas gracias».

## Qué hice

- Leí PROMPT-MAESTRO.md (Parte 4 «Exigencias para toda presentación» y «Motivos de rechazo», Parte 5, Parte 6 F–I y O, en especial O10) y el informe de ejemplo.
- Miré las 136 imágenes `l-001.jpg` … `l-136.jpg` una por una. Amplié a 170 ppp 24 láminas (figuras y tarjetas apretadas).
- Descomprimí `rev03.pptx` y `orig.pptx` en una carpeta propia y escribí mis scripts (`/tmp/r3ec_k9q/`, temporal):
  - `meas.py`: cajas de cada lámina (grupos `paso_*`, `formula*`, `reason*`, `reading*`, `answer*`, `credit*`, `status*`, marco y piezas de la figura), solapes, salidas del área 10 × 5,625 in y de la tarjeta.
  - `ovf.py`: alto real de cada texto, medido en el PDF (`pdftotext -bbox`), contra su tarjeta y contra el pie.
  - `figchk.py`: los tramos de cada curva contra la función escrita, con la rejilla como escala.
  - `anim.py`: la lista de clics de cada lámina (`p:timing`), en REV03 y en REV01.
  - `seq.py` y `samp.py`: comparación REV03 ↔ REV01 por texto y por huella (SHA-1) de cada imagen.
  - `misc*.py`: títulos, contador, versión, crédito, tamaños de letra, tarjetas doradas, resolución de imágenes, enlaces, notas.
- Incidente: empecé en `/tmp/r3`, que otro proceso también usaba y me sobrescribió un script. Pasé todo a una carpeta propia y repetí las mediciones: dieron lo mismo.

## Medidas

**1. Montajes, cortes y desbordes**
- Fuera del área 10 × 5,625 in: 0 piezas en las 136 láminas.
- Texto real más alto que su tarjeta: 0. En 24 tarjetas de dos líneas el texto termina a 0,025 in (0,6 mm) del borde inferior (L40, 41, 45, 86, 90, 91, 92, 96, 97, 99, 119, 120, 123–129).
- Notas al pie de dos líneas: terminan en 5,40 in y el crédito empieza en 5,44 in (14 láminas). No se tocan.
- Caja de `answer` sobre caja de `reading`: 0,03 in en 6 láminas (defecto 13).
- Cajas de texto `reason` más altas que su tarjeta, con texto de una línea que sí cabe: 9 (defecto 20).
- Rótulos de figura encimados: 2 casos reales (defecto 12).

**2. Figuras** (curva contra función; error máximo de los tramos de la curva)

| Figura | Láminas | Tres puntos medidos → valor de la función | Error máx. |
|---|---|---|---|
| y = x² − 5x + 6 | 9–12, 16–18, 106–107 | (0,01; 5,94)→5,96 · (2,51; −0,25)→−0,25 · (4,98; 5,94)→5,89 | 0,34 mm |
| y = x² − 4x + 3 | 65–67 | (−0,45; 4,99)→5,00 · (1,82; −0,96)→−0,97 · (4,44; 4,99)→4,94 | < 0,4 mm |
| y = x² − 4x + 4 | 68 | (−0,45; 5,99)→6,00 · (2,01; 0,00)→0,00 · (4,44; 5,99)→5,94 | 0,39 mm |
| y = x² − 4x + 5 | 69 | (−0,45; 7,00)→7,00 · (2,01; 1,00)→1,00 · (4,44; 7,00)→6,94 | 0,36 mm |
| y = x² + 2x + 5 | 85–91 | (−3,45; 10,00)→10,00 · (−0,99; 4,00)→4,00 · (1,44; 10,00)→9,94 | 0,26 mm |
| h(t) = −t² + 6t + 7 | 92–99 | (0,01; 7,23)→7,06 · (3,51; 15,76)→15,74 · (6,97; 0,27)→0,25 | 0,23 mm |
| y = −x² + 2x + 3 | 112–117 | (−1,99; −4,85)→−4,94 · (1,01; 4,00)→4,00 · (3,97; −4,85)→−4,84 | 0,33 mm |
| y = x² − 2 | 118–120 | (−2,49; 4,20)→4,21 · (0,01; −2,00)→−2,00 · (2,48; 4,20)→4,13 | 0,29 mm |
| A(x) = −x² + 10x | 123–131 | (0,03; 0,50)→0,27 · (5,03; 24,98)→25,00 · (9,97; 0,50)→0,29 | 0,15 mm |

Las 9 curvas corresponden a su función. Los puntos marcados caen donde dicen sus coordenadas (desvío ≤ 0,2 unidades del eje, menos de 0,4 mm). La animación GIF de L110, y = (x − 2)² − 1, muestra bien (0,3), (1,0), (2,−1), (3,0) y (4,3). Ejes con nombre y flecha: sí en todas. Leyendas: correctas. Los defectos de figura están en los rótulos (defectos 3, 7, 12, 17).

**3. Consistencia**
- Letra al 80 % (7 láminas): L21, 22, 62, 72, 106, 130, 131. El texto quedó en 12,5 pt sobre 15,75 pt: 79,4 %, apenas bajo el piso de 80 % (defecto 16).
- Letra al 90 % (15 láminas): L43, 44, 93, 94, 95, 101, 102, 103, 112, 113, 115, 116, 117, 121, 122.
- Las otras 114 láminas están al 100 %.
- Tarjetas doradas: los 292 marcos tienen el mismo color que en REV01, paso por paso. En las láminas fundidas alternan bien (normal–dorada–normal–dorada); no hay dos doradas seguidas.
- Títulos «· k»: 26 secuencias, todas correlativas desde 1. Contador «N/136»: correcto en las 136.
- Enlaces de la barra (MAPA, MÉTODOS, FÓRMULA, GRÁFICA): apuntan a L2, L5, L46 y L100. Correcto.

**4. Animación**
- Ninguna lámina tiene más de 8 clics. El máximo es 6 (L131). Total: 383 clics; REV01 tenía 293 para los mismos 295 pasos.
- Los pasos aparecen en orden y cada paso tiene su clic en todas las láminas. Sobran clics que no son pasos (defectos 4 y 14).

**5. Editabilidad**
- Texto editable: títulos, 224 de 292 razones, 25 de 46 notas al pie, pistas, crédito, contador.
- Imagen: 292 fórmulas, 68 razones, 63 enunciados, 21 notas al pie, 22 rótulos «qué muestra», 9 respuestas, 740 rótulos de figura y 1 GIF. Ecuaciones editables (OMML): 0.
- Grupos: 255 grupos `paso_N`, ninguno bloqueado; se pueden mover. Curvas y ejes son formas vectoriales editables.
- El archivo abre sin errores; no hay identificadores duplicados, animaciones huérfanas ni imágenes sin uso.

**6. Comparación con REV01**
- Las 136 láminas, completas: los 295 pasos (número, imagen de la fórmula por SHA-1, texto o imagen de la razón) son idénticos y están en el mismo orden. Enunciados, pistas, notas al pie y respuestas: ninguno falta ni sobra. Las 162 láminas de REV01 están usadas.
- Muestra al azar de 15 (semilla 20261202): L3, 10, 18, 20, 34, 39, 40, 43, 61, 78, 80, 86, 96, 122, 130, contra REV01 L3, 10, 18, 20, 38–39, 45, 46, 49–50, 70, 91–92, 94–95, 103, 114, 146–147, 155–156. Sin diferencias de contenido; la figura es la misma pieza por pieza.
- Lo que sí cambió está fuera de la cara de la lámina: las notas del orador (defecto 2).

**7. Cierre**
- L136 dice «Fin» y «Muchas gracias». Crédito «creado por Óscar Morales León con asistencia IA» en las 136.
- El pie dice «EC01 · REV02 · Pendiente de APR» en las 136. Ninguna dice REV03 (defecto 5).

## DEFECTOS

### Bloquean

1. **Todas las láminas con fórmula · fórmulas como imagen.** Las 292 fórmulas son PNG; no hay ninguna ecuación editable. Es motivo de rechazo inmediato (Parte 4, n.º 5) y Óscar no puede corregir una fórmula. Viene de REV01; la fusión no lo creó. Propongo: rehacer las fórmulas como ecuaciones editables desde el LaTeX que ya está en las notas. Gravedad: **bloquea**.

2. **51 láminas fundidas · las notas del orador no corresponden a la lámina.** Cada lámina fundida conservó las notas de una sola lámina de origen. Ejemplos: L22 muestra los pasos 5–8 y sus notas traen los pasos 3–4; L36 muestra el paso 19 y sus notas traen los pasos 13–14; L84 muestra los pasos 22–23 y sus notas traen los 15–16. Se perdieron 78 de 602 líneas de notas; ahí estaba el LaTeX de esas fórmulas, que es la «fuente de las fórmulas». Láminas: 21, 22, 30–39, 43, 44, 50, 51, 58–60, 62, 65, 66, 72, 74, 75, 77–84, 93–95, 101–103, 106, 108, 109, 112, 113, 115–117, 121, 122, 130, 131. Propongo: al fundir, unir las notas de todas las láminas de origen, en orden. Gravedad: **bloquea**.

3. **L128–131 «Ejercicio C · un jardín · 8 a 11» · los rótulos tapan la curva.** Los fondos opacos de «(0, 0)», «(3, 21)», «(7, 21)» y «(10, 0)» cubren el 58 % de la curva en L128 y el 63 % en L129–131, incluido el tramo del vértice. Quedan cuatro trocitos sueltos. Además «(7, 21)» toca a «(10, 0)». Viene de REV01. Propongo: sacar los rótulos fuera de la curva con línea guía, sin fondo opaco sobre ella, y rotular el vértice (5, 25). Gravedad: **bloquea**.

### Visibles

4. **49 láminas con figura · un clic que solo dibuja el marco.** El segundo clic hace aparecer únicamente el recuadro de la figura (`visual_frame`); la curva ya estaba a la vista. En REV01 el marco entraba con el primer paso. Láminas: 6, 9, 10, 12, 16, 40–45, 47, 49–51, 65, 66, 68, 69, 85–95, 97–99, 106, 112, 113, 115–118, 120–122, 124–127, 130, 131. Propongo: marco visible desde el inicio, o junto con el primer paso. Gravedad: **visible**.

5. **Las 136 láminas · el pie dice REV02.** Debe decir REV03 (regla O5: dos versiones no llevan el mismo nombre). Gravedad: **visible**.

6. **Fusión incompleta y con criterio desigual (O10).** Con la misma figura, unas láminas llevan 2 tarjetas al 100 % y otras 3 al 90 %. Secuencias que siguen de a 2 pasos o que dejan un paso solo:
   - L85–91 (Ejercicio B, fuera de la recta real): 13 pasos en 7 láminas, misma figura. A 3 por lámina serían 5.
   - L123–127 (jardín): 10 pasos en 5 láminas, misma figura. Serían 4.
   - L40–42 (cubierta): 2 + 2 + 2, y luego L43–44 van de a 3.
   - L54–57 (áreas): 8 pasos en 4 láminas, con la diagramación antigua. Serían 2.
   - L7–8 y L13–14: 2 + 2 sin figura, con media tarjeta vacía. Sería 1 lámina cada una.
   - Un paso solo en su lámina: L11, 23, 29, 48, 52, 67, 73, 76, 104, 107. Por ejemplo L21–23 va 4 + 4 + 1 al 80 %; con 3 + 3 + 3 quedaría al 100 %. L72–73 va 4 + 1; L28–29 va 2 + 1.
   Estimo entre 12 y 15 láminas menos. Propongo repasar estas secuencias con una sola regla. Gravedad: **visible**.

7. **Figuras con rótulos que tapan parte de la curva** (fuera del defecto 3). Curva cubierta: L119–120, 31 %; L123–127, 32 %; L114–117, 29 %; L96–99, 28 %; L92–95, 25 %; L65–67, L85–91 y L106–107, 20 %; L17–18, 17 %; L112–113, 15 %; L69, 14 % (la rama derecha desaparece entre x = 2,1 y x = 2,9). Viene de REV01. Propongo lo mismo que en el defecto 3. Gravedad: **visible**.

8. **L11, 23, 29, 54–57, 73 · fórmulas borrosas.** Son imágenes de baja resolución estiradas: 48 ppp en L11 y L23, 61–77 ppp en L54–57 y L73, 64 ppp en L29. Se ven pixeladas al proyectar. Otras 65 láminas tienen alguna imagen (fórmula o rótulo de figura) bajo 110 ppp. Se resuelve con el defecto 1. Gravedad: **visible**.

9. **Fórmulas con fracción mucho más chicas que las demás.** La imagen se ajusta al alto de la tarjeta, así que una fracción queda con letra cercana a la mitad. Al 80 % y 90 % baja a unos 10–11 pt, menos que el texto de la razón (12,5 pt). Casos: L62 paso 4, L78 paso 6, L79 pasos 7–9, L94 pasos 7–8, L95 pasos 9–10, L101 paso 3, L102 pasos 4–5, L103 paso 9 (fracción dentro de fracción), L64, L75 pasos 5–6, L109 paso 4, L121 paso 2. Propongo: mismo cuerpo de letra en todas las fórmulas y más alto de tarjeta donde haya fracción. Gravedad: **visible**.

10. **L130–131 al 80 % y L95, L117 al 90 % sin necesidad.** L95 y L117 tienen 2 tarjetas y sobra espacio: la reducción no ahorra lámina (O10). L130–131 llevan 3 tarjetas al 80 % mientras L43–44 llevan 3 al 90 %. Propongo: 100 % en L95 y L117; 90 % en L130–131 si cabe. Gravedad: **visible**.

11. **24 láminas de pasos sin grupos `paso_N`.** L11, 17, 18, 23, 29, 48, 52, 53, 54–57, 63, 67, 73, 76, 96, 104, 107, 114, 119, 123, 128, 129. Las piezas del paso están sueltas: para mover una tarjeta hay que seleccionar cinco objetos. Propongo agruparlas igual que el resto. Gravedad: **visible**.

12. **L112–117 · «−5» del eje vertical encimado con «−2» del eje horizontal** (0,14 × 0,06 in, esquina inferior izquierda). **L65–67 y L106–107 · el «0» del origen quedó junto a la línea punteada** del vértice, bajo el eje (en L65 a la altura de y ≈ −0,6), y se lee como si esa línea fuera el cero. Viene de REV01. Propongo: «0» pegado al origen y «−5» separado. Gravedad: **visible**.

13. **L36, 91, 99, 117, 120, 131 · la respuesta final pegada a la nota al pie y al marco.** La caja de la respuesta se mete 0,03 in en la de la nota; entre letras quedan unos 0,03 in. Propongo: 0,1 in de aire arriba y abajo. Gravedad: **visible**.

14. **33 láminas · la nota al pie pide un clic propio, y 9 la respuesta final.** En REV01 la nota entraba con el último paso. Con el defecto 4, el total sube de 293 clics en REV01 a 383. Si se quiere «un clic por paso», la nota debe entrar con el último paso; la respuesta final puede conservar su clic. Láminas con clic de nota: 3, 4, 6, 8, 12, 14, 15, 19, 20, 24–27, 36, 60, 61, 64, 68–71, 91, 99, 105, 109–111, 117, 120, 131–134. Gravedad: **visible**.

15. **Enunciados, razones y notas con fórmula son imagen, no texto.** 63 enunciados, 68 razones, 21 notas al pie, 22 rótulos «qué muestra» y 9 respuestas. Óscar no puede corregir una palabra en ellos. Se ven además con otro grosor que el texto vecino (L87 paso 6, L90 paso 12, L96 paso 12, L99 nota). Viene de REV01. Propongo: texto editable con la fórmula en línea como ecuación. Gravedad: **visible**.

### Menores

16. **Letra «80 %» en 79,4 %** (12,5 pt sobre 15,75 pt) en L21, 22, 62, 72, 130, 131. Propongo 12,6 pt. Gravedad: **menor**.

17. **Rótulos de figura.** L92–99 y L123–131: el nombre del eje vertical («h (m)», «A (m²)») está centrado arriba del marco y no en la punta del eje. L40–45 y L121–122: la cota «x + 3» / «10 − x» aparece a los dos lados y la izquierda queda a unos 0,7 in de su flecha. L47–53: tamaños de rótulo muy dispares («3» a la mitad de «x») y colores que no coinciden entre el lado y la base (v = 3 rosado a la izquierda, amarillo abajo). L106–107: «V = (5/2, −1/4)» cruzado por el eje de simetría y leyenda «x = 5/2» muy chica. L123–131: falta marcar el vértice (5, 25). Gravedad: **menor**.

18. **L110 · la animación es un GIF.** No es editable, y en el PDF y en modo edición se ve el primer cuadro: ejes vacíos y «Registro de valores» sin nada. El GIF no repite, queda en su estado final; eso está bien. Propongo: que el cuadro inicial ya muestre algo, o entregar la escena como formas animadas. Gravedad: **menor**.

19. **Lado de la figura y tamaño de títulos.** La figura va a la izquierda en la mayoría y a la derecha en L47–48, 53, 65–67, 69, 106–107. Los títulos van de 23,8 a 30 pt según su largo. Viene de REV01. Gravedad: **menor**.

20. **9 cajas de texto de razón más altas que su tarjeta** (hasta 0,16 in): L43 paso 9, L62 paso 1, L93 pasos 3 y 5, L113 paso 4, L115 paso 9, L122 paso 5, L130 paso 23, L131 paso 26. Hoy el texto es de una línea y cabe; si Óscar agrega una línea se sale. Propongo ajustar la caja a la tarjeta. Gravedad: **menor**.

21. **Tarjeta dorada y fórmula dorada no van juntas siempre.** En las demostraciones la tarjeta dorada trae fórmula dorada (L13, 20, 21); en los ejercicios hay fórmulas doradas en tarjeta normal (L30 paso 2, L77 paso 2). Viene de REV01. Gravedad: **menor**.

## Pendientes que no bloquean (régimen del 1-dic)

- Logotipo oficial de Oscar Academy: no aparece en ninguna lámina.
- L135 «Fuentes de contraste» no muestra las fuentes; los enlaces están solo en las notas.

## No pude revisar

- Cómo se ve y se anima en PowerPoint. Miré el PDF hecho con LibreOffice y leí el XML de la animación; no vi los clics en movimiento ni el ritmo.
- El ajuste de línea del texto en PowerPoint. La letra es Arial y el PDF usa una equivalente; las 24 tarjetas con 0,6 mm de margen podrían cambiar.
- La versión HTML de la presentación y el archivo de fuente de las fórmulas: no me los dieron.
- La matemática de los pasos: es de R1. Solo comprobé curvas, puntos marcados y que el contenido no cambió.
- `rev02.pptx`: no lo abrí.

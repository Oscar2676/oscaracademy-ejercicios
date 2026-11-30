# Control del prompt maestro · Lote 28 · Determinantes

Fecha: 25-nov-2026. Estado: **en curso**. Ninguna hoja tiene APR.

## Resultado del primer control (3 revisores independientes)

- Errores matemáticos: **0** en las 11 hojas.
- Hojas con 24 de 24: **0 de 11**.

| Hoja | Versión antes | Puntaje antes | Versión ahora |
|---|---|---|---|
| H01 Determinante de segundo orden | v004 | 15/24 | v005 |
| H02 Determinante de tercer orden | v004 | 16/24 | v005 |
| H03 Regla de Sarrus | v004 | 19/24 | v005 |
| H04 Propiedades | v005 | 13/24 | v006 |
| H05 Traspuesta | v004 | 17/24 | v005 |
| H06 Producto | v004 | 17/24 | v005 |
| H07 Filas y columnas | v004 | 18/24 | v005 |
| H08 Cramer | v004 | 15/24 | v005 |
| H09 Sistemas | v003 | 15/24 | v004 |
| H10 Notación | v003 | 15/24 | v004 |
| H11 Escala de áreas | v003 | 14/24 | v004 |

El puntaje «ahora» **no está medido**: falta el segundo control independiente.

## Corregido en esta ronda

- Textos: términos explicados antes de usarse, casos límite avisados, productos escritos, igualdades apiladas (H01–H11).
- Leyendas bajo cada animación: números redondeados primero y expresiones en notación matemática.
- H02: mini-matrices que quedan en cada paso (fila y columna tapadas, menor en azul).
- H08: Δ, Δx y Δy quedan armados en la lista hasta el final.
- H09: punto de corte con sus coordenadas numéricas y guías a los ejes.
- H10: área escrita sobre el paralelogramo.
- H11: punto (0; k) con su número.
- Rótulos que se pisaban: H01, H06, H08, H10, H11.

## Pendiente (hallazgos de los revisores aún sin corregir)

- H01: figura con ángulo, base y altura en el recuadro del área.
- H02: coordenadas de u, v, w y «base: área 4» en la segunda animación.
- H03: segunda animación numérica; producto escrito sobre cada banda.
- H04: prueba o aviso de la triangular inferior; base y altura dibujadas; saltos entre pasos; rótulos de mini-figuras.
- H05: las otras tres propiedades por columnas; diagonales dibujadas con su signo; coordenadas en las puntas.
- H06: flechas de factor ×|B| y ×|A|; coordenadas en las puntas.
- H07: diagonal secundaria dibujada; lectura que se adelanta a la celda.
- H08: dígitos que viajan cruzando rótulos.
- H10: términos de la entradilla.
- H11: imágenes de las esquinas; rótulos de semiejes y radio.
- Segundo control independiente de las 11 hojas.

## Fuentes leídas para el contraste

- Math Insight, determinantes y área: https://cse-docker-mathinsight-prd-01.cse.umn.edu/relationship_determinants_area_volume
- OpenStax Calculus 3 §2.4: https://openstax.org/books/calculus-volume-3/pages/2-4-the-cross-product
- LibreTexts Nicholson 3.1: https://math.libretexts.org/Bookshelves/Linear_Algebra/Linear_Algebra_with_Applications_(Nicholson)/03%3A_Determinants_and_Diagonalization/3.01%3A_The_Cofactor_Expansion
- GeoGebra, Sarrus: https://www.geogebra.org/m/ud2reec5
- LibreTexts Kuttler 3.2: https://math.libretexts.org/Bookshelves/Linear_Algebra/A_First_Course_in_Linear_Algebra_(Kuttler)/03%3A_Determinants/3.02%3A_Properties_of_Determinants
- OpenStax Algebra & Trig 2e 11.5 y 11.8: https://openstax.org/books/algebra-and-trigonometry-2e/pages/11-8-solving-systems-with-cramers-rule
- OpenStax Intermediate Algebra 4.6: https://openstax.org/books/intermediate-algebra/pages/4-6-solve-systems-of-equations-using-determinants
- LibreTexts Hartman 3.3: https://math.libretexts.org/Bookshelves/Linear_Algebra/Fundamentals_of_Matrix_Algebra_(Hartman)/03%3A_Operations_on_Matrices/3.03%3A_The_Determinant
- LibreTexts Margalit–Rabinoff 4.3: https://math.libretexts.org/Bookshelves/Linear_Algebra/Interactive_Linear_Algebra_(Margalit_and_Rabinoff)/04%3A_Determinants/4.03%3A_Determinants_and_Volumes

## Revisión cruzada de ChatGPT (30-nov-2026)

- **H09 · entrega E-0001** (`intercambio/entregas/E-0001-de-chatgpt.md`): 15 de 15 cuentas y 2 de 2 familias paramétricas coinciden; 24 preguntas: 2 sí, 3 no aplica, 19 no. Dictamen: devolver a producción.
- Corregido en **H09 v005**: clasificación contradictoria cerca de determinante cero en la segunda animación (bloqueante); dominio de precios en el ejercicio C.
- Pendiente en H09: caso a = 0 de la demostración; dominios declarados; rótulos x e y en los ejes; pasos de una sola operación; números del lienzo como fórmula; lista de fuentes; logotipo.
- H01–H08, H10 y H11: pedidas a ChatGPT en P-0002, sin entrega todavía.
- **H01–H08, H10, H11 · entrega E-0002** (10 fichas en `intercambio/entregas/`): 157 de 157 cuentas coinciden. Dictamen en las diez: devolver a producción.
- Defecto común hallado por ChatGPT y **corregido** (30-nov): en las animaciones de deslizador de H01, H02, H04, H05, H06, H08, H10 y H11 el lienzo declaraba «determinante cero» por un umbral (0,02 o 0,05) mientras la lectura mostraba un valor distinto de cero. Ahora dibujo, clasificación y lectura usan el mismo valor redondeado a 2 decimales y «cero» solo cuando ese valor es 0. Versiones nuevas: H01 v006, H02 v006, H04 v007, H05 v006, H06 v006, H08 v006, H09 v005, H10 v005, H11 v005. Verificador: 0 errores.
- Sigue pendiente, por hoja, lo que cada ficha E-0002 lista: figuras con base, altura y cotas; coordenadas en las puntas; pasos de una sola operación; dominios declarados; diagonal secundaria (H07); segunda animación numérica (H03); fuentes en la ficha; logotipo.

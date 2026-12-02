# Revisión R2 · ALUMNO · PPT «Factorización» · FAC01 · REV02 · 134 láminas

Revisor independiente (R2). Fecha: 2-dic-2026. No leí informes de otros revisores. No edité la presentación ni ningún otro archivo. Sin commit, sin push, sin publicar.

## Qué hice
- Leí las reglas (`PROMPT-MAESTRO.md`, Partes 4, 5 y 6: bloques A–E, K y L) y el informe de ejemplo `l31h01-R2-v1.md`.
- Miré las 134 imágenes `l-001.jpg` … `l-134.jpg`, una por una y en orden, como alumno que ve la pieza por primera vez.
- Saqué el texto completo con `slide_text.py` (títulos, explicaciones, notas con el LaTeX) y lo crucé con cada imagen.
- Amplié con `pdftoppm` las láminas 10, 49, 62, 65, 74, 116, 124 y 131 (figuras y láminas más cargadas).
- Medí en el `.pptx` los tamaños de letra de varias láminas fusionadas (7, 14, 52, 65, 74, 116, 124).
- Busqué en el texto la primera aparición de cada término y símbolo (∈, ≠, ≥, √, ℤ, «cero», «dominio», «término independiente», «extremos», «raíz principal», etc.).
- No rehíce las cuentas de forma sistemática (es tarea de R1); al leer no encontré ningún resultado numérico o algebraico equivocado.

## Lo que está bien (para no tocarlo)
- La cadena caso numérico → demostración con letras → uso → ejercicios se respeta en las cinco secciones.
- En casi todas las demostraciones cada línea es una sola operación y la frase de abajo nombra exactamente esa operación (29–31, 35–39, 54–56, 78–80, 81–83, 84–87, 107–109, 111–113, 116–117, 125–130).
- Las letras se leen («a, be, hache», «pe y cu», «eme y ene»), ⟺ se lee en la 110, ∉ en la 115, las llaves en la 115.
- Todas las láminas llevan crédito, código, versión, estado y número. La 134 dice «Fin / Muchas gracias».

## DEFECTOS

### A. Dónde me pierdo (pasos, saltos, términos y símbolos sin presentar)

1. **Lámina 51 · «Primero un trinomio concreto · 1»** (y 57–58, 67, 69, 72, 127). La lámina empieza con 4·5=20 y 4+5=9 «los dos números producen el término independiente», pero el trinomio x²+9x+20 todavía no se ha mostrado (aparece recién en la 52). Además, en ninguna parte de la sección se enseña cómo se buscan los dos números: siempre aparecen ya elegidos y solo se «comprueban» (8 y 9 en la 58; −4 y 3 en la 67; 6 y −10 en la 69; 5 y 7 en la 72; 6 y −4 en la 127). La 53 dice «No adivinamos factores», pero el alumno tiene que adivinarlos. **Propongo:** abrir la 51 con el trinomio y la pregunta «¿qué dos números multiplicados dan 20 y sumados dan 9?»; escribir la lista de parejas (1·20, 2·10, 4·5) con la suma de cada una y marcar la que sirve; repetir esa lista en el caso 72 = 6·12 y, con signos, en los ejercicios A y B. **Gravedad: bloquea al alumno.**

2. **Lámina 103 · «Por qué un factor lineal da un cero»** (y 105, 106, 114). Se usa la palabra «cero» de un polinomio desde aquí, pero se define recién en la 111 («Un cero es una entrada que hace cero el polinomio»). El factor ax+b nunca se escribe: la lámina arranca directo con a(−b/a)+b y no dice de dónde sale −b/a (no se resuelve ax+b=0). «Factor lineal» tampoco se define (solo «factor de grado uno» en la bajada). En la 114 vuelve a aparecer −s/r sin origen. **Propongo:** definir «cero» antes de la 103; escribir ax+b, plantear ax+b=0, despejar línea por línea hasta x=−b/a y recién entonces sustituir. **Gravedad: bloquea al alumno.**

3. **Láminas 118, 123–124 · «dominio».** La 118 dice «no nulo en el dominio» y el Ejercicio B pide «indica su dominio real»; la palabra «dominio» nunca se explica. La respuesta de la 124 («x+5, x∈ℝ, x≠5») no dice cuál de esas cosas es el dominio. **Propongo:** en la 116 definir «dominio: los valores de x para los que la expresión se puede calcular» y cerrar la 117 con «el dominio es todo real distinto de 3». **Gravedad: bloquea al alumno** (no puede responder lo que el ejercicio pide).

4. **Láminas 102–106 y 114–115 · bloque «terminar / irreducible / racionales».** (a) La 102 se titula «Qué significa terminar» y no lo dice: habla de ℚ, ℝ y de «factorizar sobre un conjunto». En ninguna lámina está la frase «se termina cuando ningún factor se puede seguir factorizando en el conjunto elegido». (b) La 104–105 pasa de x²+1>0 a «irreducible sobre ℝ» de un salto: falta decir «entonces x²+1 nunca vale 0; si tuviera un factor ax+b valdría 0 en x=−b/a (lámina 103); por eso no tiene factores de grado uno». Hoy eso va comprimido en la letra chica del pie. (c) Los títulos «Factores irreducibles: declarar los coeficientes» y la frase «Admitimos que las operaciones racionales permitidas conservan racionalidad» (114) no se entienden. (d) La 106 anuncia «Después de demostrar producto nulo, buscaremos sus ceros…»: el alumno queda con una idea abierta durante 8 láminas. **Propongo:** reordenar: producto nulo (107–110) → cero de un polinomio → factor lineal da un cero (103) → x²+1 → x²−2 → qué significa terminar; y reescribir las frases en palabras simples. **Gravedad: confunde** (el bloque completo es el más difícil de seguir de la pieza).

5. **Láminas 64–66 · «Por qué el producto de los extremos es útil».** (a) La bajada «las condiciones permiten escribir el término independiente como un cociente compatible» no se entiende. (b) Paso 8: de nx + mn/a a (n/a)(ax+m) hay más de una operación (hay que ver que (n/a)·ax = nx y (n/a)·m = mn/a); no se muestra. (c) Entre el paso 5 y el 6 cambia el lado izquierdo de la igualdad (de ax²+bx+c a ax²+(m+n)x+mn/a) sin decirlo. (d) El resultado (x+n/a)(ax+m) no se compara con el ejemplo 6x²+17x+12=(2x+3)(3x+4): el alumno no ve que es lo mismo. (e) «Extremos» nunca se define (primer uso en la 58). **Propongo:** definir «extremos: el coeficiente principal a y el término independiente c»; partir el paso 8 en dos líneas; cerrar la 66 reemplazando a=6, m=9, n=8 y mostrando que (x+8/6)(6x+9) = (3x+4)(2x+3). **Gravedad: confunde.**

6. **Lámina 46 · Ejercicio C «Ampliar un cuadrado» · paso 1.** Aparece «A(t)» con la frase «A de te nombra el área cuando equis vale te». La letra t no sirve para nada en el ejercicio y enreda; es la primera vez que se usa la notación A( ). Después se usan A(2) (73) y R(n) (92) apoyándose en esto. **Propongo:** «A(3) se lee "A de 3": es el área cuando x vale 3», sin la letra t. **Gravedad: confunde.**

7. **Lámina 3 (y 24, 92, 102, 104, 124) · símbolo ∈ sin lectura.** x,y,a,b∈ℝ: se lee ℝ («erre de doble trazo») pero nunca ∈ («pertenece a»); se usa en toda la pieza y solo se lee su negación ∉ en la 115. Tampoco se leen: las llaves y los puntos suspensivos de {0,1,2,…} en la 24 (las llaves se explican recién en la 115); ℤ en la 102; ≠ en su primer uso (61: «v≠0»; se lee recién en la 63); ≥ en la 104 (se lee en el paso 4, no en el 1); √ en la 106. **Propongo:** leer cada símbolo en la lámina donde aparece por primera vez. **Gravedad: confunde.**

8. **Lámina 106 · «raíz principal».** √2 aparece por primera vez; no se dice qué es (el número positivo cuyo cuadrado es 2) ni qué quiere decir «principal». **Propongo:** una lámina previa con (√2)²=2 y su lectura. **Gravedad: confunde.**

9. **Láminas 11–12 antes de 13–15 · orden.** En la 11 se escribe «mostrando el factor seis equis» sin decir de dónde sale 6x; la explicación de cómo se encuentra (primos, máximo común divisor, menor potencia) viene después, en 13–15. Además, la 13 no dice cuánto vale el máximo común divisor de 12 y 18, y la 15 calcula 2·3=6 sin decir «este es el máximo común divisor», ni junta al final «factor común = 6·x = 6x». **Propongo:** pasar 13–15 antes de 11–12 y cerrar la 15 con 6x. **Gravedad: confunde.**

10. **Lámina 40 · «El cuadrado con signo menos» · paso 1.** Salta de (a−b)² a a²+2a(−b)+(−b)² sin la línea (a−b)²=(a+(−b))². **Propongo:** agregar esa línea como paso 1 («restar b es sumar su opuesto»). **Gravedad: confunde.**

11. **Láminas 29 y 78 · demostraciones sin enunciado.** «Demostramos la identidad…» pero la identidad no está escrita antes de empezar ((a−b)(a+b)=a²−b² en la 29; a³+b³=(a+b)(a²−ab+b²) en la 78). En la 78 tampoco se dice por qué se agregan justo +a²b−a²b y −ab²+ab² (para que cada pareja tenga el factor a+b). **Propongo:** enunciado escrito en la bajada (regla D3) y una frase del porqué. **Gravedad: confunde.**

12. **Láminas 57–58 · método con coeficiente principal distinto de uno.** «Multiplicamos coeficiente principal por término independiente» (6·12=72) no dice para qué; la nota de la 58 («orienta cómo descomponer el término central; no reemplaza el coeficiente principal») no lo aclara. El porqué llega 6 láminas después y entremedio se cruzan la 61 (racionales) y la 62 (figura de otro tema). **Propongo:** en la 57 decir «buscamos dos números que sumen 17 y multipliquen 6·12; después se demuestra por qué»; sacar 61 y 62 de entremedio. **Gravedad: confunde.**

13. **Lámina 99 (y 122) · factor común de un solo golpe.** 2x⁴−32x² = 2x²(x²−16) en una sola línea; en la sección 1 se enseñó a escribir primero cada término con el factor a la vista (2x²·x² − 2x²·16). Igual en la 122: 2x³−18x=2x(x²−9). **Propongo:** agregar las dos líneas intermedias. **Gravedad: confunde.**

14. **Lámina 101 · «Una guía de decisión».** Aparecen letras nuevas G, A, B, C, D sin presentar. «Factor común» se muestra ya factorizado, G(A+B), mientras las otras filas se muestran sin factorizar. A²−B² lleva el rótulo «Conjugados» en vez de «Diferencia de cuadrados». En el cuadro faltan el cuadrado perfecto y los cubos; «AB+AC+DB+DC» está en letra diminuta. **Propongo:** una tabla «si ves esto → usa esto → queda así», con las mismas letras a, b de la materia y las cinco formas. **Gravedad: confunde.**

15. **Lámina 68 · paso 5; lámina 19 · paso 3.** En la 68 se pasa de x²+(−4+3)x+(−4)3 a (x−4)(x+3) sin la línea (x+(−4))(x+3). En la 19 se pasa de (−4x)(2x)+(−4x)(−3) a −4x(2x−3): extraer y además cambiar 2x+(−3) por 2x−3. **Propongo:** una línea más en cada caso. **Gravedad: menor.**

16. **Lámina 18 · paso 2.** «El segundo término necesita un factor interno negativo» no dice por qué: falta «porque (−4x)·(−3)=+12x: menos por menos da más». **Gravedad: menor.**

17. **Lámina 31 · paso 8.** «Cancelamos los términos opuestos» sin mostrar ab−ab=0. **Gravedad: menor.**

18. **Términos usados sin explicar:** «término independiente» y «coeficiente central» (51), «entradas permitidas» (6), «orden e inversos no nulos» (3), «parte literal» (4), «raíz principal» (106), «pareja de dimensiones compatibles» (72), «condición física» (125). **Propongo:** una frase para cada uno la primera vez, o cambiarlos por palabras corrientes. **Gravedad: menor** cada uno; juntos, **confunde**.

### B. ¿La explicación corresponde a lo que cambió en la fórmula?

19. **Lámina 8 · paso 5.** La fórmula es 18+30=48 y la frase «Calculamos el producto»: el producto 6·8 quedó en la lámina anterior y aquí no se ve. **Propongo:** unir con la 7 o escribir 18+30=6·8=48. **Gravedad: menor.**

20. **Lámina 86 · paso 1.** a³−b³=a³+(−b)³ con la frase «El cubo del opuesto es el opuesto del cubo»: es correcta, pero la operación hecha es «escribimos −b³ como +(−b)³, por la lámina 85». **Gravedad: menor.**

21. **Lámina 41 · nota.** «El signo escrito delante del doble producto es menos; su valor depende de a y b. El último cuadrado es no negativo.» No se entiende qué quiere advertir. **Propongo:** «Ojo: el último término es +b², no −b², porque (−b)·(−b)=b²». **Gravedad: menor.**

22. **Lámina 56 · nota.** «Encontrar ambos requisitos justifica el producto» no se entiende. **Propongo:** «Si encontramos p y q con p+q=b y p·q=c, entonces x²+bx+c=(x+p)(x+q)». **Gravedad: menor.**

En el resto de las láminas la frase bajo cada fórmula sí corresponde a lo que cambió.

### C. Figuras

23. **Faltan figuras donde el álgebra las pide** (criterio de Óscar: cada expresión algebraica debe verse en el gráfico). Solo hay dibujo de áreas para a(b+c) (10), (a+b)² (34–39), 6x+9 (62) y dos ejercicios (74, 131). No hay figura para: la diferencia de cuadrados a²−b²=(a−b)(a+b) (29–32); (a−b)² (40–41); el trinomio x²+9x+20=(x+4)(x+5) como rectángulo de piezas x², 4x, 5x, 20 (51–53); 6x²+17x+12 (57–60); 12x²+18x=6x(2x+3) (11–12, donde el panel «Símbolos y significado» solo repite 6x y 2x+3). Los cubos (sección 4) no tienen ningún dibujo. **Gravedad: confunde** (y es la exigencia central de Óscar).

24. **Lámina 62 · «Un factor común en dos regiones».** (a) Está en la sección TRINOMIOS, entre el método con a≠1 y su demostración, pero es un dibujo de factor común (sección 1): corta el hilo. (b) Es la portada fija de una animación: se ven las dos regiones separadas, y el panel derecho «La misma área, factorizada» queda casi vacío (solo x=2 y 6x=12). El rectángulo unido de alto 3 y ancho 2x+3 = 7, con área 3(2x+3)=21, que es lo que el título promete, no se ve. (c) El texto «Longitudes positivas» queda pegado a la frase de abajo. **Propongo:** llevarla a la sección 1 (después de la 12) y dibujar también el estado final unido con su cuenta 12+9=21=3·7. **Gravedad: confunde.**

25. **Láminas 46–49 · figura del Ejercicio C.** El enunciado habla de x y de 2, pero la figura dice a=3, b=2, a², ab, b², (a+b)²=25. La equivalencia (a es x=3, b es 2) se dice recién al final (49). Las piezas debieran rotularse x²=9, 2x=6, 2x=6, 4, que son los términos de x²+4x+4. **Gravedad: confunde.**

26. **Láminas 74 y 131 · figuras de los ejercicios C.** Rótulos mezclados y encimados: «a=x=2» (74) y «a=x=4» (131) con la línea de cota y la guía de «b» pasando por encima del número; «h=x+7=9» en dos renglones; «4·4=16» y «4·2=8» (131) montados sobre el borde derecho de la figura y su cota. Las letras a, b, h no pertenecen a estos ejercicios. En la 74 el panel no se dibuja como (x+5) por (x+7) con sus cuatro piezas x², 5x, 7x, 35, que es lo que diría el álgebra; solo se parte en dos. En la 131, el enunciado llama «ancho» a x y la figura lo pone como altura h. **Propongo:** rótulos solo con x y números, cada uno junto a su lado, sin encimar. **Gravedad: confunde.**

27. **Lámina 10 · modelo de área.** «b=4» no está sobre su ancho sino corrido a la derecha con una línea guía; «ha=3·2» queda encima de la cota y del borde derecho de la pieza amarilla. Las áreas no llevan su resultado (6 y 12) ni el total (18). **Propongo:** cada rótulo dentro o junto a su pieza: ha=3·2=6, hb=3·4=12, h(a+b)=3·6=18. **Gravedad: menor.**

28. **Láminas 35–39 · figura fija durante la demostración.** La figura es la misma en las cinco láminas y no acompaña los pasos: a(a+b) es la fila de arriba y b(a+b) la de abajo, pero no se marca. **Propongo:** resaltar en cada paso la parte del cuadrado que corresponde. **Gravedad: menor.**

29. **Recuadros amarillos sin significado.** Algunos pasos salen con borde y fórmula amarillos (16, 29–31, 35–40, 54–55, 64–65, 78–79, 84, 86, 103, 107–108, 111–112 y en los ejercicios) y otros en blanco, sin regla visible: el alumno cree que el amarillo marca lo importante. Parece un resto de la fusión de láminas. **Propongo:** un solo criterio (por ejemplo, amarillo solo para el resultado final) o ninguno. **Gravedad: confunde.**

### D. Orden, continuidad y ejercicios

30. **Láminas 61 y 102 · racionales explicados dos veces y fuera de lugar.** La 61 («Antes de buscar factores racionales») queda suelta en medio del método del trinomio y lo mismo se repite en la 102. **Propongo:** dejar una sola, en la sección 5. **Gravedad: menor.**

31. **Respuestas de los problemas de aplicación sin frase completa.** 24: «C=1500(p+q)» (C no se presenta; sin «pesos»; tampoco se muestra de dónde sale 1500p+1500q: costo = precio × cantidad). 49: «A=(x+2)², A(3)=25 m²». 74: «(x+5) m, (x+7) m; A(2)=63 m²». 97: «R(n)=(n−2)(n²+2n+4), R(3)=19» (sin «paquetes»). 131: «Ancho=4 m, largo=6 m». **Propongo:** una frase: «El costo total es 1500(p+q) pesos», «Con n=3 quedan 19 paquetes», «La mesa mide 4 m de ancho y 6 m de largo». **Gravedad: confunde** en la 24 y la 97; **menor** en las demás.

32. **Ejercicios · pista y respuesta sin rótulo.** La frase amarilla bajo el enunciado es la pista y la fórmula suelta de abajo es la respuesta, pero no dicen «Pista» ni «Respuesta» (22–24, 44–49, 67–74, 88–97, 122–131). **Gravedad: menor.**

33. **Lámina 92 · Ejercicio C «inventario».** La pista «Exige al menos dos posiciones por dirección» no se entiende, y la frase del paso 1 «Con ene entero, hay al menos ocho; erre cuenta el resto» tampoco. R(n) se usa sin decir cómo se lee. **Propongo:** «n debe ser 2 o más para que haya al menos 8 paquetes que retirar. R(n), "erre de ene", es la cantidad de paquetes que quedan». **Gravedad: confunde.**

34. **Lámina 72 · Ejercicio C «panel».** «Da una pareja de dimensiones positivas compatibles» es difícil de leer; A(2) se usa en la 73 sin haber llamado A al área en este ejercicio. **Propongo:** «Escribe el área como producto de dos lados y calcula el área cuando x=2». **Gravedad: menor.**

35. **Sin lámina de resumen.** La pieza cierra con «Errores frecuentes» (132) y pasa a fuentes; no hay un cuadro final con las identidades demostradas. **Gravedad: menor** (sugerencia).

Los ejercicios usan solo lo ya enseñado, salvo «dominio» (defecto 3) y la notación A( ) / R( ) (defectos 6 y 33). Cada sección trae A, B y C, con el C de la vida cotidiana.

### E. Fusión de láminas: apretadas, letra pequeña y casi vacías

36. **Láminas apretadas o con letra que cuesta.**
 - 65 y 64: bajada de dos líneas + 4 pasos; las fracciones mn/a y n/a quedan muy chicas. Es la peor de leer.
 - 116: la fracción (x²−9)/(x−3) del paso 1 es diminuta frente a los otros pasos. 124: lo mismo en los pasos 5 y 6.
 - 86, 111, 112: bajada + 4 pasos; la explicación bajo cada fórmula queda a la letra más chica de la pieza. 104, 52, 59 y 7: 4 pasos, legibles pero justos.
 - Ejercicios con enunciado de dos líneas (46–49, 72–74, 92–97, 125–131): las fórmulas dentro del enunciado (x>0, A=x²+4x+4, n=3, x+2) se ven mucho más chicas que el texto que las rodea; en 125–131 la segunda línea del enunciado toca la pista amarilla; en 74 y 131 la pista se partió en dos renglones y quedó metida entre el enunciado y la figura.
 - Pie: cuando la nota final ocupa dos renglones toca el crédito (3, 5, 15, 19, 21, 41, 49, 58, 63, 66, 103, 105, 106, 109, 110, 115, 118, 121, 122).
 **Gravedad: confunde** en 64–65, 116 y 124; **menor** en el resto.

37. **Láminas casi vacías (un solo paso o casi nada).** 8, 12, 17, 19, 39, 41, 53, 56, 60, 66, 77, 80, 83, 85, 87, 97, 105, 109, 113, 117 y 133. Y la fusión es dispareja: hay láminas con 4 pasos y, al lado, pares de 2 pasos + 1 paso con media lámina libre que caben en una sola (7+8, 14+15, 16+17, 18+19, 20+21, 76+77, 84+85, 99+100, 119–121). **Propongo:** un criterio parejo de 3 pasos por lámina, cerrando cada cadena en la misma lámina en que termina. **Gravedad: menor.**

### F. Ortografía, redacción, consistencia, crédito

38. **«Derivar / derivación» por «deducir».** 35–39 («derivación»), 64 («Derivamos el método»), 78–80 («Derivar la suma de cubos»). En matemática «derivar» es otra operación y confunde; la 86 ya usa «Deducir». **Propongo:** «deducir / deducción» en todas. **Gravedad: menor.**

39. **Multiplicación sin punto que se lee mal.** «−2(5x)2» (42–43) parece un cuadrado; «(−4)3» (67–68), «(−5x²)3» (23), «(3+2)7» (82), «1(15+4)» (96). **Propongo:** poner el punto: −2·(5x)·2, (−4)·3. **Gravedad: menor.**

40. **Términos que cambian de nombre.** «término independiente» / «la constante» / «el cuadrado constante»; «denominador» / «divisor» (102, 116); «pareja» / «los dos números»; «grupo» / «agrupación» / «par»; «entrada» por «valor de x»; «copia de equis» (15). **Propongo:** un solo nombre para cada cosa. **Gravedad: menor.**

41. **Lámina 24.** «mil quinientos pesos» en palabras y 1500 en la fórmula; el título queda pegado al enunciado. **Gravedad: menor.**

42. **Crédito.** Todas las láminas dicen «creado por Óscar Morales León con asistencia IA»; la regla K7 pide el texto exacto «Creado por Oscar Morales León asistido por IA.» **Gravedad: menor.** No se ve logotipo de Oscar Academy en ninguna lámina (pregunta 22: no bloquea, queda anotado).

43. **Lámina 133 · «Fuentes de consulta».** El título está dos veces y manda a «las notas», que el alumno no ve; casi vacía. **Gravedad: menor.**

No encontré faltas de ortografía ni de tildes. La última lámina (134) dice «Fin» y «Muchas gracias».

## Lo que no pude revisar
- La versión HTML del sitio y el orden en que aparecen los pasos con cada clic (solo vi cada lámina completa, fija). En la 62 solo vi la portada de la animación.
- Si las fórmulas del `.pptx` son ecuaciones editables (en el texto extraído salen como imágenes «formula0/formula1»; lo debe confirmar quien revise el archivo).
- Las cuentas, una por una, por código (R1) y la medida de tamaños y capturas a 820/390 px (R3).
- Las fuentes citadas (no las leí; no es tarea de R2).

## Resumen
43 defectos, contando cada uno por su gravedad más alta: 3 bloquean al alumno (1, 2, 3); 20 confunden (4–14, 18, 23–26, 29, 31, 33, 36); 20 menores (15–17, 19–22, 27, 28, 30, 32, 34, 35, 37–43).

## Veredicto
**Vuelve a producción.**

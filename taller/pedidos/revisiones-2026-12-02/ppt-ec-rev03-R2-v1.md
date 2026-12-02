# Revisión R2 · ALUMNO · PPT «Ecuaciones cuadráticas» · EC01 · REV03 · 136 láminas

Revisor independiente (R2). Fecha: 2-dic-2026. No leí informes de otros revisores. No edité la presentación ni ningún otro archivo. Sin commit, sin push, sin publicar.

## Qué hice
- Leí antes `taller/PROMPT-MAESTRO.md` (Parte 4 «Exigencias para toda presentación», Parte 5 y Parte 6 A–E) y el ejemplo `l31h01-R2-v1.md`.
- Miré las 136 imágenes `img/l-001.jpg … l-136.jpg`, una por una y en orden, como alumno que ve la materia por primera vez.
- Saqué el texto con `slide_text.py` (títulos, explicaciones y notas) para comprobar crédito, pie y redacción en las 136 láminas.
- Volví a dibujar a 150 ppp las láminas 62, 70, 91, 99, 103, 106, 110, 117 y 131 para juzgar letra pequeña y textos encimados.
- Lámina 110: es un GIF. Extraje tres cuadros (10, 20 y último de 31) para ver qué muestra al terminar.
- Con python-pptx miré el tipo de cada forma (para saber si la lámina 110 tiene animación y cómo están puestas las fórmulas).

## Resumen de lo que encontré
La cuenta línea por línea de los despejes simples (sumar, restar, cancelar opuestos, comprobar sustituyendo) está muy bien hecha y es constante. Los problemas de la vida cotidiana traen datos, unidades y descartan con razón la solución que no sirve. Lo que falla para un alumno que parte de cero está en otra parte: (a) cuatro lugares donde se usa algo que nunca se enseñó o se salta el puente; (b) símbolos y palabras que no se leen ni se explican al primer uso; (c) la misma regla con cinco nombres distintos; (d) tramos largos de puro álgebra sin gráfico (deducción de la fórmula y del vértice); (e) la fusión dejó láminas apretadas junto a láminas casi vacías.

## DEFECTOS

### A. Bloquean al alumno (4)

1. **Láminas 15, 30, 42 y 126 · «Encontrar los factores con un producto», Ejercicio A, cubierta, jardín.** Nunca se enseña cómo se encuentran los factores. La lámina 15, pese a su título, solo multiplica (x−2)(x−3) y dice «factorizar recorre esta igualdad al revés». En el Ejercicio A (30) la pista «busca dos números cuyo producto sea doce y cuya suma sea menos siete» usa una regla que no se enseñó ni se justificó. En 42 aparece (x+8)(x−5) y en 126 aparece (x−3)(x−7) sin decir de dónde salen 8 y −5, 3 y 7. **Propongo:** antes del Ejercicio A, una lámina que multiplique (x+p)(x+q)=x²+(p+q)x+pq paso a paso, muestre que el número suelto es el producto y el coeficiente de x es la suma, y lo aplique a x²−5x+6 (pares de producto 6: cuál suma −5). En 42 y 126 escribir la búsqueda («producto −40 y suma 3: 8 y −5»). **Bloquea al alumno.**

2. **Láminas 58–60 · «Deducir la fórmula sin suponer positivo el coeficiente».** Tres saltos seguidos: (a) se multiplica por 4a sin decir por qué 4a; (b) lámina 59 paso 6, «sumamos b²» sin decir por qué b²; (c) lámina 60 paso 7, se «reconoce» (2ax+b)² sin mostrar que 4a²x²=(2ax)² y que 4abx=2·(2ax)·b. Además el ejemplo con números de 49–53 usó otro camino (a=1, mitad del coeficiente), así que el alumno llega a letras sin haber visto este método con números, y no hay figura (el cuadrado de lado 2ax+b con sus áreas 4a²x², 2abx, 2abx y b²). El título tampoco se entiende («sin suponer positivo el coeficiente»). **Propongo:** antes de 58, un ejemplo numérico con a≠1 hecho con el mismo método (p. ej. 2x²−7x+3=0 multiplicado por 4·2); en la deducción, una línea que escriba 4a²x²+4abx como (2ax)²+2·(2ax)·b, decir «falta b², el cuadrado del segundo término», y la figura de áreas al lado. Título: «Deducir la fórmula general». **Bloquea al alumno.**

3. **Láminas 65–67 · «Caso 1: dos soluciones reales distintas».** Se calcula Δ=4 en seis pasos y la sección se acaba: las raíces 1 y 3 nunca se calculan con la fórmula. La gráfica muestra (1,0) y (3,0), pero el álgebra no llega a ellas. El «paso 7» de la 67 no es un paso («Conservamos la ecuación y el cálculo completo»). La primera vez que se aplica la fórmula entera es ya dentro del Ejercicio A (77). **Propongo:** terminar el ejemplo: x=(−(−4)±√4)/(2·1) → (4±2)/2 → 6/2 y 2/2 → 3 y 1, y señalar esos dos números en la gráfica. Lo mismo, breve, en 68 (calcular Δ=16−16=0 y x=4/2=2) y en 69 (Δ=16−20=−4). **Bloquea al alumno.**

4. **Láminas 101–105 · «De la identidad al vértice» y «Por qué ese punto es el extremo».** La 101 parte de «4a·f(x)=(2ax+b)²−Δ, identidad general demostrada al deducir la fórmula». Eso no se demostró: en 58–60 se trabajó con la ecuación igualada a cero y se llegó a (2ax+b)²=b²−4ac. El alumno no ve de dónde sale. Después vienen cinco láminas de fracciones con letras, sin ningún gráfico y sin ningún número; el vértice se nombra (104, «V=(h,k)») antes de decir qué es, y nunca se calcula un h y un k con números (ni siquiera el V=(5/2,−1/4) que aparece dibujado en 106). **Propongo:** empezar con números: completar el cuadrado en f(x)=x²−4x+3=(x−2)²−1 junto a su gráfica, leer ahí el punto más bajo (2,−1); después la forma general partiendo de 4a·f(x)=4a²x²+4abx+4ac desarrollado línea por línea; y cerrar calculando h=−b/(2a) y k=−Δ/(4a) para ese mismo ejemplo. **Bloquea al alumno.**

### B. Confunden (31)

5. **Símbolos que no se leen la primera vez que aparecen** (pregunta 26). ≥ (lámina 3), √ (3), ∈ (4), ≠ (6), f(x) (12), ⟺ (12 y 24), llaves { } (18), > y < (21, 24), ± (23; recién se lee en 63), ⟹ (24, 65), Δ≥0 (62), ℚ (70), ℂ (85), h(t) (92), ⇒ con otro dibujo de flecha (105), ≤ (105), ≈ (120, se nombra pero no se lee ni se da el decimal). **Propongo:** una frase «se lee…» junto a cada uno en su primera lámina, y una sola flecha para «implica». **Confunde.**

6. **Palabras usadas sin presentar** (A4). «axiomas», «teoremas», «raíz principal» (3); «miembros» (4); «coeficiente», «grado» (6, sin ejemplo); «candidata» (9); «parábola», «abscisas» (12); «factores», «producto nulo» (13, el nombre va en el título antes de decir qué es); «términos semejantes» (15); «identidad» (20); «términos mixtos» (21); «conjunto solución» (18); «cuadrado de binomio» (49); «racional», «irracional» (70); «cuerpo complejo», «leyes distributivas» (71); «conjugadas» (76); «extremo» (105, título); «abre arriba / abre abajo», «derivadas» (105); «simetría de la igualdad» (109). **Propongo:** explicar cada una en una frase al primer uso o quitarla (derivadas, cuerpo complejo, axiomas). **Confunde.**

7. **La misma regla con cinco nombres.** La regla u²=k ⇒ u=±√k se llama «por qué hay dos signos» (21), «regla de los dos cuadrados» (51), «regla demostrada para un cuadrado» (62), «regla del cuadrado» (113), «regla del cuadrado positivo» (119) y «regla compleja» (74). La identidad (u+v)²=u²+2uv+v² se llama «cuadrado perfecto» (47), «cuadrado de binomio» (49), «identidad demostrada» (50), «identidad del cuadrado» (60, 68) e «identidad del binomio» (86). También alternan «eje horizontal / eje de las abscisas / eje / eje real», «expresión original / ecuación original / miembro izquierdo original», «la fórmula / fórmula general», y «cancelamos opuestos / simplificamos» para la misma operación. **Propongo:** un nombre por cosa, fijado en la lámina donde nace, y usarlo siempre. **Confunde.**

8. **Letras que cambian de significado.** k es el número bajo la raíz (3, 21–24) y después la altura del vértice (104). d es −Δ (72–76) y después una distancia (106). h es la función altura del problema (92–99) y después la abscisa del vértice (104; la propia lámina tiene que advertirlo). **Propongo:** otra letra en el problema del suelo (p. ej. y(t) o «alt») y otra para −Δ o para la distancia. **Confunde.**

9. **Láminas 9–11 · «Comprobar una candidata».** La gráfica aparece tres láminas antes de explicar qué es (la explicación llega en 12). En 11 se escribe (2,0) sin decir que es «x=2, altura 0». **Propongo:** adelantar la lámina 12 o no mostrar la curva hasta ella. **Confunde.**

10. **Lámina 14 · «Por qué sirve el producto nulo · 2», paso 4.** De uv/u=0/u a v=0 se hacen dos cosas (uv/u=v y 0/u=0) y solo se nombra una. El enunciado completo en fórmula (uv=0 ⟺ u=0 o v=0) no está escrito en ninguna lámina (D4). **Propongo:** una línea por operación y el enunciado en recuadro. **Confunde.**

11. **Láminas 15, 20, 30, 47 · distributiva de dos paréntesis.** (x−2)(x−3)=x²−3x−2x+6 se da en un paso: son cuatro productos y ninguno se muestra (x·x, x·(−3), (−2)·x, (−2)·(−3) con su signo). Igual en (u−s)(u+s) y (u+v)(u+v). **Propongo:** mostrar una vez los cuatro productos con flechas y sus signos; después se puede citar. **Confunde.**

12. **Láminas 21–23 · «Cuadrado aislado: por qué hay dos signos».** Nueve pasos con letras u, s, k y ningún número ni gráfico. La explicación del paso 1 («Demostraremos las posibilidades») no dice qué se va a demostrar (D3). **Propongo:** antes, un caso con números (x²=9) y la gráfica de y=x² cortada por la recta y=9 en x=−3 y x=3; después la demostración; al final leer «±: más o menos». **Confunde.**

13. **Láminas 25–26 · «Qué significa incompleta» y «Una incompleta con factor común».** En 25, «aislamos x²» y «extraemos x» se comentan, no se hacen (C4). En 26, de 2x²−8x a 2x(x−4) no se muestra la extracción (2x·x−2x·4) y la explicación del paso 2 («La distributiva comprueba que este producto vuelve…») no dice qué operación se hizo. El pie «revisar el factor que contiene cero» no se entiende: ningún factor «contiene cero». **Propongo:** paso «2x²−8x=2x·x−2x·4 · escribimos cada término con el factor 2x», paso «=2x(x−4) · sacamos el factor común»; pie: «el producto nulo conserva la posibilidad x=0». **Confunde.**

14. **Láminas 33–36 y 80–84 · comprobaciones partidas.** El corte de lámina cae en medio de una cuenta: la comprobación de x=3 empieza en 33 (paso 10) y termina en 34 (paso 14); en la misma 34 empieza la de x=4. Igual en 80 (final de la solución e inicio de la comprobación juntos). **Propongo:** una lámina por unidad: resolver / comprobar la primera / comprobar la segunda, con un subtítulo que lo diga. **Confunde.**

15. **Lámina 38 · Ejercicio B, pasos 5 y 6.** De x²=4 a x=±2 no se cita la regla ni se escribe √4=2. El paso 6 comprueba las dos soluciones a la vez con ± dentro de la cuenta, que es justo lo que al alumno le cuesta. **Propongo:** «por la regla del cuadrado aislado, x=±√4; √4=2» y dos comprobaciones cortas separadas. **Confunde.**

16. **Láminas 40–45 · Ejercicio C «una cubierta».** (a) La figura es la misma en las seis láminas: nunca muestra 5 m y 8 m. (b) La respuesta es «Lados: 5 m y 8 m», no una frase completa. (c) «usamos el área admitida» no se entiende (quiere decir «la fórmula del área que usamos sin demostrar»). (d) Paso 11 (lámina 44) junta descartar −8 y sustituir 5. Sí descarta con razón (x>0). **Propongo:** figura final con 5 m y 8 m; «Respuesta: la cubierta mide 5 m por 8 m»; separar el descarte en su propio paso. **Confunde.**

17. **Láminas 49–53 · «Completar con números antes que con letras».** (a) La figura ya trae dibujado el cuadrado 9 desde el paso 1, antes de «añadir el cuadrado que falta» (paso 3): no se ve qué falta ni qué se completa. (b) No se dice que 3 es la mitad de 6: el paso 2 escribe 6=2·3 sin la frase «tomamos la mitad del coeficiente de x». (c) Paso 7 (51): de (x+3)²=16 a x+3=±4 sin √16=4. (d) Lámina 53: «El valor −7 se interpreta algebraicamente» no explica nada. **Propongo:** figura en dos tiempos (primero x², 3x y 3x con la esquina vacía; después la esquina 9 resaltada); frase de la mitad; línea √16=4; en 53 decir «−7 cumple la ecuación, pero no puede ser el lado de un cuadrado dibujado». **Confunde.**

18. **Láminas 54–57 · «Las áreas no son longitudes negativas».** El título no dice lo que hacen las láminas (comprobar 1 y −7 en x²+6x=7) y la frase no tiene sentido claro. Cuatro láminas, dos pasos cada una, sin figura. **Propongo:** título «Comprobamos las dos soluciones» y dos láminas (una por solución). **Confunde.**

19. **Lámina 61 · «Un nombre para lo que decide los casos».** «El discriminante es el valor que debe tomar un cuadrado para que se cumpla la ecuación» no se entiende. Dice «esta es la razón del nombre» y no da la razón (discriminar = distinguir casos). «La letra griega delta se lee "delta"» no informa. **Propongo:** «Δ se lee "delta". Se llama discriminante porque distingue (discrimina) los tres casos: positivo, cero o negativo». **Confunde.**

20. **Lámina 62 · paso 1.** Junta dos casos (Δ>0 y Δ=0) en una línea con ± y Δ≥0. **Propongo:** nombrar los dos casos por separado o remitir a los Casos 1 y 2. **Confunde.**

21. **Láminas 65, 68, 69, 85, 92, 112, 118, 123 · gráficas.** Todas marcan el vértice y una recta amarilla (x=2, x=−1, t=3…) mucho antes de que se presenten vértice y eje de simetría (sección 3, láminas 104–107). La leyenda solo dice «x=2», no qué es esa recta. El rótulo «Curva, coordenadas y valores» es igual en todas y no dice qué mirar. **Propongo:** hasta la sección 3 dejar solo curva y cortes; desde la 107, leyenda «eje de simetría x=…»; rótulo propio en cada figura («Los cortes con el eje x son las soluciones»). **Confunde.**

22. **Láminas 68 y 69 · Casos 2 y 3.** En 68 la frase «Hay un valor distinto de raíz, contado dos veces por sus factores» no se entiende. En 69, x²−4x+5=(x−2)²+1 aparece sin desarrollo. **Propongo:** «Hay una sola raíz, x=2; se llama doble porque el factor (x−2) aparece dos veces»; desarrollar el cuadrado en una línea. **Confunde.**

23. **Lámina 70 · «Para tener en cuenta: real no significa racional».** Escrita para matemáticos: ℚ sin leer, «solo bajo coeficientes racionales…», raíz doble irracional. Un alumno que parte de cero no sabe qué pregunta contesta esta lámina. **Propongo:** dejar solo el ejemplo x²=2 con su decimal (√2≈1,41) y la frase «la respuesta exacta es √2»; lo demás, fuera o a un anexo. **Confunde.**

24. **Láminas 71–76 · números complejos.** Se presentan en dos láminas con lenguaje de especialista («construcción del cuerpo complejo», «producto nulo complejo excluye otros valores», «conjugadas») y sin un solo ejemplo con números antes del Ejercicio B. La factorización u²+d=(u−is)(u+is) de la 73 se afirma sin desarrollarla. **Propongo:** un ejemplo numérico antes (x²=−9: (3i)²=9·i²=−9, luego x=3i o x=−3i) y quitar las frases de especialista. **Confunde.**

25. **Láminas 80 (paso 10), 84 (paso 22), 94 (paso 6), 95 (paso 10) · dos operaciones en un paso.** En 80 y 95 se separa el ± y se suman los numeradores a la vez (no se ve 7+5 ni 7−5; ni −6+8 ni −6−8). En 84, «1/2−7/2» pasa directo a −3 (falta −6/2). En 94, 36−(−28) pasa directo a 64 (falta 36+28). **Propongo:** una línea más en cada uno. **Confunde.**

26. **Lámina 89 · Ejercicio B, paso 10.** La comprobación se hace «en la forma equivalente (x+1)²+4=0», que no se había escrito antes (se tenía (x+1)²=−4) y no es la ecuación original; además −1±2i+1=±2i se hace sin mostrarlo, otra vez con las dos soluciones juntas. **Propongo:** escribir primero de dónde sale (x+1)²+4=0 (sumar 4 en ambos miembros) y comprobar cada solución por separado. **Confunde.**

27. **Lámina 92 · Ejercicio C «tocar el suelo».** El enunciado no dice qué cosa se mueve («Un modelo da h(t)=…»): no hay objeto ni situación. La explicación «no deducimos aquí una ley física» no ayuda al alumno. h(t) no se lee. (Unidades, descarte de t=−1 por t≥0, comprobación y respuesta en frase «Llega al suelo a los 7 s»: bien.) **Propongo:** «Se lanza una pelota desde 7 m de altura. Su altura, en metros, a los t segundos es…». **Confunde.**

28. **Lámina 104 · «De la identidad al vértice · 4».** De x+b/(2a) a x−h hay un cambio de signo que no se muestra (x+b/(2a)=x−(−b/(2a))). **Propongo:** escribir esa línea. **Confunde.**

29. **Lámina 105 · «Por qué ese punto es el extremo».** El paso 2 salta de (x−h)²≥0 a f(x)≥k: multiplicar por a y sumar k se comentan en la explicación, no se hacen (C4). Sin figura: no se ve el punto más bajo. «No necesitamos derivadas» sobra. **Propongo:** tres líneas (≥0; por a; más k) con una parábola que abre hacia arriba y otra hacia abajo al lado. **Confunde.**

30. **Láminas 106–107 · «Por qué hay un eje de simetría».** El álgebra habla de h, d, h+d y h−d, y en la figura no hay nada de eso: no se marca d ni se ven dos alturas iguales. El ejemplo dibujado (x²−5x+6, V=(5/2,−1/4)) no se conecta con las letras. Los rótulos «V=(5/2,−1/4)» y «x=5/2» son diminutos (ver 37). **Propongo:** marcar en la figura h=5/2, d=1/2, los puntos h−d=2 y h+d=3 y sus alturas iguales (0), y otra pareja (d=3/2: x=1 y x=4, altura 2). **Confunde.**

31. **Láminas 108–109 · «Relacionar cortes y altura del vértice».** Sin figura. El pie «Positivo: dos cortes; cero: un contacto; negativo: ningún corte real» no dice qué cosa es positiva (−k/a). «Usamos la simetría de la igualdad» es lenguaje de especialista. **Propongo:** «Si −k/a es positivo…»; «escribimos la igualdad al revés»; tres parábolas pequeñas, una por caso. **Confunde.**

32. **Láminas 112–117 · Ejercicio A «Leer y resolver desde el vértice».** (a) La ecuación es −(x−1)²+4=0 y la curva dice y=−x²+2x+3: no se muestra que son la misma cosa. (b) El enunciado pide «reconoce vértice» y la solución no lo hace paso a paso: V=(1,4) aparece solo al final (no se lee a=−1, h=1, k=4). (c) La respuesta final no es una frase y queda encimada (ver 38). **Propongo:** rotular la curva con la misma forma del enunciado, y un paso «comparamos con a(x−h)²+k: a=−1, h=1, k=4». **Confunde.**

33. **Láminas 121–131 · Ejercicio C «un jardín».** (a) La figura de la 121 ya trae «10−x» en los lados antes de deducirlo (se deduce en 122, paso 5). (b) «Encuentra sus lados positivos» está mal dicho (son las medidas las positivas). (c) Lámina 126, paso 13: «distribuimos el factor y calculamos los signos» son dos cosas. (d) La respuesta «Lados: 3 m y 7 m» no es una frase completa. Bien: aquí las dos soluciones sirven y se dice por qué («mismo rectángulo con lados intercambiados»); la gráfica con (3,21) y (7,21) ayuda. **Propongo:** figura inicial con x y L; cambiar a 10−x después del paso 5; «Respuesta: el jardín mide 3 m por 7 m». **Confunde.**

34. **Láminas 132–134 · valor absoluto y «Errores que ahora puedes detectar».** El valor absoluto aparece al final, después de los ejercicios, sin relación con lo anterior, sin ejemplo con números (√((−3)²)=√9=3=|−3|) y sin recta numérica. La 134 se titula «Errores…» y no dice cuáles son los errores (escribir √(u²)=u; partir mal la fracción de la fórmula). No hay ejercicio que use esto. **Propongo:** llevarlo junto al «cuadrado aislado» (sección 1) con ejemplo y recta numérica, o quitarlo; en 134 escribir el error tachado al lado de lo correcto. **Confunde.**

35. **Lámina 3 · «Fundamentos que usaremos».** La primera lámina de contenido habla de ℝ «como marco de trabajo», de √k≥0 con (k≥0) y de «no confundimos axiomas con teoremas». Para quien parte de cero es una pared antes de empezar. **Propongo:** dejarla en «Usaremos sin demostrar: las reglas de los números reales, que √k es el número no negativo cuyo cuadrado es k (ejemplo: √9=3), y el área del rectángulo». **Confunde.**

### C. Menores (9)

36. **Las 136 láminas · pie.** El pie dice «EC01 · REV02 · Pendiente de APR» y la pieza es REV03. Dos versiones no pueden llevar el mismo rótulo (Parte 4). **Propongo:** corregir a REV03. **Menor** (pero es dato de control).

37. **Láminas apretadas o con letra pequeña tras la fusión.** Cuatro pasos por lámina, explicación en letra chica: 21, 22, 62, 72, 102, 106. Fracciones que casi no se leen: 62 (paso 4), 75 (pasos 5 y 6), 78 (paso 6), 79, 94 (pasos 7 y 8), 95, 101 (paso 3), 102 (pasos 4 y 5), 103 (paso 9, fracción dentro de fracción: ilegible), 109 (paso 4). Líneas largas reducidas: 43 (pasos 7 y 9), 51 (paso 8), 113 (paso 6). Tres pasos con explicación reducida: 121, 130, 131. Pie en letra muy pequeña: 70. Conjunto solución diminuto: 84. En 64 las fracciones son pequeñas habiendo media lámina libre. **Propongo:** máximo tres pasos por lámina cuando hay fracciones, y fracciones en tamaño de exhibición. **Menor** (en 103 y 106 llega a «confunde»).

38. **Respuestas finales encimadas con la frase del pie.** 91 («x=−1+2i o x=−1−2i»), 99 («Llega al suelo a los 7 s»), 117 («V=(1,4), cortes…»), 120 («x∈{−√2, √2}»), 131 («Lados: 3 m y 7 m»): la respuesta queda pegada al borde de la figura y a la línea gris de abajo, sin aire. **Propongo:** recuadro propio «Respuesta» con espacio. **Menor.**

39. **Láminas casi vacías.** Con un solo paso y media lámina libre: 23, 29, 36, 52, 67, 73, 76, 104, 107. Con dos pasos y hueco: 39, 45, 60, 84. Además 54–57 (dos pasos cada una con el centro vacío) y 135. Contrasta con las apretadas del punto 37: conviene repartir (p. ej. pasar un paso de 22 a 23, de 102 a 104). **Menor.**

40. **Lámina 110 · «Raíces y vértice en una misma curva».** En PowerPoint es un GIF (31 cuadros, 12,6 s) que el alumno no puede detener ni avanzar paso a paso; en el PDF y en la imagen la lámina queda con los ejes vacíos y el «Registro de valores» en blanco. El último cuadro es bueno (cinco puntos con su cuenta, V=(2,−1), «y=0: x=1 o x=3»), pero el registro está en letra pequeña. «Otro ejemplo» no dice respecto de cuál. **Propongo:** que la versión fija muestre el último cuadro, o repartir los cinco puntos en pasos con clic. **Menor.**

41. **Notas del orador desfasadas.** Las notas siguen el reparto de la versión anterior: en 21 traen 2 pasos y la lámina tiene 4; en 31–36, 78–84 y 94–99 las notas van uno o varios pasos atrás de lo que se ve. Si el HTML o el presentador se apoyan en ellas, dirán otra cosa que la lámina. **Menor.**

42. **Lámina 12 · título y vocabulario.** «Ecuación y curva hacen preguntas distintas» y «la función asigna una altura» usan una imagen en vez del término (valor de y). Como «altura» se usa en toda la pieza, basta decir una vez «altura = valor de y, la ordenada». **Menor.**

43. **Ejes con pocas marcas.** 85 (eje y: solo 5 y 10), 92 (solo 10; el punto (3,16) no tiene marca en el eje), 118 (solo 5), 123 (solo 20). Los ejes sí tienen nombre (x, y) y, en los problemas, unidades (h (m), t (s), A (m²), x (m)): bien. **Menor.**

44. **Detalles de redacción.** 36: «no elegimos solo la raíz mayor» no viene al caso. 64: «especialmente si a<0» sobra. 60: «Todos los pasos son reversibles porque a≠0…» es para matemáticos. 111: «un método que muestre la estructura» es vago. 135: «Referencias… en las notas»: el alumno no ve las fuentes. No encontré faltas de ortografía. **Menor.**

### Comprobaciones pedidas que salieron bien
- Crédito «creado por Óscar Morales León con asistencia IA»: presente en las 136 láminas.
- Última lámina (136): «Fin» y «Muchas gracias». Bien.
- Las explicaciones bajo los despejes simples corresponden a lo que cambió en la fórmula (restar en ambos miembros, cancelar opuestos, calcular la potencia, calcular el producto); las excepciones están en los puntos 10, 13, 15, 25, 26 y 33.
- Cada sección cierra con ejercicios A, B y C, y el C es de la vida cotidiana con datos y unidades.
- Las figuras de áreas del cuadrado completado (47–53) y las gráficas con cortes ayudan; lo que falta está en los puntos 17, 21 y 30.

## Fuera de mi papel, pero lo vi
- **Fórmulas como imagen.** Con python-pptx, todas las fórmulas del `.pptx` son formas de tipo imagen (no hay ninguna ecuación editable en el archivo). La Parte 4 exige «fórmulas como ecuaciones editables, nunca como imagen» y lo pone como motivo de rechazo inmediato n.º 5. Corresponde confirmarlo a quien revise la editabilidad.
- No aparece el logotipo de Oscar Academy (pregunta 22; no bloquea según el régimen del 1-dic).

## Lo que no pude revisar
- El movimiento y el ritmo del GIF de la lámina 110 (solo vi tres cuadros fijos) y si en PowerPoint los pasos entran con clic.
- La exactitud de las cuentas: no las rehice por código (es tarea de R1). Leyendo como alumno no vi ningún resultado que no calzara.
- La versión HTML y la vista en teléfono (no me las entregaron).
- Las fuentes (están solo en las notas; no las abrí).
- Si las fórmulas-imagen tienen detrás una fuente LaTeX entregada aparte.

## Veredicto
**Vuelve a producción.** 44 defectos: 4 bloquean al alumno, 31 confunden, 9 menores.

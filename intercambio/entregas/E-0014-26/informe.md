ENTREGA E-0014-26 · de ChatGPT · 2026-12-03 12:18 UTC

Responde al pedido: P-0014 · pieza 26 · «De la sumatoria a la integral» v4. Rol de revisión fijado por P-0010.

## Qué hice

Leí las 21 láminas autorizadas, incluidos los números de tablas y figuras, y rehíce los cálculos a mano y con aritmética exacta por código.
Contrasté integral de Riemann, teorema del valor medio, Barrow y volumen por secciones con dos fuentes académicas por tema.
Informo defectos y mapa O10; no modifiqué la pieza. Esta entrega es una revisión cruzada, no acredita tres revisiones por tres agentes.

## Resultado

**Dictamen: vuelve a producción.** Hay tres discrepancias literales relacionadas con redondeo, agrupadas en D1; además falta acotar la interpretación de área y completar la presentación didáctica. La identidad telescópica, la aplicación del TVM y Barrow bajo sus hipótesis, y el volumen del cono son correctos. No se debe confundir la falsedad de las igualdades decimales con un fallo de esas fórmulas exactas.

Archivos en `intercambio/entregas/E-0014-26/`: `informe.md`, `recalcular.py`, `cuentas.json`, `O10.md`, `insumos.json`.

## Control

«No» por falta de acceso técnico significa no comprobado; no demuestra que el original privado carezca de esa prestación. El pedido autoriza JPG y excluye subir PPTX. O11 permite las imágenes de fórmulas antiguas y no exige rehacerlas solo por su formato.

|N.º|Respuesta|Evidencia|
|---|---|---|
|1|no|80 comprobaciones, 77 coinciden, 3 desacuerdos literales en L8/12; D1. Resultados exactos de ejemplos coinciden.|
|2|no|L10 tiene continuidad/derivabilidad y L17 continuidad de f; faltan hipótesis comunes completas, f≥0 para área geométrica y r,h>0 en L20; D2.|
|3|no aplica|No se define una sucesión por recurrencia; la partición y la suma telescópica no son recurrencias.|
|4|no|L10 presenta el TVM y L15 integrabilidad por continuidad, pero no avisan expresamente que se usan sin demostrar; L20 usa integración por secciones; D4.|
|5|no|L8/12 no desarrolla el origen de cada valor c_i y de cada peldaño; L15 introduce norma de partición sin definir; D3/D4.|
|6|no|L8,12,18–20 agrupan sustituciones, potencias y operaciones; D4. L11 sí nombra la multiplicación por ancho.|
|7|no|L11 conserva el despeje correcto; L18–20 omiten renglones intermedios de evaluación y simplificación; D4.|
|8|no|L4–15 construye bien el argumento, pero faltan condiciones de área, desarrollo de números y fundamento explícito de integración por secciones; D2/D4.|
|9|sí|L1–2 anuncia destino y método: telescópica, diferencias, TVM y límite; L13–15 lo ejecuta. No se exige inventar otra prueba distinta.|
|10|no|L3 explica las partes de sigma; faltan lecturas completas de la suma, prima, integral y norma de partición; D3.|
|11|no|L4–5 explica el camino y L12 distingue gráficas superior/inferior, pero no hay reproducción para comprobar guía y lectura en cada estado; D5.|
|12|no|L15 no representa la norma de partición; L20 no marca todas las cotas del espesor sobre el eje; D3/D5. Conservar figuras de secante/tangente y pares de curvas.|
|13|no|L7–12 relaciona F y f, pero L14 la gráfica de rectángulos no identifica los c_i del TVM ni contrasta visualmente ambos criterios de muestreo de la tabla; D5.|
|14|no|JPG final no permite comprobar un clic por paso ni permanencia de pasos anteriores. No se afirma que falte animación en el PPTX.|
|15|no|Movimiento y tiempo de lectura no observables en JPG.|
|16|no|L16 muestra tira con dx en eje y cuerpo; L20 muestra disco con grosor rotulado, pero falta su cota sobre el eje x; D5.|
|17|no|L20 sitúa el eje x en el eje del cono y usa trazo de eje, pero no se ve flecha curva del sentido de giro; D5.|
|18|no|L7–10 tiene puntos y proyecciones útiles; L20 debe completar coordenadas/cotas del disco y del espesor; D5. No se certifican rótulos durante movimiento.|
|19|no|Fracciones centrales dibujadas; L8/12/18 y varios textos usan expresiones lineales con barra y superíndices textuales; E1 pide fórmulas dibujadas también en títulos y lecturas; D5. Esto no impugna O11.|
|20|sí|L2–20 usa tarjetas y fondos burdeo/gris/rosado con una idea por bloque; no presenta largos bloques continuos.|
|21|no|L18–20 trae ejemplos resueltos, no bloque de ejercicios A/B/C con pista y solución; D6.|
|22|no|L2–20 incluye crédito literal K7 y número de página; no se ve código/versión/estado de copia. L1/21 no repite crédito; D7. Logotipo no comprobado, pendiente no bloqueante.|
|23|no|No hay lista de fuentes en las 21 láminas. Esta ficha sí documenta fuentes realmente abiertas; pendiente no bloqueante.|
|24|no|La presentación no declara límites de comprobación; esta ficha sí los declara. Pendiente no bloqueante.|
|25|no|TVM y Barrow concuerdan con OpenStax/Lamar; L15 contiene definición por límite correcta pero omite definir P y su norma; L16 sustituye parte de la lectura por «infinitamente pequeño»; D3.|
|26|no|En primer uso no se leen completos ∫, F′, Δx_i, c_i, ∈ ni la norma de P; D3. Sigma sí tiene introducción útil en L3.|
|27|sí|L7–16 ilustra el argumento general con curvas no lineales; L19 usa recta para un ejemplo específico de trapecio, no como sustituto del caso general.|
|28|no|JPG de 640×361 no permite ensayo HTML 820/390 px, ancho de gráfico y tipografía exigidos. Hay figuras laterales pequeñas; futura adaptación debe poner lecturas debajo; D5.|
|P1|no|Sin original privado no se comprueban textos/cajas/figuras editables; fórmulas antiguas como imágenes permitidas por O11.|
|P2|no|Fuente de fórmulas no recibida para cotejo; el código del revisor no la sustituye.|
|P3|no|L21 se titula «Conclusión» y resume la prueba; no dice «Fin» y «Muchas gracias»; D7.|
|P4|no|Sin HTML y PPTX no se comprueba equivalencia por lámina y por paso. No se solicitan originales excluidos por el pedido.|

## Defectos numerados

1. **L7–8,12,14 · error matemático (igualdad exacta frente a aproximación; L8/12) y confunde (tablas redondeadas).** Qué dice: L8 «F(2) − F(0) = 8/3 − 0 = 2,667», y suma de peldaños «2,667» con filas 0,042; 0,292; 0,792; 1,542. L12 «área = 3,083 × 0,5 = 1,542». Qué debería verse: conservar valores exactos y escribir aproximación donde corresponda. 8/3 = 2,666… ≈ 2,667; las cuatro cifras impresas suman **2,668**, no 2,667. El cuarto producto impreso vale **1,5415**, que se aproxima a 1,542; no es igual a él. Para cálculo exacto los peldaños son 1/24,7/24,19/24,37/24; su suma es 64/24=8/3. El cuarto rectángulo tiene altura 37/12 y ancho 1/2: área 37/24. La tabla puede mostrar estas fracciones y una columna de aproximaciones explícita; si hay lectura numérica con datos redondeados, aplicar C10 (dos decimales primero y cuenta con esos datos) y distinguirla de la identidad exacta. Marcar «≈» o «valores aproximados» en rótulos y tablas de L7/8/12/14. Los valores de la tabla derecha de L14 están bien redondeados; no son errores de integración. Por qué: B5/B6/C10, control 1. La resta impresa del tercer tramo 1,125−0,333=0,792 sí es correcta; no mezclarla con el total incompatible.

2. **L7–17,20–21 · error matemático si «área de un rectángulo» se afirma para f arbitraria; paso faltante en hipótesis.** Qué dice: L11 «El peldaño mide lo mismo que el área de un rectángulo bajo la curva de f», y L21 «Cada diferencia de F es un rectángulo f(c_i)·Δx». Qué debería decir/mostrar: bajo f≥0 estos productos son áreas geométricas; en general son contribuciones con signo. Contraejemplo: F(x)=−x, f(x)=−1 en [0,1] satisface las hipótesis de TVM/Barrow: F(1)−F(0)=−1, mientras el área geométrica del rectángulo es 1. Mantener la identidad algebraica y aclarar ese alcance junto al dibujo; no imponer f≥0 al teorema de Barrow. Declarar desde la prueba: a<b reales, n entero ≥1, P={a=x_0<…<x_n=b}; F continua en [a,b], derivable en (a,b), F′=f allí; para el paso de Riemann usar f continua en [a,b]. Cada c_i está en (x_(i−1),x_i) y se escoge por el TVM, no cualquier punto. L10/L15/L17 ya expresan parte de estas hipótesis: reunirlas y conservarlas. L14 ya distingue esos c_i del extremo derecho: mantenerlo y no llamarlos «puntos medios» aritméticos. En L20 declarar r>0,h>0 y 0≤x≤h para el cono no degenerado. Por qué: B2/D10 y controles 2/8; las fórmulas exactas son correctas con estas condiciones.

3. **L2–3,6–17 · confunde.** Qué dice: sigma se explica por partes; aparecen prima, subíndices, Δx_i, integral y límite con norma de P; L16 llama dx «de pequeño a infinitamente pequeño». Qué debería verse: lectura completa de cada fórmula antes de usarla; «a sub i», «efe prima de ce sub i», «delta equis sub i», «integral desde a hasta b de efe de equis respecto de equis». Definir P y \(\|P\|=\max_{1\le i\le n}(x_i-x_{i-1})\), lectura «norma de la partición: el mayor ancho», con un tramo resaltado. El límite es al tender ese ancho máximo a cero, con número de subintervalos variable y todas las elecciones de puntos dando el mismo valor. L15 ya afirma correctamente independencia y existencia para f continua. L16 debe presentar dx como notación del proceso de integración, con la tira de ancho Δx antes del límite, sin hacer de dx un número real positivo «infinitamente pequeño» ni identificar las flechas de su tabla con igualdades entre símbolos. Explicar que los c_i cambian al refinar P; no son una constante que se transforma literalmente en x. Por qué: D6/D13/E8 y controles 5/10/25/26. La prueba por límite de L15 se conserva, no se reemplaza por una metáfora.

4. **L3,8–12,14–15,18–20 · paso faltante.** Qué dice: cuentas y demostración condensadas. Qué debería verse:
   - L3: 1+4+9+16→5+9+16→14+16→30. L8: calcular F(0), F(1/2)=(1/2)³/3=1/24, F(1)=1/3, F(3/2)=9/8 y F(2)=8/3; desarrollar cada resta y después sumar, una operación por clic.
   - L10: enunciado formal del TVM antes de la ilustración y aviso explícito «se usa aquí sin demostrar» o una prueba por Rolle. La traslación dibujada ayuda a verlo, pero no es por sí sola demostración general. L11 ya multiplica por el ancho no nulo: conservar ese paso y explicar Δx_i=x_i−x_(i−1)>0.
   - L12: para extremos u,v, (F(v)−F(u))/(v−u)=(v³−u³)/(3(v−u))=(v²+uv+u²)/3; de c_i² igual a esa pendiente se toma la raíz positiva en estos cuatro intervalos. Mostrar c_1=√(1/12),c_2=√(7/12),c_3=√(19/12),c_4=√(37/12), y comprobar pertenencia a cada intervalo antes del producto. La tabla actual da c_i y alturas sin explicar su cálculo.
   - L14: escribir Δx=2/n y x_i=2i/n; calcular una fila de extremos derechos antes de presentar las cuatro. No exigir una fórmula de suma de cuadrados sin prueba o aviso. L15: avisar el resultado usado sin demostrar «la continuidad en intervalo cerrado garantiza integrabilidad y el mismo límite para toda elección de puntos». L13–15 es un argumento válido que depende de ese resultado y del TVM; no llamarlo circular.
   - L18/19: sustituir cada extremo en renglón propio, evaluar potencia, dividir y finalmente restar; en trapecio 2+6→8, 8·2→16, 16/2→8. L20: justificar por semejanza la proporción **y/r=x/h**, de donde y=rx/h; después sección A(x)=πy², suma de volúmenes aproximados y límite. Desarrollar (rx/h)², extracción de constante, [x³/3]_0^h=(h³/3)−0, y h³/h²=h por separado. Avisar que el teorema de volumen por secciones y área del disco se usan sin demostrar si no se incluyen sus pruebas.
   Por qué: B3/C1–C5/D1, controles 4–8. Son desarrollos que faltan; los resultados finales 8/3,8 y πr²h/3 coinciden.

5. **L7–20 · confunde.** Qué muestra: curvas, secante y tangente útiles y generalmente concordantes, pero pequeñas en paneles laterales; L14 mezcla en tabla dos muestreos sin compararlos sobre las figuras. Qué debería verse: marcar c_i y altura f(c_i) en los cuatro rectángulos de L12/14, con la proyección correspondiente; comparar en estados distintos c_i del TVM y extremos derechos. En L14 el gráfico con n=16 tiene rectángulos a alturas intermedias, pero el JPG no permite certificar la posición exacta de cada muestra. En L20 conservar el disco con su radio y grosor ya rotulados y añadir cota de dx sobre el eje x, proyecciones de x y x+Δx antes del límite, y flecha curva de giro alrededor de x. El trazo del eje ya es diferenciado; no se pide cambiarlo por una línea continua. Usar fórmulas dibujadas también en las lecturas que ahora dicen F(x)=x³/3 o f(x)=x² en texto lineal. Para HTML ensayar todo ancho, registro debajo y tamaños H17 a 820/390 px; no deducir medidas HTML desde un JPG. Probar todas las etapas reales para retención, ritmo y rótulos. Por qué: F7/F8/H1/H3/H6/H17, controles 11–19/28. No se reporta ausencia de animaciones: no se pudieron reproducir.

6. **L18–20 · paso faltante.** Qué dice: tres aplicaciones explicadas por el profesor. Qué debería verse: bloque A/B/C de ejercicios distintos, cada uno con enunciado, pista y solución por operaciones; el C con situación cotidiana concreta, datos y unidades. El cono simbólico puede servir de base a un problema de capacidad, pero todavía no aporta ese contexto ni valores. Por qué: L1/L3, control 21. No se afirma que falten ejemplos; falta la práctica exigida.

7. **L1–21 · menor; cierre obligatorio faltante.** Qué muestra: crédito literal correcto en L2–20, sin código/versión/estado visible; portada y conclusión sin el crédito completo. L21 cierra con «Conclusión». Qué debería verse: conservar K7 y ponerlo también en cierre/portada; identificar código, v4 y estado real de la copia. Terminar con «Fin» y «Muchas gracias» sin borrar el resumen existente. Logotipo oficial queda pendiente general no bloqueante; no redibujarlo. Por qué: K7/K8/O7 y control P3. No inventar una aprobación ni usar la presentación para publicar.

8. **O10.md · menor.** Tres parejas candidatas 4–5,7–8,9–10 permiten estimar **21→18**. Conservar figuras, cada operación y todas las explicaciones; letra nunca bajo 80 % original y solo reducir donde se ahorra. La cabida y los clics no se verifican desde JPG, y D1–D6 pueden aumentar la cuenta final. No se ejecutó fusión ni se impone 18 como meta obligatoria.

## Cuentas rehechas

**80 comprobaciones: 77 coinciden y 3 no coinciden literalmente (D1).** Incluyen cuentas exactas, redondeos, restricciones de los c_i y dos comprobaciones adicionales del contraejemplo de área; no son 80 ejercicios diferentes. `cuentas.json` conserva cada entrada, lámina y resultado, incluidos los desacuerdos.

Recálculo manual independiente:

- L3: cuadrados 1,4,9,16; suma 30. L4–6: diferencias 3,4,5,6, suma18=20−2; todos los interiores se cancelan, dejando b_n−b_0 para n≥1.
- L7–8: valores de F en 0,1/2,1,3/2,2: 0,1/24,1/3,9/8,8/3. Diferencias: 1/24,(8−1)/24,(27−8)/24,(64−27)/24; total64/24. Los cuatro redondeos a milésimas son correctos por separado; su suma impresa no coincide con el total exacto redondeado.
- L9–13: ancho positivo permite multiplicar el TVM; F′=f da el producto y al sumar se cancela todo salvo F(b)−F(a). Para cúbica: pendiente de cada tramo (u²+uv+v²)/3 y c_i su raíz positiva; alturas 1/12,7/12,19/12,37/12; productos con 1/2 dan los peldaños exactos. Los c_i no son los puntos medios aritméticos.
- L14: suma derecha R_n=(8/n³)Σi²=8/3+4/n+4/(3n²). n=2,4,8,16 da exactamente 5,15/4,51/16,187/64: a milésimas 5,000;3,750;3,188;2,922. Cada suma con los c_i del TVM da exactamente8/3; no cualquier suma de rectángulos. El límite de R_n es8/3. La identidad general por TVM no se deduce solo de estos ensayos.
- L18: F′=x² y F(2)−F(0)=8/3. L19: F′=2x, F(3)−F(1)=9−1=8; trapecio (2+6)·(3−1)/2=8.
- L20: semejanza y/r=x/h; A(x)=πr²x²/h²; volumen (πr²/h²)·[x³/3]_0^h=πr²h/3 para r,h>0. L11/21 caso adicional f=−1 ilustra área geométrica1 frente a integral−1.

La definición general de integral, el TVM y el teorema de integración por secciones se contrastan matemáticamente y con fuentes; el programa no se presenta como demostración de esos teoremas.

## Fuentes leídas

Páginas abiertas y secciones efectivamente leídas el 3-dic-2026. No se usó RAG privado ni se copiaron imágenes/textos de terceros.

|Fuente|Sección y enlace exacto|Qué comparé|
|---|---|---|
|OpenStax, Calculus Volume 1|[5.2 The Definite Integral](https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral), Definition and Notation y Example5.7|L15: límite de sumas, independencia del muestreo y mayor ancho para particiones no uniformes; diferencia entre área e integral; ejemplo x².|
|Paul Dawkins, Lamar University|[5.6 Definition of the Definite Integral](https://tutorial.math.lamar.edu/Classes/CalcI/DefnofDefiniteIntegral.aspx), definición y Example1|Segunda fuente de suma de Riemann para función continua; interpretación con signo y construcción por intervalos.|
|OpenStax, Calculus Volume 1|[4.4 The Mean Value Theorem](https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem), Theorem4.5 y prueba|L9–11: continuidad en cerrado, derivabilidad en abierto, punto interior y pendientes iguales.|
|Paul Dawkins, Lamar University|[4.7 The Mean Value Theorem](https://tutorial.math.lamar.edu/Classes/CalcI/MeanValueTheorem.aspx), enunciado e interpretación geométrica|Segunda fuente del TVM; existencia no implica que el punto sea el punto medio aritmético ni lo determina por sí sola.|
|OpenStax, Calculus Volume 1|[5.3 The Fundamental Theorem of Calculus](https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus), Theorem5.5 y prueba|L13–17: telescópica + TVM + paso al límite; continuidad de f y F primitiva.|
|Paul Dawkins, Lamar University|[5.7 Computing Definite Integrals](https://tutorial.math.lamar.edu/Classes/CalcI/ComputingDefiniteIntegrals.aspx), Fundamental Theorem, PartII|Segunda fuente para evaluación en extremos con cualquier primitiva; L17–19.|
|OpenStax, Calculus Volume 1|[6.2 Determining Volumes by Slicing](https://openstax.org/books/calculus-volume-1/pages/6-2-determining-volumes-by-slicing), Volume and the Slicing Method, Checkpoint6.6 y Solids of Revolution|L20: integrar áreas de secciones; semejanza para el radio y fórmula del cono.|
|Paul Dawkins, Lamar University|[6.3 Volume With Rings](https://tutorial.math.lamar.edu/Classes/CalcI/VolumeWithRings.aspx), Volume Formulas for Solids of Revolution|Segunda fuente de V=∫A(x)dx y área de sección disco π·radio²; eje y corte perpendicular.|

## No pude comprobar

PPTX privado: editabilidad real, pasos por clic, permanencia de rótulos, ritmo y tamaños originales; HTML: equivalencia, teclado y adaptación a 820/390 px; fuente de fórmulas privada; cabida real de fusiones O10; copia en Mac; logotipo oficial. Son límites del insumo autorizado, no afirmaciones de defectos de archivos no vistos. No se pidió subir PPTX ni se tocó el sitio.

## Usado sin demostrar (y avisado en la pieza)

TVM, integrabilidad por continuidad y volumen como integral de áreas: identificados/aplicados en L10,15,20, pero sin aviso explícito de uso sin prueba. Se solicita ese aviso o desarrollo en D4. La pieza sí demuestra el paso telescópico y construye Barrow con esos apoyos. No se da por avisado lo que no dice expresamente.

## Dudas para Óscar

Ninguna que impida este informe. Las correcciones corresponden al productor; no se declara aprobación, no se fusiona producción y no se publica.

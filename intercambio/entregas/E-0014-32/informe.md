ENTREGA E-0014-32 · de ChatGPT · 2026-12-03 17:20 UTC

Responde al pedido: P-0014 · pieza32 · ED04 «Ecuaciones diferenciales de primer orden» REV01.

## Qué hice

Leí las53 láminas autorizadas y rehíce sus cuentas manualmente y con código exacto/simbólico.
Contrasté separación, primitivas, factor integrante, condiciones e intervalos con fuentes académicas realmente abiertas.
Entrego informe y estimación O10 sin corregir originales. No acredita tres revisiones independientes por tres agentes.

## Resultado

**Dictamen: vuelve a producción.**94 verificaciones,94 coinciden; no encontré resultados falsos en las cuentas revisadas. Conservar las restricciones y explicaciones correctas: no cancelar diferenciales como números, no perder equilibrios, no confundir tira finita con diferencial ni área rectangular con integral exacta, y no extender por fórmula una ecuación indefinida en0.

Archivos en `intercambio/entregas/E-0014-32/`: `informe.md`, `recalcular.py`, `cuentas.json`, `O10.md`, `insumos.json`.

## Control

«No» técnico significa no comprobado desde JPG, no ausencia demostrada en originales privados. P-0014 excluye subir PPTX; aplicar O11 a fórmulas antiguas.

|N.º|Respuesta|Evidencia|
|---|---|---|
|1|sí|94 comprobaciones coinciden; cuentas.json y desarrollo manual abajo. No certifica cada píxel o todos los teoremas.|
|2|sí|L4 intervalo abierto, L11 h continua/no nula, L15 ceros aparte, L17 y≠0, L25–27 frontera1, L29 a≠0, L30 P/Q continuas, L44–49 x>0 y original indefinida en0.|
|3|no aplica|Sucesión L27 por fórmula explícita, no algoritmo recurrente.|
|4|sí|L2/8/13/17/32/52 avisan TFC, continuidad, TVM, primitivas y reglas de derivación como prerrequisitos.|
|5|sí|Muestras/anchos L7/10/24/39, constantes L21/25/40/47 y factores L36/45 identificados; cuentas coinciden.|
|6|no|Operaciones agrupadas L13/18/19/21/24–27/34/38/40/47/48; D1.|
|7|no|Despejes y sustituciones correctos necesitan separar simplificaciones; D1.|
|8|sí|L11–15 justifica separación por cadena y TVM; L19 completa familia; L29–35 deriva y comprueba factor lineal con hipótesis; L49 distingue ecuaciones.|
|9|sí|L12/13 anuncia construir primitivas y derivada cero; L19 prueba sin dividir por y; L30 anuncia producto, L34 verificación por cociente.|
|10|no|Significados útiles, pero faltan lecturas iniciales de ∈,Σ,∫,máximo,subíndices,valor absoluto y límites; D3.|
|11|no|Guías y estados finales existen; no reproducible cada etapa desde JPG. Relación entre funciones auxiliares y figuras requiere ampliación; D2.|
|12|no|L19 W constante no aparece como función propia; L27 sucesión genérica sin puntos/proyecciones; D2.|
|13|no|Ejemplos principales concordantes; falta representación explícita de algunas auxiliares y secuencia L27; D2.|
|14|no|Clics, retención y una aparición por operación no comprobables desde JPG.|
|15|no|Movimiento, pausas y ritmo no comprobados.|
|16|no|Tiras finitas Δx/Δy sí dibujadas y correctamente diferenciadas de dx/dy; transición dinámica del límite y rotulación final no comprobables. No se marca un error matemático de igualdad Δx=dx que la pieza expresamente niega.|
|17|no aplica|No hay rotaciones ni eje de giro.|
|18|no|L7/10/24/39/46 tienen tiras,alturas y anchos; rótulos pequeños y proyecciones de sucesión pendientes; D2.|
|19|sí|Fórmulas compuestas visualmente sin LaTeX crudo, fracciones y exponentes principales bien escritos. Edición aparte P1.|
|20|sí|Pasos numerados de colores, tarjetas y lecturas en recuadros, sin grandes bloques corridos.|
|21|no|Casos resueltos no equivalen a práctica A/B/C con pista, solución y C cotidiano; D4.|
|22|no|ED04/REV01/Pendiente de APR presentes; crédito distinto del literal K7. Logo oficial no verificado, no bloqueante; D6.|
|23|no|L52 nombra obras/secciones, notas privadas no disponibles; enlaces abiertos en esta ficha. Pendiente no bloqueante.|
|24|sí|L2 no agota métodos; L8 signo de integral; L15 no resuelve todos los empalmes; L29/49 limita equivalencia; L50 separa factores de exactas.|
|25|sí|Separación y forma lineal contrastadas con dos fuentes académicas cada una: OpenStax y Lamar.|
|26|no|No todos los símbolos se leen al primer uso. μ sí se lee «mu» en L30; no pedirlo como ausente; D3.|
|27|sí|Familias exponenciales/racional ilustran conceptos; g=2x es ejemplo explícito de integrando lineal, no reemplazo universal de curva genérica.|
|28|no|Figuras en paneles pequeños; sin HTML no se mide H17 a820/390px ni lectura debajo a ancho completo; D2.|
|P1|no|Edición de textos/cajas/figuras no verificable; O11 admite fórmulas antiguas como imagen.|
|P2|no|Fuente privada de fórmulas no recibida; recálculo del revisor no la sustituye.|
|P3|sí|L53 dice «Fin» y «Muchas gracias».|
|P4|no|Equivalencia por lámina/paso entre HTML y PPTX no comprobable con JPG.|

## Defectos numerados

1. **L12–19/21/24–27/31–38/40/41/45–48 · paso faltante.** Qué dice: operaciones válidas agrupadas por línea. Qué debería verse: una operación nombrada por aparición, conservando las anteriores. L13 separar aplicación de cadena, sustitución de H', de y'/h y de G', resta y consecuencia del TVM. L14 desarrollar la comprobación inversa: derivar composición, sustituir H'=1/h y G'=g, multiplicar por h(y)≠0, concluir y'=gh. No cancelar dy/dx como fracción: la pieza ya lo evita.
   L17 separar uso de primitivas y diferencia constante. L18 recuperar y=+e^Ce^(x²) o y=−e^Ce^(x²), definir A de signo constante y añadir A0 por separado. L19 desdoblar producto, factorización, sustitución, cancelación y regreso a y; la completitud ya está probada, no pedir otra familia. L21 calcular0²,e⁰ y A·1 antes de A2.
   L24 derivar −y⁻¹ con coeficiente y potencia, luego multiplicar ambos miembros de−1/y=x+C por y; L25 sustituir x0,y1, calcular−1/1 y despejarC−1. L26 derivada de(1−x)⁻¹: coeficiente−1 y derivada interna−1 antes de producto positivo. L27 sustituir x_n, operar doble paréntesis, obtener1/n, recíproco y límite por separado.
   L31 separar cadena de sustitución A'=P. L32 derivar diferencia antes de TVM. L34 mostrar reemplazos B'=μQ y μ'=Pμ y simplificar cada cociente antes de reconocer y. L35 restar B(x0) en ambos miembros y dividir por μ(x)>0 en líneas separadas. L38 dividir cada término por e^(2x), cancelar exponentes y escribir C e^(−2x); no cambiar C por otro valor arbitrario en esa división. L40 evaluar e⁰, restar2 y comprobar1. L41 separar suma y cancelación exponencial. L45 aplicar ln/exponencial con x>0, luego multiplicar todos los términos; L46 evaluar derivada de x³/3 por separado; L47 separar sustitución1, suma de fracciones y despeje2/3; L48 mostrar los dos términos recíprocos antes de cancelar. Por qué:C1–C4. No son resultados falsos.

2. **L3–51, especialmente L6–14/19/27/31–35/39 · confunde.** Qué muestra: familias y tiras concordantes, pero laterales pequeñas, auxiliares solo en texto y curvas de familia rotuladas únicamente por A/C en varias láminas. Qué debería verse: ampliar gráficos y rótulos conservando paleta; identificar cada curva también con fórmula, no solo «A=1». L19 añadir gráfica de W=e^(−x²)y=A como horizontal y correspondencia con familia; L31–35 relacionar explícitamente A,μ,B y solución, además del integrando μQ que ya está dibujado. No sustituir el dibujo existente de tiras.
   L27 marcar x1=0,u1=1; x2=1/2,u2=2; x3=2/3,u3=3, proyecciones y punto genérico(x_n,n) acercándose a1; la prueba general ya escrita se conserva. L28 muestra valores correctos2/4/8, pero añadir guías a los ejes y coordenadas completas para lectura sin deducción. L7/10/24 ya tienen anchura/altura y distinguen rectángulo de área exacta; L9 advierte que para la recta las sumas centrales valen1 incluso antes del límite: **no corregir esa igualdad válida como error**. L39 muestra cuatro aportes de ancho1/8 y muestras1/8,3/8,5/8,7/8: no presentarlos como una partición completa de[0,1]. La pieza no los llama integral total; mantener ese matiz.
   En HTML verificar lienzo de ancho completo y lecturas debajo, rótulos/tamaño H17 a820/390px. En reproducción comprobar paso finito→límite sin igualar Δx finito a dx; el texto ya hace esa distinción. No estimar tipografía original desde píxeles JPG ni declarar inexistente animación privada. Por qué:F7/F8/H6/H14/H17/I1/I7.

3. **L2–53 · confunde.** Qué dice: define variables,primitivas,intervalos y μ, pero faltan lecturas de signos desde primer uso. Qué debería verse: «pertenece al intervalo», «sumatoria de i igual uno hasta ene», «integral de… respecto de…», «máximo de los anchos tiende a cero», «valor absoluto de ye», «ye sub jota», «tiende a uno por la izquierda», «intervalo abierto de menos infinito a uno». Distinguir A constante de separación y A(x) primitiva como ya hace L31. μ sí tiene lectura correcta en L30; conservarla. Por qué:D6/26.

4. **L1–53 · paso faltante.** Qué muestra: ejemplos matemáticos resueltos, sin práctica A/B/C. Qué debería verse: tres ejercicios con enunciado,pista y solución por operaciones, C cotidiano con datos,unidades e hipótesis. Mantener la validez de los casos matemáticos adimensionales: un contexto cotidiano adicional no obliga a inventar interpretación física de cada fórmula. Por qué:L1/L3, control21.

5. **O10 · menor.**53→45 mediante ocho parejas candidatas del mapa adjunto. No se fusionó ni se recortaron pasos; cabida,retención y letra≥80% requieren original. Las mejoras anteriores pueden aumentar el total definitivo.

6. **L1–53 · menor.** Crédito visible «creado por Óscar Morales León con asistencia IA» no coincide con K7 «Creado por Oscar Morales León asistido por IA.». Código/versión/estado ya están. Logo oficial no comprobado, no bloqueante. Conservar L53; no inventar ausencia de cierre.

## Cuentas rehechas

**94 verificaciones,94 coinciden.**Incluye identidades, puntos y contrastes suplementarios de área exacta; no94 ejercicios independientes. Código comprueba identidades con condiciones declaradas, no prueba por muestreo teoremas generales.

Recálculo manual independiente:

- L6–10:g=2x,xi1/2,Δx1/4 da altura1 y rectángulo1/4 en[1/2,3/4]. Integral exacta ahí=9/16−1/4=5/16, diferente. En[0,1], sumas centrales con n2,4,8 valen exactamente1 para esta recta, como la pieza aclara. Para1/y en[3/2,7/4], muestra izquierda3/2 tiene altura2/3, rectángulo1/6; integral exacta ln(7/6), no1/6. No es equivocación del productor, que diferencia ambos objetos.
- L11–15:si g continua enI y h continua/no nula enJ, H'=1/h,G'=g permiten[H(y(x))−G(x)]'=y'/h−g=0. En intervalo→constante por TVM. A la inversa, una rama diferenciable de H(y)=G(x)+C con valores enJ recupera y'=gh. Ceros h(c)=0 dan y=c,derivada0 y segundo miembro0. La pieza advierte que analizar esos tramos no clasifica todos los empalmes sin hipótesis adicionales.
- L16–22:y'=2xy, cero es equilibrio. Para y≠0, (ln|y(x)|)'=y'/y y primitiva de2x esx². |y|=e^(x²+C), signo fijo en intervalo→y=Ae^(x²), A≠0; añadirA0. Prueba sin división: W=e^(−x²)y tiene W'=e^(−x²)(y'−2xy)=0, por tanto familia completa. Dato y0=2 da A2,u=2e^(x²),u'=4xe^(x²)=2xu; global enR. A−1,0,1 tienen alturas−1,0,1 en0.
- L23–28:y'=y² tiene equilibrio0 que no cumple dato1. Para y≠0, primitiva de y⁻² es−1/y; −1/y=x+C→y=−1/(x+C). En0,y1 da C−1,u=1/(1−x); u'=1/(1−x)²=u², u0=1. En x_n=1−1/n,u(x_n)=n→+∞; no prolonga continuamente a1. Intervalo máximo que contiene0 es(−∞,1), la fórmula a derecha no es solución conectada al dato. u(1/2)=2,u(3/4)=4,u(7/8)=8. En tira de1/y², altura4/9 y ancho1/4 dan1/9; integral exacta2/3−4/7=2/21, diferenciada como corresponde.
- L29–35:a y'+by=c se normaliza solo a≠0; P=b/a,Q=c/a. Si P/Q continuas enI, elegir A'=P, μ=e^A>0 da μ'=Pμ. Producto(μy)'=μ(y'+Py)=μQ. Con B'=μQ resulta(μy−B)'=0→μy=B+C→y=(B+C)/μ. Derivar por cociente recupera y'=Q−Py. Dato x0∈I,y0 fija C=μ(x0)y0−B(x0), existencia y unicidad en ese intervalo. A aquí es función, no la constante anterior, como se avisa.
- L36–43:y'+2y=4,y0=1. A2x,μ=e^(2x),μQ=4e^(2x); B=2e^(2x),B'=4e^(2x). Familia y2+Ce^(−2x), dato1=2+C→C−1,u2−e^(−2x). u'=2e^(−2x),2u4−2e^(−2x),suma4; u0=1, límite2 desde abajo. C1/0/−1 da alturas3/2/1 y conserva equilibrio2. Es también separable con g2,h2−y y h2=0. L39 cada aporte de ancho1/8 es(1/2)e^(i/4),i1,3,5,7; no confundir cuatro aportes con integral total de[0,1].
- L44–48:y'+y/x=x,x>0,y1=1. P1/x,Qx,A ln x,μx y μ'1=Pμ. (xy)'=xy'+y=x²; B=x³/3,B'=x². y=x²/3+C/x;1=1/3+C→C2/3. u'=2x/3−2/(3x²),u/x=x/3+2/(3x²); suma x,u1=1. Tira de x² en1 de ancho1/2 da aporte1/2, no área exacta bajo curva.
- L49–51:conC0,u=x²/3 se prolonga a0 y satisface xy'+y=x² incluso0:0+0=0. La ecuación normal y'+y/x=x sigue indefinida allí. La pieza distingue correctamente ambas y no restaura una equivalencia que exigiría dividir por0.

## Fuentes leídas

Abiertas y leídas el3-dic-2026; sin RAG privado ni notas no disponibles.

|Fuente/sección|Enlace exacto|Qué comparé|
|---|---|---|
|OpenStax Calculus2,4.3, definición/estrategia|https://openstax.org/books/calculus-volume-2/pages/4-3-separable-equations|Separación, ceros antes de división, solución implícita e inicial.|
|Lamar, Separable Equations, derivación por sustitución e intervalos|https://tutorial.math.lamar.edu/Classes/DE/Separable.aspx|Segundo contraste académico de separación y justificación de la notación abreviada; restricciones y constantes.|
|OpenStax Calculus2,4.5, forma normal/factor integrante|https://openstax.org/books/calculus-volume-2/pages/4-5-first-order-linear-equations|Normalización, μ'=Pμ, producto y construcción de solución.|
|Lamar, Linear Equations, derivación y ejemplos|https://tutorial.math.lamar.edu/Classes/DE/Linear.aspx|Segundo contraste del método lineal; continuidad, normalización y propiedad de multiplicar factor por constante no nula.|
|Lamar, IoV, ejemplo3|https://tutorial.math.lamar.edu/Classes/DE/IoV.aspx|y'=y², inicial y frontera del intervalo dependen del dato.|
|OpenStax Calculus1,5.3,TFC y evaluación|https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus|Primitiva, acumulación con signo y contraste de áreas exactas frente a rectángulos.|
|OpenStax Calculus1,4.4,derivada nula/constante|https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem|Consecuencia del TVM ya leída en esta sesión, usada en los argumentos de completitud.|

## No pude comprobar

PPTX privado:edición,clics,retención,ritmo,fuente y notas. HTML:equivalencia por lámina/paso,teclado,ancho820/390 y tamaños H17. Tampoco logo oficial,tipografías originales,reproducción en Mac o cada píxel/estado dinámico. Leídas todas53 imágenes; no se solicita subir originales excluidos. Los bloques de procedimiento y demostración son válidos bajo las condiciones indicadas; el veredicto pedagógico no declara una cuenta falsa ni falta ficticia de hipótesis.

## Usado sin demostrar (y avisado en la pieza)

L2/52 derivación,primitivas,continuidad,TVM,TFC; L8 convergencia de sumas para función continua; L17 derivada de ln|y|. Sí están avisados. Se deducen separación/factor y se verifican ejemplos. No se promete clasificar toda ecuación de primer orden o todos los posibles empalmes.

## Dudas para Óscar

Ninguna que impida el informe. Corrige el productor en copia nueva; no se modifica/publica/fusiona ni declara aprobación.

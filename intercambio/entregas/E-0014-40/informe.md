ENTREGA E-0014-40 · de ChatGPT · 2026-12-03 18:48 UTC

Responde al pedido: P-0014 · pieza40, `integral-de-riemann-v6`, 33 JPG; rol P-0010.

Qué hice:
Leí las33 láminas y contrasté el antecedente parcial E-0005, sin reabrir su producción cerrada por P-0010.
Completé la revisión del paquete JPG, los32 controles y las cuentas, incluidas cifras de figuras cuyos datos están en los generadores originales autorizados.
Abrí las fuentes académicas y rehíce las deducciones y contraejemplos de hipótesis por mi cuenta.
No modifiqué ni ejecuté generadores de producción; no edité las láminas ni produje una nueva Riemann v8.

Resultado:

- `intercambio/entregas/E-0014-40/informe.md`: dictamen, defectos,32controles y cuentas a mano.
- `intercambio/entregas/E-0014-40/recalcular.py` y `cuentas.json`:84comprobaciones,77coinciden,7discrepancias documentadas.
- `intercambio/entregas/E-0014-40/insumos.json`:**33 JPG** y generadores de datos consultados, con SHA-256.
- `intercambio/entregas/E-0014-40/O10.md`: estimación, sin modificar la pieza.

**Dictamen: vuelve a producción.** Se confirma la integral8/3 del ejemplo principal. Las7 discrepancias comprenden una falsa igualdad con decimal redondeado, tres problemas de trazabilidad con cifras visibles y tres contraejemplos a formulaciones sin matices/hipótesis. No se presentan como7sumas erróneas del ejemplo. Este informe completa el control de revisión para P-0014; E-0005 era un ensayo parcial de producción de otro pedido y no cubría todas estas preguntas. No se atribuyen tres agentes revisores ni aprobación.

### Defectos numerados

1. **L4 · error matemático.** Dice «Valor exacto:8/3=2,667». Debería decir8/3≈2,667, manteniendo8/3como exacto. **Por qué:** B5;8/3−2667/1000=−1/3000≠0. Otras láminas sí usan≈;conservarlas.
2. **L8 · error matemático por generalización.** Dice «Afinar la partición=agregar estacas:‖P‖se achica». Debería decir que la norma **no aumenta** con refinamiento y explicar qué subdividir para que tienda a0. **Por qué:** partir solo[1,2]en la partición{0,1,2}deja intacto[0,1],y la norma sigue1. El dibujo particular sí puede achicar su máximo;eso no demuestra descenso estricto para cualquier refinamiento.
3. **L24–25 · error matemático si se omiten hipótesis.** Monotonía necesita f≤g integrables y a≤b;valor absoluto requiere orden de extremos;TFC debe declarar continuidad de f en[a,b]para F'(x)=f(x)en(a,b),y primitiva en la segunda parte. Debería verse junto al enunciado. **Por qué:** con límites1→0,f0≤g1pero∫f=0>−1=∫g;para función escalón integrable con salto en1/2,la acumulación max(0,x−1/2)tiene derivadas laterales0y1,no una derivada en el salto. El generador puede guardar hipótesis en notas,pero no están a la vista del alumno. No se dice que TFC sea falso con continuidad.
4. **L6 y L9 · confunde, trazabilidad de redondeo.** L6muestra base0,88,altura1,78yárea1,56;con esas cifras0,88·1,78=1,5664redondea1,57. L9tramo1muestra(2,29−2,14)·0,88=0,132→0,13,pero área0,14;tramo4muestra1,78−1,43=0,35,pero resta0,34. Debería declarar cálculo con cifras internas,mostrar más precisión o elegir datos que permitan reproducir cada operación visible. **Por qué:** C2/C10. La fuente usa precisión oculta y extremos muestreados;no se confunde este problema con equivocación de sus cálculos internos. Los antecedentes E-0005 ya detectaban el tramo1;ahora se amplía a las demás cifras visibles.
5. **L5–13,L16–17 · paso faltante.** «Ínfimo=valor más bajo»y«supremo=valor más alto»requieren distinguir cota alcanzada de extremo no alcanzado;el marco general debe comenzar con f acotada y a<b. El criterio Darboux necesita su equivalencia con integrabilidad y el límite por norma,independiente de toda elección de c_i,con hipótesis explícitas. Debería presentar primero partición finita ordenada,Δx_i>0,ínfimo/supremo y definición clásica;las estacas/potrero pueden acompañar después. **Por qué:** B2/M6/F-bis. No basta una única sucesión de sumas convergente:Dirichlet tiene sumas derechas1y muestras irracionales0. La propia L17 da correctamente su contraejemplo;hay que conectarlo al requisito «toda elección».
6. **L13,L15,L16,L25–27 · paso faltante.** «Si‖P‖→0,la franjaU−Ldesaparece»y«S llegó a la integral»,«tiritas infinitamente finas»,«se calcula con primitivas»requieren condicionar a integrabilidad y distinguir proceso de un estado finito exacto. Debería explicar el límite,qué teoremas se admiten sin demostrar y cuáles se prueban. Lebesgue y Riemann–Stieltjes son temas nuevos que se nombran o describen por metáfora;faltan sus definiciones/alcance,medida nula y aviso de resultados usados. **Por qué:** A4/B3/M6. La afirmación Lebesgue(1_Q)=0es verdadera en intervalo finito;la analogía de billetes no es su definición ni su prueba.
7. **L15 · confunde.** La columna «falta»es |S−I|en el generador;con n8yn32,S>I. Debería decir «distancia/error absoluto al valor exacto»,con signo separado si se quiere indicar exceso o defecto. **Por qué:** no siempre falta área;en n64,0,000es redondeo,no prueba error exactamente0. Antecedente E-0005 confirmado con la semilla7y los datos originales.
8. **L18–23,L24–25,L28–32 · paso faltante.** La cuenta principal y la identidad de inducción son correctas,pero se comprimen factorizaciones,operaciones y paso al límite. Las fórmulas de aplicaciones requieren derivación,cases y datos:discos/arandelas alrededor de x,0≤g≤f para los radios;trabajo de fuerza componente sobre desplazamiento,unidades;promedio a<b. Debería explicitar un paso por operación y avisar regularidad. L31«en cada uno no cambia»debe ser«se aproxima por una fuerza constante»si la fuerza original varía. **Por qué:** C1–C4/B2;las cifras20,41/18,01/8,65se reproducen con datos de código,pero f,g,F,a,bconcretos no están dados para que el alumno las rehaga.
9. **L3–15,L19–23,L25,L29–32 · confunde.** Algunas bases/alturas y el eje de giro se ven;faltan lecturas iniciales y cotas de toda expresión,en particulardxen eje y cuerpo de cada disco/arandela,y radios f/gcon guías desde centro común. La tira deL15tiene etiqueta dxen eje,pero debe conservar ancho/cota en la región y distinguirla de una franja finita. Debería extraerse una rodaja conservando hueco,cotas y rótulos,y mostrar su relación con la integral. **Por qué:** H1–H8/H14/H17. No se reporta ausencia del eje de giro:está dibujado y rotulado enL29–30;su estilo técnico y todas sus fases no quedan certificados por JPG.
10. **L10–14 y conjunto · confunde.** L11explica significado de∀/∃/εyL14deΣ/∫/límite,pero después de usarlos. Debería leerse la fórmula completa al primer uso:para todo ε>0existe P…,sumatoria desde i1hasta n,etc.;presentar también‖·‖,Δ,subíndices y≤. La figura debe ocupar ancho≥700a820,registro fuera y debajo,letra15/13en teléfono. **Por qué:** E/P26/H17;actualmente se comparte media lámina o paneles pequeños,con letras difíciles a640×361.
11. **Conjunto y L33 · paso faltante/menor.** Hay ejemplos y aplicaciones,pero no A/B/Ccon pista/solución y Ccotidiano;no se ve crédito K7,código/versión/estado ni fuentes/límites;L33cierra con«Ideas clave»,sin«Fin»y«Muchas gracias». Debería completarse el contrato,conservar el diseño didáctico que sirve y aplicar paleta institucional sin atribuir aprobación. **Por qué:** L1/K7–K8/O7/M2–M3. Logo y fuentes son pendientes generales no bloqueantes;los demás síseexigen.

### Control

| Pregunta | Respuesta | Evidencia |
|---|---|---|
| 1. Todas cuentas a mano/código sin diferencias | no |84/77/7,desglose arriba y JSON;integral principal8/3correcta. |
| 2. Restricciones exactas/justificadas | no |HipótesisD3,D5–6,D8. |
| 3. Recurrencias completas | no aplica |L21prueba por inducción una suma,no define recurrencia nueva;su paso se revisa bajo6–9. |
| 4. Todo uso sin demostrar avisado | no |Integrabilidad,TFC,propiedades,Lebesgue y aplicaciones sin pruebas/avisos suficientes,D6/D8. |
| 5. Origen de cifras/signos/letras | no |Cifras ocultasD4/D8;alumno no puede reproducirlas solo con JPG. |
| 6. Una operación nombrada | no |L21inducción y L22ordenamiento condensados,D8. |
| 7. Sustitución/despeje completo | no |L22/L25/L28requieren puentes,D8. |
| 8. Fórmulas:origen/casos/regularidad/check | no |Ejemplo x²sí;generalidades/aplicaciones sin hipótesis y derivaciones completas,D3/D5/D8. |
| 9. Meta/método antes de prueba | no |L21anuncia inducción,pero TFC/Darboux/aplicaciones no tienen mapa de qué se demuestra y qué se admite,D5–6. |
| 10. Símbolos/términos explicados | no |Lecturas tardías y temas de medida nuevos,D6/D10. |
| 11. Qué muestra/cómo leer animación | no |Buenas tiras/barras;«infinitamente finas/llegó»sin distinguir límite y cuadro finito,D6. |
| 12. Conceptos apuntables | no |Radios,diferenciales de cuerpos y magnitudes aplicadas incompletos,D9. |
| 13. Álgebra visible en figura | no |Datos de funciones/intervalos de aplicaciones no rotulados,D8/D9;redondeosD4. |
| 14. Pasos uno a uno/retención | no |No se ejecutan animaciones privadas ni se certifican todos sus estados. |
| 15. Movimiento/ritmo | no |No comprobable con JPG;generador no equivale a reproducción. |
| 16. Diferencial en eje/cuerpo | no |L15tira rotulada,pero discos/arandelas sin espesor/cota completo,D9. |
| 17. Eje/sentido de giro | no |L29–30sí tienen eje/flecha;no se certifica estilo técnico y constancia en fases/rodaja,D9. |
| 18. Cotas/coordenadas sin colisión | no |Bases/alturas varias presentes;radios/espesor y datos faltantes,D8–10. |
| 19. Expresiones compuestas | sí |Fórmulas conΣ,raíces,fracciones,integrales y subíndices dibujados;noLaTeXcrudo. Semántica editable no comprobada. |
| 20. Paneles/sin prosa larga | sí |Recuadros verdes/grises/amarillos por idea y texto breve;paleta oficial completa pendienteD11. |
| 21. A/B/C,pista,solución,Ccotidiano | no |Ejemplo x²y aplicaciones no completan ese contrato,D11. |
| 22. Logo/crédito/código/versión/estado | no |No visibles en JPG,D11;logo no bloqueante. |
| 23. Fuentes exactas/comparación | no |No lista visible en la pieza;fuentes del revisor abajo;no bloqueante. |
| 24. Límites declarados | no |No visibles;fuente muestrea extremos y cifras ocultas no avisadas,D4/D7;no bloqueante. |
| 25. Definición clásica,dos fuentes | no |El límite y criterio corresponden a OpenStax/Lamar/Lebl,pero faltan acotación/independencia de muestras y definición clásica antes de metáforas,D5–6. No se valida la analogía de dinero como definición de Lebesgue. |
| 26. Lectura al primer uso | no |∀/∃aparecenL10antesL11;Σ/∫antesL14,D10. |
| 27. Curva no lineal para concepto general | sí |Curva genérica ondulada enL2–15/25/27/32;parábola para ejemplo específico;no se esconde todo en recta. |
| 28. Gráfico700/820,390,letra15/13 | no |Láminas comparten gráfico/registro o varios paneles pequeños;sin prueba820/390,D10. |
| P1. Editable/ecuaciones | no |No comprobable por JPG;O11permite imágenes antiguas,no se pide convertirlas. |
| P2. Fuente fórmulas | no |No certificada la fuente completa del PPTX privado;se leyeron fórmulas en generadores autorizados,no equivalencia total. |
| P3. Fin y Muchas gracias | no |L33Ideasclave,no cierre requerido,D11. |
| P4. HTML igual PPTXporcada clic | no |Paquete no permite esa prueba;no significa que no exista privado. |

### Cuentas rehechas

**84comprobaciones,77coinciden,7discrepancias**. Código conSymPy/NumPy/mpmath,JSONporoperación. Cuadraturas numéricas de40dígitos no son certificados exactos de error. Las restricciones se prueban además por contraejemplos explícitos. No se asume que una muestra de400puntos encuentre ínfimo/supremo exacto.

Reconstrucción a mano:

- x²en[0,2],Δx2/n,xi2i/n,Sn=(8/n³)Σi²=(4/3)(1+1/n)(2+1/n)=8/3+4/n+4/(3n²). n4da15/4=3.75;n8da51/16=3.1875;n16da187/64=2.921875;n32da715/256=2.79296875;n64da2795/1024=2.7294921875. Restar8/3da errores que redondean1.083,.521,.255,.126,.063. n10=3.08,n100=2.7068,n1000=2.670668;lim8/3. Base de inducción n1:1;paso: sumar(n+1)²a n(n+1)(2n+1)/6,factorizar(n+1)[2n²+7n+6]/6=(n+1)(n+2)(2n+3)/6. Primeras sumas1,5,14,30. No se reusan sin comprobar las29cuentas de E-0005.
- Datos no rotulados de la curva genérica en fuente: g(x)=1.5+0.6sen(1.3x)+0.15x,intervalo[0.8,5.2],primitiva1.5x−(6/13)cos(1.3x)+0.075x². Su integral≈8.40,media≈1.91. Para extrema,buscar g'=0equivale cos(1.3x)=−5/26:en cada celda comparar extremos y todas esas raíces. Así se obtienen sumas que redondeanL7.53,S8.39,U9.36para5celdas;yU−L≈1.84,.94,.47,.24para n5,10,20,40,con anchos.88,.44,.22,.11. Paraε1,.5,.25sirven los ejemplos n10,20,40. Estos ensayos no prueban el «para todo ε»;la continuidad sí permite probarlo por continuidad uniforme.
- Redondeos visibles:1.78·.88=1.5664→1.57,frente1.56deL6;(2.29−2.14)·.88=.132→.13,frente.14deL9;1.78−1.43=.35,frente.34. Los otros productos deL6yrestas/productos deL9comprobados coinciden a precisión visible. Sumar áreas mostradas.14+.41+.30+.30+.69=1.84. Las cifras internas explican diferencias;falta trazabilidad para alumno,no licencia para cambiar≈por=.
- Partición{0,1,2},refinamiento{0,1,1.5,2}:norma1enambas. Para g integrable, refinamientos no aumentanU−L,pero norma no siempre desciende estrictamente. En Dirichlet sobre[0,1],cada subintervalo contiene racionales/irracionales;inf0,sup1,L0,U1para cualquier partición:correctoL17. Derecho racionalproduceSn1;muestras irracionalesSn0. No hay límite independiente de selección.
- L15reconstruida con semilla7y partición fuente:sumas redondeadas8.241,8.457,8.321,8.409,8.403para n4,8,16,32,64;normas1.50,.84,.49,.25,.14;errores absolutos.163,.053,.083,.005,.000. n8y32danexceso,no falta. El último decimal0.000no indica igualdad exacta.
- TFC necesita continuidad para la primera conclusión universal. Escalón f0antes1/2,f1después:acumulaciónA(x)=max(0,x−1/2),derivada por izquierda0,por derecha1;no derivable en1/2. Monotonía con límites invertidos da el contraejemplo0>−1descritoD3. Condicionar a≤b y f,g integrables resuelve esa parte.
- Datos ocultos de aplicaciones:radiof=1+0.4sen(1.1x)+0.08x,interiorg=.45+.08cos(1.3x),[.5,4.5]. Cuadraturaπ∫f²≈20.41,π∫(f²−g²)≈18.01. Aquí f≥.6+.08x>.45+.08≥g>0,así orden de radios es válido en intervalo. Fuerza1.3+.8sen(.9x−.3)+.12x,[.5,5]:∫≈8.65. No se inventan unidades:no se especifican en la lámina. Promedio genéricoI/(5.2−.8)≈1.91;con8.40/4.4también1.91. Falta que estos datos queden a la vista.
- Lebesgue de indicadora racionales0:al enumerar racionales q_k,cubrirlos con intervalos de longitudε/2^(k+1)da medida total≤ε;por todoε>0,medida0. Integral de indicadora=medida del conjunto,por definición de Lebesgue. La pieza no presenta esas definiciones,así no se da por enseñada la prueba mediante billetes. Este razonamiento independiente no certifica una lectura externa de teoría de medida no realizada.

### Fuentes leídas

| Nombre | Sección/enlace exacto | Qué comparé |
|---|---|---|
| OpenStax,CalculusVolume1 |§5.2 · https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral |Definición,límite por norma si partición no regular,área neta,ejemplo5.7x²en[0,2],propiedades y promedio. |
| Paul Dawkins,Lamar University |CalculusI§5.6,definición efectiva tras navegación · https://tutorial.math.lamar.edu/Classes/CalcI/DefnOfDefiniteIntegral.aspx |Segunda definición académica de integral como límite de sumas en caso continuo,partición y notación. |
| JiříLebl,BasicAnalysis |§5.1,definiciones5.1.1/5.1.3/5.1.6/5.1.9,ejemplo5.1.4y ejercicios5.1.12–13 · https://www.jirka.org/ra/html/sec_rint.html |Acotación,Darboux,refinamientos y Dirichlet,equivalencia con límite independiente de muestras. Fuente primaria del autor,no se cuenta como otra lectura de medida deLebesgue. |
| OpenStax,CalculusVolume1 |§5.3,enunciados y pruebasTFC1–2 · https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus |Continuidad,derivación interior,primitiva y promedio;L25/L32. |
| OpenStax,mismo libro |§6.2,regla de arandelas · https://openstax.org/books/calculus-volume-1/pages/6-2-determining-volumes-by-slicing |0≤g≤f,área de sección,volumen alrededorx;L28–30. |
| OpenStax,mismo libro |§6.5,trabajo de fuerza variable · https://openstax.org/books/calculus-volume-1/pages/6-5-physical-applications |Aproximación local de fuerza,trabajo/unidades;L31. |

También se consultaron las secciones de datos de `intercambio/fuentes/riemann-v6/figs.py`, `figs2.py`, `figs3.py` y `figs4.py`,y se leyó el antecedente `E-0005/HALLAZGOS_FUENTE_v6.md`. No se ejecutaron esos archivos ni se tomaron sus resultados por certificados exactos. No se usó RAG privado ni se copiaron figuras.

### No pude comprobar

- PPTX/HTMLprivados,editabilidad,fuente completa de fórmulas,equivalencia por clic,ritmo/retención,todos los estados ni capturas820/390. Se acepta el alcanceJPG deP-0014,no se pide reenvío.
- Historias de Arquímedes/Riemann1854,definiciones completas Riemann–Stieltjes/Lebesgue en una segunda fuente externa:sin lectura específica no se certifican como contrastadas.
- Los extremos de los generadores como certificados exactos:usan400muestras. Esta revisión localiza puntos críticos de la función genérica para contrastar cifras,con evaluación numérica de alta precisión;no aporta aritmética de intervalos.
- Tres revisores independientes ni respaldo enMac. Este informe no cierra producción v8 ni sustituyeentregaHTML/PPTXdeP-0005,queP-0010cerró sin entregar.
- Ahorro realO10:estimación condicionada,control posterior de integridad imprescindible.

### Usado sin demostrar (y avisado en la pieza)

El original usa resultados de integrabilidad,criterio deLebesgue,propiedades,TFC,aproximaciones físicas y volumen sin demostrar todos ni avisar explícitamente cuáles admite. La suma de cuadrados sí incluye base/paso de inducción,pero faltan operaciones intermedias. La imposibilidad de integrarDirichlet se argumenta mediante densidad de racionales/irracionales,también a explicar o admitir. Ningún aviso de este informe se atribuye retrospectivamente a la pieza.

### Dudas para Óscar

Ninguna decisión nueva necesaria. Claude recibe este control completo y puede corregir la pieza,después devolverla íntegra para revisión. No publicar,no fusionar producción,no atribuir APR.

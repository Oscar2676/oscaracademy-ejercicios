# P-0005 · Hallazgos de la fuente original v6

Estado: avance de producción, no entrega completa de las tres piezas. P-0005 permanece abierto.

Se leyeron los generadores autorizados de intercambio/fuentes/riemann-v6/ y el prompt maestro v2. El trabajo local preparó un candidato de 31 láminas, pero no terminó de transferirse: el entorno quedó unavailable. El conector GitHub sigue operativo. No afirmar que el PowerPoint o el HTML estén entregados por existir este informe.

## Hallazgos concretos

1. Original 9, tabla de U−L: bajo=2,14, alto=2,29 y ancho=0,88. Con los números mostrados, (2,29−2,14)×0,88=0,132, que redondea a 0,13. La fuente muestra 0,14 porque usa cifras ocultas: (2,292374636592006−2,1374425363460032)×0,88=0,136340… . Hay una diferencia de trazabilidad con C10. No se corrigió la fuente.
2. Originales 5–12: los extremos se aproximan con 400 muestras por intervalo. No es un certificado exacto del ínfimo/supremo.
3. Original 15: “falta” se calcula como valor absoluto de S−integral; n=8 y n=32 dan sumas superiores al valor exacto. “Distancia al valor exacto” evita insinuar que siempre falta área.
4. Original 21: la identidad de inducción es correcta; faltan las operaciones intermedias de factorización.
5. Original 25: continuidad de f se menciona en notas, no en el lienzo. Debe verse junto al teorema fundamental.
6. Integrabilidad, propiedades, TFC y Lebesgue requieren pruebas completas o avisos explícitos de qué se usa sin demostrar. La migración no puede declararse didácticamente cerrada por conservar el original.

## O10

La propuesta local fue 33→31: distribuir el panorama 18 entre las originales 19–23 y el panorama 28 entre 29–32. El mapa adjunto tiene 33 filas. Esto aún debe contrastarse contra todo texto y fórmula; no se presenta como reducción aprobada ni como conservación literal ya probada.

## Cuentas rehechas

29 casos exactos, 29 coinciden, 0 diferencias dentro de ese conjunto: nueve sumas derechas de x² en [0,2] y veinte sumas de cuadrados. El JSON adjunto conserva cada caso. No abarca todas las cifras aproximadas de las figuras originales.

A mano: n=4 usa ancho 1/2 y alturas 1/4,1,9/4,4. La suma de alturas es 15/2; multiplicar por 1/2 da 15/4=3,75. La fórmula (4/3)(5/4)(9/4) también da 15/4. Para n=10: (4/3)(11/10)(21/10)=77/25=3,08. Para n=100: 6767/2500=2,7068. Para n=1000: 667667/250000=2,670668. Al tomar el límite resulta (4/3)×1×2=8/3.

## Fuentes abiertas realmente

- OpenStax, Calculus Volume 1, §5.2: https://openstax.org/books/calculus-volume-1/pages/5-2-the-definite-integral · definición, partición no regular, ejemplo 5.7 de x² y propiedades.
- Paul Dawkins, Lamar University, §5.6: https://tutorial.math.lamar.edu/Classes/CalcI/DefnOfDefiniteIntegral.aspx · ancho 2/n, extremo 2i/n, sumas de cuadrados y propiedades. Su ejemplo x²+1 da 14/3; la presentación usa x² y da 8/3.
- Jiří Lebl, Basic Analysis, §5.1: https://www.jirka.org/ra/html/sec_rint.html · particiones, refinamiento y Dirichlet; fuente complementaria del autor.

## Bloqueo exacto y continuación

El entorno ccarenv_b64_Y2NhcmVudl82YTc3OWM3NjA2ZjQ4MTkxOWNjZWRmNDc0NWY5NDI0MA cambió a unavailable. exec_command devuelve “No usable execution environment is available”. Por ello no se pueden leer ni transferir ahora los archivos locales restantes. Una rama vacía o unos blobs sueltos no constituyen entrega. La URL file: había sido rechazada además por la política del navegador; no hay capturas HTML.

Directorio local a recuperar cuando el entorno vuelva: /workspace/scratch/475847377c37/oa-production-20261201/intercambio/entregas/E-0005/. Revisar el manifiesto /tmp/E-0005-upload.json antes de volver a subir; las cuatro primeras cargas pequeñas se completaron, pero el HTML principal no aparece como blob accesible. Completar archivos, controles y revisión cruzada; no cerrar el pedido por este avance.

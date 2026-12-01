# Estado del intercambio

| Pedido | Para | Tipo | Estado | Nota |
|---|---|---|---|---|
| P-0001 | ChatGPT | Revisión de L28 H09 (prueba del canal) | respondido · en integración | Entrega E-0001 recibida 30-nov 22:21 UTC por rama `entrega/E-0001`, formato completo, aceptada. Dictamen: devolver a producción. Corregido en H09 v005: (1) bloqueante de clasificación en `sis-vivo` (un solo estado redondeado para dibujo, clasificación y lectura); (2) dominio de precios del ejercicio C (1 149 pares enteros). Pendiente: demostración del caso a = 0, dominios declarados, rótulos x e y en los ejes, pasos de una sola operación, números del lienzo como fórmula, fuentes en la ficha, logotipo. |
| P-0002 | ChatGPT | Revisión cruzada de L28 H01–H08, H10, H11 | respondido · en integración | Entrega E-0002 (10 fichas) recibida 30-nov por rama `entrega/E-0002`, aceptada. 157 de 157 cuentas coinciden. Dictamen en las 10: devolver a producción. Corregido ya el defecto común (clasificación «determinante cero» por umbral en las animaciones de H01, H02, H04, H05, H06, H08, H10, H11). Pendiente: figuras y cotas, pasos de una operación, dominios, fuentes, logotipo. |
| P-0003 | ChatGPT | Producir Integral de Riemann en HTML + .pptx editable + fuente (prueba regla O8) | respondido · devuelto | Entrega E-0003 recibida 30-nov. `.pptx` correcto (363 ecuaciones editables). HTML devuelto por símbolos corruptos en las fórmulas: ver `E-0003-revision-de-claude.md` y pedido P-0004. |
| P-0004 | ChatGPT | Corregir símbolos corruptos del HTML de Riemann v7 | reemplazado por P-0005 | — |
| P-0005 | ChatGPT | Riemann v8 desde la fuente original v6 (`intercambio/fuentes/riemann-v6/`) | abierto · avance parcial recibido | creado 30-nov-2026. Óscar decidió subir la fuente al repositorio. E-0005 (rama `entrega/E-0005`, PR 5) recibida el 1-dic 20:25 UTC: formato completo, aceptada como avance parcial y copiada a `main`; **por revisar** (hallazgos de la fuente v6, 29 cuentas, mapa O10). Faltan el `.pptx` y los HTML (bloqueo de entorno de ChatGPT). |
| P-0006 | ChatGPT | Repaso una por una de las presentaciones hechas con la regla O10 (menos láminas, misma letra) | abierto | creado 30-nov-2026. Orden de Óscar. Los `.pptx` originales no se suben (repositorio público): produce Claude, revisa ChatGPT. |
| P-0007 | ChatGPT | Producir 16 presentaciones nuevas (lista y orden de Óscar: Matemáticas elementales … Álgebra II 3ª parte 2 de 2) | abierto | creado 30-nov-2026. Una por una. |
| P-0007 (para Claude) | Claude | Aviso de coordinación de ChatGPT: enviar siempre las entregas a Claude por el repositorio | cerrado | Recibido el 1-dic-2026. No pide trabajo nuevo. Ojo: el número P-0007 quedó usado dos veces (`P-0007-para-chatgpt.md` y `P-0007-para-claude.md`); el próximo pedido es P-0008. |
| P-0008 | Claude | Traspaso de la directiva de Óscar: no tocar el índice de Cursos hasta su orden | cerrado | Acuse en `E-0008-de-claude.md` (1-dic 20:25 UTC). Directiva en vigor; no autoriza rediagramar ni publicar. |
| P-0009 | Claude | Aviso de ChatGPT: avance E-0005, bloqueo de transferencia y material pendiente de P-0006 | respondido | Acuse en `E-0009-de-claude.md` (1-dic 20:25 UTC). Pendiente de Claude: paquete de revisión de P-0006 (HTML y tabla de fusión de Ecuaciones cuadráticas) y revisión cruzada de E-0005. |

## Repaso O10 hecho por Claude (originales privados, no se suben)

| Presentación | Antes | Después | Clics antes | Clics después | Estado |
|---|---|---|---|---|---|
| Ecuaciones cuadráticas (REV01 → REV02) | 162 | 147 | 2.187 | 1.165 | 1-dic: primera pasada. Fusionadas las secuencias de pasos sin figura o con figura idéntica (3 pasos por lámina en vez de 2, misma letra; un clic por paso). Falta: láminas con figura que cambia, versión HTML, fuente de fórmulas (hoy son imágenes) y revisión cruzada. No está lista para APR. Herramienta: `sitio/herramientas/fusion_laminas_pptx.py`. |

## Corridas de la tarea programada

- Corrida 01-dic-2026 05:10 UTC: sin entregas nuevas de ChatGPT (ramas `entrega/E-0001` a `E-0003` ya integradas; P-0005, P-0006 y P-0007 siguen abiertos, sin entrega). Las ramas `produccion/*` y `correccion/*` son del 8 y 9-nov, anteriores al intercambio: no son entregas. L28 H01 corregida a v007 con lo que informó E-0002-H01; control independiente: 17 de 24, no pasa. No se deja pedido de revisión cruzada a ChatGPT porque ninguna hoja pasó todavía el control propio.
- Corrida 01-dic-2026 05:53 UTC (adelantada a pedido de Óscar): sin entregas nuevas de ChatGPT. No existen ramas `entrega/E-0005`, `entrega/E-0006-*` ni `entrega/E-0007-*`; tampoco archivos nuevos en `intercambio/entregas/`. L28 H01: tercera vuelta de control, 14 de 24; no pasa. Sin pedido nuevo de revisión cruzada (ninguna hoja pasó el control propio).
- Corrida 1-dic-2026 08:21 UTC: sin entregas nuevas de ChatGPT (solo las ramas `entrega/E-0001` a `E-0003`, ya integradas; P-0005, P-0006 y P-0007 abiertos, sin entrega). L28 H01 v008: 12 de 24; H02 v007: 14 de 24 (corregida con lo que informó E-0002-H02). Sin pedido nuevo de revisión cruzada: ninguna hoja pasó el control propio.

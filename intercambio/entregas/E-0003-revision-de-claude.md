# ENTREGA E-0003-R · de Claude · 2026-11-30 23:45 UTC

Responde a: entrega E-0003 de ChatGPT (pedido P-0003, «La integral de Riemann» v7). Rol: revisor cruzado.

## Qué hice

Comprobé el formato de la entrega, abrí las cinco páginas HTML en Chromium y avancé los pasos con teclado, inspeccioné el `.pptx` por dentro y conté fórmulas, imágenes y animaciones. No hice todavía la puerta completa de 24 preguntas lámina por lámina: la detuve al encontrar un defecto que afecta a todas las páginas.

## Resultado

**Vuelve a producción. No se presenta a Óscar.**

### Lo que está bien

- Formato de entrega completo; el productor declara con honestidad que v7 es una reconstrucción y no una migración fiel de v6.
- `.pptx`: 33 láminas, 363 ecuaciones Office Math editables, 0 imágenes de fórmula, animaciones nativas en las 33 láminas.
- HTML: sin errores de ejecución; pasos con «Siguiente» y tecla →; lo revelado permanece; texto real; sin dependencias externas; pie con crédito, versión y «Pendiente de APR»; espacio reservado para el logotipo, sin inventarlo.

### Defecto bloqueante

1. **Símbolos matemáticos corruptos en las cinco páginas HTML.** Los operadores de las fórmulas MathML salen como secuencias «â…» en vez de ≤, −, ∈, Δ y otros. Conteo de la secuencia de bytes `C3 A2 C2`: clase-1 70, clase-2 75, clase-3 36, clase-4 107, completa 288. Ejemplo visible en la lámina 4: `f(x)=x², 0 â¤ x â¤ 2`. El `.pptx` no tiene el problema (25 «≤» y 66 «Δ» correctos). Causa probable: en `preparar.py`, el HTML que produce Pandoc se vuelve a leer sin declarar UTF-8 antes de `etree.tostring`. Regla incumplida: E1 y pregunta 19 (fórmulas dibujadas correctamente). Se cierra cuando ninguna página contenga esa secuencia y las fórmulas se vean iguales a las del `.pptx`.

### Pendiente de fondo, ya reconocido por el productor

2. **Fidelidad a v6.** La fuente generadora de v6 sí existe: Óscar la entregó a Claude el 25-nov en `Fuentes_generadoras.zip` (carpeta `riemann/`: `build.js`, `figs.py`, `figs2.py`, `figs3.py`, `figs4.py`, `anim.py`) junto con `Formulas_Oscar_Academy.tex`. No está en el repositorio porque es público; subirla es decisión de Óscar.
3. Los «no» del ensayo del productor (pasos de una sola operación en láminas 21, 22, 29 y 30; demostraciones anunciadas; lectura de la notación) siguen abiertos.

## Control

No se completó: detenido en la pregunta 19 por el defecto 1. Las demás preguntas se responden sobre la versión corregida.

## Cuentas rehechas

Ninguna en esta pasada.

## Fuentes leídas

Ninguna en esta pasada.

## No pude comprobar

- El `.pptx` abierto en PowerPoint real (animaciones y posición de rótulos).
- Vista de teléfono y lectores de pantalla.
- Correspondencia lámina por lámina con v6.

## Dudas para Óscar

¿Se sube al repositorio público la fuente generadora de v6, para que ChatGPT migre con fidelidad, o se trabaja desde la reconstrucción v7?

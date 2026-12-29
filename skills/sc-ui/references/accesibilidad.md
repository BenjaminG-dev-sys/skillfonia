# Accesibilidad: WCAG 2.2 nivel AA

Selección de lo que más falla en interfaces, no la norma completa. Una revisión con esta lista no equivale a una certificación de conformidad.

## Contenido
- Ver
- Operar
- Entender
- Tecnologías de apoyo
- Cómo comprobar

## Ver

| Requisito | Umbral | Criterio |
|---|---|---|
| Texto normal | Contraste 4,5:1 | 1.4.3 |
| Texto grande (≥ 24 px, o ≥ 18,66 px en negrita) | 3:1 | 1.4.3 |
| Bordes de campos, iconos con significado, foco | 3:1 frente a lo adyacente | 1.4.11 |
| El color no es la única señal | Añadir texto, icono o forma | 1.4.1 |
| Texto ampliable | 200 % sin perder contenido | 1.4.4 |
| Sin desplazamiento horizontal | A 320 px CSS de ancho | 1.4.10 |

Sobre fotos y degradados, mide en el punto más desfavorable.

## Operar

| Requisito | Umbral | Criterio |
|---|---|---|
| Todo funciona con teclado y sin trampas | — | 2.1.1, 2.1.2 |
| Foco visible y no tapado por barras fijas | — | 2.4.7, 2.4.11 |
| Orden de foco lógico | — | 2.4.3 |
| Tamaño del objetivo | 24 × 24 px CSS, o separación equivalente | 2.5.8 |
| Alternativa a arrastrar | Un toque o clic | 2.5.7 |
| Movimiento automático de más de 5 s | Se puede pausar u ocultar | 2.2.2 |
| Sin destellos | No más de 3 por segundo | 2.3.1 |

Para dedos, 44 × 44 px es un objetivo mejor que el mínimo.

## Entender

- Cada campo tiene etiqueta visible; el texto de ejemplo no la sustituye (3.3.2).
- El error se describe en texto, junto al campo, con la forma de corregirlo (3.3.1, 3.3.3).
- No pedir dos veces el mismo dato en un proceso (3.3.7).
- Iniciar sesión sin pruebas de memoria: permitir pegar y gestores de contraseñas (3.3.8).
- Idioma de la página declarado (3.1.1).

## Tecnologías de apoyo

- HTML nativo antes que ARIA: `button`, `a`, `label`, `dialog`, encabezados en orden, regiones.
- Los botones de solo icono tienen nombre accesible (4.1.2).
- Imágenes informativas con `alt` que diga lo que aportan; decorativas con `alt=""` (1.1.1).
- Los avisos que aparecen sin mover el foco se anuncian (`role="status"`) (4.1.3).
- Al abrir un diálogo el foco entra; al cerrarlo vuelve a donde estaba.

## Cómo comprobar

1. Recorre la tarea principal solo con Tab, Mayús+Tab, Enter, Espacio y Esc.
2. Mide los contrastes con una herramienta o calculándolos; no a ojo.
3. Zoom al 200 % y ancho de 320 px.
4. Lee el árbol de accesibilidad: cada control tiene rol y nombre correctos.
5. Activa movimiento reducido.
6. Pasa un analizador automático si ya está disponible. Detecta solo una parte de los problemas: cero errores no significa accesible.

Anota lo que no se comprobó, por ejemplo "sin probar con lector de pantalla".

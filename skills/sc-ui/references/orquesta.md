# Once skills, un solo diseño

Cómo coordinar las skills de diseño instaladas para que entreguen **una** propuesta y no once opiniones.

## Contenido
- Regla central
- Qué aporta cada una
- Elegir la base
- Hoja de aportes
- Cuando se contradicen
- Fallos y ausencias
- Ejemplo

## Regla central

1. **Una sola fuente:** `DESIGN.md` en la raíz del proyecto. Lo que no está ahí no se construye.
2. **Una sola base:** la skill que construye. Las demás aportan decisiones antes o revisan después; no generan su propia versión.
3. **Una sola voz:** la entrega habla del diseño, no de qué skill dijo qué. El reparto se cuenta solo si preguntan.

Si se deja que dos skills construyan, salen dos estructuras, dos escalas y dos estilos de botón. Por eso el orden importa más que la cantidad.

## Qué aporta cada una

Invoca cada skill al llegar a su etapa, no todas al principio: juntas llenan el contexto y las primeras se olvidan.

| Etapa | Skill | Aporta a `DESIGN.md` |
|---|---|---|
| 1. Brief | `ux-design-principles` | Usuario principal, meta, contexto, qué espera ya |
| 1. Brief | `lean-ux` | El supuesto más arriesgado y cómo se comprobaría |
| 2. Dirección | `ui-ux-pro-max` | Candidatas de paleta, tipografía y patrón para ese producto; reglas del stack |
| 2. Dirección | `hallmark` | Tema o dirección con carácter, rasgo memorable, qué material real la sostiene |
| 2. Dirección | `design-taste-frontend` | Tipo de negocio, plan de pantallas y qué imágenes necesita |
| 3. Diseño | la **base** | Construye |
| 3. Diseño | `web-typography` | Tamaños, interlineado, medida de línea, carga de fuentes |
| 3. Diseño | `refactoring-ui` | Jerarquía, espaciado, una función por color |
| 3. Diseño | `design-everyday-things` | Que cada control muestre qué hace y qué pasó |
| 3. Diseño | `microinteractions` | Pulsación, espera, éxito, error, deshacer |
| 4. Revisión | `ux-heuristics` | Problemas de uso ordenados por daño |
| 4. Revisión | `ui-ux-fixer` | Formularios, móvil y flujos; segunda mirada independiente |

Búsqueda de `ui-ux-pro-max` (en Windows necesita la codificación):

```bash
PYTHONIOENCODING=utf-8 python ~/.claude/skills/ui-ux-pro-max/scripts/search.py "<producto> <sector> <rasgo>" --design-system
```

Sus resultados son candidatas: descarta las que cualquier competidor podría usar.

**Cuántas usar.** Página, pantalla o sitio nuevo: las once. Rediseño: todas menos la que no sea base. Un componente o un ajuste: `refactoring-ui`, `microinteractions` y la que toque el problema. Pieza impresa o cartel: `refactoring-ui`, `web-typography` y la dirección; las de interacción no aplican.

## Elegir la base

La primera fila que coincida:

| Situación | Base |
|---|---|
| Ya existe un diseño y hay que mejorarlo | El sistema del proyecto, con `refactoring-ui` |
| App nativa (iOS, Android, React Native, Flutter) | Los componentes de la plataforma, con `ui-ux-pro-max --stack` |
| Web de empresa, producto, tienda, local, SaaS o juego | `design-taste-frontend` |
| Cualquier otra página nueva, panel o pantalla de aplicación | `hallmark` |
| La persona nombra una | Esa |

- **Si la base es `hallmark`:** trata un `DESIGN.md` en la raíz como sistema cerrado que manda sobre lo suyo. Escríbelo antes de invocarla. Da por contestadas sus preguntas con el brief.
- **Si la base es `design-taste-frontend`:** no lee `DESIGN.md`. Pásale los colores con `start.mjs brand` y elige la tipografía entre sus parejas; anota en `DESIGN.md` lo que quede.

La que no es base participa solo en la etapa 2 y con una lectura final de sus prohibiciones. No ejecutes su generador, su plantilla ni su verificador: miden contra otra estructura y darían fallos falsos.

## Hoja de aportes

Notas de trabajo, máximo tres líneas por skill. No es un entregable.

```markdown
| Skill | Propone | Decisión | Motivo |
|---|---|---|---|
| ui-ux-pro-max | Rojo de equipo, Bebas Neue | Rechazado | Es el cliché del deporte |
| hallmark | La cancha como selector | Aceptado | Sale del tema y resuelve la tarea |
```

Cierra la hoja en `DESIGN.md`: idea, base, paleta por función, tipografía y escala, espaciado, bordes, imagen, movimiento, rasgo distintivo y qué se evita. Una decisión por línea, sin alternativas abiertas.

## Cuando se contradicen

Gana lo que esté más arriba:

1. Lo que pidió la persona y la marca existente
2. Accesibilidad AA (`accesibilidad.md`)
3. Que se complete la tarea principal
4. `DESIGN.md` cerrado
5. Las reglas de la base
6. Las demás

| Choque habitual | Resolución |
|---|---|
| Originalidad frente a convención | Convención en navegación, formularios y controles; originalidad en imagen, tipografía y composición |
| Dos paletas o parejas de fuentes | Una entera. Mezclar mitades rompe las dos |
| Tamaño táctil de 24 o 44 px | 44 en pantallas táctiles; 24 es el mínimo legal, no el objetivo |
| Alto de secciones y pliegue | La regla de la base; la otra no se aplica |
| Movimiento | La base decide el de la página; `microinteractions`, el de los controles |
| Datos plausibles o ninguno | Ninguno inventado; lo provisional va marcado |
| Más contenido o menos | Menos, salvo que falte algo para decidir |
| Sellos o firmas que una skill añade al código | Solo los de la base |

Dos revisiones que se contradicen: mira la captura y decide por el efecto en la persona que usa la pantalla.

## Fallos y ausencias

- **Una skill no está instalada:** sigue sin ella y dilo al final. No la instales.
- **Un verificador necesita algo que falta** (Chrome, `puppeteer-core`): no lo instales sin permiso; revisa con capturas del navegador disponible e indica qué quedó sin pasar.
- **`ui-ux-fixer` sin su archivo en línea:** usa sus referencias incluidas y llama a eso revisión solo con referencias.
- **Queda poco contexto:** conserva base, `web-typography`, `refactoring-ui` y `ux-heuristics`, en ese orden, y di cuáles no participaron.

## Ejemplo

**Pedido:** "Pantalla para reservar la cancha del colegio."

- **Brief:** estudiante de pie, móvil en una mano. Supuesto arriesgado: que miren el móvil antes de ir a la cancha.
- **Dirección:** `ui-ux-pro-max` sugiere rojo y tipografía de estadio, que se descarta por tópico. De Hallmark queda la cancha vista desde arriba como selector.
- **Base:** `hallmark`, porque es una pantalla de aplicación. `DESIGN.md` cerrado.
- **Diseño:** textos a 16 px, un solo color de acción, los turnos ocupados llevan también la palabra, y reservar ofrece "Deshacer".
- **Revisión:** no se distinguía "mi turno" de "ocupado"; se añade etiqueta y se vuelve a mirar.
- **Entrega:** una pantalla, un `DESIGN.md`, una lista corta de lo no comprobado.

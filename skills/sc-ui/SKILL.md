---
name: sc-ui
description: Lleva un diseño de interfaz o pieza visual de principio a fin y entrega una sola propuesta, coordinando las skills de diseño instaladas (taste, hallmark, ui-ux-pro-max, refactoring-ui, web-typography, ux-heuristics y otras). Cubre brief, dirección visual, pantallas y estados, accesibilidad WCAG 2.2 AA y revisión con hallazgos priorizados. Usar cuando se pida un brief de diseño, definir el estilo, diseñar o rediseñar una pantalla, web, app, cartel o componente, revisar un diseño antes de entregarlo o combinar varias skills de diseño ("design brief", "design review", "se ve genérico"). No es para gráficos de datos ni para fallos de código.
---

# sc-ui

Lleva un diseño del problema a una pieza revisada. Cuatro etapas; entra por la que haga falta.

| Lo que hay | Empieza en |
|---|---|
| Una idea o un pedido vago | 1. Brief |
| Brief claro, sin estilo | 2. Dirección |
| Dirección o sistema de diseño existente | 3. Diseño |
| Diseño ya hecho | 4. Revisión |

Un botón o un ajuste pequeño no necesita brief: aplica las etapas 3 y 4 a esa pieza.

## Un solo diseño entre varias skills

Esta skill dirige a las de diseño instaladas. Lee [references/orquesta.md](references/orquesta.md) antes de empezar una página, pantalla o rediseño: dice qué aporta cada una, cómo elegir la base y quién gana si se contradicen.

| Etapa | Invocar |
|---|---|
| 1. Brief | `ux-design-principles`, `lean-ux` |
| 2. Dirección | `ui-ux-pro-max`, `hallmark`, `design-taste-frontend` |
| 3. Diseño | **una** base, más `web-typography`, `refactoring-ui`, `design-everyday-things`, `microinteractions` |
| 4. Revisión | `ux-heuristics`, `ui-ux-fixer` |

- Todo se decide en un único `DESIGN.md`; solo la base construye. Las demás aportan o revisan.
- Base: `design-taste-frontend` para webs de empresa, producto o local; `hallmark` para otras páginas y pantallas nuevas; el sistema del proyecto si ya existe un diseño.
- Invoca cada una al llegar a su etapa. La entrega es una propuesta, no una por skill.

## 1. Brief

Extrae lo posible del proyecto (código, marca, `DESIGN.md`, contenido) y pregunta solo lo que falte y cambie el diseño, tres preguntas como mucho. Resume en una página:

```markdown
**Para quién y en qué situación:** …
**Tarea principal:** <una sola acción>
**Lo que debe entender en 5 segundos:** …
**Contenido real disponible:** textos, fotos, datos
**Restricciones:** marca, plataforma, tecnología, idiomas
**Referencias:** 2–3, y qué se toma de cada una (no "como X")
**Evitar:** …
**Funciona si:** <comprobable>
```

Sin contenido real, el diseño será genérico. Pídelo; si no existe, escribe un borrador plausible y márcalo como provisional. No inventes testimonios, cifras ni logotipos de clientes.

## 2. Dirección visual

Si el proyecto ya tiene sistema de diseño, úsalo y salta a la etapa 3. Las propuestas de las skills de esta etapa son candidatas: elige una dirección entera, no trozos de cada una.

1. Escribe la idea en una frase que salga del tema: "cuaderno de campo de un biólogo", no "moderno y limpio".
2. Define las decisiones mínimas: tipografías y escala, paleta con funciones (fondo, texto, acción, estado), espaciado, forma de bordes, tipo de imagen y **un** rasgo distintivo.
3. Prueba de sustitución: si al cambiar el nombre por el de otro negocio todo sigue encajando, la dirección aún es genérica. Rehaz el paso 1.
4. Cierra las decisiones en `DESIGN.md` y nombra la base.
5. Si hay duda real de gusto, presenta dos direcciones distintas de verdad y recomienda una. Si no, decide y sigue.

## 3. Diseño

Orden: estructura → jerarquía → detalle → movimiento. Cambiar la estructura después de pulir desperdicia el trabajo.

- **Estructura:** qué pantallas hay, cómo se llega y cómo se vuelve. Primero en 360 px de ancho, luego en grande.
- **Jerarquía:** un solo elemento dominante y una acción principal por pantalla. Entrecierra los ojos: lo importante debe seguir viéndose.
- **Estados:** vacío, cargando, error, éxito, contenido largo, sin permiso, foco, deshabilitado. Diseña los que esa pantalla puede tener.
- **Texto:** botones que nombran la acción ("Guardar cambios"); errores que dicen qué pasó y cómo salir.
- **Movimiento:** solo si explica un cambio o confirma una acción. Respeta `prefers-reduced-motion`.
- **Accesibilidad:** se diseña aquí, no al final. Umbrales y cómo comprobarlos: [references/accesibilidad.md](references/accesibilidad.md).

Si se construye en código, respeta el stack y los componentes que ya existen. No añadas dependencias sin pedir permiso.

## 4. Revisión

Mira el resultado **renderizado**, no el código: captura en móvil y escritorio, tema claro y oscuro si existen, y recorre la tarea principal con teclado. Si no puedes renderizar, dilo y limita las conclusiones.

Método, gravedad y formato de hallazgos: [references/revision.md](references/revision.md).

Corrige lo bloqueante y lo grave, vuelve a mirar y repite hasta que no quede ninguno. Si solo pidieron opinión, entrega hallazgos y no edites.

## Entregables

| Etapa | Entrega |
|---|---|
| Brief | La página de arriba |
| Dirección | Idea, decisiones y motivo; en `DESIGN.md`, que es la fuente única |
| Diseño | Archivos o código, lista de estados cubiertos |
| Revisión | Hallazgos priorizados, qué se corrigió, qué no se pudo comprobar |

## Ejemplo

**Pedido:** "Hazme la pantalla para reservar la cancha del colegio, que no se vea genérica."

> **Tarea principal:** reservar un turno libre en menos de cuatro toques, de pie y con el móvil en una mano.
> **Idea:** la pizarra del entrenador: la cancha vista desde arriba es el selector de turnos.
> **Decisiones:** verde pizarra de fondo, trazo de tiza para lo libre, bloque sólido para lo ocupado; el estado también va escrito, no solo en color.
> **Estados:** sin turnos hoy (ofrece el siguiente día libre), turno recién ocupado por otra persona (explica y propone el más cercano), sin conexión.
> **Revisión:** *Grave* — la tiza sobre verde da 3,1:1 en texto pequeño; subir la luminosidad hasta 4,5:1.

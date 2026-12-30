<p align="center">
  <img src="docs/portada.png" alt="SkillFonia. 19 skills de Claude Code, un solo resultado. Diecinueve líneas se unen y terminan en una sola nota musical." width="100%" />
</p>

**SkillFonia instala 19 skills para Claude Code que trabajan como una orquesta: cuatro dirigen y quince tocan.** Pides un plan, un diseño o un video y recibes una sola propuesta, no quince opiniones.

https://github.com/user-attachments/assets/dd9a6bcb-99de-42a7-81a2-8ed77a4d3093

<p align="center"><sub>Presentación de 27 segundos, con música. Hecha con <code>sc-video-gen</code> y Blender.</sub></p>

[Instalar](#instalar) · [Qué puedes pedir](#qué-puedes-pedir) · [Cómo sale un solo diseño](#cómo-sale-un-solo-diseño) · [Con y sin sc-ui](#la-misma-página-con-y-sin-sc-ui) · [Seguridad](#qué-hace-y-qué-no-hace-el-instalador) · [Autores](#autores)

## Instalar

Necesitas [Claude Code](https://code.claude.com/docs/en/overview), [Python](https://www.python.org/downloads/) 3.8 o posterior y [git](https://git-scm.com).

```bash
git clone https://github.com/BenjaminG-dev-sys/skillfonia.git
python skillfonia/skillfonia.py
```

Te enseña la lista, pregunta y copia las skills en `~/.claude/skills` (unos 53 MB). Las que ya tengas se quedan como están. Si en tu equipo Python se llama `python3`, usa ese nombre.

Después abre Claude Code y prueba:

```text
/sc-ui Diseña la web de una cafetería de barrio
```

<details>
<summary>Más opciones: simular, instalar solo una parte, actualizar</summary>

<br>

Ejecútalas dentro de la carpeta `skillfonia`.

| Quiero… | Comando |
|---|---|
| Ver qué haría, sin descargar nada | `python skillfonia.py --simular` |
| Solo las cuatro que dirigen | `python skillfonia.py --solo sc` |
| Las que dirigen y las de diseño | `python skillfonia.py --solo sc diseno` |
| Poner las versiones de este repositorio en las que ya tengo | `python skillfonia.py --reemplazar` |
| Instalar en otra carpeta | `python skillfonia.py --destino ruta/skills` |

Para desinstalar una skill, borra su carpeta de `~/.claude/skills`.

</details>

## Qué puedes pedir

Escribe el comando o pide la tarea con tus palabras.

| Skill | Qué entrega | Prueba con |
|---|---|---|
| `/sc-plan` | Alcance, hitos, tareas, dependencias, riesgos y criterios de éxito | "Organiza el club de robótica por fases" |
| `/sc-ui` | Brief, dirección visual, pantallas, accesibilidad y revisión | "Diseña la web de una cafetería de barrio" |
| `/sc-video-gen` | Guion por escenas, storyboard, voz, subtítulos y control de calidad | "Reel de 30 s para el club de ciencias" |
| `/sc-skill-master` | Skills nuevas, evaluadas o mejoradas, y cuál conviene usar | "¿Qué skill uso para una presentación?" |

## Cómo sale un solo diseño

Varias skills de diseño a la vez suelen dar varias webs mezcladas. `sc-ui` hace entrar a cada una en su momento, como en una partitura. **Solo una construye**; las demás aportan antes o revisan después.

<p align="center">
  <img src="docs/partitura.png" alt="Partitura con once skills en filas y cuatro etapas en compases: brief, dirección, diseño y revisión. sc-ui dirige de principio a fin, design-taste-frontend construye en la etapa de diseño y todo se anota en DESIGN.md. La tabla siguiente lo detalla." width="820" />
</p>

| Etapa | Quién entra | Qué queda decidido |
|---|---|---|
| Brief | `ux-design-principles`, `lean-ux` | Para quién es y qué hay que comprobar |
| Dirección | `ui-ux-pro-max`, `hallmark`, `design-taste-frontend` | Una idea, una paleta y una tipografía |
| Diseño | La que construye, con `web-typography`, `refactoring-ui`, `design-everyday-things` y `microinteractions` | Pantallas y estados |
| Revisión | `ux-heuristics`, `ui-ux-fixer` | Qué corregir antes de entregar |

La partitura muestra el caso de una web de empresa o producto, donde construye `design-taste-frontend`. En otras páginas y pantallas nuevas construye `hallmark`, y si ya existe un diseño, manda el del proyecto. Las reglas completas, incluido quién gana cuando dos se contradicen, están en [orquesta.md](skills/sc-ui/references/orquesta.md).

`sc-video-gen` sigue la misma idea: cierra guion y storyboard, y después pasa la animación y el render a HyperFrames.

## La misma página, con y sin `sc-ui`

Página de presentación de [DeLey](https://github.com/BenjaminG-dev-sys/deley), un facturador electrónico para Ecuador. Las dos versiones usan los mismos textos, capturas y logo.

<p align="center">
  <img src="docs/comparacion-inicio.png" alt="Primera pantalla de las dos versiones. Sin skill: título centrado sobre un fondo degradado y, debajo, la captura entera de la app en pequeño, cortada por el borde de la pantalla. Con sc-ui: título a la izquierda y la captura recortada y ampliada dentro de un talonario verde con hoja amarilla detrás." width="100%" />
</p>

| | Sin skill | Con `sc-ui` |
|---|---|---|
| Textos del contenido presentes | 48 de 48 | 48 de 48 |
| Texto de 20 px de la app, tal como se ve en las capturas del móvil | 3,6–5 px | 10,7–13,2 px |
| Textos por debajo del contraste mínimo (4,5:1) | 2 | 0 |
| Letra más pequeña de la página | 14,4 px | 16 px |
| Menú en el móvil | No aparece | Funciona |
| Transiciones con movimiento reducido activado | 8 | 0 |
| Alto de la página en escritorio | 4197 px | 4551 px |
| Fuentes descargadas | 0 kB | 66 kB |

<details>
<summary>Ver las páginas completas, en escritorio y en móvil</summary>

<br>

<img src="docs/comparacion-escritorio.jpg" alt="Las dos páginas completas en escritorio. Sin skill: tarjetas iguales con emojis y capturas en miniatura. Con sc-ui: lista con líneas de factura, capturas ampliadas y pasos como talones recortables." width="100%" />

<img src="docs/comparacion-movil.jpg" alt="Las dos páginas completas en móvil. Sin skill, las capturas de la app se ven enteras y muy pequeñas. Con sc-ui, cada captura muestra solo la parte que se explica, a un tamaño legible." width="100%" />

</details>

**Qué demuestra y qué no.** Es una sola página y las dos versiones las hizo la misma sesión de Claude, así que no es una prueba independiente. La versión sin skill se escribió primero, de una pasada, y no se volvió a tocar; la de `sc-ui` pasó por su etapa de revisión y corrección. No la han probado usuarios reales ni un lector de pantalla.

## Qué hace y qué no hace el instalador

- **Usa versiones fijas.** Descarga el commit exacto anotado en [fuentes.json](fuentes.json). Si un autor cambia algo mañana, no te llega sin avisar.
- **Conserva lo tuyo.** Si ya tienes una skill con ese nombre, no la toca. Con `--reemplazar` guarda antes una copia en `~/.claude/skills-respaldo`.
- **No ejecuta nada de lo descargado** ni instala programas.
- **Un fallo no arrastra al resto.** Vuelve a ejecutarlo y solo reintenta lo que falta.

Una skill son instrucciones que Claude seguirá, y algunas incluyen scripts. Míralas antes de usarlas en un proyecto delicado.

Algunas funciones necesitan programas aparte: Node.js 22 o posterior y Chrome para los verificadores de taste y para HyperFrames, y `ffmpeg` para revisar y exportar videos.

## Autores

Las cuatro `sc-*` y el instalador son de este repositorio, con licencia [MIT](LICENSE). Las otras quince son trabajo de sus autores: aquí no se copian, el instalador las descarga de su repositorio e incluye su licencia.

| Skills | Autor | Licencia |
|---|---|---|
| `refactoring-ui`, `web-typography`, `ux-heuristics`, `design-everyday-things`, `microinteractions`, `lean-ux` | [wondelai/skills](https://github.com/wondelai/skills) | MIT |
| `ux-design-principles` | [sbrudz/agent-skills](https://github.com/sbrudz/agent-skills) | MIT |
| `ui-ux-fixer` | [nerdstalker/ui-ux-fixer](https://github.com/nerdstalker/ui-ux-fixer) | MIT |
| `design-taste-frontend` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT |
| `hallmark` | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |

## Estado

- **Comprobado en Windows 11:** instalación completa, conservación de las existentes, reemplazo con copia, fallo de descarga, estructura de las skills y [una página completa con `sc-ui`](#la-misma-página-con-y-sin-sc-ui) y un video completo con `sc-video-gen`, el del principio.
- **Sin comprobar:** macOS y Linux, un video renderizado con HyperFrames (el del principio usa Blender) y con qué frecuencia se activan solas las `sc-*`. Los casos de prueba están en la carpeta `evals/` de cada una.

Dos comprobaciones que puedes usar por separado, desde la carpeta `skillfonia`:

```bash
python skills/sc-skill-master/scripts/validar_skill.py skills/sc-plan
python skills/sc-video-gen/scripts/revisar_video.py video.mp4 --srt subtitulos.srt
```

## Inspiración

Las skills parten de las [buenas prácticas de Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), de Anthropic, y de [awesome-claude-code-skills-collections](https://github.com/zhuyansen/awesome-claude-code-skills-collections). La forma de presentar este repositorio aprende de [Hallmark](https://github.com/Nutlope/hallmark), [Taste Skill](https://github.com/Leonxlnx/taste-skill), [Superpowers](https://github.com/obra/superpowers) y [Archify](https://github.com/tt-a1i/archify).

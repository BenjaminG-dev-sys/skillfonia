# sc-skills

**Cuatro skills en español para Claude Code que planifican, diseñan, hacen videos y crean más skills.** Dirigen a otras 15 skills de código abierto para que el resultado sea uno solo, no quince opiniones.

Se instalan juntas con **Batuta**, el instalador incluido.

## Instalar

Necesitas [Claude Code](https://code.claude.com/docs/en/overview), [Python](https://www.python.org/downloads/) 3.8 o posterior y [git](https://git-scm.com).

```bash
git clone https://github.com/BenjaminG-dev-sys/sc-skills.git
cd sc-skills
python batuta.py
```

Batuta enseña la lista, pregunta y copia 19 skills en `~/.claude/skills` (unos 53 MB). Si en tu equipo Python se llama `python3`, usa ese nombre.

| Quiero… | Comando |
|---|---|
| Ver qué haría, sin descargar nada | `python batuta.py --simular` |
| Solo las cuatro propias | `python batuta.py --solo sc` |
| Las propias y las de diseño | `python batuta.py --solo sc diseno` |
| Actualizar las que ya tengo | `python batuta.py --reemplazar` |
| Instalar en otra carpeta | `python batuta.py --destino ruta/skills` |

## Usar

Escribe el comando o pide la tarea con tus palabras.

| Skill | Qué entrega | Prueba con |
|---|---|---|
| `/sc-skill-master` | Skills nuevas, evaluadas o mejoradas, y cuál conviene usar | "¿Qué skill uso para una presentación?" |
| `/sc-plan` | Alcance, hitos, tareas, dependencias, riesgos y criterios de éxito | "Organiza el club de robótica por fases" |
| `/sc-ui` | Brief, dirección visual, pantallas, accesibilidad y revisión | "Diseña la web de una cafetería de barrio" |
| `/sc-video-gen` | Guion por escenas, storyboard, voz, subtítulos y control de calidad | "Reel de 30 s para el club de ciencias" |

## Cómo sale un solo diseño

`sc-ui` llama a cada skill en su etapa y anota las decisiones en un único `DESIGN.md`. Solo una construye; las demás aportan o revisan.

```mermaid
flowchart LR
  A["Brief<br/>ux-design-principles<br/>lean-ux"] --> B["Dirección<br/>ui-ux-pro-max<br/>hallmark<br/>design-taste-frontend"]
  B --> C["DESIGN.md<br/>una sola decisión"]
  C --> D["Diseño<br/>una base construye<br/>web-typography<br/>refactoring-ui<br/>design-everyday-things<br/>microinteractions"]
  D --> E["Revisión<br/>ux-heuristics<br/>ui-ux-fixer"]
  E -->|corregir| D
```

La base es taste para webs de empresa o producto, y Hallmark para otras páginas y pantallas nuevas. Si ya existe un diseño, manda el del proyecto. Las reglas completas están en [orquesta.md](skills/sc-ui/references/orquesta.md).

`sc-video-gen` hace lo mismo con el video: cierra guion y storyboard, y pasa la animación y el render a HyperFrames.

## Qué instala Batuta y de quién es

| Skills | Autor | Licencia |
|---|---|---|
| `sc-*` | Este repositorio | |
| `refactoring-ui`, `web-typography`, `ux-heuristics`, `design-everyday-things`, `microinteractions`, `lean-ux` | [wondelai/skills](https://github.com/wondelai/skills) | MIT |
| `ux-design-principles` | [sbrudz/agent-skills](https://github.com/sbrudz/agent-skills) | MIT |
| `ui-ux-fixer` | [nerdstalker/ui-ux-fixer](https://github.com/nerdstalker/ui-ux-fixer) | MIT |
| `design-taste-frontend` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | MIT |
| `hallmark` | [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | MIT |
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use` | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 |

El trabajo de esas 15 skills es de sus autores. Este repositorio no las copia: Batuta las descarga del suyo e incluye su licencia.

## Qué hace y qué no hace Batuta

- **Versiones fijas.** Descarga el commit exacto anotado en [fuentes.json](fuentes.json), con el que se preparó este conjunto. Si un autor cambia algo mañana, no te llega sin avisar.
- **Conserva lo tuyo.** Si ya tienes una skill con ese nombre, la deja como está. Con `--reemplazar` guarda antes una copia en `~/.claude/skills-respaldo`.
- **No ejecuta nada de lo descargado** ni instala programas.
- **Un fallo no arrastra al resto.** Vuelve a ejecutarlo y solo reintenta lo que falta.

Una skill son instrucciones que Claude seguirá, y algunas incluyen scripts. Míralas antes de usarlas en un proyecto delicado.

Para desinstalar una, borra su carpeta de `~/.claude/skills`.

## Programas opcionales

| Programa | Para qué |
|---|---|
| Node.js 22 o posterior y Chrome | Los verificadores de taste; HyperFrames |
| `ffmpeg` | Revisar y exportar videos |

## Estado

- **Comprobado en Windows 11:** instalación completa, conservación de las existentes, reemplazo con copia, fallo de descarga y estructura de las skills.
- **Sin comprobar:** macOS y Linux, y con qué frecuencia se activan solas las `sc-*`. Los casos de prueba están en `evals/`.

Comprobar una skill o un video:

```bash
python skills/sc-skill-master/scripts/validar_skill.py skills/sc-plan
python skills/sc-video-gen/scripts/revisar_video.py video.mp4 --srt subtitulos.srt
```

## Inspiración

[Buenas prácticas de Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), de Anthropic, y [awesome-claude-code-skills-collections](https://github.com/zhuyansen/awesome-claude-code-skills-collections).

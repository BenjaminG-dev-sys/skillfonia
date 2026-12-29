# sc-skills

Cuatro skills en español para [Claude Code](https://code.claude.com/docs/en/skills): planificar, diseñar, hacer videos y crear más skills.

| Skill | Qué hace | Prueba con |
|---|---|---|
| `sc-skill-master` | Crea, evalúa y mejora skills, y dice cuál usar | "¿Qué skill uso para una presentación?" |
| `sc-plan` | Alcance, hitos, tareas, dependencias, riesgos y criterios de éxito | "Organiza el club de robótica por fases" |
| `sc-ui` | Brief, dirección visual, accesibilidad y revisión, con un solo diseño final | "Brief y estilo para la web de una cafetería" |
| `sc-video-gen` | Guion por escenas, storyboard, voz, subtítulos y control de calidad | "Reel de 30 s para el club de ciencias" |

## Instalar

Copia las carpetas de `skills/` a `~/.claude/skills/`. Si ya tienes una con el mismo nombre, no la reemplaces sin mirarla antes.

PowerShell:

```powershell
Copy-Item -Recurse skills\* "$HOME\.claude\skills\"
```

macOS o Linux:

```bash
mkdir -p ~/.claude/skills && cp -Rn skills/. ~/.claude/skills/
```

Después escribe `/sc-plan`, `/sc-ui`, etc., o pide la tarea con tus palabras.

## Requisitos

- Los scripts usan Python 3 sin paquetes adicionales.
- La revisión de video necesita `ffmpeg` y `ffprobe`.
- `sc-ui` coordina otras skills de diseño que **no están incluidas**: `design-taste-frontend`, `hallmark`, `ui-ux-pro-max`, `refactoring-ui`, `web-typography`, `ux-heuristics`, `design-everyday-things`, `ux-design-principles`, `ui-ux-fixer`, `microinteractions` y `lean-ux`. Son de sus autores. Si falta alguna, `sc-ui` sigue sin ella.

## Comprobar

```bash
python skills/sc-skill-master/scripts/validar_skill.py skills/sc-plan
python skills/sc-video-gen/scripts/revisar_video.py video.mp4 --srt subtitulos.srt
```

## Estado

La estructura y la invocación directa están comprobadas. La activación automática todavía no se ha medido; los casos de prueba están en `evals/` dentro de cada skill.

## Fuentes de inspiración

- [Buenas prácticas de Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), de Anthropic
- [awesome-claude-code-skills-collections](https://github.com/zhuyansen/awesome-claude-code-skills-collections)

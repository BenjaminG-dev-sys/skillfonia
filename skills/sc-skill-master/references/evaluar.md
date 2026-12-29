# Evaluar una skill

## Casos de invocación

`evals/triggers.json` es una lista de frases con el resultado esperado:

```json
[
  {"query": "frase tal como la escribiría la persona", "should_trigger": true},
  {"query": "frase parecida que corresponde a otra cosa", "should_trigger": false}
]
```

- Mínimo 3 positivas y 3 negativas; 8 y 8 si la skill es importante.
- Positivas: varía tono, longitud e idioma. Incluye alguna que no nombre la skill ni su tema de forma literal.
- Negativas: casi aciertos. "Escribe una función de Fibonacci" no prueba nada; para una skill de planes, "¿a qué hora es mi reunión de planificación?" sí.
- Que la tarea tenga cierta entidad. Claude resuelve directamente lo trivial y no consulta ninguna skill.

El script solo informa de la **primera skill** que se invoca en una sesión nueva. Un fallo aislado puede ser azar: repite con `--veces 3` antes de cambiar la descripción.

## Leer los fallos

| Resultado | Causa probable |
|---|---|
| Positiva → ninguna skill | Descripción sin los términos usados, o tarea demasiado simple |
| Positiva → otra skill | Solapamiento: precisa el entregable o acepta que la otra es mejor |
| Negativa → esta skill | Descripción demasiado amplia |
| Falla en todas | La skill no se carga: revisa el frontmatter y pruébala con `/nombre` |

Ganar a una especialista no es el objetivo. Si otra skill resuelve mejor ese caso, corrige la prueba, no la descripción.

## Calidad del resultado

1. Elige tres tareas reales: una típica, una con datos incompletos y una límite.
2. Escribe de 3 a 6 comprobaciones por tarea, verificables mirando el resultado ("cada tarea tiene criterio de terminado").
3. Ejecuta cada tarea en una sesión nueva con la skill y otra sin ella. La sesión que escribió la skill no sirve de juez: ya conoce la intención.
4. Compara. Una comprobación que se cumple igual sin la skill no demuestra nada; quítala o hazla más exigente.
5. Mira también el recorrido: referencias que nunca se leen sobran; las que se leen siempre van en SKILL.md.

Prueba con los modelos que se vayan a usar: los pequeños necesitan más guía, a los grandes les sobra.

## Informe

```markdown
## <skill> — evaluación
Estructura: OK / errores
Invocación: x/y positivas, x/y negativas (modelo, repeticiones)
Calidad: comprobaciones cumplidas con skill vs. sin skill
Fallos: frase → esperado → obtenido → causa
Siguiente cambio: uno
Sin probar: …
```

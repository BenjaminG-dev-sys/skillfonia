# Plantilla y ejemplo de plan

## Contenido
- Plantilla
- Añadidos del nivel completo
- Ejemplo: inscripciones en línea
- Adaptar según el proyecto

## Plantilla

Omite las secciones que no aporten; no las rellenes por cumplir.

```markdown
# Plan: <nombre>

**Objetivo:** <cambio observable y para quién>
**Nivel:** estándar | completo
**Estado:** borrador | aprobado | en marcha

## Alcance
- Entra: …
- No entra: …
- Después: …

## Supuestos y decisiones pendientes
| # | Supuesto o decisión | Si resulta falso / quién decide |
|---|---|---|

## Hitos
| Hito | Qué se puede enseñar | Se avanza cuando |
|---|---|---|

## Tareas
| ID | Tarea | Terminado cuando | Depende de | Responsable |
|---|---|---|---|---|

**Cadena más larga:** T1 → T3 → T6
**En paralelo:** T2, T4
**Externas:** …

## Riesgos
| Riesgo | Prob. / impacto | Señal temprana | Prevención | Si ocurre |
|---|---|---|---|---|

## Criterios de éxito
- Se entregó: …
- Funcionó: <medida, cómo se mide, umbral>

## Siguiente paso
…
```

## Añadidos del nivel completo

- **Registro de decisiones:** decisión, alternativas descartadas, motivo, qué la haría cambiar.
- **Prueba previa:** versión mínima con poca gente o datos de prueba antes de la salida real.
- **Marcha atrás:** qué señal obliga a retroceder, quién lo decide, pasos y qué no se puede deshacer.

## Ejemplo: inscripciones en línea

**Pedido:** "Quiero que las inscripciones al club de ciencias dejen de ser en papel."

**Objetivo:** las familias inscriben a un estudiante desde el móvil y la coordinadora ve la lista al día sin transcribir nada.

**Alcance**
- Entra: formulario, confirmación por correo, lista exportable.
- No entra: pagos, cuentas de usuario, app.
- Después: lista de espera automática.

**Supuestos y decisiones**

| # | Supuesto o decisión | Si resulta falso / quién decide |
|---|---|---|
| S1 | Casi todas las familias tienen correo | Añadir confirmación en pantalla para imprimir |
| D1 | Qué datos de menores se guardan y hasta cuándo | Decide dirección; bloquea T2 |

**Hitos**

| Hito | Qué se puede enseñar | Se avanza cuando |
|---|---|---|
| H1 Datos acordados | Lista de campos aprobada | Dirección aprueba D1 |
| H2 Prueba real | 5 familias se inscriben | 5 de 5 lo logran sin ayuda |
| H3 Abierto a todos | Enlace publicado | La coordinadora exporta la lista ella sola |

**Tareas**

| ID | Tarea | Terminado cuando | Depende de |
|---|---|---|---|
| T1 | Acordar campos y conservación de datos | Hay lista aprobada por escrito | D1 |
| T2 | Construir el formulario | Rechaza datos incompletos y guarda uno válido | T1 |
| T3 | Enviar confirmación | Llega a dos proveedores de correo distintos | T2 |
| T4 | Redactar el aviso a familias | La coordinadora lo aprueba | — |
| T5 | Probar con 5 familias | Fallos anotados y corregidos | T2, T3 |
| T6 | Publicar y retirar el papel | Enlace activo y aviso enviado | T4, T5 |

**Cadena más larga:** T1 → T2 → T3 → T5 → T6. **En paralelo:** T4. **Externa:** aprobación de dirección.

**Riesgos**

| Riesgo | Prob. / impacto | Señal temprana | Prevención | Si ocurre |
|---|---|---|---|---|
| Dirección tarda en aprobar los datos | Media / alto | Sin respuesta al primer mensaje | Llevar una propuesta mínima ya escrita | Empezar solo con nombre, curso y contacto |
| Familias sin internet | Media / medio | Preguntas en la prueba | Punto de ayuda en secretaría | La coordinadora inscribe por ellas en el mismo formulario |

**Éxito.** Se entregó: formulario y exportación en uso. Funcionó: ninguna inscripción transcrita a mano en la primera convocatoria.

**Siguiente paso:** enviar a dirección la propuesta de campos (T1).

## Adaptar según el proyecto

| Tipo | Cuida especialmente |
|---|---|
| Software | Primer hito que recorra todo el sistema de punta a punta, aunque sea mínimo; pruebas y marcha atrás |
| Evento | Permisos, plan alternativo, quién decide durante el evento |
| Escolar | Rúbrica como criterio de éxito; reparto claro en grupo |
| Contenido o campaña | Público y mensaje antes que formatos; aprobaciones |
| Investigación | La pregunta y qué resultado haría parar |

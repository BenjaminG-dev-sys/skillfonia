---
name: sc-plan
description: Convierte una idea o proyecto en un plan accionable con alcance, hitos, tareas, dependencias, riesgos y criterios de éxito. Usar cuando se pida planificar, organizar, hacer un roadmap, dividir un proyecto en fases o tareas, ordenar por dónde empezar o replantear un plan que se atascó, sea de software, escolar, un evento o contenido (también "project plan", "break this down"). No es para agendar citas ni para revisar la arquitectura de código.
---

# sc-plan

Deja un plan que otra persona podría ejecutar sin preguntar. Un plan sirve para decidir: qué entra, qué no, qué va primero y cuándo parar.

## Tamaño del plan

Elige el menor que baste y dilo en una línea.

| Caso | Nivel | Qué entregar |
|---|---|---|
| Un entregable, sin terceros | **Rápido** | Objetivo, "terminado cuando", 3–8 tareas en orden, el riesgo principal |
| Varias piezas o personas | **Estándar** | Plantilla completa |
| Caro, público o difícil de deshacer | **Completo** | Plantilla, más registro de decisiones, plan de marcha atrás y prueba previa |
| Ya hay un plan y no avanza | **Replantear** | Ver [Replantear](#replantear) |

## Flujo

1. **Contexto.** Lee lo que ya existe (repo, notas, conversación) antes de preguntar. Pregunta como mucho tres cosas, y solo si la respuesta cambia el plan. Lo demás va como supuesto marcado.
2. **Resultado.** Escribe el objetivo como un cambio observable, no como actividad: "las familias se inscriben solas desde el móvil", no "hacer una web".
3. **Alcance.** Lista qué entra, qué no entra y qué queda para después. "No entra" es la parte más útil: si está vacía, falta pensar.
4. **Hitos.** Cada hito es algo que se puede enseñar o probar, con una condición de paso. Pon primero lo que más incertidumbre quita, no lo más fácil.
5. **Tareas.** Verbo + objeto + "terminado cuando". Si no puedes escribir cómo se comprueba, divídela o conviértela en una investigación con una pregunta concreta.
6. **Dependencias.** Señala qué bloquea a qué, la cadena más larga y qué puede ir en paralelo. Separa las externas (permisos, proveedores, otra gente): son las que más frenan.
7. **Riesgos.** De tres a cinco reales. Cada uno con señal temprana, prevención y qué hacer si ocurre.
8. **Criterios de éxito.** Medibles y comprobables al terminar. Distingue "se entregó" de "funcionó".
9. **Revisión.** Pasa la lista de abajo y corrige antes de entregar.

## Tiempo y cifras

- **Sin fechas, semanas ni duraciones** salvo que la persona las dé o las pida. Usa fases con condiciones para avanzar: quien decide el cuándo es ella.
- Si da una fecha límite, planifica hacia atrás desde ella y di qué se recorta si no cabe.
- Precios, metas y presupuestos no decididos: `por definir`, con quién lo decide. No los inventes.

## Revisión antes de entregar

- [ ] Cada tarea contribuye a un hito y cada hito al objetivo; lo que sobra se quita
- [ ] Toda tarea tiene "terminado cuando"
- [ ] No hay dependencias circulares ni tareas que usen algo que nadie produce
- [ ] El primer paso se puede empezar hoy sin esperar a nadie
- [ ] Supuestos y decisiones pendientes están a la vista
- [ ] No hay fechas ni cifras inventadas

## Entregable

Plantilla completa y ejemplo desarrollado: [references/plantilla-y-ejemplo.md](references/plantilla-y-ejemplo.md). Léela para los niveles estándar y completo.

Por defecto responde en la conversación. Si el plan se va a usar durante el trabajo, guárdalo como `PLAN.md` en el proyecto (o el nombre que ya se use allí); si ya existe uno, actualízalo en vez de crear otro.

Termina con el **siguiente paso concreto** y, si la hay, la única decisión que bloquea. Planificar no autoriza a ejecutar: espera el visto bueno, salvo que ya lo hayan dado.

## Replantear

1. Compara plan y realidad: hecho, a medias, sin tocar.
2. Busca la causa: alcance que creció, dependencia externa, tarea demasiado grande o decisión sin dueño.
3. Ofrece una recomendación (recortar, reordenar o parar) con lo que se pierde.
4. Reescribe solo lo que cambia y anota el motivo.

## Ejemplo rápido

**Pedido:** "Ayúdame a organizar un torneo de fútbol del colegio."

> **Nivel:** estándar. **Objetivo:** 8 equipos juegan un torneo completo con árbitro y sin choques con clases.
> **No entra:** transmisión en vivo, equipos de otros colegios.
> **Hito 1 — Permiso y cancha confirmados.** Se avanza cuando la dirección lo aprueba por escrito.
> **T1.** Pedir permiso a dirección. *Terminado cuando:* hay respuesta escrita con espacios permitidos. Bloquea T2 y T3.
> **Riesgo:** lluvia. *Señal:* pronóstico la víspera. *Prevención:* espacio cubierto reservado. *Si ocurre:* formato corto bajo techo.
> **Éxito:** se juegan todos los partidos y al menos 6 de 8 equipos repetirían. *(cifra propuesta, por confirmar)*
> **Siguiente paso:** redactar la solicitud a dirección.

## Con otras skills

Si parte del plan es una interfaz o un video, deja aquí solo el hito y su condición de paso; el detalle lo llevan `sc-ui` y `sc-video-gen`. Para revisar a fondo la arquitectura de una función de software o preparar la salida a producción, usa una skill especializada si está instalada.

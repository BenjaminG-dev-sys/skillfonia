# Revisión de diseño

## Orden

Mira en este orden; un problema de arriba hace irrelevantes los de abajo.

1. **Propósito:** ¿se entiende en 5 segundos qué es y qué hacer?
2. **Tarea:** ¿se completa la acción principal? Recórrela, no la supongas.
3. **Jerarquía:** ¿lo primero que se ve es lo más importante?
4. **Contenido:** ¿es real, claro y sin relleno? ¿Aguanta textos largos y listas vacías?
5. **Consistencia:** mismos elementos, mismo aspecto; espaciados y tamaños de una escala.
6. **Accesibilidad:** lista de `accesibilidad.md`.
7. **Carácter:** ¿se reconoce la idea de la dirección visual, o podría ser de cualquiera?

## Gravedad

| Nivel | Significado |
|---|---|
| Bloqueante | Alguien no puede completar la tarea |
| Grave | La completa con error, confusión o esfuerzo notable; o incumple AA |
| Menor | Molesta, pero no estorba |
| Gusto | Opinión; se marca como tal y no obliga |

## Formato de hallazgo

```markdown
**[Grave] El error de pago no dice qué corregir** — Pago, móvil 360 px
Se ve: "Error 402" en rojo, arriba y fuera de la vista.
Efecto: la persona pulsa Pagar otra vez.
Cambio: mensaje junto a la tarjeta: "El banco rechazó la tarjeta. Prueba otra o contacta con tu banco."
```

Cada hallazgo señala un lugar, lo observado, el efecto en la persona y un cambio concreto. "Mejorar el espaciado" no es un hallazgo.

## Informe

```markdown
## Revisión: <pieza>
**Veredicto:** listo | listo con cambios | rehacer <etapa>
**Comprobado en:** tamaños, temas, teclado
**Funciona bien:** 1–3 cosas que conviene conservar
**Hallazgos:** ordenados por gravedad (máximo 10; agrupa los repetidos)
**Sin comprobar:** …
```

Si casi todo es "Gusto", el diseño está listo: dilo.

# Crear una skill

## Contenido
- Formato
- Descripción
- Cuerpo
- Cuánta libertad dar
- Plantilla
- Lista final

## Formato

- Carpeta `~/.claude/skills/<nombre>/SKILL.md` (todos los proyectos) o `.claude/skills/<nombre>/SKILL.md` (uno solo). Con el mismo nombre, la personal gana a la del proyecto.
- `name`: hasta 64 caracteres, minúsculas, números y guiones; sin "claude" ni "anthropic". Igual que la carpeta.
- `description`: obligatoria, hasta 1024 caracteres, sin etiquetas XML.
- Rutas con `/`, también en Windows.
- Campos opcionales útiles en Claude Code: `disable-model-invocation: true` (solo se lanza a mano; bueno para acciones con efectos externos), `argument-hint`, `allowed-tools`. No los añadas sin motivo.

## Descripción

Es lo único que Claude ve antes de decidir. Va en tercera persona y responde a dos cosas: qué hace y cuándo usarla. Pon lo principal al inicio: con muchas skills instaladas la lista se recorta por el final.

| Floja | Por qué falla | Mejor |
|---|---|---|
| "Ayuda con documentos" | No dice qué hace ni cuándo | "Extrae tablas de facturas en PDF a CSV. Usar cuando se pidan datos de facturas o recibos escaneados." |
| "Puedo ayudarte a escribir commits" | Primera persona | "Redacta mensajes de commit a partir del diff. Usar al pedir un commit o revisar cambios preparados." |
| "Experto en marketing" | Un rol, no un entregable | "Escribe secuencias de correo de bienvenida. Usar cuando se pida onboarding por email." |

Incluye los términos que la persona escribiría, en los idiomas que usa. Si hay una vecina parecida, nombra el límite en media frase.

## Cuerpo

- Menos de 500 líneas; lo normal es 60–150.
- Solo lo que Claude no sabe ya: preferencias, criterios, umbrales, orden, errores conocidos. No expliques qué es un PDF.
- Detalle en `references/`, enlazado directamente desde SKILL.md (un solo nivel) y diciendo cuándo leerlo. Índice al inicio si pasa de 100 líneas.
- Da una opción por defecto y una salida para el caso raro, no un catálogo.
- Un término por concepto en todo el texto.
- Sin datos que caduquen (precios, "la última versión"). Indica dónde comprobarlos.
- Explica el motivo de cada regla importante: permite aplicarla bien en casos no previstos.

## Cuánta libertad dar

| Tarea | Forma |
|---|---|
| Muchas soluciones válidas (redactar, diseñar) | Criterios y ejemplos |
| Hay un patrón preferido | Plantilla o script con parámetros |
| Frágil o irreversible | Script exacto y verificación antes de seguir |

Los scripts deben resolver sus errores con mensajes claros y declarar lo que necesitan. Indica si se ejecutan o solo se leen.

## Plantilla

```markdown
---
name: <nombre>
description: <Verbo en tercera persona + entregable>. Usar cuando <situaciones y frases reales>. <Límite, si hay vecina>.
---

# <nombre>

<Una frase: qué deja hecho.>

## Flujo
1. <Entrada mínima; qué asumir si falta>
2. <Trabajo>
3. <Comprobación; si falla, volver a 2>

## Entregable
<Plantilla o lista de archivos>

## Ejemplo
Entrada: <pedido real>
Salida: <fragmento del resultado>
```

## Lista final

- [ ] Dice qué hace y cuándo, en tercera persona
- [ ] Nombre libre y carpeta igual a `name`
- [ ] Enlaces existentes y a un solo nivel
- [ ] Al menos un ejemplo concreto de entrada y salida
- [ ] Tres tareas de prueba y casos positivos y negativos
- [ ] `validar_skill.py` sin errores

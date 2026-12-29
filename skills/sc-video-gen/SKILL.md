---
name: sc-video-gen
description: Produce videos de principio a fin con brief, guion por escenas, storyboard, producción, voz, subtítulos y control de calidad de fotogramas, ritmo y audio. Usar cuando se pida planear, guionizar o hacer un video, reel, short, tutorial, explicativo, promo o anuncio, escribir un guion o storyboard, o revisar un video antes de publicarlo ("make a video", "video script"). La animación o el render en una herramienta concreta los ejecuta su skill especializada. No publica.
---

# sc-video-gen

Lleva un video de la idea al archivo revisado. La regla central: **las escenas se escriben y se aprueban antes de producir**. Cambiar una línea del guion cuesta segundos; rehacer una escena renderizada, mucho más.

| Lo que hay | Empieza en |
|---|---|
| Una idea | 1. Brief |
| Brief o tema cerrado | 2. Guion |
| Guion aprobado | 3. Storyboard |
| Material grabado para editar | Transcribe y selecciona primero; luego 2, con lo que se dijo de verdad |
| Video terminado | 6. Control de calidad |

Para un clip corto o informal, une las etapas 1–3 en una sola tabla de escenas.

## 1. Brief

```markdown
**Público y dónde lo verá:** …
**Una idea:** <lo único que debe recordar>
**Acción al final:** …
**Formato:** 9:16 | 16:9 | 1:1 · duración aproximada · idioma
**Voz:** persona real | sintética | sin voz
**Material real disponible:** grabaciones, capturas, fotos, logotipo, datos
**Referencias de estilo:** 1–3, y qué se toma de cada una (ritmo, color, tipografía, encuadre)
**Límites:** presupuesto, herramientas, permisos, qué no mostrar
```

Pregunta solo lo que falte y cambie el video. Si no hay respuesta, propone valores y márcalos como supuestos.

**Material real primero.** Un producto, un lugar, una persona o una interfaz que existen se muestran con capturas o grabaciones reales; lo generado sirve para conceptos, transiciones y lo que no se puede grabar. Inventar cómo se ve algo real quita credibilidad y puede engañar.

## 2. Guion por escenas

Escribe la tabla completa y muéstrala antes de producir. Estructuras, ganchos, cálculo de duración y ejemplos: [references/guion-y-storyboard.md](references/guion-y-storyboard.md).

Comprueba: el gancho promete algo que el video cumple; cada escena aporta una idea; la imagen no repite literalmente lo que dice la voz; leído en voz alta cabe en la duración.

## 3. Storyboard

Por escena: encuadre, qué se mueve, texto en pantalla, origen del material y transición. Fija una **hoja de estilo** (colores, tipografías, tipo de imagen, ritmo) antes de la primera escena; es lo que mantiene la coherencia.

**Punto de control:** enseña guion y storyboard y espera el visto bueno, salvo que hayan pedido seguir sin parar.

## 4. Producción

1. Elige la herramienta por el material: animación de textos e interfaces → video por código (HyperFrames o Remotion si están disponibles); metraje grabado → edición con `ffmpeg` o el editor de la persona; imágenes que no existen → generador disponible en la sesión.
2. Si hay una skill para esa herramienta, invócala y pásale guion, storyboard y hoja de estilo cerrados.
3. Produce **una escena representativa**, revísala y corrige el estilo. Después, el resto.
4. Trabaja en borrador de baja resolución y exporta en calidad final una sola vez.

No instales programas ni uses servicios de pago sin permiso: di qué falta y ofrece lo que se puede hacer con lo que hay. Si no se puede renderizar, entrega el paquete de producción (guion, storyboard, textos, SRT, lista de tomas).

## 5. Voz, música y subtítulos

Criterios de narración, mezcla, subtítulos y derechos: [references/voz-y-subtitulos.md](references/voz-y-subtitulos.md). Lo esencial:

- Voz definitiva **antes** de ajustar los tiempos de imagen: manda ella.
- Clonar o imitar la voz de alguien exige su consentimiento explícito.
- Subtítulos sincronizados con el audio final y corregidos a mano, sobre todo nombres y cifras.

## 6. Control de calidad

```bash
python ~/.claude/skills/sc-video-gen/scripts/revisar_video.py video.mp4 --srt subtitulos.srt
```

Requiere `ffmpeg` y `ffprobe` ya instalados. Genera hojas de fotogramas y un informe técnico en `<video>_qc/`; no modifica el original. **Abre y mira las hojas**: el script detecta negros, silencios, volumen y tiempos, pero no si un texto está cortado o una mano tiene seis dedos.

Lista completa y cómo decidir: [references/control-de-calidad.md](references/control-de-calidad.md). Corrige, vuelve a exportar y repite sobre el archivo nuevo. Indica qué no pudiste comprobar: mirar fotogramas no equivale a haber escuchado el audio.

## Entregables

```text
<proyecto>/
├── brief.md
├── guion.md          # tabla de escenas y hoja de estilo
├── assets/           # material y FUENTES.md con origen y licencia
├── subtitulos.srt
├── final.mp4
└── final_qc/         # hojas de fotogramas e informe
```

Cierra con: ruta del video, formato y duración, qué es real y qué generado, resultado del control de calidad y pendientes. Publicar es otra acción y necesita permiso expreso.

## Ejemplo

**Pedido:** "Un reel de 20 segundos para que la gente se apunte al club de ciencias."

| # | Tiempo | Voz | Imagen | Texto | Origen |
|---|---|---|---|---|---|
| 1 | 0–3 s | "Esto explotó tres veces antes de funcionar." | Primer plano del volcán fallando | *Intento 3* | Grabación real |
| 2 | 3–11 s | "En el club nadie llega sabiendo. Se prueba, se falla y se vuelve a probar." | Tres cortes: manos, risas, pizarra | — | Grabación real |
| 3 | 11–16 s | "Los jueves, en el laboratorio." | Puerta abriéndose | *Jueves · Laboratorio* | Grabación real |
| 4 | 16–20 s | "Trae una pregunta." | Código QR quieto | *Apúntate aquí* | Gráfico |

30 palabras de voz en 20 s: deja aire para el sonido ambiente. Antes de publicar: permiso de imagen de quienes salen, por ser menores.

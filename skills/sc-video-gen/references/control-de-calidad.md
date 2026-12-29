# Control de calidad

Tres pasadas sobre el **archivo exportado**, no sobre la vista previa. En cada una se busca una cosa.

## 1. Fotogramas

Abre las hojas de contacto y amplía el primero, el último, los de cada cambio de escena y todos los que llevan texto.

- [ ] Textos completos, sin errores, dentro de la zona segura y legibles a tamaño de móvil
- [ ] Sin elementos solapados, cortados ni marcadores de posición
- [ ] Color, tipografía y personajes coherentes entre escenas
- [ ] En lo generado: manos, caras, letras, logotipos, objetos que cambian
- [ ] Sin datos privados en capturas (correos, nombres, pestañas, notificaciones)
- [ ] El primer fotograma funciona como miniatura

Las hojas muestrean cada pocos segundos: para animaciones rápidas extrae más fotogramas de ese tramo (`--cada 0.25`).

## 2. Ritmo

- [ ] La idea aparece en los primeros 3 segundos en formatos cortos
- [ ] Ningún plano se alarga sin aportar; ningún texto desaparece antes de poder leerlo dos veces
- [ ] Hay variación: no todos los planos duran lo mismo
- [ ] Los cambios de imagen caen con la voz o la música
- [ ] El final deja tiempo para la acción pedida

## 3. Audio y subtítulos

- [ ] Volumen y pico dentro de lo previsto; sin saturación
- [ ] Sin silencios o cortes no buscados, ni música que tape la voz
- [ ] Subtítulos sincronizados al principio, a la mitad y al final (la deriva aparece al final)
- [ ] Nombres, cifras y términos escritos correctamente
- [ ] Se entiende sin sonido

Si no puedes escuchar el audio, compara la transcripción con el guion si hay transcriptor, usa las medidas del script y pide a la persona que lo escuche. Dilo en el informe.

## Decidir

| Hallazgo | Acción |
|---|---|
| Error de datos, texto cortado, dato privado, audio roto | Corregir antes de entregar |
| Ritmo flojo, incoherencia de estilo | Corregir si afecta a la idea principal o al gancho |
| Preferencia | Anotar y dejar decidir |

## Informe

```markdown
**Archivo:** final.mp4 · 1080×1920 · 30 fps · 20,0 s
**Veredicto:** listo | corregir | rehacer escena N
| Momento | Hallazgo | Gravedad | Estado |
|---|---|---|---|
| 0:12 | Subtítulo tapado por la interfaz | Alta | Corregido |
**Sin comprobar:** escucha humana del audio
```

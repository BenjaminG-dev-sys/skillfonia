#!/usr/bin/env python3
"""Control técnico de un video: hojas de fotogramas, cortes, negros, congelados,
silencios, volumen y subtítulos SRT. No modifica el original.

Uso: python revisar_video.py video.mp4 [--srt subs.srt] [--cada SEG] [--salida CARPETA]
Requiere ffmpeg y ffprobe en el PATH (no los instala). Solo biblioteca estándar.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

COLS, ROWS = 4, 4          # 16 fotogramas por hoja: aún se lee el texto
CELL = 480                 # lado mayor de cada fotograma, en píxeles
MAX_SHEETS = 8             # si hay más, se espacia el muestreo
SCENE = 0.3                # umbral habitual de ffmpeg para detectar cortes
CPS_MAX, DUR_MIN, DUR_MAX = 17, 0.5, 7.0
CHARS_H, CHARS_V = 42, 28  # caracteres por línea en horizontal y vertical


def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        sys.exit(f"Falló {cmd[0]}:\n" + "\n".join(p.stderr.splitlines()[-5:]))
    return p.stdout, p.stderr


def seg(ts):
    h, m, s = ts.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def reloj(t):
    return f"{int(t // 60)}:{t % 60:05.2f}"


def revisar_srt(path, dur, vertical):
    limit = CHARS_V if vertical else CHARS_H
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    issues, prev_end, count = [], 0.0, 0
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = block.split("\n")
        idx = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if idx is None:
            issues.append(f"bloque sin tiempos: {block[:40]!r}")
            continue
        try:
            a, b = (seg(x.strip().split()[0]) for x in lines[idx].split("-->"))
        except (ValueError, IndexError):
            issues.append(f"tiempo ilegible: {lines[idx]!r}")
            continue
        count += 1
        body = [re.sub(r"<[^>]+>", "", l).strip() for l in lines[idx + 1:] if l.strip()]
        at, length = f"#{count} ({reloj(a)})", b - a
        chars = len(" ".join(body))
        if not body:
            issues.append(f"{at} vacío")
        if length <= 0:
            issues.append(f"{at} termina antes de empezar")
            continue
        if a < prev_end - 0.001:
            issues.append(f"{at} se solapa con el anterior")
        if b > dur + 0.1:
            issues.append(f"{at} termina después del video")
        if not DUR_MIN <= length <= DUR_MAX:
            issues.append(f"{at} dura {length:.1f} s")
        if chars / length > CPS_MAX:
            issues.append(f"{at} va a {chars / length:.0f} caracteres/s (máximo {CPS_MAX})")
        if len(body) > 2:
            issues.append(f"{at} tiene {len(body)} líneas")
        if any(len(l) > limit for l in body):
            issues.append(f"{at} tiene una línea de {max(map(len, body))} caracteres (máximo {limit})")
        prev_end = b
    return count, issues


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video", type=Path)
    ap.add_argument("--srt", type=Path)
    ap.add_argument("--cada", type=float, help="segundos entre fotogramas")
    ap.add_argument("--salida", type=Path)
    a = ap.parse_args()
    for tool in ("ffmpeg", "ffprobe"):
        if not shutil.which(tool):
            sys.exit(f"No se encuentra {tool}. Revisa los fotogramas a mano o pide permiso para instalarlo.")
    for f in filter(None, (a.video, a.srt)):
        if not f.is_file():
            sys.exit(f"No existe {f}")
    if a.cada is not None and a.cada <= 0:
        sys.exit("--cada debe ser mayor que 0")

    info = json.loads(run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                           "-of", "json", str(a.video)])[0])
    video = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    if not video:
        sys.exit("El archivo no tiene video")
    dur = float(info["format"].get("duration") or video.get("duration") or 0)
    if dur <= 0:
        sys.exit("No se pudo leer la duración")
    w, h = video["width"], video["height"]
    num, den = map(int, video["avg_frame_rate"].split("/"))
    fps = num / den if den else 0

    out = a.salida or a.video.with_name(a.video.stem + "_qc")
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("fotogramas_*.png"):    # solo hojas de una revisión anterior
        old.unlink()
    per = COLS * ROWS
    step = a.cada or max(0.5, dur / (per * MAX_SHEETS))
    scale = f"scale={CELL}:{CELL}:force_original_aspect_ratio=decrease"
    run(["ffmpeg", "-v", "error", "-y", "-i", str(a.video), "-vf",
         f"fps=1/{step}:round=up,{scale},tile={COLS}x{ROWS}:padding=6:color=gray",
         "-fps_mode", "passthrough", str(out / "fotogramas_%02d.png")])
    sheets = sorted(p.name for p in out.glob("fotogramas_*.png"))

    log = run(["ffmpeg", "-hide_banner", "-i", str(a.video), "-an", "-vf",
               "blackdetect=d=0.3:pix_th=0.10,freezedetect=n=-60dB:d=2", "-f", "null", "-"])[1]
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", log)
    freezes = re.findall(r"freeze_start: ([\d.]+)", log)
    log = run(["ffmpeg", "-hide_banner", "-i", str(a.video), "-an", "-vf",
               f"select='gt(scene,{SCENE})',showinfo", "-f", "null", "-"])[1]
    cuts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", log)]
    marks = [0.0, *cuts, dur]
    shots = [(e - s, s) for s, e in zip(marks, marks[1:]) if e > s]

    r = [f"# Control técnico: {a.video.name}", "",
         f"- Formato: {w}×{h}, {fps:.2f} fps, {dur:.2f} s, video {video['codec_name']}, "
         f"audio {audio['codec_name'] if audio else 'ninguno'}",
         f"- Fotogramas: {len(sheets)} hoja(s) de {COLS}×{ROWS}, uno cada {step:.2f} s, "
         "de izquierda a derecha y de arriba abajo", "", "## Ritmo",
         f"- Cortes detectados: {len(cuts)}" + (f" ({', '.join(map(reloj, cuts[:30]))})" if cuts else "")
         + ". Los fundidos y las animaciones suaves no se detectan."]
    longest = max(shots)
    r += [f"- Plano medio {dur / len(shots):.1f} s; el más largo {longest[0]:.1f} s, desde {reloj(longest[1])}",
          "- Negros: " + (", ".join(f"{reloj(float(s))}–{reloj(float(e))}" for s, e in blacks) or "ninguno"),
          "- Imagen quieta 2 s o más desde: " + (", ".join(reloj(float(x)) for x in freezes) or "ninguna"),
          "", "## Audio"]
    if audio:
        log = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(a.video), "-vn", "-af",
                   "silencedetect=n=-45dB:d=1,ebur128=peak=true:framelog=quiet", "-f", "null", "-"])[1]
        lufs = re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS", log)
        peak = re.findall(r"Peak:\s+(-?[\d.]+|-inf) dBFS", log)
        silences = re.findall(r"silence_start: (-?[\d.]+)", log)
        r += [f"- Volumen integrado: {lufs[-1] if lufs else '?'} LUFS (redes: alrededor de -14)",
              f"- Pico real: {peak[-1] if peak else '?'} dBTP (no más de -1)",
              "- Silencios de 1 s o más desde: " + (", ".join(reloj(max(0, float(x))) for x in silences) or "ninguno")]
    else:
        r.append("- Sin pista de audio")
    if a.srt:
        count, issues = revisar_srt(a.srt, dur, h > w)
        r += ["", "## Subtítulos", f"- {count} subtítulos, {len(issues)} avisos"]
        r += [f"  - {i}" for i in issues]
    r += ["", "## Falta mirar y escuchar",
          "- Hojas: " + ", ".join(sheets),
          "- Este informe no juzga textos cortados, coherencia, pronunciación ni sincronía."]
    report = out / "informe.md"
    report.write_text("\n".join(r) + "\n", encoding="utf-8")
    print("\n".join(r))
    print(f"\nGuardado en {out}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()

#!/usr/bin/env python3
"""Comprueba qué skill invoca Claude con cada frase de evals/triggers.json.

Uso: python probar_invocacion.py <carpeta-de-skill> [--modelo M] [--veces N] [--paralelo N]

Requiere el CLI `claude` con sesión iniciada. Cada frase abre una sesión nueva, en
una carpeta temporal vacía y con Skill como única herramienta integrada: Claude no
puede tocar archivos ni ejecutar comandos. Consume uso de la cuenta.
"""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TIMEOUT = 180   # segundos por frase; una sesión normal decide en menos de 60


def primera_skill(query, model):
    """Devuelve (skill | None, error | None)."""
    exe = shutil.which("claude")
    if not exe:
        return None, "no se encuentra el CLI claude"
    cmd = [exe, "-p", "--output-format", "stream-json", "--verbose",
           "--tools", "Skill", "--strict-mcp-config", "--no-session-persistence"]
    if model:
        cmd += ["--model", model]
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as cwd:
        proc = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE,
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                text=True, encoding="utf-8", errors="replace")
        # Vigilante: corta la sesión si no termina
        timed_out = threading.Event()

        def cortar():
            timed_out.set()
            matar(proc)

        timer = threading.Timer(TIMEOUT, cortar)
        timer.start()
        try:
            proc.stdin.write(query)
            proc.stdin.close()
            for line in proc.stdout:
                try:
                    ev = json.loads(line)
                except ValueError:
                    continue
                if ev.get("type") == "assistant":
                    for block in ev["message"].get("content", []):
                        if block.get("type") == "tool_use" and block.get("name") == "Skill":
                            return block["input"].get("skill", "?"), None
                elif ev.get("type") == "result":
                    if ev.get("is_error"):
                        return None, str(ev.get("result") or ev.get("subtype"))[:200]
                    return None, None
            return None, "tiempo agotado" if timed_out.is_set() else "la sesión terminó sin resultado"
        finally:
            timer.cancel()
            matar(proc)
            proc.wait()


def matar(proc):
    """Termina la sesión y sus procesos hijos (en Windows claude es un .cmd)."""
    if proc.poll() is not None:
        return
    if sys.platform == "win32":
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        proc.kill()


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("skill", type=Path)
    ap.add_argument("--modelo")
    ap.add_argument("--veces", type=int, default=1)
    ap.add_argument("--paralelo", type=int, default=4)
    args = ap.parse_args()

    folder = args.skill.expanduser().resolve()
    cases_file = folder / "evals" / "triggers.json"
    if not cases_file.is_file():
        sys.exit(f"Falta {cases_file}")
    cases = json.loads(cases_file.read_text(encoding="utf-8-sig"))
    runs = [c for c in cases for _ in range(args.veces)]
    with ThreadPoolExecutor(args.paralelo) as pool:
        results = list(pool.map(lambda c: primera_skill(c["query"], args.modelo), runs))

    ok = {True: 0, False: 0}
    total = {True: 0, False: 0}
    errors = 0
    for case, (got, error) in zip(runs, results):
        want = case["should_trigger"]
        if error:
            errors += 1
            print(f"ERROR  {case['query'][:90]}\n       {error}")
            continue
        passed = (got == folder.name) == want
        total[want] += 1
        ok[want] += passed
        print(f"{'BIEN' if passed else 'MAL':6} {'sí' if want else 'no'} -> {got or 'ninguna':32} {case['query'][:90]}")
    print(f"\n{folder.name}: positivas {ok[True]}/{total[True]}, "
          f"negativas {ok[False]}/{total[False]}, errores {errors}")
    return 0 if ok == total and not errors else 1


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

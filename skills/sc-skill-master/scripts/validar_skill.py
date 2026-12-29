#!/usr/bin/env python3
"""Valida la estructura de una o varias skills. Solo biblioteca estándar.

Uso: python validar_skill.py <carpeta-de-skill> [<otra> ...]
Sale con 1 si hay errores; los avisos no cambian el código de salida.
"""
import json
import re
import sys
from pathlib import Path

MAX_NAME = 64           # límites del formato oficial
MAX_DESC = 1024
MAX_LINES = 500
TOC_LINES = 100         # a partir de aquí una referencia necesita índice


def frontmatter(text):
    """Devuelve (campos de primer nivel, cuerpo) o (None, texto)."""
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.S)
    if not m:
        return None, text
    fields, key = {}, None
    for line in m.group(1).splitlines():
        top = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if top:
            key = top.group(1)
            fields[key] = top.group(2).strip()
        elif key and line.startswith((" ", "\t")):
            fields[key] = (fields[key] + " " + line.strip()).strip()
    for k, v in fields.items():
        v = re.sub(r"^[>|][+-]?\s+", "", v)
        if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        fields[k] = v
    return fields, m.group(2)


def sin_codigo(text):
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def enlaces(text):
    for target in re.findall(r"\]\(([^)\s]+)\)", sin_codigo(text)):
        if not re.match(r"^(https?:|mailto:|#)", target):
            yield target.split("#")[0]


def validar(folder):
    err, warn = [], []
    skill = folder / "SKILL.md"
    if not skill.is_file():
        return [f"falta {skill}"], warn
    text = skill.read_text(encoding="utf-8-sig")
    fields, body = frontmatter(text)
    if fields is None:
        return ["SKILL.md no empieza con un bloque --- de frontmatter"], warn

    name = fields.get("name", "")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        err.append(f"name no válido: {name!r}")
    if len(name) > MAX_NAME:
        err.append(f"name supera {MAX_NAME} caracteres")
    if re.search(r"claude|anthropic", name):
        err.append("name contiene una palabra reservada")
    if name != folder.resolve().name:
        err.append(f"name ({name}) distinto de la carpeta ({folder.resolve().name})")

    raw = re.search(r"^description:\s*(.*)$", text, re.M)
    desc = fields.get("description", "")
    if not desc:
        err.append("falta description")
    if len(desc) > MAX_DESC:
        err.append(f"description: {len(desc)} caracteres (máximo {MAX_DESC})")
    if re.search(r"<[^>]+>", desc):
        err.append("description contiene etiquetas XML")
    if raw and raw.group(1)[:1] not in "\"'>|" and ": " in raw.group(1):
        err.append("description contiene ': ' sin comillas; rompe el YAML")
    if re.search(r"\b(puedo|te ayudo|I can|I help|you can use)\b", desc, re.I):
        warn.append("description no parece estar en tercera persona")
    if desc and not re.search(r"\b(usar|úsala|use|when|cuando)\b", desc, re.I):
        warn.append("description no dice cuándo usarla")

    n = len(text.splitlines())
    if n > MAX_LINES:
        err.append(f"SKILL.md tiene {n} líneas (máximo {MAX_LINES})")
    if not re.search(r"ejemplo|example", body, re.I):
        warn.append("SKILL.md no incluye ejemplos")

    linked = set()
    for target in enlaces(body):
        path = (folder / target).resolve()
        linked.add(path)
        if not path.exists():
            err.append(f"enlace roto: {target}")
    for ref in sorted((folder / "references").glob("**/*.md")):
        rel = ref.relative_to(folder).as_posix()
        content = ref.read_text(encoding="utf-8-sig")
        if ref.resolve() not in linked:
            warn.append(f"{rel} no está enlazado desde SKILL.md")
        if any(True for _ in enlaces(content)):
            warn.append(f"{rel} enlaza a otros archivos (mejor un solo nivel)")
        lines = content.splitlines()
        if len(lines) > TOC_LINES and not re.search(
                r"contenido|contents|índice", "\n".join(lines[:15]), re.I):
            warn.append(f"{rel} supera {TOC_LINES} líneas y no tiene índice")
    if re.search(r"\b(?:references|scripts|assets)\\\w", text):
        err.append("hay rutas con barra invertida; usar /")

    cases = folder / "evals" / "triggers.json"
    if cases.is_file():
        try:
            data = json.loads(cases.read_text(encoding="utf-8-sig"))
            yes = sum(c["should_trigger"] is True for c in data)
            no = sum(c["should_trigger"] is False for c in data)
            if yes < 3 or no < 3:
                warn.append(f"triggers.json: {yes} positivas y {no} negativas (mínimo 3 y 3)")
        except (ValueError, KeyError, TypeError) as e:
            err.append(f"triggers.json no válido: {e!r}")
    else:
        warn.append("sin evals/triggers.json")
    return err, warn


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) > 1 else 2
    failed = False
    for arg in sys.argv[1:]:
        folder = Path(arg).expanduser()
        err, warn = validar(folder)
        failed |= bool(err)
        print(f"{'ERROR' if err else 'OK':5} {folder.resolve().name}")
        for e in err:
            print(f"      error: {e}")
        for w in warn:
            print(f"      aviso: {w}")
    return 1 if failed else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())

#!/usr/bin/env python3
"""SkillFonia: instala las skills sc- y las que coordinan.

  python skillfonia.py                 instala todo (pregunta antes)
  python skillfonia.py --simular       enseña el plan sin descargar ni escribir
  python skillfonia.py --solo sc       solo un grupo: sc, diseno o video (se pueden combinar)
  python skillfonia.py --reemplazar    cambia las que ya existen y guarda antes una copia

Descarga cada skill del repositorio de su autor, en una versión fija (fuentes.json).
No ejecuta nada de lo descargado, no instala programas y no toca lo que ya tienes
salvo con --reemplazar. Requiere Python 3.8+ y git.
"""
import argparse
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
GRUPOS = ("sc", "diseno", "video")
ESPERA = 300    # segundos por orden de git; el paquete mayor ronda los 40 MB


class Fallo(Exception):
    pass


def git(carpeta, *args):
    entorno = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1")
    orden = ["git", "-c", "core.autocrlf=false", "-c", "core.symlinks=false",
             "-c", "core.longpaths=true", "-c", "core.hooksPath=" + os.devnull,
             "-c", "advice.detachedHead=false", *args]
    try:
        p = subprocess.run(orden, cwd=str(carpeta), env=entorno, stdin=subprocess.DEVNULL,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=ESPERA)
    except subprocess.TimeoutExpired:
        raise Fallo("la descarga tardó demasiado")
    if p.returncode:
        lineas = p.stderr.decode("utf-8", "replace").strip().splitlines()
        raise Fallo(lineas[-1] if lineas else "git falló")
    return p.stdout.decode("utf-8", "replace")


def borrar(ruta):
    """Borra una carpeta temporal; git deja archivos de solo lectura en Windows."""
    def forzar(funcion, camino, _):
        os.chmod(camino, stat.S_IWRITE)
        funcion(camino)
    shutil.rmtree(str(ruta), onerror=forzar)


def descargar(fuente, nombres, base):
    """Trae solo las carpetas pedidas, en el commit fijado. Devuelve {skill: carpeta}."""
    repo = Path(tempfile.mkdtemp(dir=str(base)))
    git(repo, "init", "-q")
    git(repo, "remote", "add", "origin", "https://github.com/%s.git" % fuente["repo"])
    rutas = [fuente["skills"][n] for n in nombres]
    if "." not in rutas:
        git(repo, "sparse-checkout", "set", "--no-cone", "/LICENSE*",
            *["/%s/" % r for r in rutas])
    git(repo, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", fuente["commit"])
    for linea in git(repo, "ls-tree", "-r", fuente["commit"], "--", *rutas).splitlines():
        if linea.startswith(("120000", "160000")):
            raise Fallo("contiene enlaces o submódulos: " + linea.split("\t")[-1])
    git(repo, "checkout", "-q", fuente["commit"])
    borrar(repo / ".git")
    salida = {}
    for n, r in zip(nombres, rutas):
        carpeta = repo / r
        if not any(carpeta.glob("LICENSE*")):
            for licencia in repo.glob("LICENSE*"):
                shutil.copy2(str(licencia), str(carpeta))
        salida[n] = carpeta
    return salida


def comprobar(carpeta, nombre):
    archivo = carpeta / "SKILL.md"
    if not archivo.is_file():
        raise Fallo("no contiene SKILL.md")
    m = re.search(r"^name:\s*[\"']?([\w-]+)", archivo.read_text(encoding="utf-8-sig"), re.M)
    if not m or m.group(1) != nombre:
        raise Fallo("SKILL.md declara otro nombre")


def colocar(origen, destino, nombre, base, respaldo):
    """Copia aparte y renombra al final: nunca queda una skill a medias."""
    comprobar(origen, nombre)
    listo = Path(tempfile.mkdtemp(dir=str(base))) / nombre
    shutil.copytree(str(origen), str(listo), ignore=shutil.ignore_patterns("__pycache__", ".git"))
    final = destino / nombre
    guardada = None
    if os.path.lexists(str(final)):
        if respaldo is None:
            raise Fallo("ya existe")
        respaldo.mkdir(parents=True, exist_ok=True)
        guardada = respaldo / nombre
        os.rename(str(final), str(guardada))
    try:
        os.rename(str(listo), str(final))
    except OSError:
        if guardada:
            os.rename(str(guardada), str(final))
        raise


def main():
    ap = argparse.ArgumentParser(prog="skillfonia", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--solo", nargs="+", choices=GRUPOS, metavar="GRUPO", help="sc, diseno, video")
    ap.add_argument("--simular", action="store_true", help="no descarga ni escribe")
    ap.add_argument("--reemplazar", action="store_true", help="cambia las existentes, con copia previa")
    ap.add_argument("--si", action="store_true", help="no pregunta")
    ap.add_argument("--destino", type=Path, default=Path.home() / ".claude" / "skills")
    a = ap.parse_args()
    destino = Path(os.path.abspath(str(a.destino.expanduser())))
    grupos = a.solo or GRUPOS

    propias = sorted(p.parent for p in (AQUI / "skills").glob("*/SKILL.md")) if "sc" in grupos else []
    fuentes = json.loads((AQUI / "fuentes.json").read_text(encoding="utf-8"))
    fuentes = [f for g in ("diseno", "video") if g in grupos for f in fuentes[g]]

    def pendiente(nombre):
        return a.reemplazar or not os.path.lexists(str(destino / nombre))

    def linea(nombre, origen):
        existe = os.path.lexists(str(destino / nombre))
        accion = "nueva" if not existe else "reemplazar" if a.reemplazar else "se conserva"
        print("  %-24s %-12s %s" % (nombre, accion, origen))

    print("SkillFonia\nDestino: %s\n" % destino)
    for p in propias:
        linea(p.name, "este repositorio")
    for f in fuentes:
        for n in f["skills"]:
            linea(n, "%s @ %s (%s)" % (f["repo"], f["commit"][:7], f["licencia"]))

    propias = [p for p in propias if pendiente(p.name)]
    trabajos = [(f, [n for n in f["skills"] if pendiente(n)]) for f in fuentes]
    trabajos = [(f, ns) for f, ns in trabajos if ns]
    total = len(propias) + sum(len(ns) for _, ns in trabajos)
    if not total:
        print("\nNo hay nada que instalar: ya las tienes todas.")
        return 0
    if a.simular:
        print("\nSimulación: se instalarían %d. No se ha descargado ni escrito nada." % total)
        return 0
    if trabajos and not shutil.which("git"):
        print("\nFalta git. Instálalo desde https://git-scm.com o usa: python skillfonia.py --solo sc")
        return 1
    if not a.si:
        try:
            respuesta = input("\n¿Instalar %d skills? [s/N] " % total)
        except EOFError:
            respuesta = ""
        if respuesta.strip().lower() not in ("s", "si", "sí", "y", "yes"):
            print("Cancelado. No se ha cambiado nada.")
            return 1

    destino.mkdir(parents=True, exist_ok=True)
    respaldo = None
    if a.reemplazar:    # fuera de la carpeta de skills, para que Claude no cargue las copias
        respaldo = destino.parent / "skills-respaldo" / time.strftime("%Y%m%d-%H%M%S")
    bien, mal = [], []
    # Junto al destino: renombrar solo es inmediato dentro del mismo disco
    base = Path(tempfile.mkdtemp(prefix=".skillfonia-", dir=str(destino.parent)))
    try:
        def instalar(nombre, origen):
            try:
                colocar(origen, destino, nombre, base, respaldo)
                bien.append(nombre)
                print("  listo   " + nombre)
            except (Fallo, OSError) as e:
                mal.append(nombre)
                print("  FALLO   %s: %s" % (nombre, e))

        def traer(trabajo):
            try:
                return descargar(trabajo[0], trabajo[1], base), None
            except (Fallo, OSError) as e:
                return None, e

        print()
        for p in propias:
            instalar(p.name, p)
        if trabajos:
            print("  descargando de %d repositorios..." % len(trabajos))
            with ThreadPoolExecutor(4) as grupo:
                for (f, nombres), (carpetas, error) in zip(trabajos, grupo.map(traer, trabajos)):
                    for n in nombres:
                        if error:
                            mal.append(n)
                            print("  FALLO   %s: %s: %s" % (n, f["repo"], error))
                        else:
                            instalar(n, carpetas[n])
    finally:
        borrar(base)

    print("\nInstaladas: %d. Con fallo: %d." % (len(bien), len(mal)))
    if respaldo and respaldo.exists():
        print("Copia de las anteriores: %s" % respaldo)
    if mal:
        print("Vuelve a ejecutar SkillFonia para reintentar: conserva las que ya están.")
    avisos = [t for t, uso in (("node", "taste, Hallmark y HyperFrames"), ("ffmpeg", "los videos"))
              if not shutil.which(t) for t in ["%s (para %s)" % (t, uso)]]
    if avisos:
        print("No encontrado, y conviene tenerlo: %s." % ", ".join(avisos))
    print("Abre Claude Code y prueba: /sc-skill-master ¿qué skill uso para una web?")
    return 1 if mal else 0


if __name__ == "__main__":
    for flujo in (sys.stdout, sys.stderr):
        if hasattr(flujo, "reconfigure"):
            flujo.reconfigure(encoding="utf-8", errors="replace")
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit("\nInterrumpido.")

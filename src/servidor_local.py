"""Arranque y paro en local de las APIs de ejemplo de este repositorio."""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import requests

RAIZ = Path(__file__).resolve().parent.parent
DIR_ABC = Path(__file__).resolve().parent / "abc_alumnos"
DIR_FAST = Path(__file__).resolve().parent / "fast_api"


def _cargar_entorno() -> dict[str, str]:
    """Copia el entorno y completa los secretos de la lección desde `.env` o `.env.example`."""
    env = os.environ.copy()
    try:
        from dotenv import dotenv_values, load_dotenv

        ruta = RAIZ / ".env" if (RAIZ / ".env").is_file() else RAIZ / ".env.example"
        if ruta.is_file():
            load_dotenv(ruta, override=False)
            for clave, valor in dotenv_values(ruta).items():
                if valor is not None:
                    env.setdefault(clave, valor)
    except ImportError:
        pass
    env.setdefault("FLASK_ENV", "development")
    return env


def _esperar(url: str, timeout: float = 20.0) -> None:
    limite = time.time() + timeout
    ultimo = "sin respuesta"
    while time.time() < limite:
        try:
            respuesta = requests.get(url, timeout=1)
            if respuesta.status_code < 500:
                return
            ultimo = f"HTTP {respuesta.status_code}"
        except requests.RequestException as exc:
            ultimo = str(exc)
        time.sleep(0.2)
    raise RuntimeError(f"El servidor en {url} no respondió a tiempo ({ultimo}).")


def detener(proceso: subprocess.Popen | None) -> None:
    """Termina el proceso del servidor y su grupo."""
    if proceso is None or proceso.poll() is not None:
        return
    try:
        os.killpg(proceso.pid, signal.SIGTERM)
    except (ProcessLookupError, PermissionError, OSError):
        return
    try:
        proceso.wait(timeout=5)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proceso.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError, OSError):
            pass
        proceso.wait(timeout=3)


def _arrancar(comando: list[str], cwd: Path, env: dict[str, str] | None, salud: str) -> subprocess.Popen:
    proceso = subprocess.Popen(
        comando,
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
    try:
        _esperar(salud)
    except Exception:
        registro = ""
        if proceso.stdout is not None:
            try:
                os.killpg(proceso.pid, signal.SIGTERM)
            except (ProcessLookupError, PermissionError, OSError):
                pass
            try:
                salida, _ = proceso.communicate(timeout=3)
                registro = salida.decode("utf-8", errors="replace")[-2000:]
            except Exception:
                pass
        else:
            detener(proceso)
        raise RuntimeError(f"No fue posible arrancar el servidor para {salud}.\n{registro}") from None
    return proceso


def iniciar_abc_alumnos(puerto: int = 3000) -> subprocess.Popen:
    """Inicia la API Flask de ejemplo en `127.0.0.1:puerto` y espera un chequeo de salud."""
    env = _cargar_entorno()
    env["FLASK_APP"] = "main.py"
    return _arrancar(
        [
            sys.executable,
            "-m",
            "flask",
            "run",
            "--host",
            "127.0.0.1",
            "--port",
            str(puerto),
            "--no-reload",
        ],
        cwd=DIR_ABC,
        env=env,
        salud=f"http://127.0.0.1:{puerto}/openapi.json",
    )


def iniciar_fastapi(puerto: int = 8000) -> subprocess.Popen:
    """Inicia la API FastAPI de ejemplo en `127.0.0.1:puerto`, sin --reload, y espera un chequeo de salud."""
    return _arrancar(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "main:app",
            "--host",
            "127.0.0.1",
            "--port",
            str(puerto),
        ],
        cwd=DIR_FAST,
        env=None,
        salud=f"http://127.0.0.1:{puerto}/openapi.json",
    )

"""Pruebas del API de ejemplo abc_alumnos (Flask / APIFlask).

El cliente es httpx con WSGITransport: las peticiones se atienden en el
mismo proceso, sin red. Los secretos de la lección se inyectan con
valores de prueba mediante variables de entorno.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import httpx
import pytest

RAIZ = Path(__file__).resolve().parents[2]
DIR_APP = RAIZ / "src" / "abc_alumnos"

# Datos mínimos y neutros, visibles para el estudiante.
ALUMNO_PEDRO = {
    "cuenta": 1231221,
    "nombre": "Pedro",
    "primer_apellido": "Solis",
    "segundo_apellido": "Cabanas",
    "carrera": "Arquitectura",
    "semestre": 3,
    "promedio": 7.8,
    "al_corriente": False,
}

DATOS_NUEVO = {
    "nombre": "Laura",
    "primer_apellido": "Robles",
    "segundo_apellido": "Ruiz",
    "carrera": "Sistemas",
    "semestre": 1,
    "promedio": 9.2,
    "al_corriente": True,
}

USUARIO_ADMIN = {
    "username": "admin",
    "password": "admin",
    "email": "admin@example.com",
}

MODULOS_DE_LA_APP = (
    "main",
    "models",
    "schemas",
    "settings",
    "blueprints",
    "data",
    "auth",
    "auth.blueprints",
    "auth.schemas",
)


def _quitar_modulos_de_la_app() -> None:
    for nombre in list(sys.modules):
        if nombre in MODULOS_DE_LA_APP or nombre.startswith("auth."):
            sys.modules.pop(nombre, None)


@pytest.fixture
def variables_de_entorno(monkeypatch, tmp_path):
    """Define secretos ficticios y la URI SQLite de prueba."""
    monkeypatch.setenv("FLASK_ENV", "development")
    monkeypatch.setenv("TESTING", "true")
    monkeypatch.setenv("SECRET_KEY", "clave-de-prueba-no-usar-en-produccion")
    monkeypatch.setenv(
        "SECURITY_PASSWORD_SALT", "sal-de-prueba-no-usar-en-produccion"
    )
    base = tmp_path / "alumnos_prueba.db"
    monkeypatch.setenv("SQLALCHEMY_DATABASE_URI", f"sqlite:///{base}")


@pytest.fixture
def aplicacion(variables_de_entorno, monkeypatch):
    """Importa la app con la base y los secretos de prueba ya configurados."""
    _quitar_modulos_de_la_app()
    monkeypatch.chdir(DIR_APP)
    monkeypatch.syspath_prepend(str(DIR_APP))
    import main as modulo_principal

    modulo_principal.app.config["TESTING"] = True
    yield modulo_principal.app
    _quitar_modulos_de_la_app()


@pytest.fixture(autouse=True)
def base_de_datos(aplicacion):
    """Reconstruye la base de datos de prueba antes de cada caso.

    Es la única fixture automática: aísla los casos entre sí sin que
    el estudiante tenga que pedirla en cada prueba.
    """
    from models import Alumno, User, db

    with aplicacion.app_context():
        db.drop_all()
        db.create_all()
        db.session.add(Alumno(**ALUMNO_PEDRO))
        db.session.add(
            User(
                username=USUARIO_ADMIN["username"],
                email=USUARIO_ADMIN["email"],
                password=USUARIO_ADMIN["password"],
                active=True,
            )
        )
        db.session.commit()
        yield
        db.session.remove()
        db.drop_all()


@pytest.fixture
def cliente(aplicacion):
    """Cliente httpx contra la app WSGI, sin salir a la red."""
    transporte = httpx.WSGITransport(app=aplicacion)
    with httpx.Client(transport=transporte, base_url="http://prueba") as cliente_http:
        yield cliente_http


@pytest.fixture
def alumno_existente():
    """Registro de alumno que la fixture de base de datos deja cargado."""
    return dict(ALUMNO_PEDRO)


@pytest.fixture
def datos_nuevo_alumno():
    """Cuerpo válido para crear un alumno (sin número de cuenta)."""
    return dict(DATOS_NUEVO)


@pytest.fixture
def cliente_autenticado(cliente):
    """Cliente httpx que ya inició sesión con el usuario de la lección."""
    respuesta = cliente.post("/auth/login", json={
        "username": USUARIO_ADMIN["username"],
        "password": USUARIO_ADMIN["password"],
    })
    assert respuesta.status_code == 200
    return cliente

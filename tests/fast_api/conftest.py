"""Pruebas del API de ejemplo fast_api (FastAPI).

get_db se sustituye con dependency_overrides para apuntar a una SQLite
temporal: así las pruebas no escriben en sql_app.db y no dependen de
la red. El cliente es TestClient (httpx por debajo).
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

RAIZ = Path(__file__).resolve().parents[2]
DIR_APP = RAIZ / "src" / "fast_api"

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

MODULOS_DE_LA_APP = (
    "main",
    "models",
    "schemas",
    "database",
    "crud",
)


def _quitar_modulos_de_la_app() -> None:
    for nombre in list(sys.modules):
        if nombre in MODULOS_DE_LA_APP:
            sys.modules.pop(nombre, None)


@pytest.fixture
def aplicacion(monkeypatch, tmp_path):
    """App FastAPI con get_db apuntando a una SQLite temporal.

    La sustitución (dependency_overrides) permite inyectar la sesión de
    prueba sin modificar el código de la aplicación ni tocar sql_app.db.
    """
    _quitar_modulos_de_la_app()
    monkeypatch.chdir(tmp_path)
    monkeypatch.syspath_prepend(str(DIR_APP))
    import main as modulo_principal
    import models as modelos

    motor = create_engine(
        f"sqlite:///{tmp_path / 'fastapi_prueba.db'}",
        connect_args={"check_same_thread": False},
    )
    modelos.Base.metadata.create_all(bind=motor)
    SesionPrueba = sessionmaker(autocommit=False, autoflush=False, bind=motor)

    def get_db_prueba():
        db = SesionPrueba()
        try:
            yield db
        finally:
            db.close()

    modulo_principal.app.dependency_overrides[modulo_principal.get_db] = get_db_prueba
    modulo_principal.app.state.sesion_prueba = SesionPrueba
    modulo_principal.app.state.modelos = modelos
    yield modulo_principal.app
    modulo_principal.app.dependency_overrides.clear()
    motor.dispose()
    _quitar_modulos_de_la_app()


@pytest.fixture(autouse=True)
def base_de_datos(aplicacion):
    """Reconstruye las tablas y carga el alumno de ejemplo antes de cada caso.

    Es la única fixture automática: aísla los casos entre sí sin que
    el estudiante tenga que pedirla en cada prueba.
    """
    SesionPrueba = aplicacion.state.sesion_prueba
    modelos = aplicacion.state.modelos
    db = SesionPrueba()
    try:
        db.query(modelos.Alumno).delete()
        db.commit()
        db.add(modelos.Alumno(**ALUMNO_PEDRO))
        db.commit()
        yield
        db.query(modelos.Alumno).delete()
        db.commit()
    finally:
        db.close()


@pytest.fixture
def cliente(aplicacion):
    """Cliente TestClient de FastAPI (httpx por debajo), sin salir a la red."""
    with TestClient(aplicacion) as cliente_http:
        yield cliente_http


@pytest.fixture
def alumno_existente():
    """Registro de alumno que la fixture de base de datos deja cargado."""
    return dict(ALUMNO_PEDRO)


@pytest.fixture
def datos_nuevo_alumno():
    """Cuerpo válido para crear un alumno (sin número de cuenta)."""
    return dict(DATOS_NUEVO)

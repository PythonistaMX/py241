"""Inicio y cierre de sesión (POST /auth/login y GET /auth/logout)."""

import pytest


def test_iniciar_sesion_con_credenciales_validas_devuelve_200(cliente):
    # Preparar
    credenciales = {"username": "admin", "password": "admin"}

    # Ejecutar
    respuesta = cliente.post("/auth/login", json=credenciales)

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json()["msg"] == "logged in"


def test_iniciar_sesion_con_password_incorrecta_devuelve_403(cliente):
    # Preparar
    credenciales = {"username": "admin", "password": "no-es-la-clave"}

    # Ejecutar
    respuesta = cliente.post("/auth/login", json=credenciales)

    # Verificar
    assert respuesta.status_code == 403


def test_cerrar_sesion_devuelve_200(cliente_autenticado):
    # Preparar
    # El cliente ya tiene una sesión abierta.

    # Ejecutar
    respuesta = cliente_autenticado.get("/auth/logout")

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json()["msg"] == "logged out"


@pytest.mark.parametrize(
    "cuerpo",
    [
        {},
        {"username": "admin"},
        {"password": "admin"},
    ],
    ids=["sin_campos", "sin_password", "sin_usuario"],
)
def test_iniciar_sesion_con_cuerpo_incompleto_devuelve_422(cliente, cuerpo):
    # Preparar
    # El esquema de acceso exige usuario y contraseña.

    # Ejecutar
    respuesta = cliente.post("/auth/login", json=cuerpo)

    # Verificar
    assert respuesta.status_code == 422

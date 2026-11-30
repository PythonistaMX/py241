"""Sustitución de un alumno (PUT /api/<cuenta>)."""

import pytest


def test_sustituir_alumno_existente_devuelve_datos_nuevos(
    cliente_autenticado, alumno_existente, datos_nuevo_alumno
):
    # Preparar
    cuenta = alumno_existente["cuenta"]
    cuerpo = dict(datos_nuevo_alumno)

    # Ejecutar
    respuesta = cliente_autenticado.put(f"/api/{cuenta}", json=cuerpo)

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json()["cuenta"] == cuenta
    assert respuesta.json()["nombre"] == cuerpo["nombre"]


def test_sustituir_alumno_sin_sesion_devuelve_403(
    cliente, alumno_existente, datos_nuevo_alumno
):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    respuesta = cliente.put(f"/api/{cuenta}", json=datos_nuevo_alumno)

    # Verificar
    assert respuesta.status_code == 403


def test_sustituir_alumno_inexistente_devuelve_404(
    cliente_autenticado, datos_nuevo_alumno
):
    # Preparar
    cuenta_ausente = 1999999

    # Ejecutar
    respuesta = cliente_autenticado.put(f"/api/{cuenta_ausente}", json=datos_nuevo_alumno)

    # Verificar
    assert respuesta.status_code == 404


@pytest.mark.parametrize(
    "campo, valor",
    [
        ("carrera", "Medicina"),
        ("semestre", 0),
    ],
    ids=["carrera_desconocida", "semestre_invalido"],
)
def test_sustituir_alumno_con_dato_invalido_devuelve_422(
    cliente_autenticado, alumno_existente, datos_nuevo_alumno, campo, valor
):
    # Preparar
    cuerpo = dict(datos_nuevo_alumno)
    cuerpo[campo] = valor

    # Ejecutar
    respuesta = cliente_autenticado.put(
        f"/api/{alumno_existente['cuenta']}", json=cuerpo
    )

    # Verificar
    assert respuesta.status_code == 422

"""Alta de un alumno (POST /api/<cuenta>)."""

import pytest


def test_crear_alumno_con_datos_validos_devuelve_200(cliente, datos_nuevo_alumno):
    # Preparar
    cuenta = 1231268
    cuerpo = dict(datos_nuevo_alumno)

    # Ejecutar
    respuesta = cliente.post(f"/api/{cuenta}", json=cuerpo)

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json()["cuenta"] == cuenta
    assert respuesta.json()["nombre"] == cuerpo["nombre"]


def test_crear_alumno_con_cuenta_duplicada_devuelve_409(
    cliente, alumno_existente, datos_nuevo_alumno
):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    respuesta = cliente.post(f"/api/{cuenta}", json=datos_nuevo_alumno)

    # Verificar
    assert respuesta.status_code == 409


@pytest.mark.parametrize(
    "campo, valor",
    [
        ("nombre", "A"),
        ("carrera", "Medicina"),
        ("semestre", 0),
        ("promedio", 11),
    ],
    ids=["nombre_corto", "carrera_desconocida", "semestre_invalido", "promedio_fuera_de_rango"],
)
def test_crear_alumno_con_dato_invalido_devuelve_422(
    cliente, datos_nuevo_alumno, campo, valor
):
    # Preparar
    cuerpo = dict(datos_nuevo_alumno)
    cuerpo[campo] = valor

    # Ejecutar
    respuesta = cliente.post("/api/1231268", json=cuerpo)

    # Verificar
    assert respuesta.status_code == 422


def test_crear_alumno_con_promedio_cero_devuelve_200(cliente, datos_nuevo_alumno):
    """El promedio válido está en el rango 0–10, como en el resto de la lección."""
    # Preparar
    cuerpo = dict(datos_nuevo_alumno)
    cuerpo["promedio"] = 0

    # Ejecutar
    respuesta = cliente.post("/api/1231268", json=cuerpo)

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json()["promedio"] == 0

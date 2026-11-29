"""Consulta de un alumno (GET /api/{cuenta})."""


def test_consultar_alumno_existente_devuelve_200(cliente, alumno_existente):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    respuesta = cliente.get(f"/api/{cuenta}")

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json()["nombre"] == alumno_existente["nombre"]


def test_consultar_alumno_inexistente_devuelve_404(cliente):
    # Preparar
    cuenta_ausente = 1999999

    # Ejecutar
    respuesta = cliente.get(f"/api/{cuenta_ausente}")

    # Verificar
    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "Recurso no encontrado"

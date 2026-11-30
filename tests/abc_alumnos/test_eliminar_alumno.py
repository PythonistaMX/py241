"""Baja de un alumno (DELETE /api/<cuenta>)."""


def test_eliminar_alumno_autenticado_devuelve_el_registro(
    cliente_autenticado, alumno_existente
):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    respuesta = cliente_autenticado.delete(f"/api/{cuenta}")

    # Verificar
    assert respuesta.status_code == 200
    assert respuesta.json()["cuenta"] == cuenta


def test_eliminar_alumno_sin_sesion_devuelve_403(cliente, alumno_existente):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    respuesta = cliente.delete(f"/api/{cuenta}")

    # Verificar
    assert respuesta.status_code == 403


def test_eliminar_alumno_inexistente_autenticado_devuelve_404(cliente_autenticado):
    # Preparar
    cuenta_ausente = 1999999

    # Ejecutar
    respuesta = cliente_autenticado.delete(f"/api/{cuenta_ausente}")

    # Verificar
    assert respuesta.status_code == 404

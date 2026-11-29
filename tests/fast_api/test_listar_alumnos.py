"""Listado de alumnos (GET /api/)."""


def test_listar_alumnos_con_registros_devuelve_lista(cliente, alumno_existente):
    # Preparar
    cuenta = alumno_existente["cuenta"]

    # Ejecutar
    respuesta = cliente.get("/api/")

    # Verificar
    assert respuesta.status_code == 200
    cuerpos = respuesta.json()
    assert any(item["cuenta"] == cuenta for item in cuerpos)

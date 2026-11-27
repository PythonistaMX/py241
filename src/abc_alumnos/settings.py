"""Configuración de la aplicación de ejemplo ``abc_alumnos``.

Los secretos no van en el código: si se escriben aquí, quedan en el
repositorio y en el historial de Git, y el mismo valor se usaría en todos
los entornos. Por eso ``SECRET_KEY`` y ``SECURITY_PASSWORD_SALT`` se leen
de variables de entorno (por ejemplo, desde un archivo ``.env`` que no se
confirma; hay una plantilla en ``.env.example``).

En producción (``FLASK_ENV=production``) esas variables son obligatorias:
si faltan, la aplicación no arranca. Los valores de ``.env.example`` son
solo de muestra para la lección, no sirven para un servicio publicado.
"""

import os

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

ENV = os.environ.get("FLASK_ENV", "development")
DEBUG = os.environ.get("FLASK_DEBUG", "true" if ENV == "development" else "false").lower() in {
    "1",
    "true",
    "yes",
}
TESTING = os.environ.get("TESTING", "false").lower() in {"1", "true", "yes"}
_ES_PRODUCCION = ENV in {"production", "prod"}


def _secreto(nombre: str) -> str:
    valor = os.environ.get(nombre)
    if valor:
        return valor
    if _ES_PRODUCCION:
        raise RuntimeError(
            f"La variable de entorno {nombre} es obligatoria cuando FLASK_ENV=production."
        )
    raise RuntimeError(
        f"Falta la variable de entorno {nombre}. "
        "Copia .env.example a .env, ajusta los valores de muestra y no confirmes .env."
    )


SECURITY_PASSWORD_SALT = _secreto("SECURITY_PASSWORD_SALT")
SECRET_KEY = _secreto("SECRET_KEY")
SQLALCHEMY_DATABASE_URI = os.environ.get("SQLALCHEMY_DATABASE_URI", "sqlite:///alumnos.db")

# py241 - Diseño y Desarrollo de APIs con Python

Curso completo sobre diseño, desarrollo y consumo de APIs modernas utilizando Python.

## 📋 Contenido del Curso

### Fundamentos
- **01. Web APIs** - Introducción a las APIs web y servicios
- **02. Internet y la Web** - Conceptos fundamentales de networking
- **03. Diseño de APIs** - Principios y mejores prácticas
- **04. OpenAPI** - Especificación estándar para APIs REST
- **05. JSON** - Formato de intercambio de datos
- **06. JSONSchema** - Validación y especificación de estructuras JSON
- **07. Swagger Tools** - Herramientas para documentación de APIs
- **08. Postman** - Testing y desarrollo de APIs

El cuaderno `00_cliente_api.ipynb` es el **cierre del curso**: se trabaja al final, no al inicio. El nombre del archivo no cambia.

### Desarrollo con Python
- **09. El paquete httpx** - Cliente HTTP para Python (`09_el_paquete_requests.ipynb`)
- **10. El cliente httpx.Client** - Manejo de sesiones y estado (`10_la_clase_requests_session.ipynb`)
- **11. OAuth 2 con httpx** - Autenticación OAuth (`11_requests_oauthlib.ipynb`)
- **12. Introducción a YAML** - Formato alternativo de configuración
- **14. Tipado estricto con Python** - Type hints y validación
- **15. FastAPI** - Framework moderno para crear APIs
- **17. GraphQL** - APIs basadas en queries

### Cierre del curso
- **00. Cliente de la API** (`00_cliente_api.ipynb`) - Se trabaja al final. Integra *httpx* (09), `httpx.Client` (10), YAML (12) y *OpenAPI* (04 y 15).

## 🚀 Proyectos de Ejemplo

### `src/abc_alumnos/`
API completa de gestión de alumnos con:
- Blueprints y rutas organizadas
- Modelos de datos
- Schemas de validación
- Sistema de autenticación
- Configuración mediante settings

### `src/fast_api/`
Implementación de API con FastAPI incluyendo:
- Operaciones CRUD completas
- Conexión a base de datos
- Modelos SQLAlchemy
- Schemas Pydantic
- Documentación automática

## 📦 Estructura del Proyecto

```
py241/
├── 01-17_*.ipynb          # Notebooks del curso
├── data/                   # Datos de ejemplo
├── img/                    # Imágenes y recursos
└── src/                    # Código fuente
    ├── abc_alumnos/        # API ejemplo con Flask
    └── fast_api/           # API ejemplo con FastAPI
```

## 🛠️ Requisitos y entorno

El entorno de trabajo es **GitHub Codespaces** o un [contenedor de desarrollo](https://containers.dev/) de *Visual Studio Code*, con *Python* 3.12 y las dependencias fijadas en `requirements.txt`. *Jupyter* corre dentro del contenedor. No se usa una máquina virtual.

1. En la página del repositorio, el menú **Code** permite crear un *Codespace*.
2. En *VS Code*, abre el proyecto y elige **Reopen in Container**.

También puedes clonar el repositorio, crear un entorno virtual e instalar `requirements.txt`.

La API de ejemplo ya no usa `flask-user` (el paquete fue retirado de PyPI). El modelo de usuario usa `UserMixin` de *Flask-Login*; el flujo de autenticación del ejemplo sigue basado en la sesión, en `auth/`.

La API de ejemplo `src/abc_alumnos/` lee `SECRET_KEY` y `SECURITY_PASSWORD_SALT` de variables de entorno (no van en el código). Copia `.env.example` a `.env` y trabaja con esa copia; `.env` no se confirma. Los valores de la plantilla son de muestra, solo para la lección.

## 📚 Recursos Adicionales

El curso incluye archivos de configuración y ejemplos en:
- JSON (`alumnos.json`, `abc_alumnos.json`)
- YAML (`abc_alumnos.yaml`, `api_muestra.yaml`)
- Scripts de servidor (`server.sh`)

## 👨‍💻 Autor

**Pythonista MX**
- Website: [pythonista.io](https://www.pythonista.io)

---

© 2025 Pythonista MX - Todos los derechos reservados

# Prompts y resultados del Taller 9

## Actividad 1: Entrada del niño

### Prompt adaptado

Actúa como desarrollador web con experiencia en FastAPI, Jinja2 y sesiones de Starlette. Implementa la entrada del niño: debe escribir el código de la clase, elegir su alias entre los niños de esa clase y escoger uno de los seis avatares permitidos; después, la aplicación guarda el avatar y abre una sesión.

Lee `AGENTS.md`, `specs/spec.md`, `specs/respuestas-cliente.md`, `app/main.py`, `app/modelos/__init__.py`, `app/rutas/paginas.py`, `app/templates/base.html`, `app/static/estilos.css`, `tests/aceptacion/conftest.py` y `tests/aceptacion/test_ingreso_nino.py`. Las pruebas son el contrato y no se modifican.

Requisitos:

- Configurar `SessionMiddleware` en `app/main.py` con `os.getenv("SECRET_KEY")` o una clave temporal generada con `secrets.token_urlsafe(32)` si no existe.
- `GET /api/clases/{codigo}/ninos` devuelve los niños de la clase ordenados por id, o 404 si no existe la clase.
- `POST /api/ingreso` valida código, pertenencia del niño a la clase y avatar; guarda el avatar y `nino_id` en la sesión.
- `GET /api/yo` devuelve los datos del niño de la sesión o 401 si no hay sesión.
- `POST /api/salida` elimina `nino_id` de la sesión y responde 204.
- Crear las páginas `GET /entrar` y `GET /entrar/{codigo}` para elegir clase, alias y avatar. El formulario convierte el código a mayúsculas; el envío de la selección guarda la sesión y redirige con 303 a `/juego`.
- Crear `app/rutas/dependencias.py` con `SesionDep = Annotated[Session, Depends(obtener_sesion)]` y `nino_actual`.
- Poner la lógica de negocio en `app/servicios/ninos.py`, las rutas API en `app/rutas/ninos.py` con `tags=["Niños"]`, y las páginas en `app/rutas/paginas.py` con plantillas que extienden `base.html`.
- Las páginas usan la misma dependencia de base de datos que la API. Los campos de formulario usan `Annotated` y `Form()`.
- No modificar pruebas ni volver a modificar `requirements.txt`.
- Antes de escribir código, presentar el plan con rutas completas y esperar aprobación.

Ejemplo adaptado a los datos iniciales del proyecto: clase `MAT001`, alias `Colibrí`, avatar `jaguar`; al ingresar, la respuesta contiene el id, el alias y el avatar, y `GET /api/yo` devuelve esos mismos datos.

### Resultado

- Se presentó el plan con rutas completas y fue aprobado antes de implementar.
- Se añadieron los esquemas de entrada y respuesta, las dependencias de sesión, la lógica del servicio, las rutas API y las páginas HTML de entrada y selección de avatar.
- Se configuró `SessionMiddleware` con la clave del entorno o una clave temporal, se integró el router y se añadieron estilos para los formularios y avatares.
- Se conservaron intactos los archivos de pruebas entregados.
- Pruebas iniciales antes de implementar: 7 fallidas, 2 aprobadas y 1 error; evidencia capturada.
- Validación final: `python -m pytest -v` resultó en 31 pruebas aprobadas; `ruff check .` no reportó errores.
- Evidencia del plan: Evidencia 2, parte 2 de 4, capturada.
- CI del PR detectó una incompatibilidad entre FastAPI y `opentelemetry-api` 1.46.0; se limita esta dependencia a una versión compatible mientras se valida nuevamente el flujo.


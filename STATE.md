# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Actualizado: 2026-12-03.

- FastAPI sirve la página `/`, `/salud`, `/api/proyecto`, `GET /api/version` y la documentación `/docs`. La interfaz usa plantillas Jinja2, archivos estáticos y recursos PWA.
- SQLModel tiene los modelos Clase, Nino, Actividad, Pregunta e Intento. La base de datos se configura con `DATABASE_URL` y usa SQLite por defecto.
- H1 tiene una API CRUD de actividades y preguntas, con validación de entradas. H2 carga una clase, tres niños ficticios y tres actividades de cinco preguntas al iniciar, solo si aún no hay una clase.
- Las 15 preguntas iniciales coinciden con la tabla revisada del documento de evidencias. Las preguntas 1 y 2 son iguales porque así aparecen en dicha tabla.
- `python -m pytest -v` pasa 21 pruebas y `python -m ruff check .` pasa. Se verificó el endpoint local `GET /api/actividades`; falta repetir la captura después de borrar la base local y reiniciar para comprobar visualmente el contenido actualizado y la idempotencia.
- H3 (entrada del niño), H4 (resolución de actividad e intentos), H5 (racha diaria) y H6 (consulta del progreso) siguen pendientes. El despliegue público no se verificó durante esta actualización.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-10 | `GET /api/version` devuelve `{"version": proyecto.VERSION}` con un modelo de respuesta Pydantic. | Mantiene la versión vinculada a la fuente definida en `app/proyecto.py`; la prueba comprueba el contrato. |
| 2026-11-10 | `/salud` devuelve `{"estado": "ok"}`. | La respuesta implementada coincide con el valor verificado por la prueba del endpoint. |
| 2026-12-03 | La carga inicial se ejecuta después de crear las tablas y solo cuando no existe una clase. | Evita duplicar el contenido en cada inicio. |
| 2026-12-03 | El contenido inicial usa las preguntas de la tabla del documento de evidencias, incluida la repetición de las preguntas 1 y 2. | Conserva la correspondencia con el contenido revisado y aprobado. |
| — | No hay decisiones de arquitectura registradas en ADR. | `specs/adr/` contiene únicamente la plantilla. |

## Siguiente paso

Para la evidencia 7, detener el servidor, borrar la base local `plataforma.db`, iniciar de nuevo y comprobar que `GET /api/actividades` muestra las tres actividades sin duplicados. Después, registrar el avance en Git por cuenta del desarrollador. Las siguientes funcionalidades pendientes son H3–H6.

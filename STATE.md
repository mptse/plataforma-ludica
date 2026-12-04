# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Actualizado: 2026-12-03.

- FastAPI sirve la página `/`, `/salud`, `/api/proyecto`, `GET /api/version` y la documentación `/docs`. La interfaz usa plantillas Jinja2, archivos estáticos y recursos PWA.
- La especificación del MVP incluye las seis historias H1–H6. El modelo SQLModel y la conexión configurable mediante `DATABASE_URL` incluyen Clase, Nino, Actividad, Pregunta e Intento.
- H1 implementa el CRUD de actividades y preguntas con validaciones. H2 carga una clase, tres niños ficticios y tres actividades de cinco preguntas cuando la base no contiene clases.
- Las 15 preguntas iniciales se contrastaron con la tabla aprobada del documento de evidencias: no se corrigió ninguna; las preguntas 1 y 2 permanecen duplicadas como en la tabla.
- `python -m pytest -v` pasa 21 pruebas y `ruff check .` pasa. `GET /api/actividades` devuelve las tres actividades iniciales. La aprendiz confirma que la evidencia 7, parte 2, está completa.
- H3–H6 quedan para el taller 9. El despliegue público no se verificó durante esta actualización.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-10 | `GET /api/version` devuelve `{"version": proyecto.VERSION}` con un modelo de respuesta Pydantic. | Mantiene la versión vinculada a la fuente definida en `app/proyecto.py`; la prueba comprueba el contrato. |
| 2026-11-10 | `/salud` devuelve `{"estado": "ok"}`. | La respuesta implementada coincide con el valor verificado por la prueba del endpoint. |
| 2026-12-03 | La carga inicial se ejecuta después de crear las tablas y solo cuando no existe una clase. | Evita duplicar el contenido en cada inicio. |
| 2026-12-03 | El contenido inicial usa las preguntas de la tabla del documento de evidencias, incluida la repetición de las preguntas 1 y 2. | Conserva la correspondencia con el contenido revisado y aprobado. |
| 2026-12-03 | Las rutas HTTP delegan las reglas de negocio en servicios. | Mantiene la separación definida por la estructura del proyecto. |
| — | No hay decisiones de arquitectura registradas en ADR. | `specs/adr/` contiene únicamente la plantilla. |

## Siguiente paso

Cerrar el Taller 8: el desarrollador registra y publica los cambios pendientes de `AGENTS.md`, `STATE.md` y `prompts/taller-8-actividades.md`; después toma la evidencia 8 en GitHub, abre el pull request, espera el CI, lo fusiona, verifica el despliegue en Render y crea la etiqueta `taller-8`. La evidencia 7, parte 2, ya está completa y no se repite. Después de cerrar la publicación, iniciar el Taller 9: entrada del niño, pantalla de juego y regla de la mecánica.

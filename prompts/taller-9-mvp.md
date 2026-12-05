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

## Actividad 2: Pantalla de juego

### Prompt adaptado

Actúa como desarrollador web con experiencia en FastAPI, SQLModel, Jinja2 y JavaScript. Implementa la pantalla de juego para que el niño vea las actividades, responda una pregunta a la vez, reciba retroalimentación inmediata y, al terminar, registre su intento.

Lee `AGENTS.md`, `specs/spec.md`, `specs/respuestas-cliente.md`, `app/modelos/__init__.py`, `app/rutas/dependencias.py`, `app/rutas/paginas.py`, `app/servicios/actividades.py`, `app/templates/base.html`, `app/static/estilos.css`, `tests/aceptacion/conftest.py` y `tests/aceptacion/test_juego.py`. Las pruebas son el contrato y no se modifican.

Requisitos:

- Todas las rutas del juego requieren un niño en sesión: la API responde 401 sin ingreso y las páginas redirigen con 303 a `/entrar`.
- `GET /api/actividades/{id}/jugar` entrega id, título, descripción y preguntas en orden, sin incluir respuestas correctas.
- `POST /api/actividades/{id}/respuestas` devuelve si la respuesta es correcta y la respuesta correcta; responde 404 cuando la pregunta no pertenece a la actividad.
- `POST /api/intentos` valida aciertos, total y duración; guarda el intento asociado al niño, calcula el porcentaje y responde 201. Responde 404 si no existe la actividad y 422 ante datos inválidos.
- Crear `app/servicios/fechas.py` con `ahora_colombia()` usando UTC-5 y una fecha sin zona horaria. Declarar `Intento.fecha` con `sa_column=Column(DateTime)`.
- Mantener la lógica en `app/servicios/juego.py`, rutas API con `tags=["Juego"]` en `app/rutas/juego.py` y páginas en `app/rutas/paginas.py`.
- Crear `app/templates/juego.html`, `app/templates/jugar.html` y `app/static/juego.js`. El JavaScript solo recibe la respuesta correcta después de enviar la respuesta del niño.
- El botón de salida envía `POST /salir`, cierra la sesión y redirige con 303 a `/entrar`.
- No modificar ningún archivo de `tests/` ni `requirements.txt`.

Ejemplo adaptado a la carga inicial: en la pregunta «Sara tenía 12 canicas y ganó 5. ¿Cuántas tiene ahora?», la respuesta correcta es `17`. Responder `15` devuelve `{"correcta": false, "respuesta_correcta": "17"}`.

### Resultado

- La prueba de aceptación inicial se ejecutó antes de implementar: 12 fallidas y 3 aprobadas; evidencia capturada.
- Se añadieron los esquemas, la fecha de Colombia, los servicios y rutas de juego, las vistas de actividades y preguntas, y el JavaScript de respuesta y registro del intento.
- La respuesta correcta solo se envía al navegador después de que se registra la respuesta elegida.
- Validación final: `python -m pytest -v` resultó en 46 pruebas aprobadas; `ruff check .` no reportó errores.
- Se comprobó que `/static/juego.js` responde 200 y que `/juego` redirige a `/entrar` sin sesión.
- La aprendiz verificó manualmente el flujo del juego en el navegador y guardó las capturas de la actividad, la retroalimentación y el resultado final.

## Actividad 3: Racha diaria

### Prompt adaptado

Actúa como desarrollador backend con experiencia en FastAPI, SQLModel y reglas de juegos educativos. Implementa la mecánica Racha diaria descrita en `specs/contrato-mecanica.md`.

Lee `AGENTS.md`, `specs/respuestas-cliente.md`, `specs/contrato-mecanica.md`, `app/modelos/__init__.py`, `app/datos_iniciales.py`, `app/servicios/fechas.py`, `app/servicios/juego.py`, `app/rutas/juego.py`, `app/rutas/paginas.py`, `app/templates/juego.html`, `app/templates/jugar.html`, `app/static/juego.js`, `tests/aceptacion/conftest.py` y `tests/aceptacion/test_mecanica_racha.py`. La prueba es el contrato y no se modifica.

Requisitos:

- Crear `app/servicios/mecanica.py` con `puntos_del_dia`, `estado_racha`, `al_registrar_intento` y `progreso`.
- Los puntos son 10 para el primer día, aumentan 5 por día de racha hasta un máximo de 35.
- Contar días distintos con intentos según `fecha.date()` y reiniciar la racha al pasar un día sin jugar.
- Agregar `hoy_colombia()` en `app/servicios/fechas.py`.
- `GET /api/progreso` responde el estado de racha para el niño de la sesión o 401 sin sesión.
- `POST /api/intentos` llama a `al_registrar_intento` después de guardar el intento.
- Mostrar la racha actual, la racha más larga y los puntos en `/juego` y al terminar una actividad.
- No modificar contratos, pruebas ni `requirements.txt`.

Ejemplo adaptado al contrato: jugar el lunes, martes y miércoles produce `{"racha_actual": 3, "racha_mas_larga": 3, "puntos": 45}`.

### Resultado

- Se confirmó que el contrato y la prueba inicial estaban ausentes de implementación: la prueba de Racha quedó roja por `ModuleNotFoundError: No module named 'app.servicios.mecanica'`.
- Se implementó `hoy_colombia()` y el servicio de mecánica con cálculo de puntos, racha actual, racha más larga y progreso diario.
- Se añadió `GET /api/progreso`, la integración con el registro de intentos y la información de racha en las páginas del juego.
- La prueba específica pasó con 14 casos aprobados.
- La suite completa pasó con 60 pruebas aprobadas y `ruff check .` no reportó errores.

## Actividad 4: Acceso del docente

### Resultado

- La prueba inicial quedó roja por la ausencia del modelo `Docente`.
- Se añadió el modelo y los servicios de seguridad y autenticación del docente.
- Se protegieron crear, actualizar y eliminar actividades; listar y obtener siguen públicos.
- Se añadió `POST /api/docente/ingreso`, `POST /api/docente/salida` y la página `/docente/ingreso`.
- La contraseña inicial se crea mediante `DOCENTE_CONTRASENA` y se guarda únicamente como hash PBKDF2-SHA256.
- Las pruebas específicas del docente y actividades pasaron con 24 casos aprobados.
- La suite completa pasó con 72 pruebas aprobadas y `ruff check .` no reportó errores.

## Actividad 5: Reporte de progreso

### Resultado

- La prueba de aceptación inicial se ejecutó antes de implementar: los cinco casos fallaron porque las rutas del reporte todavía no existían; evidencia capturada.
- Se creó `app/servicios/reporte.py` para contar intentos, actividades distintas y tiempo total por niño, incluyendo niños sin intentos y filtro por alias sin distinción de mayúsculas.
- Se añadieron `GET /api/reporte`, la página `/docente/reporte` y la salida con redirección al ingreso.
- Se creó la tabla del reporte con avatar, alias, intentos, actividades completadas y minutos de juego con un decimal.
- La prueba específica pasó con 5 casos aprobados; la suite completa pasó con 77 pruebas aprobadas y `ruff check .` no reportó errores.
- Se verificó manualmente el reporte con 3 intentos en 2 actividades: API 200, 150 segundos y presentación de 2.5 minutos. La salida redirige con 303 al ingreso.


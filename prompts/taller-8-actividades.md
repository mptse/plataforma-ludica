# Taller 8: especificación, modelo de datos y actividades

Curso: Matematicas. Mecanica: Racha Diaria.

## Especificacion

**Objetivo:** redactar specs/spec.md con las seis historias del MVP.

**Herramienta y modelo:** Copilot SDK en VS Code.

**Prompt:**
```text
## Rol
Actúa como analista de requisitos de software.

## Objetivo
Redactar en specs/spec.md la especificación del MVP de la plataforma, con la estructura que ya tiene ese archivo.

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/ficha-mecanica.md, specs/dudas-encargo.md y specs/respuestas-cliente.md. Cuando una respuesta del cliente contradiga un supuesto de dudas-encargo.md, prevalece la respuesta del cliente.

## Restricciones
- Incluye exactamente estas seis historias de usuario:
  H1. El docente gestiona las actividades del curso.
  H2. La plataforma inicia con contenido del curso.
  H3. El niño entra con el código de la clase, su alias y un avatar.
  H4. El niño resuelve una actividad y sabe de inmediato si acertó.
  H5. La plataforma aplica la regla de la mecánica.
  H6. El docente consulta el progreso de cada niño.
- Cada historia tiene al menos dos criterios Dado/Cuando/Entonces, con los valores exactos de specs/respuestas-cliente.md.
- Todas las actividades son preguntas con 3 o 4 opciones y una sola respuesta correcta. Los demás tipos de actividad del encargo van en la sección Fuera de alcance.
- Las dudas que no responde el cliente van en Dudas abiertas, con el supuesto de dudas-encargo.md.
- No agregues funcionalidades que no estén en los documentos.
- En la tabla de Dudas abiertas, la columna Respuesta del cliente se renombra como Supuesto, porque esas dudas no tienen respuesta del cliente.
- Modifica solo specs/spec.md.

## Formato de salida
Antes de escribir, muestra la lista de historias con sus criterios resumidos en una línea cada uno y espera mi aprobación.

## Ejemplo
H5. Como niño, quiero ganar puntos por mantener una racha diaria, para sentir el progreso de jugar en días consecutivos.
- Dado que el niño juega el primer día de una racha, cuando termina una actividad, entonces obtiene 10 puntos base.
- Dado que el niño mantiene una racha de 6 días o más, cuando termina una actividad, entonces obtiene 35 puntos como máximo.

## Criterio de éxito
Las seis historias tienen al menos dos criterios cada una y ningún criterio usa términos vagos como rápido, fácil o adecuado.
```

**Resultado:** se creó specs/spec.md con las seis historias, se ajustaron los puntos de las rachas de 2 a 6 días y se dejó el registro de dudas no resueltas por el cliente.

## Modelo de datos

**Objetivo:** crear los modelos, app/db.py y el diagrama entidad-relación.

**Herramienta y modelo:** Copilot SDK en VS Code.

**Prompt:**
```text
## Rol
Actúa como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Crear el modelo de datos del MVP y la conexión con la base de datos:
1. En app/modelos/__init__.py, los modelos de tabla Clase, Nino, Actividad, Pregunta e Intento, con los campos del contrato.
2. En app/db.py, la variable motor, la función crear_tablas() y la dependencia obtener_sesion(), que entrega una sesión por petición.
3. En app/main.py, un ciclo de vida (lifespan) que llame a crear_tablas() al iniciar la aplicación.
4. En specs/plan.md, el diagrama entidad-relación en Mermaid, dentro de la sección Modelo de datos.

## Contexto
Lee AGENTS.md, specs/spec.md, specs/plan.md y app/main.py.
Contrato de datos:
- Clase: id, nombre, codigo (texto de 6 caracteres, único).
- Nino: id, alias, avatar, clase_id (clave foránea a Clase).
- Actividad: id, titulo, descripcion (texto opcional, vacío por defecto), orden (entero).
- Pregunta: id, enunciado, opciones (lista de textos), respuesta_correcta, actividad_id (clave foránea a Actividad).
- Intento: id, nino_id, actividad_id, aciertos, total, duracion_segundos, fecha (fecha y hora).

## Restricciones
- Usa exactamente los nombres de clases y campos del contrato.
- Guarda opciones en una columna JSON.
- La URL de la base de datos se lee de la variable de entorno DATABASE_URL, con el valor por defecto sqlite:///./plataforma.db.
- No agregues dependencias: sqlmodel ya está en requirements.txt.
- No crees endpoints ni modifiques las pruebas.

## Formato de salida
Antes de escribir código, muestra el plan con las rutas completas de los archivos y espera mi aprobación.

## Ejemplo
Pregunta(enunciado="¿Cuál operación permite repartir 12 dulces en 3 grupos?", opciones=["Sumar", "Restar", "Dividir"], respuesta_correcta="Dividir", actividad_id=1)

## Criterio de éxito
python -m pytest -v pasa todas las pruebas existentes, ruff check . no reporta errores y el comando python -c "import app.main" termina sin errores.
```

**Resultado:** se crearon las cinco tablas, app/db.py y specs/plan.md. Las 7 pruebas existentes pasan, Ruff no reporta errores y se verificaron las cinco sentencias CREATE TABLE.

## API de actividades

**Objetivo:** implementar una API REST para crear, consultar, actualizar y eliminar actividades con sus preguntas.

**Herramienta y modelo:** Copilot SDK en VS Code.

**Prompt:**
```text
## Rol
Actua como desarrollador backend con experiencia en FastAPI y SQLModel.

## Objetivo
Implementa la API REST de actividades en la aplicacion existente.

## Contexto
Lee AGENTS.md, los modelos de app/modelos/__init__.py, app/db.py y app/main.py.
Usa las tablas Actividad y Pregunta existentes y la dependencia obtener_sesion().

## Restricciones
- Separa los esquemas Pydantic en app/esquemas.py, la logica CRUD en
  app/servicios/actividades.py y las rutas HTTP en app/rutas/actividades.py.
- Implementa GET /api/actividades, GET /api/actividades/{actividad_id},
  POST /api/actividades, PUT /api/actividades/{actividad_id} y
  DELETE /api/actividades/{actividad_id}.
- Cada actividad debe tener titulo no vacio, orden mayor que cero y al menos
  cinco preguntas. Cada pregunta debe tener 3 o 4 opciones y la respuesta
  correcta debe coincidir con una de ellas.
- Devuelve 404 si no existe la actividad solicitada; POST responde 201 y DELETE
  responde 204.
- Registra el router en app/main.py.
- No modifiques las pruebas de aceptacion ni agregues dependencias.

## Criterio de exito
Las pruebas de aceptacion pasan y ruff check . no reporta errores.
```

**Resultado:** se implementaron los esquemas, las operaciones CRUD y las cinco rutas. Las 19 pruebas pasan y Ruff no reporta errores. En Swagger, POST creó la actividad de prueba “Sumas de práctica” con cinco preguntas; GET /api/actividades respondió 200 y devolvió la actividad y sus preguntas.

## Contenido inicial del curso

**Objetivo:** crear `app/datos_iniciales.py` con la clase, los niños y las actividades iniciales del curso, y cargar los datos al iniciar la aplicación solo cuando no exista una clase.

**Herramienta y modelo:** Copilot SDK en VS Code; el nombre específico del modelo no quedó registrado.

**Prompt:**
```text
## Rol
Actúa como desarrollador backend y diseñador de contenidos educativos para niños de primaria.

## Objetivo
Crear en app/datos_iniciales.py la función cargar_datos_iniciales(sesion), que carga el contenido inicial del curso Matemáticas, y llamarla en el ciclo de vida de app/main.py después de crear_tablas().

## Contexto
Lee AGENTS.md, specs/encargo.md, specs/respuestas-cliente.md, app/modelos/__init__.py, app/main.py y tests/aceptacion/test_datos_iniciales.py. Contrasta las preguntas con la tabla aprobada del documento de evidencias.

## Restricciones
- Carga una clase con un código de 6 caracteres, 3 niños ficticios con alias de animales y avatares de la lista de specs/respuestas-cliente.md, y 3 actividades de 5 preguntas cada una, con su descripción.
- Las preguntas cubren las cuatro operaciones básicas y problemas cotidianos del curso; usan 3 o 4 opciones y una sola respuesta correcta.
- Conserva el contenido de la tabla aprobada del documento de evidencias, incluso si hay preguntas repetidas.
- Solo carga los datos si la base de datos no tiene ninguna clase, para que al ejecutarla dos veces no se duplique nada.
- No modifiques ningún archivo de la carpeta tests.

## Formato de salida
Antes de escribir código, muestra los títulos de las 3 actividades y sus 15 preguntas con sus opciones y la respuesta correcta, y espera mi aprobación.

## Ejemplo
Actividad 1: «Sumas y restas del día a día». Pregunta: «Sara tenía 12 canicas y ganó 5. ¿Cuántas tiene ahora?». Opciones: 15, 17, 19. Respuesta correcta: 17.

## Criterio de éxito
python -m pytest -v pasa todas las pruebas, incluidas las de tests/aceptacion/test_datos_iniciales.py, y ruff check . no reporta errores.
```

**Prueba de aceptación:** se copió `tests/aceptacion/test_datos_iniciales.py` del paquete del taller sin modificarlo.

**Contenido aprobado:** “Sumas y restas del día a día”, “Multiplicaciones y repartos” y “Compras y problemas del salón”, con las 15 preguntas revisadas en la tabla del documento de evidencias. Las preguntas 1 y 2 se conservan duplicadas, tal como aparecen en la tabla aprobada.

**Resultado:** se agregó la carga idempotente con una clase, tres niños ficticios, tres actividades y sus preguntas. En la revisión se corrigieron 0 preguntas: las 15 coincidían con la tabla aprobada; se conservó la repetición de las preguntas 1 y 2. El ciclo de vida de FastAPI ejecuta la carga después de crear las tablas.

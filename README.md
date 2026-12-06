# Plataforma lúdica de cursos para niños

## Descripción

La plataforma lúdica es una aplicación web para practicar Matemáticas mediante actividades de preguntas. Está dirigida a niños de primaria y docentes del curso. Los niños ingresan con el código de una clase, un alias y un avatar, sin utilizar correo electrónico. El docente puede gestionar las actividades y consultar el progreso del grupo.

La mecánica seleccionada es Racha diaria: los niños obtienen puntos por jugar días consecutivos, mantienen una racha actual y pueden superar su racha más larga.

## Funcionalidades

- El docente crea, consulta, actualiza y elimina actividades con preguntas.
- La plataforma carga una vez una clase, tres niños, tres actividades y sus preguntas iniciales.
- El niño entra con el código de clase, su alias y uno de los avatares disponibles.
- El niño resuelve preguntas, recibe retroalimentación inmediata y registra sus intentos.
- La plataforma calcula la racha diaria, la racha más larga y los puntos según los intentos de Colombia.
- El docente consulta intentos, actividades completadas, tiempo de juego y progreso por alias.

## Requisitos

- Windows, Linux o macOS.
- Python 3.11 o superior.
- Dependencias de ejecución y desarrollo indicadas en `requirements.txt` y `requirements-dev.txt`.
- Git para obtener el código y colaborar mediante ramas y solicitudes de cambios.

## Ejecución local

Desde PowerShell, en la carpeta del proyecto, cree el entorno virtual y active el entorno:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale las dependencias de desarrollo:

```powershell
pip install -r requirements-dev.txt
```

Configure las variables necesarias en la sesión de PowerShell:

```powershell
$env:SECRET_KEY="[clave secreta]"
$env:DOCENTE_CONTRASENA="[contraseña del docente]"
```

También puede copiar `.env.example` a `.env`, escribir los valores y modificar `DATABASE_URL` si se requiere otra base de datos. Para desarrollo se utiliza SQLite en `plataforma.db`.

Inicie el servidor:

```powershell
uvicorn app.main:app --reload
```

Abra `http://127.0.0.1:8000`. La documentación interactiva estará disponible en `http://127.0.0.1:8000/docs`.

## Pruebas

Ejecute todas las pruebas de aceptación y unitarias:

```powershell
python -m pytest -v
```

Revise el estilo del código con Ruff:

```powershell
ruff check .
```

El flujo de integración continua utiliza Python 3.13, instala `requirements-dev.txt`, ejecuta Ruff, ejecuta pytest y comprueba que `/salud` responda.

## Despliegue

El proyecto puede desplegarse en Render mediante `render.yaml`. El servicio utiliza `pip install -r requirements.txt` y inicia FastAPI con Uvicorn.

Configure en Render las variables de entorno siguientes:

- `SECRET_KEY`: clave que firma las sesiones.
- `DOCENTE_CONTRASENA`: contraseña inicial del usuario `docente`.
- `DATABASE_URL`: opcional; si no se configura, el proyecto utiliza SQLite.

GitHub Actions ejecuta las verificaciones de cada rama y solicitud de cambios. El despliegue automático de Render está configurado para ejecutarse cuando los checks pasan.

## Dirección pública

La dirección pública configurada en `app/proyecto.py` mediante `URL_PUBLICA` es:

```text
https://plataforma-ludica-d9ub.onrender.com
```

## Limitaciones conocidas

- En Render, el uso actual de SQLite escribe la información en un disco temporal.
- En el plan gratuito, el disco y sus datos se eliminan con cada despliegue y al reactivar el servicio después de una suspensión por inactividad.
- Al perderse el disco temporal, también se pierden los intentos registrados. Al reiniciar la aplicación, el contenido inicial y el docente se crean nuevamente si corresponden.
- `GET /api/actividades` es público y muestra las respuestas correctas de las preguntas.
- Los aciertos de un intento se reciben desde el navegador. La protección actual evita modificar las rutas sin ingreso, pero no verifica criptográficamente que el navegador no haya enviado aciertos incorrectos.

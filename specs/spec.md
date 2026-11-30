# Especificacion del MVP

Curso: Matematicas.

Mecanica: Racha Diaria.

## Alcance incluido

- Actividades con un minimo de 5 preguntas.
- Cada pregunta tiene entre 3 y 4 opciones y una sola respuesta correcta.
- Gestion CRUD de actividades por el docente.
- Entrada del nino mediante codigo de clase, alias y avatar.
- Racha diaria con fecha de Colombia.
- Intentos completos con aciertos, total de preguntas, duracion y fecha.
- Consulta del progreso por el docente.

## Fuera de alcance

- Tipos de actividad distintos de preguntas.
- Publicidad.
- Adaptacion automatica de dificultad que no este definida por el docente.
- Refuerzo automatico con criterios no definidos por el cliente.

## H1. El docente gestiona las actividades del curso

Como docente, quiero crear, consultar, actualizar y eliminar actividades, para controlar la practica de mi grupo.

- Dado que el docente proporciona una actividad con al menos 5 preguntas, cuando crea la actividad, entonces la plataforma devuelve 201 y guarda las preguntas.
- Dado que una pregunta tiene menos de 3 opciones, mas de 4 opciones o ninguna respuesta correcta, cuando el docente crea la actividad, entonces la plataforma rechaza los datos con 422.
- Dado que existe una actividad, cuando el docente consulta su identificador, entonces la plataforma devuelve 200 con sus datos.
- Dado que no existe una actividad, cuando el docente consulta, actualiza o elimina su identificador, entonces la plataforma devuelve 404.

## H2. La plataforma inicia con contenido del curso

Como plataforma, quiero cargar contenido inicial una sola vez, para que la aplicacion publicada nunca arranque sin datos.

- Dado que la base de datos esta vacia, cuando inicia la aplicacion, entonces carga 1 clase de ejemplo, 3 actividades de 5 preguntas y 3 niños ficticios.
- Dado que ya existen datos, cuando reinicia la aplicacion, entonces no duplica la clase, las actividades ni los niños.

## H3. El nino entra con el codigo de la clase, su alias y un avatar

Como niño, quiero entrar con el codigo de la clase, elegir mi alias y elegir un avatar, para iniciar sin correo electronico.

- Dado que el codigo corresponde a una clase, cuando el nino elige un alias perteneciente a esa clase, entonces la plataforma permite la entrada.
- Dado que el nino elige uno de los 6 avatares validos, cuando completa la entrada, entonces guarda avatar con uno de estos valores: colibri, tortuga, delfin, jaguar, buho o rana.
- Dado que el codigo no corresponde a una clase o el alias no pertenece a ella, cuando el nino intenta entrar, entonces la plataforma rechaza la entrada.

## H4. El nino resuelve una actividad y sabe de inmediato si acerto

Como niño, quiero conocer inmediatamente si una respuesta es correcta, para continuar la practica con informacion inmediata.

- Dado que el nino selecciona una respuesta correcta, cuando envia la opcion, entonces la plataforma indica acierto de inmediato.
- Dado que el nino selecciona una respuesta incorrecta, cuando envia la opcion, entonces la plataforma indica error de inmediato.
- Dado que el nino termina una actividad completa, cuando se crea el intento, entonces guarda aciertos, total de preguntas, duracion en segundos y fecha.

## H5. La plataforma aplica la regla de la mecanica

Como niño, quiero ganar puntos por jugar en dias consecutivos, para mantener una racha diaria.

- Dado que el nino termina al menos una actividad en un dia, cuando se registra su juego, entonces cuenta ese dia como jugado segun la fecha de Colombia.
- Dado que el nino juega el primer dia de una racha, cuando termina una actividad, entonces obtiene 10 puntos base.
- Dado que el nino mantiene una racha de 2 dias, cuando termina una actividad el segundo dia, entonces obtiene 15 puntos.
- Dado que el nino mantiene una racha de 3 dias, cuando termina una actividad el tercer dia, entonces obtiene 20 puntos.
- Dado que el nino mantiene una racha de 4 dias, cuando termina una actividad el cuarto dia, entonces obtiene 25 puntos.
- Dado que el nino mantiene una racha de 5 dias, cuando termina una actividad el quinto dia, entonces obtiene 30 puntos.
- Dado que el nino mantiene una racha de 6 dias o mas, cuando termina una actividad, entonces obtiene 35 puntos como maximo.
- Dado que el nino juega varias veces el mismo dia, cuando termina otra actividad, entonces no aumenta la racha ni suma puntos adicionales por ese dia.
- Dado que pasa un dia sin jugar, cuando el nino vuelve a jugar, entonces la racha actual vuelve a 1.
- Dado que la racha actual se reinicia, cuando consulta su progreso, entonces conserva la racha mas larga alcanzada.

## H6. El docente consulta el progreso de cada niño

Como docente, quiero consultar el progreso de cada niño, para saber a quien reforzar.

- Dado que existen intentos del niño, cuando el docente consulta su progreso, entonces ve el porcentaje de aciertos calculado como aciertos dividido por el total de preguntas multiplicado por 100.
- Dado que existen intentos del niño, cuando el docente consulta su progreso, entonces ve la racha actual y la racha mas larga.
- Dado que existen intentos del niño, cuando el docente consulta su progreso, entonces ve los puntos acumulados.
- Dado que existen intentos del niño, cuando el docente consulta su progreso, entonces ve el tiempo total como la suma de la duracion en segundos de los intentos.
- Dado que un niño completa varias veces la misma actividad, cuando el docente consulta las actividades completadas, entonces cuenta la actividad una sola vez.

## Dudas abiertas

| N.o | Pregunta | Supuesto |
| --- | --- | --- |
| 1 | ¿El niño puede repetir una actividad ya completada? | Inicialmente el niño podrá repetir actividades completadas. |
| 2 | ¿Para qué grados de primaria está destinada la plataforma? | Inicialmente se diseñará para primaria sin limitar la atención a un grado específico. |
| 3 | ¿Qué contenidos y niveles de dificultad comprende la práctica de cada operación? | Inicialmente cubre suma, resta, multiplicacion y division en actividades de 5 preguntas o mas. |
| 4 | ¿Cómo se determina qué dificultad es adecuada para cada niño y cuándo cambia? | Inicialmente el docente define la dificultad y esta no cambia automaticamente. |
| 5 | ¿Qué información exacta recibe el niño al acertar o equivocarse? | Inicialmente recibirá los mensajes visibles «Correcto» o «Incorrecto». |
| 6 | ¿Qué debe poder definir o modificar el docente al crear actividades? | Inicialmente define el enunciado, de 3 a 4 opciones, la respuesta correcta y el orden de las preguntas. |
| 7 | ¿Con qué criterios se determina a qué niño conviene reforzar? | Inicialmente el docente compara los porcentajes de aciertos y las actividades completadas. |

"""Contenido ficticio cargado al iniciar una base de datos vacía."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

ACTIVIDADES_INICIALES = [
    {
        "titulo": "Sumas y restas del día a día",
        "descripcion": "Resuelve sumas y restas con situaciones cotidianas.",
        "preguntas": [
            (
                "Sara tenía 12 canicas y ganó 5. ¿Cuántas tiene ahora?",
                ["15", "17", "19"],
                "17",
            ),
            (
                "Sara tenía 12 canicas y ganó 5. ¿Cuántas tiene ahora?",
                ["15", "17", "19"],
                "17",
            ),
            (
                "En una bolsa había 20 naranjas. Se vendieron 7. ¿Cuántas quedan?",
                ["12", "13", "14"],
                "13",
            ),
            (
                "En el salón había 26 libros y prestaron 9. ¿Cuántos quedaron?",
                ["15", "17", "19"],
                "17",
            ),
            (
                "Julia compra una galleta de 6 monedas y un jugo de 8. ¿Cuánto paga?",
                ["13", "14", "15"],
                "14",
            ),
        ],
    },
    {
        "titulo": "Multiplicaciones y repartos",
        "descripcion": "Practica multiplicaciones y divisiones en partes iguales.",
        "preguntas": [
            (
                "Hay 4 platos con 3 galletas en cada uno. ¿Cuántas galletas hay?",
                ["7", "12", "16"],
                "12",
            ),
            (
                "Se reparten 20 dulces por igual entre 4 niños. ¿Cuántos recibe cada uno?",
                ["4", "5", "6"],
                "5",
            ),
            (
                "Hay 3 bolsas con 5 naranjas en cada una. ¿Cuántas naranjas hay?",
                ["8", "15", "20"],
                "15",
            ),
            (
                "Se organizan 18 lápices en 3 grupos iguales. "
                "¿Cuántos lápices quedan en cada grupo?",
                ["3", "6", "9"],
                "6",
            ),
            (
                "En el salón hay 6 filas con 4 sillas en cada fila. ¿Cuántas sillas hay?",
                ["20", "24", "28"],
                "24",
            ),
        ],
    },
    {
        "titulo": "Compras y problemas del salón",
        "descripcion": "Resuelve problemas matemáticos de compras y del salón.",
        "preguntas": [
            (
                "Cada cuaderno cuesta 7 monedas. ¿Cuánto cuestan 3 cuadernos?",
                ["14", "21", "28"],
                "21",
            ),
            (
                "Dos panes cuestan 4 monedas cada uno. Si se paga con 10 monedas, "
                "¿cuánto cambio se recibe?",
                ["1", "2", "4"],
                "2",
            ),
            (
                "Se reparten 24 fichas por igual entre 6 niños. ¿Cuántas recibe cada uno?",
                ["3", "4", "6"],
                "4",
            ),
            (
                "En un huerto hay 5 filas con 4 plantas cada una. ¿Cuántas plantas hay?",
                ["15", "20", "25"],
                "20",
            ),
            (
                "La clase tiene 30 hojas y usa 12. ¿Cuántas quedan?",
                ["12", "18", "22"],
                "18",
            ),
        ],
    },
]


def cargar_datos_iniciales(sesion: Session) -> None:
    if sesion.exec(select(Clase)).first() is not None:
        return

    clase = Clase(nombre="Grupo de Matemáticas", codigo="MAT001")
    sesion.add(clase)
    sesion.flush()
    if clase.id is None:
        raise RuntimeError("La base de datos no asignó un identificador a la clase.")

    sesion.add_all(
        [
            Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id),
            Nino(alias="Tortuga", avatar="tortuga", clase_id=clase.id),
            Nino(alias="Delfín", avatar="delfin", clase_id=clase.id),
        ]
    )

    for orden, datos_actividad in enumerate(ACTIVIDADES_INICIALES, start=1):
        actividad = Actividad(
            titulo=datos_actividad["titulo"],
            descripcion=datos_actividad["descripcion"],
            orden=orden,
        )
        sesion.add(actividad)
        sesion.flush()
        if actividad.id is None:
            raise RuntimeError(
                "La base de datos no asignó un identificador a la actividad."
            )

        for enunciado, opciones, respuesta_correcta in datos_actividad["preguntas"]:
            sesion.add(
                Pregunta(
                    enunciado=enunciado,
                    opciones=opciones,
                    respuesta_correcta=respuesta_correcta,
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()


def cargar_docente_inicial(sesion: Session) -> None:
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena:
        return
    if sesion.exec(select(Docente)).first() is not None:
        return
    crear_docente(sesion, "docente", contrasena)

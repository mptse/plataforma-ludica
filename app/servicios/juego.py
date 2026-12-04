"""Reglas de negocio para el juego y el registro de intentos."""

from sqlmodel import Session, select

from app.esquemas import (
    ActividadJuegoRespuesta,
    IntentoEntrada,
    IntentoRespuesta,
    PreguntaJuegoRespuesta,
    RetroalimentacionRespuesta,
)
from app.modelos import Actividad, Intento, Pregunta
from app.servicios.fechas import ahora_colombia


def obtener_actividad_para_jugar(
    sesion: Session, actividad_id: int
) -> ActividadJuegoRespuesta | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    if actividad.id is None:
        raise RuntimeError("La actividad no tiene un identificador.")

    return ActividadJuegoRespuesta(
        id=actividad.id,
        titulo=actividad.titulo,
        descripcion=actividad.descripcion,
        preguntas=[
            PreguntaJuegoRespuesta(
                id=pregunta.id,
                enunciado=pregunta.enunciado,
                opciones=pregunta.opciones,
            )
            for pregunta in preguntas
        ],
    )


def revisar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> RetroalimentacionRespuesta | None:
    pregunta = sesion.exec(
        select(Pregunta).where(
            Pregunta.id == pregunta_id,
            Pregunta.actividad_id == actividad_id,
        )
    ).first()
    if pregunta is None:
        return None

    return RetroalimentacionRespuesta(
        correcta=respuesta == pregunta.respuesta_correcta,
        respuesta_correcta=pregunta.respuesta_correcta,
    )


def registrar_intento(
    sesion: Session, datos: IntentoEntrada, nino_id: int
) -> IntentoRespuesta | None:
    actividad = sesion.get(Actividad, datos.actividad_id)
    if actividad is None:
        return None

    intento = Intento(
        nino_id=nino_id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    if intento.id is None:
        raise RuntimeError("La base de datos no asignó un identificador al intento.")

    return IntentoRespuesta(
        id=intento.id,
        actividad_id=intento.actividad_id,
        aciertos=intento.aciertos,
        total=intento.total,
        porcentaje=intento.aciertos / intento.total * 100,
        fecha=intento.fecha,
    )

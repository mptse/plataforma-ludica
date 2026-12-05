"""Endpoints de la API para jugar actividades y registrar intentos."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.esquemas import (
    ActividadJuegoRespuesta,
    IntentoEntrada,
    IntentoRespuesta,
    RespuestaPreguntaEntrada,
    RetroalimentacionRespuesta,
)
from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios.juego import (
    obtener_actividad_para_jugar,
    registrar_intento,
    revisar_respuesta,
)
from app.servicios.mecanica import al_registrar_intento, progreso

router = APIRouter()


@router.get(
    "/api/actividades/{actividad_id}/jugar",
    dependencies=[Depends(nino_actual)],
    response_model=ActividadJuegoRespuesta,
    tags=["Juego"],
)
def obtener_preguntas(
    actividad_id: int,
    sesion: SesionDep,
):
    actividad = obtener_actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La actividad no existe.",
        )
    return actividad


@router.post(
    "/api/actividades/{actividad_id}/respuestas",
    dependencies=[Depends(nino_actual)],
    response_model=RetroalimentacionRespuesta,
    tags=["Juego"],
)
def responder_pregunta(
    actividad_id: int,
    datos: RespuestaPreguntaEntrada,
    sesion: SesionDep,
):
    retroalimentacion = revisar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if retroalimentacion is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La pregunta no pertenece a esta actividad.",
        )
    return retroalimentacion


@router.post(
    "/api/intentos",
    response_model=IntentoRespuesta,
    status_code=status.HTTP_201_CREATED,
    tags=["Juego"],
)
def crear_intento(
    datos: IntentoEntrada,
    sesion: SesionDep,
    nino: Annotated[Nino, Depends(nino_actual)],
):
    if nino.id is None:
        raise RuntimeError("El niño no tiene un identificador.")

    intento = registrar_intento(sesion, datos, nino.id)
    if intento is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La actividad no existe.",
        )
    al_registrar_intento(sesion, nino.id)
    return intento


@router.get(
    "/api/progreso",
    response_model=dict[str, int],
    tags=["Juego"],
)
def obtener_progreso(
    sesion: SesionDep,
    nino: Annotated[Nino, Depends(nino_actual)],
):
    if nino.id is None:
        raise RuntimeError("El niño no tiene un identificador.")
    return progreso(sesion, nino.id)

"""Endpoints de la API para la entrada del niño."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status

from app.esquemas import NinoEntrada, NinoRespuesta
from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios.ninos import ingresar_nino, listar_ninos_de_clase

router = APIRouter()


@router.get(
    "/api/clases/{codigo}/ninos",
    response_model=list[NinoRespuesta],
    tags=["Niños"],
)
def obtener_ninos(codigo: str, sesion: SesionDep):
    ninos = listar_ninos_de_clase(sesion, codigo.upper())
    if ninos is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No existe una clase con ese código.",
        )
    return ninos


@router.post("/api/ingreso", response_model=NinoRespuesta, tags=["Niños"])
def iniciar_sesion_nino(
    datos: NinoEntrada,
    request: Request,
    sesion: SesionDep,
):
    nino = ingresar_nino(sesion, datos.codigo.upper(), datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="La clase o el niño no existen.",
        )
    request.session["nino_id"] = nino.id
    return nino


@router.get("/api/yo", response_model=NinoRespuesta, tags=["Niños"])
def obtener_nino_actual(
    nino: Annotated[Nino, Depends(nino_actual)],
):
    return NinoRespuesta(id=nino.id, alias=nino.alias, avatar=nino.avatar)


@router.post("/api/salida", status_code=status.HTTP_204_NO_CONTENT, tags=["Niños"])
def cerrar_sesion_nino(request: Request):
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)

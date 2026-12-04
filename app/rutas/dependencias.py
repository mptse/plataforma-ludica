"""Dependencias compartidas por las rutas del niño."""

from typing import Annotated

from fastapi import Depends, HTTPException, Request, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.modelos import Nino

SesionDep = Annotated[Session, Depends(obtener_sesion)]


def nino_actual(request: Request, sesion: SesionDep) -> Nino:
    nino_id = request.session.get("nino_id")
    if not isinstance(nino_id, int):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El niño debe iniciar sesión.",
        )

    nino = sesion.get(Nino, nino_id)
    if nino is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="El niño de la sesión ya no existe.",
        )
    return nino

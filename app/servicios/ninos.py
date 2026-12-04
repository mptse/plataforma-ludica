"""Reglas de negocio para la entrada de niños."""

from sqlmodel import Session, select

from app.esquemas import NinoRespuesta
from app.modelos import Clase, Nino


def _respuesta_nino(nino: Nino) -> NinoRespuesta:
    if nino.id is None:
        raise RuntimeError("La base de datos no asignó un identificador al niño.")
    return NinoRespuesta(id=nino.id, alias=nino.alias, avatar=nino.avatar)


def listar_ninos_de_clase(
    sesion: Session, codigo: str
) -> list[NinoRespuesta] | None:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    ninos = sesion.exec(
        select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    ).all()
    return [_respuesta_nino(nino) for nino in ninos]


def ingresar_nino(
    sesion: Session, codigo: str, nino_id: int, avatar: str
) -> NinoRespuesta | None:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    nino = sesion.get(Nino, nino_id)
    if nino is None or nino.clase_id != clase.id:
        return None

    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return _respuesta_nino(nino)

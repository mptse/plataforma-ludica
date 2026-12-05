"""Consultas de progreso para el reporte del docente."""

from sqlmodel import Session, func, select

from app.modelos import Intento, Nino


def obtener_reporte(
    sesion: Session, alias: str | None = None
) -> list[dict[str, int | str]]:
    consulta = (
        select(
            Nino.id,
            Nino.alias,
            Nino.avatar,
            func.count(Intento.id).label("intentos"),
            func.count(func.distinct(Intento.actividad_id)).label(
                "actividades_completadas"
            ),
            func.coalesce(func.sum(Intento.duracion_segundos), 0).label(
                "tiempo_juego_segundos"
            ),
        )
        .outerjoin(Intento, Intento.nino_id == Nino.id)
        .group_by(Nino.id, Nino.alias, Nino.avatar)
        .order_by(Nino.alias)
    )
    if alias:
        consulta = consulta.where(Nino.alias.ilike(f"%{alias}%"))

    filas = sesion.exec(consulta).all()
    reporte = []
    for fila in filas:
        if fila.id is None:
            raise RuntimeError("El niño del reporte no tiene un identificador.")
        reporte.append(
            {
                "nino_id": fila.id,
                "alias": fila.alias,
                "avatar": fila.avatar,
                "intentos": fila.intentos,
                "actividades_completadas": fila.actividades_completadas,
                "tiempo_juego_segundos": fila.tiempo_juego_segundos,
            }
        )
    return reporte

"""Reglas de la mecánica Racha diaria."""

from datetime import date, timedelta

from sqlmodel import Session, select

from app.modelos import Intento
from app.servicios.fechas import hoy_colombia


def puntos_del_dia(dia_de_racha: int) -> int:
    return min(10 + 5 * (dia_de_racha - 1), 35)


def estado_racha(
    sesion: Session, nino_id: int, hoy: date
) -> dict[str, int]:
    intentos = sesion.exec(
        select(Intento).where(Intento.nino_id == nino_id)
    ).all()
    dias = sorted({intento.fecha.date() for intento in intentos})

    if not dias:
        return {"racha_actual": 0, "racha_mas_larga": 0, "puntos": 0}

    racha_actual_temporal = 0
    racha_mas_larga = 0
    puntos = 0
    dia_anterior: date | None = None

    for dia in dias:
        if dia_anterior is None or dia != dia_anterior + timedelta(days=1):
            racha_actual_temporal = 1
        else:
            racha_actual_temporal += 1

        racha_mas_larga = max(racha_mas_larga, racha_actual_temporal)
        puntos += puntos_del_dia(racha_actual_temporal)
        dia_anterior = dia

    ultimo_dia = dias[-1]
    if ultimo_dia == hoy:
        racha_actual = racha_actual_temporal
    elif ultimo_dia == hoy - timedelta(days=1):
        racha_actual = racha_actual_temporal
    else:
        racha_actual = 0

    return {
        "racha_actual": racha_actual,
        "racha_mas_larga": racha_mas_larga,
        "puntos": puntos,
    }


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    return None


def progreso(sesion: Session, nino_id: int) -> dict[str, int]:
    return estado_racha(sesion, nino_id, hoy_colombia())

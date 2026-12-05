"""Funciones para trabajar con fechas y horas de Colombia."""

from datetime import date, datetime, timedelta, timezone


def ahora_colombia() -> datetime:
    return datetime.now(timezone(timedelta(hours=-5))).replace(tzinfo=None)


def hoy_colombia() -> date:
    return ahora_colombia().date()

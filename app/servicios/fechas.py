"""Funciones para trabajar con fechas y horas de Colombia."""

from datetime import datetime, timedelta, timezone


def ahora_colombia() -> datetime:
    return datetime.now(timezone(timedelta(hours=-5))).replace(tzinfo=None)

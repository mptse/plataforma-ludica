"""Esquemas de entrada y salida de la API."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, field_validator, model_validator

AvatarNino = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]


class PreguntaEntrada(BaseModel):
    enunciado: str = Field(min_length=1)
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str = Field(min_length=1)

    @model_validator(mode="after")
    def validar_respuesta_correcta(self) -> "PreguntaEntrada":
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones.")
        return self


class ActividadEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descripcion: str | None = ""
    orden: int = Field(ge=1)
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @field_validator("titulo")
    @classmethod
    def validar_titulo(cls, valor: str) -> str:
        if not valor.strip():
            raise ValueError("El título no puede estar vacío.")
        return valor


class PreguntaRespuesta(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    orden: int
    preguntas: list[PreguntaRespuesta]


class NinoEntrada(BaseModel):
    codigo: str = Field(min_length=6, max_length=6)
    nino_id: int = Field(gt=0)
    avatar: AvatarNino


class NinoRespuesta(BaseModel):
    id: int
    alias: str
    avatar: AvatarNino


class PreguntaJuegoRespuesta(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuegoRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    preguntas: list[PreguntaJuegoRespuesta]


class RespuestaPreguntaEntrada(BaseModel):
    pregunta_id: int = Field(gt=0)
    respuesta: str = Field(min_length=1)


class RetroalimentacionRespuesta(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int = Field(gt=0)
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos(self) -> "IntentoEntrada":
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total de preguntas.")
        return self


class IntentoRespuesta(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: float
    fecha: datetime


class DocenteIngresoEntrada(BaseModel):
    usuario: str = Field(min_length=1)
    contrasena: str = Field(min_length=1)


class DocenteRespuesta(BaseModel):
    usuario: str

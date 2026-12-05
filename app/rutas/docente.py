"""Acceso del docente y páginas de ingreso."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.esquemas import DocenteIngresoEntrada, DocenteRespuesta
from app.rutas.dependencias import SesionDep
from app.servicios.docentes import autenticar

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter()


@router.post(
    "/api/docente/ingreso",
    response_model=DocenteRespuesta,
    tags=["Docente"],
)
def ingresar_docente_api(
    datos: DocenteIngresoEntrada,
    request: Request,
    sesion: SesionDep,
):
    docente = autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario o contraseña incorrectos.",
        )
    if docente.id is None:
        raise RuntimeError("El docente no tiene un identificador.")
    request.session["docente_id"] = docente.id
    return DocenteRespuesta(usuario=docente.usuario)


@router.post(
    "/api/docente/salida",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Docente"],
)
def salir_docente_api(request: Request):
    request.session.pop("docente_id", None)
    return None


@router.get("/docente/ingreso", response_class=HTMLResponse)
def pagina_ingreso_docente(request: Request):
    return plantillas.TemplateResponse(
        request,
        "docente_ingreso.html",
        {"aviso": None},
    )


@router.post("/docente/ingreso")
def enviar_ingreso_docente(
    request: Request,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
    sesion: SesionDep,
):
    docente = autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "docente_ingreso.html",
            {"aviso": "Usuario o contraseña incorrectos."},
        )
    if docente.id is None:
        raise RuntimeError("El docente no tiene un identificador.")
    request.session["docente_id"] = docente.id
    return RedirectResponse(url="/docente/reporte", status_code=303)

"""Acceso del docente y páginas de ingreso."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.esquemas import DocenteIngresoEntrada, DocenteRespuesta
from app.modelos import Docente
from app.rutas.dependencias import SesionDep, docente_actual
from app.servicios.docentes import autenticar
from app.servicios.reporte import obtener_reporte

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


@router.get(
    "/api/reporte",
    response_model=list[dict[str, int | str]],
    tags=["Docente"],
)
def obtener_reporte_api(
    sesion: SesionDep,
    _docente: Annotated[Docente, Depends(docente_actual)],
    alias: str | None = None,
):
    return obtener_reporte(sesion, alias)


def _docente_actual_o_redireccion(
    request: Request, sesion: SesionDep
) -> Docente | RedirectResponse:
    try:
        return docente_actual(request, sesion)
    except HTTPException as error:
        if error.status_code != status.HTTP_401_UNAUTHORIZED:
            raise
        return RedirectResponse(url="/docente/ingreso", status_code=303)


@router.get("/docente/reporte", response_class=HTMLResponse)
def pagina_reporte_docente(
    request: Request,
    sesion: SesionDep,
    alias: str | None = None,
):
    docente = _docente_actual_o_redireccion(request, sesion)
    if isinstance(docente, RedirectResponse):
        return docente

    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {
            "alias": alias or "",
            "filas": obtener_reporte(sesion, alias),
        },
    )


@router.post("/docente/salir")
def salir_docente(request: Request):
    request.session.pop("docente_id", None)
    return RedirectResponse(url="/docente/ingreso", status_code=303)

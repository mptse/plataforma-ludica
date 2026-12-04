"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.esquemas import AvatarNino
from app.rutas.dependencias import SesionDep
from app.servicios.ninos import ingresar_nino, listar_ninos_de_clase

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")
AVATARES = [
    ("colibri", "Colibrí"),
    ("tortuga", "Tortuga"),
    ("delfin", "Delfín"),
    ("jaguar", "Jaguar"),
    ("buho", "Búho"),
    ("rana", "Rana"),
]

router = APIRouter(include_in_schema=False)


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrada(request: Request):
    return plantillas.TemplateResponse(request, "entrada.html", {"aviso": None})


@router.post("/entrar")
def enviar_codigo(
    codigo: Annotated[str, Form()],
):
    codigo = codigo.strip().upper()
    if len(codigo) != 6 or not codigo.isalnum():
        return RedirectResponse(url="/entrar", status_code=303)
    return RedirectResponse(url=f"/entrar/{codigo}", status_code=303)


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def pagina_seleccion_nino(request: Request, codigo: str, sesion: SesionDep):
    codigo = codigo.upper()
    ninos = listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrada.html",
            {"aviso": "No encontramos una clase con ese código."},
            status_code=404,
        )
    return plantillas.TemplateResponse(
        request,
        "eleccion_nino.html",
        {"aviso": None, "avatares": AVATARES, "codigo": codigo, "ninos": ninos},
    )


@router.post("/entrar/{codigo}")
def enviar_seleccion_nino(
    request: Request,
    codigo: str,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[AvatarNino, Form()],
    sesion: SesionDep,
):
    codigo = codigo.upper()
    ninos = listar_ninos_de_clase(sesion, codigo)
    if ninos is None:
        return plantillas.TemplateResponse(
            request,
            "entrada.html",
            {"aviso": "No encontramos una clase con ese código."},
            status_code=404,
        )

    nino = ingresar_nino(sesion, codigo, nino_id, avatar)
    if nino is None:
        return plantillas.TemplateResponse(
            request,
            "eleccion_nino.html",
            {
                "aviso": "El alias seleccionado no pertenece a esta clase.",
                "avatares": AVATARES,
                "codigo": codigo,
                "ninos": ninos,
            },
            status_code=404,
        )

    request.session["nino_id"] = nino.id
    return RedirectResponse(url="/juego", status_code=303)

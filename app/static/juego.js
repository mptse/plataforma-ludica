"use strict";

const pantallaJuego = document.querySelector("[data-actividad-id]");
const estadoJuego = document.getElementById("estado-juego");
const enunciadoPregunta = document.getElementById("enunciado-pregunta");
const opcionesPregunta = document.getElementById("opciones-pregunta");
const resultadoJuego = document.getElementById("resultado-juego");
const progresoRacha = document.getElementById("progreso-racha");
const botonSiguiente = document.getElementById("siguiente-pregunta");
const actividadId = Number(pantallaJuego.dataset.actividadId);
const inicioJuego = performance.now();

let actividad;
let indicePregunta = 0;
let aciertos = 0;

function mostrarError(mensaje) {
  estadoJuego.textContent = mensaje;
  resultadoJuego.textContent = "";
  botonSiguiente.hidden = true;
}

async function leerRespuesta(respuesta) {
  if (!respuesta.ok) {
    throw new Error(`El servidor respondió con estado ${respuesta.status}.`);
  }
  return respuesta.json();
}

function mostrarPregunta() {
  const pregunta = actividad.preguntas[indicePregunta];
  estadoJuego.textContent = `Pregunta ${indicePregunta + 1} de ${actividad.preguntas.length}`;
  enunciadoPregunta.textContent = pregunta.enunciado;
  resultadoJuego.textContent = "";
  opcionesPregunta.replaceChildren();
  botonSiguiente.hidden = true;
  botonSiguiente.textContent =
    indicePregunta === actividad.preguntas.length - 1 ? "Terminar actividad" : "Siguiente pregunta";

  for (const opcion of pregunta.opciones) {
    const boton = document.createElement("button");
    boton.className = "boton";
    boton.type = "button";
    boton.textContent = opcion;
    boton.addEventListener("click", () => enviarRespuesta(pregunta.id, opcion));
    opcionesPregunta.append(boton);
  }
}

async function enviarRespuesta(preguntaId, respuestaElegida) {
  for (const boton of opcionesPregunta.querySelectorAll("button")) {
    boton.disabled = true;
  }

  try {
    const respuesta = await fetch(`/api/actividades/${actividadId}/respuestas`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pregunta_id: preguntaId, respuesta: respuestaElegida }),
    });
    const retroalimentacion = await leerRespuesta(respuesta);

    if (retroalimentacion.correcta) {
      aciertos += 1;
      resultadoJuego.textContent = "¡Muy bien!";
    } else {
      resultadoJuego.textContent =
        `La respuesta correcta es: ${retroalimentacion.respuesta_correcta}.`;
    }
    botonSiguiente.hidden = false;
  } catch (error) {
    mostrarError(`No se pudo revisar la respuesta. ${error.message}`);
    for (const boton of opcionesPregunta.querySelectorAll("button")) {
      boton.disabled = false;
    }
  }
}

async function terminarActividad() {
  const duracionSegundos = Math.max(
    0,
    Math.floor((performance.now() - inicioJuego) / 1000),
  );

  try {
    const respuesta = await fetch("/api/intentos", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        actividad_id: actividadId,
        aciertos,
        total: actividad.preguntas.length,
        duracion_segundos: duracionSegundos,
      }),
    });
    const intento = await leerRespuesta(respuesta);
    const progresoRespuesta = await fetch("/api/progreso");
    const progreso = await leerRespuesta(progresoRespuesta);
    estadoJuego.textContent = "¡Actividad completada!";
    enunciadoPregunta.textContent = `Obtuviste ${intento.aciertos} de ${intento.total} aciertos.`;
    opcionesPregunta.replaceChildren();
    resultadoJuego.textContent = `Porcentaje de aciertos: ${intento.porcentaje}%.`;
    progresoRacha.textContent =
      `Racha actual: ${progreso.racha_actual} días · Racha más larga: ${progreso.racha_mas_larga} días · Puntos: ${progreso.puntos}`;
    botonSiguiente.hidden = true;
  } catch (error) {
    mostrarError(`No se pudo guardar el intento. ${error.message}`);
  }
}

botonSiguiente.addEventListener("click", () => {
  if (indicePregunta === actividad.preguntas.length - 1) {
    void terminarActividad();
    return;
  }
  indicePregunta += 1;
  mostrarPregunta();
});

async function iniciarJuego() {
  try {
    const respuesta = await fetch(`/api/actividades/${actividadId}/jugar`);
    actividad = await leerRespuesta(respuesta);
    mostrarPregunta();
  } catch (error) {
    mostrarError(`No se pudo cargar la actividad. ${error.message}`);
  }
}

void iniciarJuego();

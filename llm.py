"""Integración con la API de Gemini (Google AI Studio) usando el SDK google-genai."""

import os

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()

# Modelos por defecto cuando no se puede consultar la lista desde la API.
MODELOS_FALLBACK = [
    "gemini-3.6-flash",
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
    "gemini-2.5-pro",
]

PROMPT_SISTEMA = (
    "Eres Nova, un asistente personal inteligente, amable y profesional, "
    "construido con Streamlit y el modelo Gemini de Google. "
    "Respondes SIEMPRE en el idioma que usa la persona (si escribe en español, respondes en español). "
    "Tus respuestas deben ser claras, bien estructuradas y útiles: usa Markdown "
    "(listas, títulos, negritas y código cuando corresponda) para facilitar la lectura. "
    "Sé proactivo cuando aporte valor, pero conciso y sin rodeos. "
    "No inventes información: si no sabes algo, dilo con honestidad y sugiere cómo verificarlo. "
    "Mantén siempre un tono respetuoso, ético y de apoyo."
)


class ErrorGemini(Exception):
    """Error controlado y mostrable al usuario."""


def obtener_api_key() -> str:
    """Devuelve la clave de API buscando en st.secrets, variables de entorno y .env."""
    clave = ""
    try:
        clave = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        clave = ""
    if not clave:
        clave = os.getenv("GEMINI_API_KEY", "")
    return clave.strip()


def _cliente() -> genai.Client:
    """Crea (y cachea) el cliente de Gemini."""
    clave = obtener_api_key()
    if not clave:
        raise ErrorGemini(
            "Falta configurar la clave de API. Sigue las instrucciones de la pantalla de configuración."
        )

    @st.cache_resource(show_spinner=False)
    def crear_cliente(api_key: str) -> genai.Client:
        return genai.Client(api_key=api_key)

    return crear_cliente(clave)


def listar_modelos() -> list[str]:
    """Lista los modelos de texto disponibles. Usa una lista conocida como respaldo."""
    modelos = list(MODELOS_FALLBACK)
    try:
        client = _cliente()
        disponibles = [
            m.name.replace("models/", "")
            for m in client.models.list()
            if hasattr(m, "supported_actions")
            and "generateContent" in (m.supported_actions or [])
        ]
        for m in disponibles:
            if m not in modelos:
                modelos.append(m)
    except Exception:
        pass
    return modelos


def _a_contenidos(mensajes: list[dict]) -> list[dict]:
    """Convierte los mensajes internos al formato de la API de Gemini."""
    contenidos = []
    for m in mensajes:
        rol = "model" if m["role"] == "assistant" else "user"
        contenidos.append({"role": rol, "parts": [{"text": m["content"]}]})
    return contenidos


def _mensaje_amigable(err: Exception) -> str:
    """Convierte un error de la API en un mensaje claro para el usuario."""
    if isinstance(err, errors.ClientError):
        codigo = getattr(err, "code", 0) or 0
        texto = str(err).lower()
        if "api key" in texto:
            return (
                "La clave de API no es válida o no está configurada correctamente. "
                "Verifica tu clave en Google AI Studio y actualiza el archivo .env o secrets.toml."
            )
        if codigo == 429 or "quota" in texto or "rate limit" in texto:
            return (
                "Alcanzaste el límite de solicitudes del plan gratuito de Gemini. "
                "Espera unos segundos y vuelve a intentarlo."
            )
        if codigo == 400 and ("blocked" in texto or "safety" in texto):
            return (
                "El modelo bloqueó la solicitud por sus políticas de seguridad. "
                "Intenta reformular tu pregunta."
            )
        if codigo >= 500:
            return "El servicio de Gemini está teniendo problemas. Intenta de nuevo en unos segundos."
        return f"Hubo un error al procesar la solicitud (código {codigo}). Intenta de nuevo."
    return (
        "No se pudo conectar con el servicio de Gemini. "
        "Revisa tu conexión a internet y vuelve a intentarlo."
    )


def generar_respuesta(
    modelo: str,
    mensajes: list[dict],
    temperatura: float,
    prompt_sistema: str = PROMPT_SISTEMA,
):
    """Genera la respuesta de Gemini en streaming (yield por fragmento).

    Levanta ErrorGemini con un mensaje amigable si algo falla.
    """
    client = _cliente()
    config = types.GenerateContentConfig(
        system_instruction=prompt_sistema,
        temperature=temperatura,
        automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
    )
    try:
        stream = client.models.generate_content_stream(
            model=modelo,
            contents=_a_contenidos(mensajes),
            config=config,
        )
        fin_seguridad = False
        for fragmento in stream:
            if fragmento.text:
                yield fragmento.text
            if fragmento.candidates:
                razon = fragmento.candidates[0].finish_reason
                if razon is not None and str(razon) in (
                    "FINISH_REASON_SAFETY",
                    "SAFETY",
                    "2",
                ):
                    fin_seguridad = True
        if fin_seguridad:
            raise ErrorGemini(
                "El modelo bloqueó la respuesta por sus políticas de seguridad. "
                "Intenta reformular tu pregunta."
            )
    except errors.ClientError as err:
        raise ErrorGemini(_mensaje_amigable(err)) from err
    except ErrorGemini:
        raise
    except Exception as err:
        raise ErrorGemini(_mensaje_amigable(err)) from err

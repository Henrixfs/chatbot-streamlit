"""Persistencia del historial de conversaciones en archivos JSON."""

import json
import re
import time
import uuid
from pathlib import Path

BASE = Path(__file__).resolve().parent / "data" / "conversaciones"
BASE.mkdir(parents=True, exist_ok=True)


def _ruta(conv_id: str) -> Path:
    return BASE / f"{conv_id}.json"


def _titulo_desde(texto: str, max_caracteres: int = 52) -> str:
    """Genera un título corto a partir del primer mensaje."""
    limpio = re.sub(r"\s+", " ", texto).strip()
    if len(limpio) <= max_caracteres:
        return limpio or "Conversación"
    recorte = limpio[: max_caracteres - 1]
    if " " in recorte:
        recorte = recorte.rsplit(" ", 1)[0]
    return recorte + "…"


def crear(primer_mensaje: str) -> dict:
    """Crea una conversación nueva y la guarda."""
    ahora = time.time()
    conversacion = {
        "id": uuid.uuid4().hex,
        "titulo": _titulo_desde(primer_mensaje),
        "creada": ahora,
        "actualizada": ahora,
        "mensajes": [{"role": "user", "content": primer_mensaje}],
    }
    _ruta(conversacion["id"]).write_text(
        json.dumps(conversacion, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return conversacion


def cargar(conv_id: str) -> dict | None:
    """Carga una conversación por id."""
    ruta = _ruta(conv_id)
    if not ruta.exists():
        return None
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def listar() -> list[dict]:
    """Lista todas las conversaciones ordenadas por actividad (más recientes primero)."""
    conversaciones = []
    for ruta in BASE.glob("*.json"):
        try:
            datos = json.loads(ruta.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue
        conversaciones.append(
            {
                "id": datos.get("id"),
                "titulo": datos.get("titulo", "Conversación"),
                "actualizada": datos.get("actualizada", 0),
            }
        )
    conversaciones.sort(key=lambda c: c["actualizada"], reverse=True)
    return conversaciones


def guardar_mensajes(conv_id: str, mensajes: list[dict]) -> None:
    """Guarda la lista completa de mensajes de una conversación."""
    conversacion = cargar(conv_id)
    if conversacion is None:
        return
    conversacion["mensajes"] = mensajes
    conversacion["actualizada"] = time.time()
    _ruta(conv_id).write_text(
        json.dumps(conversacion, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def renombrar(conv_id: str, titulo: str) -> None:
    """Actualiza el título de una conversación."""
    conversacion = cargar(conv_id)
    if conversacion is None:
        return
    conversacion["titulo"] = _titulo_desde(titulo, 60)
    _ruta(conv_id).write_text(
        json.dumps(conversacion, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def eliminar(conv_id: str) -> None:
    """Elimina una conversación."""
    ruta = _ruta(conv_id)
    if ruta.exists():
        ruta.unlink()

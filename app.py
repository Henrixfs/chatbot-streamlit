"""Nova AI — Chatbot con Streamlit y la API de Gemini (Google AI Studio).

Ejecución:
    streamlit run app.py
"""

import json
import time

import streamlit as st

import history as h
import llm
from ui import (
    error_card,
    exportar_conversacion,
    formatear_hora,
    hero,
    inyectar_css,
    marcador_escribiendo,
    meta_mensaje,
    pantalla_configuracion,
    pie,
    sugerencias,
)

st.set_page_config(
    page_title="Nova AI",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded",
)

inyectar_css()

# ---------------------------------------------------------------------------
# Estado de la sesión
# ---------------------------------------------------------------------------

if "conv_id" not in st.session_state:
    st.session_state.conv_id = None
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []
if "temperatura" not in st.session_state:
    try:
        st.session_state.temperatura = float(
            st.secrets.get("TEMPERATURA_DEFAULT", 0.7)
        )
    except Exception:
        st.session_state.temperatura = 0.7
if "modelo" not in st.session_state:
    st.session_state.modelo = None
if "error_chat" not in st.session_state:
    st.session_state.error_chat = None
if "primera_carga" not in st.session_state:
    st.session_state.primera_carga = True


def reiniciar_conversacion() -> None:
    """Vuelve a la pantalla de bienvenida."""
    st.session_state.conv_id = None
    st.session_state.mensajes = []
    st.session_state.error_chat = None


# ---------------------------------------------------------------------------
# Barra lateral
# ---------------------------------------------------------------------------

st.sidebar.markdown(
    """
    <div class="marca-sb">
        <div class="logo">✨</div>
        <div>
            <div class="nombre">Nova <span>AI</span></div>
            <div class="lema">Asistente con Gemini</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.sidebar.button(
    "➕ Nueva conversación", use_container_width=True, type="primary"
):
    reiniciar_conversacion()
    st.rerun()

conversaciones = h.listar()
ids = [c["id"] for c in conversaciones]
titulos = {c["id"]: c["titulo"] for c in conversaciones}

st.sidebar.markdown('<div class="titulo-seccion">💬 Conversaciones</div>', unsafe_allow_html=True)

if ids:
    indice_actual = (
        ids.index(st.session_state.conv_id)
        if st.session_state.conv_id in ids
        else 0
    )
    seleccion = st.sidebar.selectbox(
        "Conversaciones",
        ids,
        index=indice_actual,
        format_func=lambda i: titulos.get(i, "Sin título"),
        key="sel_conv",
        label_visibility="collapsed",
        disabled=st.session_state.conv_id is None,
    )

    if (
        st.session_state.conv_id is not None
        and seleccion != st.session_state.conv_id
    ):
        conversacion = h.cargar(seleccion) or {}
        st.session_state.conv_id = seleccion
        st.session_state.mensajes = conversacion.get("mensajes", [])
        st.session_state.error_chat = None

    activa = st.session_state.conv_id
    if activa is not None:
        datos_activa = h.cargar(activa) or {}
        st.sidebar.caption(f"Última actividad: {formatear_hora(datos_activa.get('actualizada', 0))}")

        st.sidebar.markdown('<div class="titulo-seccion">✨ Personalizar</div>', unsafe_allow_html=True)
        nuevo_titulo = st.sidebar.text_input(
            "Título de la conversación",
            value=datos_activa.get("titulo", ""),
            key="renombrar_titulo",
        )
        if st.sidebar.button("💾 Guardar nombre", use_container_width=True):
            if nuevo_titulo.strip() and nuevo_titulo.strip() != datos_activa.get("titulo"):
                h.renombrar(activa, nuevo_titulo.strip())
                st.toast("Nombre actualizado ✨")
                st.rerun()

        with st.sidebar.popover("⬇️ Descargar conversación"):
            st.download_button(
                "Descargar como Markdown",
                data=exportar_conversacion(
                    {
                        "id": activa,
                        "titulo": datos_activa.get("titulo", "Conversación"),
                        "creada": datos_activa.get("creada", 0),
                        "mensajes": st.session_state.mensajes,
                    }
                ),
                file_name=f"nova-{activa[:8]}.md",
                mime="text/markdown",
                use_container_width=True,
            )
            st.download_button(
                "Descargar como JSON",
                data=json.dumps(datos_activa, ensure_ascii=False, indent=2),
                file_name=f"nova-{activa[:8]}.json",
                mime="application/json",
                use_container_width=True,
            )

        with st.sidebar.popover("🗑️ Eliminar conversación"):
            st.warning("Esta acción no se puede deshacer.")
            if st.button("Eliminar definitivamente", use_container_width=True):
                h.eliminar(activa)
                st.toast("Conversación eliminada")
                reiniciar_conversacion()
                st.rerun()

st.sidebar.markdown('<hr>', unsafe_allow_html=True)
st.sidebar.markdown('<div class="titulo-seccion">⚙️ Configuración</div>', unsafe_allow_html=True)

modelos = llm.listar_modelos()
if st.session_state.modelo is None:
    preferido = next((m for m in modelos if "3.6-flash" in m), None)
    st.session_state.modelo = preferido or (modelos[0] if modelos else "gemini-3.6-flash")

modelo = st.sidebar.selectbox(
    "Modelo",
    modelos,
    index=modelos.index(st.session_state.modelo)
    if st.session_state.modelo in modelos
    else 0,
    key="select_modelo",
)
st.session_state.modelo = modelo

temperatura = st.sidebar.slider(
    "Creatividad (temperatura)",
    min_value=0.0,
    max_value=1.5,
    value=st.session_state.temperatura,
    step=0.05,
    key="slider_temp",
    help="Valores bajos = respuestas precisas; valores altos = más creativas.",
)
st.session_state.temperatura = temperatura

st.sidebar.markdown('<div class="titulo-seccion">🎨 Apariencia</div>', unsafe_allow_html=True)
tema_actual = st.query_params.get("theme", "light")
opciones_tema = {"☀️ Claro": "light", "🌙 Oscuro": "dark"}
tema = st.sidebar.radio(
    "Tema",
    list(opciones_tema.keys()),
    index=0 if tema_actual != "dark" else 1,
    key="select_tema",
    label_visibility="collapsed",
)
if opciones_tema[tema] != tema_actual:
    st.query_params["theme"] = opciones_tema[tema]
    st.rerun()

st.sidebar.markdown(
    '<div class="nova-pie-sb">Nova AI · Hecho con<br>'
    "Streamlit y la API de Gemini</div>",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Configuración de la clave de API
# ---------------------------------------------------------------------------

if not llm.obtener_api_key():
    pantalla_configuracion()
    st.stop()


def atender_mensaje(texto: str) -> None:
    """Procesa un mensaje del usuario: guarda, responde en streaming y persiste."""
    st.session_state.error_chat = None

    if st.session_state.conv_id is None:
        conversacion = h.crear(texto)
        st.session_state.conv_id = conversacion["id"]
        st.session_state.mensajes = conversacion["mensajes"]
    else:
        st.session_state.mensajes.append({"role": "user", "content": texto})
        h.guardar_mensajes(st.session_state.conv_id, st.session_state.mensajes)

    with st.chat_message("user"):
        st.markdown(texto)

    contenedor = st.chat_message("assistant")
    hueco = contenedor.empty()
    hueco.markdown(marcador_escribiendo(), unsafe_allow_html=True)
    time.sleep(0.35)
    hueco.empty()

    def _stream_con_errores():
        try:
            yield from llm.generar_respuesta(
                modelo=st.session_state.modelo,
                mensajes=st.session_state.mensajes,
                temperatura=st.session_state.temperatura,
            )
        except llm.ErrorGemini as err:
            st.session_state.error_chat = str(err)

    texto_final = hueco.write_stream(_stream_con_errores())

    if texto_final:
        st.session_state.mensajes.append(
            {"role": "assistant", "content": texto_final}
        )
        h.guardar_mensajes(st.session_state.conv_id, st.session_state.mensajes)

    if st.session_state.error_chat:
        st.markdown(error_card(st.session_state.error_chat), unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Cuerpo principal
# ---------------------------------------------------------------------------

if st.session_state.conv_id is None:
    if st.session_state.primera_carga:
        st.toast("✨ ¡Hola! Soy Nova, tu asistente con Gemini", icon="✨")
        st.session_state.primera_carga = False
    hero()
    sugerencias()
    pie()
else:
    st.session_state.primera_carga = False
    modelo_activo = st.session_state.modelo or ""
    for i, mensaje in enumerate(st.session_state.mensajes):
        with st.chat_message(mensaje["role"]):
            st.markdown(mensaje["content"])
        # Los timestamps no se persisten en history; usamos la hora relativa al orden.
        st.markdown(
            meta_mensaje(
                rol=mensaje["role"],
                timestamp=None,
                modelo=modelo_activo if mensaje["role"] == "assistant" else None,
            ),
            unsafe_allow_html=True,
        )
    if st.session_state.get("error_chat"):
        st.markdown(error_card(st.session_state.error_chat), unsafe_allow_html=True)
        pie()

pendiente = st.session_state.pop("entrada_pendiente", None)
entrada = st.chat_input("Escribe tu mensaje a Nova…", key="entrada_chat")

if pendiente:
    atender_mensaje(pendiente)
    st.rerun()
elif entrada:
    atender_mensaje(entrada)
    st.rerun()

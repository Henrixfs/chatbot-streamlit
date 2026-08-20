"""Componentes de interfaz: estilos CSS, hero, sugerencias e indicador de escritura."""

from datetime import datetime

import streamlit as st

# ---------------------------------------------------------------------------
# Sugerencias iniciales
# ---------------------------------------------------------------------------

PREGUNTAS_SUGERIDAS = [
    "💡 Explícame qué es la inteligencia artificial con un ejemplo",
    "✍️ Escribe un correo profesional de agradecimiento",
    "🐍 Ayúdame a depurar un error de Python",
    "📝 Hazme un resumen de los beneficios de la meditación",
]

MESES = [
    "ene", "feb", "mar", "abr", "may", "jun",
    "jul", "ago", "sep", "oct", "nov", "dic",
]


def _tema() -> str:
    tema = st.query_params.get("theme", "light")
    return tema if tema in ("light", "dark") else "light"


# ---------------------------------------------------------------------------
# Estilos
# ---------------------------------------------------------------------------

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --borde: __BORDE__;
    --texto: __TEXTO__;
    --texto-suave: __TEXTO_SUAVE__;
    --superficie: __SUPERFICIE__;
    --burbuja-bot: __BURBUJA_BOT__;
    --sombra: __SOMBRA__;
    --grad-primario: linear-gradient(135deg, #7C3AED, #DB2777);
    --grad-secundario: linear-gradient(135deg, #6366F1, #A855F7);
}

/* ---------- Ocultar elementos nativos que no aportan ---------- */
#MainMenu, footer,
[data-testid="stToolbar"],
.stAppDeployButton,
[data-testid="stStatusWidget"] {
    display: none !important;
}

/* ---------- Fuente y fondo ---------- */
html, body {
    font-family: "Inter", "Segoe UI", -apple-system, BlinkMacSystemFont,
        Roboto, "Helvetica Neue", Arial, sans-serif !important;
}
[data-testid="stAppViewContainer"],
[data-testid="stApp"],
[data-testid="stMain"],
[data-testid="stSidebar"],
[data-testid="stHeader"] {
    font-family: inherit !important;
}
[data-testid="stApp"] {
    background:
        radial-gradient(1200px 500px at 80% -10%, rgba(124, 58, 237, .10), transparent 60%),
        radial-gradient(900px 420px at -10% 10%, rgba(219, 39, 119, .07), transparent 55%);
}
.stMarkdown, .stCaption, [data-testid="stMarkdownContainer"] {
    font-family: inherit !important;
}

/* ---------- Scrollbar ---------- */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--borde); border-radius: 8px; }
::-webkit-scrollbar-thumb:hover { background: #8B5CF6; }

::selection { background: rgba(124, 58, 237, .25); }

/* ---------- Barra lateral ---------- */
[data-testid="stSidebar"] {
    border-right: 1px solid var(--borde);
}
[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.1rem;
}
[data-testid="stSidebar"] hr {
    border-color: var(--borde);
}
.marca-sb {
    display: flex;
    align-items: center;
    gap: .6rem;
    padding: .2rem 0 .4rem;
}
.marca-sb .logo {
    width: 40px; height: 40px;
    border-radius: 12px;
    background: var(--grad-primario);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.25rem;
    box-shadow: 0 6px 16px rgba(124, 58, 237, .35);
    flex-shrink: 0;
}
.marca-sb .nombre {
    font-weight: 800;
    font-size: 1.15rem;
    letter-spacing: -0.01em;
    color: var(--texto);
}
.marca-sb .nombre span { color: #8B5CF6; }
.marca-sb .lema {
    font-size: .72rem;
    color: var(--texto-suave);
    margin-top: -2px;
}

.titulo-seccion {
    font-size: .72rem;
    text-transform: uppercase;
    letter-spacing: .09em;
    font-weight: 700;
    color: var(--texto-suave);
    margin: .9rem 0 .35rem;
}

/* ---------- Hero de bienvenida ---------- */
.nova-hero { text-align: center; padding: 2.6rem 1rem 0; }
.nova-avatar {
    width: 84px; height: 84px;
    margin: 0 auto 1.1rem;
    border-radius: 26px;
    background: var(--grad-primario);
    display: flex; align-items: center; justify-content: center;
    font-size: 2.4rem;
    box-shadow: 0 16px 40px rgba(124, 58, 237, .40);
    animation: nova-flotar 3.2s ease-in-out infinite;
}
@keyframes nova-flotar {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-8px); }
}
.nova-badge {
    display: inline-flex;
    align-items: center;
    gap: .45rem;
    padding: .38rem 1rem;
    border-radius: 999px;
    background: var(--grad-primario);
    color: #fff;
    font-size: .85rem;
    font-weight: 600;
    box-shadow: 0 8px 20px rgba(124, 58, 237, .30);
}
.nova-hero h1 {
    font-size: clamp(2.1rem, 5vw, 2.9rem);
    font-weight: 800;
    letter-spacing: -0.025em;
    margin: 1rem 0 .45rem;
    color: var(--texto);
}
.nova-grad {
    background: var(--grad-primario);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
}
.nova-hero p {
    color: var(--texto-suave);
    font-size: 1.08rem;
    max-width: 560px;
    margin: 0 auto;
    line-height: 1.6;
}

/* ---------- Chips de sugerencias ---------- */
div.nova-chips {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: .65rem;
    max-width: 720px;
    margin: 1.6rem auto 0;
}
div.nova-chips [data-testid="stButton"] button {
    width: 100%;
    text-align: left;
    border-radius: 14px;
    background: var(--burbuja-bot);
    border: 1px solid var(--borde);
    color: var(--texto);
    font-weight: 500;
    padding: .7rem .95rem;
    box-shadow: var(--sombra);
    transition: transform .15s ease, border-color .15s ease, box-shadow .15s ease;
}
div.nova-chips [data-testid="stButton"] button:hover {
    border-color: #8B5CF6;
    color: #8B5CF6;
    transform: translateY(-2px);
    box-shadow: 0 10px 24px rgba(124, 58, 237, .22);
}

/* ---------- Burbujas de chat ---------- */
[data-testid="stChatMessage"] {
    padding: .55rem 0;
    animation: nova-entrada .32s cubic-bezier(.2,.7,.2,1) both;
}
@keyframes nova-entrada {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* El contenedor del mensaje usa flex para alinear la burbuja a un lado */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
    flex-direction: row-reverse;
}
[data-testid="stChatMessage"] [data-testid="stChatMessageContent"] {
    display: inline-block;
    max-width: 78%;
    padding: .85rem 1.1rem;
    line-height: 1.55;
    font-size: 1rem;
    word-wrap: break-word;
}

/* Tipografía del cuerpo del mensaje */
[data-testid="stChatMessageContent"] p { margin: 0 0 .55rem; }
[data-testid="stChatMessageContent"] p:last-child { margin-bottom: 0; }
[data-testid="stChatMessageContent"] h1,
[data-testid="stChatMessageContent"] h2,
[data-testid="stChatMessageContent"] h3 {
    margin: .7rem 0 .35rem;
    font-weight: 700;
    letter-spacing: -0.01em;
}
[data-testid="stChatMessageContent"] h1 { font-size: 1.35rem; }
[data-testid="stChatMessageContent"] h2 { font-size: 1.18rem; }
[data-testid="stChatMessageContent"] h3 { font-size: 1.05rem; }
[data-testid="stChatMessageContent"] ul,
[data-testid="stChatMessageContent"] ol {
    margin: .4rem 0 .6rem;
    padding-left: 1.3rem;
}
[data-testid="stChatMessageContent"] li { margin: .2rem 0; }

/* Burbuja del usuario */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] {
    background: var(--grad-primario);
    color: #fff;
    border-radius: 20px 20px 6px 20px;
    box-shadow: 0 8px 22px rgba(124, 58, 237, .28);
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] p,
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] li,
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] h1,
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] h2,
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] h3,
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] strong {
    color: #fff;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] a {
    color: #fff;
    text-decoration: underline;
}

/* Burbuja del asistente */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"] {
    background: var(--burbuja-bot);
    color: var(--texto);
    border: 1px solid var(--borde);
    border-radius: 20px 20px 20px 6px;
    box-shadow: var(--sombra);
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"] a {
    color: #7C3AED;
    text-decoration: none;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) [data-testid="stChatMessageContent"] a:hover {
    text-decoration: underline;
}

/* Bloques de código dentro de los mensajes */
[data-testid="stChatMessageContent"] pre,
[data-testid="stChatMessageContent"] code {
    font-family: "JetBrains Mono", "Fira Code", Consolas, "Courier New", monospace;
}
[data-testid="stChatMessageContent"] code {
    background: rgba(124, 58, 237, .10);
    padding: 2px 6px;
    border-radius: 6px;
    font-size: .92em;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] code {
    background: rgba(255, 255, 255, .18);
    color: #fff;
}
[data-testid="stChatMessageContent"] pre {
    background: rgba(124, 58, 237, .08);
    border: 1px solid var(--borde);
    border-radius: 12px;
    padding: .9rem 1rem;
    overflow-x: auto;
    font-size: .88rem;
    margin: .6rem 0;
    line-height: 1.5;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] pre {
    background: rgba(255, 255, 255, .14);
    border-color: rgba(255, 255, 255, .22);
}
[data-testid="stChatMessageContent"] pre code {
    background: transparent;
    padding: 0;
    border-radius: 0;
    color: inherit;
}

/* Citas */
[data-testid="stChatMessageContent"] blockquote {
    border-left: 3px solid #8B5CF6;
    margin: .6rem 0;
    padding: .15rem 0 .15rem 1rem;
    color: var(--texto-suave);
    font-style: italic;
}

/* Tablas */
[data-testid="stChatMessageContent"] table {
    border-collapse: collapse;
    margin: .6rem 0;
    width: 100%;
    font-size: .92rem;
}
[data-testid="stChatMessageContent"] th,
[data-testid="stChatMessageContent"] td {
    border: 1px solid var(--borde);
    padding: .45rem .7rem;
    text-align: left;
}
[data-testid="stChatMessageContent"] th {
    background: rgba(124, 58, 237, .06);
    font-weight: 700;
}

/* Línea de metadatos bajo cada mensaje */
.nova-meta-msg {
    font-size: .72rem;
    color: var(--texto-suave);
    margin: .15rem 0 .55rem;
    letter-spacing: .01em;
    display: block;
}
.nova-meta-msg .rol { font-weight: 600; }
.nova-meta-msg .sep { opacity: .6; margin: 0 .35rem; }
.nova-meta-msg .modelo {
    display: inline-block;
    padding: 1px 7px;
    border-radius: 999px;
    background: rgba(124, 58, 237, .08);
    color: #7C3AED;
    font-weight: 500;
    margin-left: .35rem;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) + .nova-meta-wrap {
    text-align: right;
}

[data-testid="stChatMessageAvatarUser"] {
    background: linear-gradient(135deg, #FDE68A, #F59E0B);
    color: #78350F !important;
    box-shadow: 0 4px 12px rgba(245, 158, 11, .40);
}
[data-testid="stChatMessageAvatarAssistant"] {
    background: var(--grad-secundario);
    color: #fff !important;
    box-shadow: 0 4px 12px rgba(99, 102, 241, .40);
}
[data-testid="stChatMessageAvatarUser"] svg,
[data-testid="stChatMessageAvatarAssistant"] svg {
    color: inherit;
    fill: currentColor;
}

/* ---------- Entrada de chat ---------- */
[data-testid="stChatInput"] {
    border-radius: 999px;
    border: 1px solid var(--borde);
    background: var(--superficie);
    box-shadow: 0 6px 24px rgba(15, 23, 42, .10);
    padding: .25rem .25rem .25rem 1rem;
    transition: border-color .2s ease, box-shadow .2s ease, transform .2s ease;
}
[data-testid="stChatInput"]:focus-within {
    border-color: #8B5CF6;
    box-shadow: 0 0 0 3px rgba(124, 58, 237, .20), 0 6px 24px rgba(15, 23, 42, .10);
    transform: translateY(-1px);
}
[data-testid="stChatInput"] input {
    font-size: 1rem;
}
[data-testid="stChatInput"] input::placeholder {
    color: var(--texto-suave);
}
[data-testid="stChatInputSubmitButton"] button {
    border-radius: 999px;
    background: var(--grad-primario);
    border: none;
    box-shadow: 0 4px 14px rgba(124, 58, 237, .35);
    width: 42px;
    height: 42px;
    padding: 0;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    transition: transform .18s ease, box-shadow .18s ease, opacity .18s ease;
}
[data-testid="stChatInputSubmitButton"] button:hover {
    opacity: .95;
    transform: scale(1.06);
    box-shadow: 0 8px 22px rgba(124, 58, 237, .45);
}
[data-testid="stChatInputSubmitButton"] button:active {
    transform: scale(.96);
}

/* ---------- Indicador de escritura ---------- */
.nova-escribiendo {
    display: inline-flex;
    gap: 5px;
    align-items: center;
    padding: .8rem 1.1rem;
    background: var(--burbuja-bot);
    border: 1px solid var(--borde);
    border-radius: 20px 20px 20px 6px;
    box-shadow: var(--sombra);
}
.nova-escribiendo span {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: var(--grad-primario);
    animation: nova-pulso 1.2s infinite ease-in-out;
}
.nova-escribiendo span:nth-child(2) { animation-delay: .15s; }
.nova-escribiendo span:nth-child(3) { animation-delay: .3s; }
@keyframes nova-pulso {
    0%, 60%, 100% { transform: translateY(0); opacity: .45; }
    30% { transform: translateY(-5px); opacity: 1; }
}

/* ---------- Tarjeta informativa / configuración ---------- */
.nova-card {
    max-width: 680px;
    margin: 1.2rem auto 0;
    background: var(--burbuja-bot);
    border: 1px solid var(--borde);
    border-radius: 18px;
    padding: 1.5rem 1.8rem;
    box-shadow: var(--sombra);
    text-align: left;
}
.nova-card h3 {
    margin: 0 0 .4rem;
    font-weight: 700;
    color: var(--texto);
}
.nova-card p, .nova-card li {
    color: var(--texto-suave);
    line-height: 1.6;
}
.nova-card ul { margin: .4rem 0; padding-left: 1.2rem; }
.nova-card pre {
    background: rgba(124, 58, 237, .08);
    border: 1px solid var(--borde);
    border-radius: 10px;
    padding: .7rem .9rem;
    font-size: .88rem;
    overflow-x: auto;
    color: var(--texto);
    margin: .5rem 0;
    font-family: "JetBrains Mono", "Fira Code", Consolas, monospace;
}

/* ---------- Tarjeta de error personalizada ---------- */
.nova-error {
    background: rgba(239, 68, 68, .08);
    border: 1px solid rgba(239, 68, 68, .30);
    color: #B91C1C;
    padding: .85rem 1.1rem;
    border-radius: 14px;
    font-size: .95rem;
    display: flex;
    align-items: flex-start;
    gap: .6rem;
    margin: .4rem 0 .8rem;
    animation: nova-entrada .28s ease-out both;
}
[data-theme="dark"] .nova-error,
[data-testid="stApp"][data-theme="dark"] .nova-error {
    color: #FCA5A5;
}
.nova-error .icono { font-size: 1.15rem; line-height: 1.4; }

/* ---------- Slider / select coherentes ---------- */
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background: var(--grad-primario) !important;
    border: 2px solid var(--superficie) !important;
    box-shadow: 0 2px 8px rgba(124, 58, 237, .35);
}
.stSlider [data-baseweb="slider"] > div > div {
    background: var(--grad-primario) !important;
}
[data-baseweb="select"] > div {
    border-radius: 12px !important;
    border-color: var(--borde) !important;
    transition: border-color .2s ease, box-shadow .2s ease;
}
[data-baseweb="select"] > div:hover {
    border-color: #8B5CF6 !important;
}

/* ---------- Transición suave al cambiar tema ---------- */
[data-testid="stApp"],
[data-testid="stSidebar"],
[data-testid="stChatMessageContent"],
[data-testid="stChatInput"],
.nova-card {
    transition: background-color .35s ease, color .35s ease, border-color .35s ease;
}

/* ---------- Footer del sidebar ---------- */
.nova-pie-sb {
    text-align: center;
    font-size: .72rem;
    color: var(--texto-suave);
    margin-top: 1.6rem;
    padding-top: .8rem;
    border-top: 1px solid var(--borde);
    line-height: 1.5;
}

/* ---------- Pie ---------- */
.nova-pie {
    text-align: center;
    font-size: .78rem;
    color: var(--texto-suave);
    margin-top: 1.4rem;
}

/* ---------- Accesibilidad ---------- */
:focus-visible {
    outline: 2px solid #8B5CF6;
    outline-offset: 2px;
}
"""


def inyectar_css() -> None:
    """Inyecta los estilos adaptados al tema activo (claro/oscuro)."""
    oscuro = _tema() == "dark"
    variables = {
        "__BORDE__": "#E5E1F2" if not oscuro else "#2E3650",
        "__TEXTO__": "#1E2330" if not oscuro else "#E6E9F2",
        "__TEXTO_SUAVE__": "#6B7280" if not oscuro else "#9CA3AF",
        "__SUPERFICIE__": "#FFFFFF" if not oscuro else "#202738",
        "__BURBUJA_BOT__": "#FFFFFF" if not oscuro else "#252D42",
        "__SOMBRA__": "0 2px 10px rgba(15, 23, 42, .05)" if not oscuro
        else "0 2px 10px rgba(0, 0, 0, .35)",
    }
    css = CSS
    for token, valor in variables.items():
        css = css.replace(token, valor)
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Componentes
# ---------------------------------------------------------------------------

def hero() -> None:
    """Pantalla de bienvenida con el avatar animado y presentación."""
    st.markdown(
        f"""
        <div class="nova-hero">
            <div class="nova-avatar">✨</div>
            <div class="nova-badge">Impulsado por Gemini</div>
            <h1>Hola, soy <span class="nova-grad">Nova</span></h1>
            <p>Tu asistente inteligente. Pregúntame lo que quieras: ideas,
            dudas, textos o código. Estoy aquí para ayudarte.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def sugerencias() -> None:
    """Chips clicables con preguntas rápidas."""
    st.markdown('<div class="nova-chips">', unsafe_allow_html=True)
    for pregunta in PREGUNTAS_SUGERIDAS:
        if st.button(pregunta, key=f"sug_{hash(pregunta) % 10**9}", use_container_width=True):
            st.session_state["entrada_pendiente"] = pregunta
    st.markdown("</div>", unsafe_allow_html=True)


def marcador_escribiendo() -> str:
    """HTML del indicador animado de escritura."""
    return '<div class="nova-escribiendo"><span></span><span></span><span></span></div>'


def meta_mensaje(rol: str, timestamp: float | None = None, modelo: str | None = None) -> str:
    """Línea de metadatos que aparece debajo de cada mensaje del historial.

    Parameters
    ----------
    rol : str
        ``"user"`` o ``"assistant"``.
    timestamp : float | None
        Segundos epoch. Si es ``None`` se omite la hora.
    modelo : str | None
        Nombre del modelo que generó la respuesta. Solo se muestra para el asistente.
    """
    quien = "Tú" if rol == "user" else "Nova"
    partes = [f'<span class="rol">{quien}</span>']
    if timestamp:
        partes.append(f'<span class="sep">·</span><span class="hora">{formatear_hora(timestamp)}</span>')
    if modelo and rol == "assistant":
        partes.append(f'<span class="modelo">{modelo}</span>')
    return f'<div class="nova-meta-msg">{"".join(partes)}</div>'


def error_card(texto: str) -> str:
    """HTML de una tarjeta de error estilizada."""
    return (
        f'<div class="nova-error">'
        f'<span class="icono">⚠️</span>'
        f'<span>{texto}</span>'
        f'</div>'
    )


def pie() -> None:
    """Pie de página discreto."""
    st.markdown(
        '<div class="nova-pie">Nova puede cometer errores. Verifica la información importante.</div>',
        unsafe_allow_html=True,
    )


def pantalla_configuracion() -> None:
    """Pantalla con instrucciones cuando falta la clave de API."""
    hero()
    st.markdown(
        """
        <div class="nova-card">
            <h3>🔑 Configura tu clave de Google AI Studio</h3>
            <p>Para empezar a conversar necesitas una clave de API gratuita:</p>
            <ol>
                <li>Entra a <strong>https://aistudio.google.com/apikey</strong> y crea una clave.</li>
                <li>Crea el archivo <strong>.env</strong> en la raíz del proyecto
                (copia de <strong>.env.example</strong>).</li>
                <li>Pega tu clave así:</li>
            </ol>
            <pre>GEMINI_API_KEY=tu_clave_aqui</pre>
            <p>Alternativa: copia <strong>.streamlit/secrets.toml.example</strong> a
            <strong>.streamlit/secrets.toml</strong> y completa el valor de <code>GEMINI_API_KEY</code>.</p>
            <p>⚠️ La clave se lee al iniciar la app. Reinicia <code>streamlit run app.py</code> después de configurarla.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def error_clave(texto: str) -> None:
    """Tarjeta compacta para errores relacionados con la clave."""
    st.markdown(
        f"""
        <div class="nova-card">
            <h3>🔑 Necesitamos tu clave de API</h3>
            <p>{texto}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------

def formatear_hora(timestamp: float) -> str:
    """Formatea una fecha de forma amigable en español."""
    fecha = datetime.fromtimestamp(timestamp)
    ahora = datetime.now()
    if fecha.date() == ahora.date():
        return f"Hoy, {fecha.strftime('%H:%M')}"
    diferencia = (ahora - fecha).days
    if diferencia == 1:
        return "Ayer"
    if fecha.year == ahora.year:
        return f"{fecha.day} {MESES[fecha.month - 1]}"
    return f"{fecha.day}/{fecha.month}/{fecha.year}"


def exportar_conversacion(conversacion: dict) -> str:
    """Convierte una conversación en texto Markdown para descargar."""
    lineas = [
        f"# {conversacion.get('titulo', 'Conversación')}",
        f"_Conversación con Nova · {formatear_hora(conversacion.get('creada', 0))}_",
        "",
    ]
    for m in conversacion.get("mensajes", []):
        quien = "**Tú**" if m["role"] == "user" else "**Nova**"
        lineas.append(f"### {quien}\n\n{m['content']}\n")
    return "\n".join(lineas)

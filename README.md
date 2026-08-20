# ✨ Nova AI — Chatbot con Streamlit y Gemini

Chatbot profesional construido con **Streamlit** y la **API de Gemini** (Google AI Studio).
Interfaz en español con diseño moderno: streaming de respuestas, historial persistente,
modo claro/oscuro, control de creatividad y gestor de conversaciones.

## Características

- 💬 Respuestas en **streaming** (efecto de escritura tipo ChatGPT)
- 🗂️ **Historial persistente** de conversaciones (archivos JSON en `data/`)
- 🌙/☀️ **Modo oscuro y claro** con un clic
- 🎚️ **Control de creatividad** (temperatura) y selector de **modelo Gemini**
- ⚡ Chips de **preguntas sugeridas** y pantalla de bienvenida
- ⬇️ **Descarga** de conversaciones en Markdown o JSON
- ✏️ Renombrar, eliminar y crear conversaciones desde la barra lateral
- 🛡️ Manejo amigable de errores (clave inválida, límite de cuota, contenido bloqueado)

## Requisitos

- Python 3.10 o superior
- Una clave de API gratuita de Google AI Studio

## Instalación

```bash
# 1. Crear el entorno virtual (opcional pero recomendado)
python -m venv venv

# 2. Activar el entorno
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt
```

## Configurar la clave de API

1. Obtén tu clave gratuita en: <https://aistudio.google.com/apikey>
2. Copia `.env.example` a `.env` y pega tu clave:

```bash
GEMINI_API_KEY=tu_clave_aqui
```

> **Alternativa:** copia `.streamlit/secrets.toml.example` a `.streamlit/secrets.toml`
> y completa el valor de `GEMINI_API_KEY`. Es compatible con Streamlit Cloud.

Opcionalmente puedes definir el modelo y la temperatura por defecto en el mismo archivo:

```bash
MODELO=gemini-3.6-flash
TEMPERATURA_DEFAULT=0.7
```

## Ejecutar

```bash
streamlit run app.py
```

Se abrirá el navegador en <http://localhost:8501>.

## Estructura del proyecto

```
├── app.py          # Orquestación: página, barra lateral, flujo del chat
├── llm.py          # Cliente de Gemini, streaming y errores amigables
├── history.py      # Persistencia de conversaciones (JSON)
├── ui.py           # Estilos CSS, hero, sugerencias e indicador de escritura
├── requirements.txt
└── .streamlit/
    ├── config.toml      # Tema y configuración de Streamlit
    └── secrets.toml     # Clave de API (no se sube a git)
```

## Notas

- Las conversaciones se guardan en `data/conversaciones/` (ignorado por git).
- No se necesita exponer la clave en el código: se lee de `.env`, variables de
  entorno o `secrets.toml`.

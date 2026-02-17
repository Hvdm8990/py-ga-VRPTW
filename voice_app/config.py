"""Kenonz Voice App - configuratie, CSS en constanten."""

import os
import streamlit as st

APP_TITLE = "Kenonz Spraaknotitie"
APP_SUBTITLE = "Niet lullen, maar poetsen."

KENONZ_ORANGE = "#FF6B00"
KENONZ_BLUE = "#003366"

CUSTOM_CSS = """
<style>
    /* Header bar */
    .kenonz-header {
        background: linear-gradient(135deg, #003366 0%, #004080 100%);
        padding: 1.5rem 2rem;
        border-radius: 0 0 1rem 1rem;
        margin: -1rem -1rem 2rem -1rem;
        text-align: center;
    }
    .kenonz-header h1 {
        color: #FFFFFF;
        font-size: 2rem;
        margin: 0;
    }
    .kenonz-header p {
        color: #FF6B00;
        font-size: 1.1rem;
        margin: 0.25rem 0 0 0;
        font-style: italic;
    }

    /* Opname sectie */
    .record-section {
        background: #F0F4F8;
        border: 2px dashed #FF6B00;
        border-radius: 1rem;
        padding: 1.5rem;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .record-section h3 {
        color: #003366;
        margin: 0;
    }

    /* Output cards */
    .output-card {
        background: #FFFFFF;
        border-left: 4px solid #FF6B00;
        border-radius: 0.5rem;
        padding: 1rem 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }
    .output-card h2 {
        color: #003366;
        margin-top: 0;
    }

    /* Verberg Streamlit defaults voor schonere look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    [data-testid="stHeader"] {background: transparent;}

    /* Audio input widget */
    [data-testid="stAudioInput"] {
        max-width: 400px;
        margin: 0 auto;
    }
</style>
"""


def get_openai_api_key() -> str:
    """Haal OpenAI API key op uit secrets of environment."""
    try:
        key = st.secrets["OPENAI_API_KEY"]
        if key and key != "sk-jouw-key-hier":
            return key
    except (KeyError, FileNotFoundError):
        pass

    key = os.environ.get("OPENAI_API_KEY")
    if key:
        return key

    st.error(
        "**Geen OpenAI API key gevonden.**\n\n"
        "Maak een bestand `voice_app/.streamlit/secrets.toml` aan met:\n\n"
        '```\nOPENAI_API_KEY = "sk-jouw-key"\n```'
    )
    st.stop()

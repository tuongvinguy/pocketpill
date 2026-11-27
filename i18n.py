import streamlit as st
from deep_translator import GoogleTranslator


@st.cache_data(show_spinner=False)
def languages():
    try:
        return GoogleTranslator().get_supported_languages(as_dict=True)
    except Exception:
        return {"english": "en"}


@st.cache_data(show_spinner=False, max_entries=5000)
def _translate(text, lang):
    try:
        return GoogleTranslator(source="en", target=lang).translate(text) or text
    except Exception:
        return text


def tr(text):
    lang = st.session_state.get("lang", "en")
    return text if lang == "en" or not text else _translate(text, lang)

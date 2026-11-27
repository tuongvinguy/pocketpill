import streamlit as st

MODEL = "gpt-4o-mini"


@st.cache_resource
def get_client():
    try:
        from openai import OpenAI
        key = st.secrets["OPENAI_API_KEY"]
        return OpenAI(api_key=key)
    except Exception:
        return None


def no_key_note():
    st.info("Add OPENAI_API_KEY to .streamlit/secrets.toml to turn this on 🔑")

import streamlit as st
from style import apply_style, window_bar, navbar, footer
from i18n import languages

st.set_page_config(page_title="PocketPill", page_icon="data/mascot.png", layout="wide")
apply_style()

st.session_state.setdefault("lang", "en")
st.session_state.setdefault("pillbox", [])
st.session_state.setdefault("taken", {})

pages = [
    st.Page("app_pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("app_pages/lookup.py", title="Lookup", icon="🔎", url_path="lookup"),
    st.Page("app_pages/reviews.py", title="Reviews", icon="⭐", url_path="reviews"),
    st.Page("app_pages/conditions.py", title="Conditions", icon="🌷", url_path="conditions"),
    st.Page("app_pages/compare.py", title="Compare", icon="⚖️", url_path="compare"),
    st.Page("app_pages/pillbox.py", title="Pill Box", icon="💊", url_path="pillbox"),
    st.Page("app_pages/interactions.py", title="Mix Check", icon="🧪", url_path="interactions"),
    st.Page("app_pages/chatbot.py", title="Doctor", icon="🩺", url_path="doctor"),
]
pg = st.navigation(pages, position="hidden")

window_bar(pg.url_path or "home")
navbar(pages, pg)

langs = languages()
with st.container(horizontal=True, horizontal_alignment="right"), st.popover("🌐 language", width="content"):
    names = list(langs.keys())
    current = next((n for n, c in langs.items() if c == st.session_state.lang), "english")
    pick = st.selectbox("Language", names, index=names.index(current), label_visibility="collapsed")
    if langs[pick] != st.session_state.lang:
        st.session_state.lang = langs[pick]
        st.rerun()

pg.run()
footer()

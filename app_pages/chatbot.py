import streamlit as st
from style import ribbon, mascot
from i18n import tr
from ai import get_client, no_key_note, MODEL


def page():
    ribbon("PocketDoctor 🩺", "blue-d")

    st.html(f"""
    <div style="display:flex;align-items:center;gap:16px;justify-content:center;margin-bottom:10px">
      <img src="{mascot()}" style="height:64px;animation:bob 2.4s ease-in-out infinite">
      <div class="sx-review" style="margin:0;max-width:520px">
        <b style="font-family:Fredoka">{tr("Hi! I'm PocketDoctor")} ♡</b><br>{tr("Ask me about medicines, side effects or healthy habits. I'm an AI, so always double check with a real doctor!")}
      </div>
    </div>""")

    client = get_client()
    if client is None:
        no_key_note()
        return

    share = st.toggle(tr("Let PocketDoctor see my Pill Box"), value=bool(st.session_state.pillbox),
                      disabled=not st.session_state.pillbox)
    lang = st.session_state.get("lang", "en")

    system = ("You are PocketDoctor, a warm, friendly health helper in a cute medicine app. Keep answers short and clear, "
              "use simple words and a little kindness. You are not a doctor: for anything urgent or personal, suggest a doctor or pharmacist. "
              f"Reply in the language with code '{lang}'.")
    if share:
        meds = "; ".join(f"{m['name']} {m['dose']} ({', '.join(m['times'])})" for m in st.session_state.pillbox)
        system += f" The user currently takes: {meds}."

    if "messages" not in st.session_state:
        st.session_state.messages = []

    starter = None
    if not st.session_state.messages:
        cols = st.columns(3)
        ideas = [tr("What are common side effects of ibuprofen?"), tr("Can I take allergy meds with coffee?"),
                 tr("What's the difference between generic and brand drugs?")]
        for c, idea in zip(cols, ideas):
            if c.button(idea, width="stretch"):
                starter = idea
    else:
        if st.button("🧹 " + tr("New chat")):
            st.session_state.messages = []
            st.rerun()

    for msg in st.session_state.messages:
        st.chat_message(msg["role"], avatar="🩺" if msg["role"] == "assistant" else "🌸").markdown(msg["content"])

    prompt = st.chat_input(tr("Ask me anything...")) or starter
    if prompt:
        st.chat_message("user", avatar="🌸").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("assistant", avatar="🩺"):
            try:
                stream = client.chat.completions.create(
                    model=MODEL, stream=True,
                    messages=[{"role": "system", "content": system}] + st.session_state.messages,
                )
                reply = st.write_stream(stream)
            except Exception as e:
                reply = f"{tr('Oops, I could not answer right now')} ({e})"
                st.write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})
        if starter:
            st.rerun()


page()

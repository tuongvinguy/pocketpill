import streamlit as st
from urllib.parse import quote_plus
from style import ribbon, label, chips, badge, carousel
from i18n import tr
from data_utils import search_medicines, get_medicine
import pillbox_state as pb


def page():
    ribbon(tr("Medicine Lookup"), "pink-d")

    q = st.text_input(tr("Type a medicine name"), value=st.session_state.get("lookup_q", ""),
                      placeholder="dolo 650, azithral 500, allegra 120mg...")
    st.session_state.lookup_q = q

    if not q.strip():
        with st.container(key="card_blue_empty"):
            label(tr("Try one of these"), "blue")
            cols = st.columns(4)
            for col, ex in zip(cols, ["dolo 650 tablet", "azithral 500 tablet", "allegra 120mg tablet", "pan 40 tablet"]):
                if col.button(ex, width="stretch"):
                    st.session_state.lookup_q = ex
                    st.rerun()
        return

    results = search_medicines(q)
    if results.empty:
        st.warning(tr("No medicine found. Try fewer letters or a brand name 🧐"))
        return

    name = st.selectbox(f"{len(results)} {tr('matches')}", results["name"].tolist())
    med = get_medicine(name)

    with st.container(key="card_pink_detail"):
        top_l, top_r = st.columns([3, 1.3], vertical_alignment="center")
        with top_l:
            st.markdown(f"## 💊 {name.title()}")
            badges = ""
            if isinstance(med["Therapeutic Class"], str):
                badges += badge(med["Therapeutic Class"].title(), "blue")
            if isinstance(med["Action Class"], str):
                badges += badge(med["Action Class"], "green")
            if isinstance(med["Chemical Class"], str):
                badges += badge(med["Chemical Class"], "yellow")
            if med["Habit Forming"] == "Yes":
                badges += badge("⚠️ " + tr("habit forming"), "orange")
            else:
                badges += badge("✓ " + tr("not habit forming"), "green")
            st.html(badges)
        with top_r:
            cmp = st.session_state.setdefault("compare", [])
            if st.button("⚖️ " + tr("Add to compare"), width="stretch", disabled=name in cmp):
                st.session_state.compare = (cmp + [name])[-2:]
                st.toast(tr("Added to compare!"), icon="⚖️")

        t1, t2, t3, t4 = st.tabs(["🌱 " + tr("Uses"), "🍃 " + tr("Side effects"), "🔁 " + tr("Substitutes"), "💊 " + tr("Add to Pill Box")])
        with t1:
            for u in med["uses"]:
                st.write(f"✿ {tr(u)}")
        with t2:
            if med["side_effects"]:
                st.caption(tr("Commonly reported. Not everyone gets these!"))
                chips([tr(s) for s in med["side_effects"]])
            else:
                st.write(tr("No side effects listed."))
        with t3:
            if med["substitutes"]:
                st.caption(tr("Same active ingredients, often a different price. Check with your pharmacist before switching."))
                carousel([{"title": s, "subtitle": tr("look it up") + " ↗", "url": "https://www.google.com/search?q=" + quote_plus(s)}
                          for s in med["substitutes"]])
            else:
                st.write(tr("No substitutes listed."))
        with t4:
            with st.form("add_pill", border=False):
                c1, c2 = st.columns(2)
                dose = c1.text_input(tr("Dose"), placeholder="1 tablet / 500 mg")
                times = c2.multiselect(tr("When"), list(pb.SLOTS), default=["Morning"],
                                       format_func=lambda s: f"{pb.SLOTS[s][0]} {tr(s)}")
                c3, c4 = st.columns(2)
                stock = c3.number_input(tr("Pills you have"), 0, 1000, 30)
                per = c4.number_input(tr("Pills per dose"), 1, 10, 1)
                notes = st.text_input(tr("Notes"), placeholder=tr("with food, avoid grapefruit..."))
                if st.form_submit_button("💊 " + tr("Add to my Pill Box"), type="primary"):
                    pb.add_med(name.title(), dose, times or ["Morning"], stock, per, notes)
                    st.toast(f"{name.title()} {tr('added to your Pill Box!')}", icon="💊")


page()

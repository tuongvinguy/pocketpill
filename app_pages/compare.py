import streamlit as st
from style import ribbon, label, chips, badge
from i18n import tr
from data_utils import search_medicines, get_medicine


def page():
    ribbon(tr("Compare"), "blue-d")
    st.caption(tr("Pick two medicines. Shared side effects light up so you can spot them quickly."))

    saved = st.session_state.get("compare", [])
    picked = []
    cols = st.columns(2, gap="medium")
    for i, (col, color) in enumerate(zip(cols, ["pink", "blue"])):
        with col, st.container(key=f"card_{color}_cmp{i}"):
            label(f"{tr('Medicine')} {i + 1}", color)
            q = st.text_input(tr("Search"), value=saved[i] if i < len(saved) else "", key=f"cmp_q{i}",
                              placeholder="dolo 650 / crocin advance...")
            res = search_medicines(q, limit=20) if q else None
            if res is not None and not res.empty:
                picked.append(get_medicine(st.selectbox(tr("Choose"), res["name"].tolist(), key=f"cmp_s{i}")))
            elif q:
                st.warning(tr("Nothing found"))

    if len(picked) < 2:
        st.info(tr("Choose a medicine on both sides to compare ✿"))
        return

    a, b = picked
    shared_se = sorted(set(a["side_effects"]) & set(b["side_effects"]))
    shared_use = sorted(set(a["uses"]) & set(b["uses"]))
    same_drug = a["name"] in b["substitutes"] or b["name"] in a["substitutes"] or bool(set(a["substitutes"]) & set(b["substitutes"]))

    with st.container(key="card_yellow_summary"):
        label(tr("At a glance"), "yellow")
        m1, m2, m3 = st.columns(3)
        m1.metric(tr("shared side effects"), len(shared_se))
        m2.metric(tr("shared uses"), len(shared_use))
        m3.metric(tr("listed as substitutes"), tr("yes") if same_drug else tr("no"))
        if shared_use and shared_se:
            st.warning(tr("These look like they do similar jobs. Taking both at once could mean doubling up, ask a pharmacist first."))

    cols = st.columns(2, gap="medium")
    for col, med, color in zip(cols, picked, ["pink", "blue"]):
        with col, st.container(key=f"card_{color}_res{med.name}"):
            st.markdown(f"### {med['name'].title()}")
            info = ""
            for k, c in [("Therapeutic Class", "blue"), ("Action Class", "green"), ("Chemical Class", "yellow")]:
                if isinstance(med[k], str):
                    info += badge(med[k].title() if k == "Therapeutic Class" else med[k], c)
            info += badge("⚠️ " + tr("habit forming"), "orange") if med["Habit Forming"] == "Yes" else badge("✓ " + tr("not habit forming"), "green")
            st.html(info)
            st.markdown("**" + tr("Uses") + "**")
            for u in med["uses"]:
                st.write(("💞 " if u in shared_use else "✿ ") + tr(u))
            st.markdown("**" + tr("Side effects") + "**")
            chips([tr(s) for s in med["side_effects"]], hot=[tr(s) for s in shared_se])


page()

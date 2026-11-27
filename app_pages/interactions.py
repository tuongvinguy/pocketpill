import json
import streamlit as st
from style import ribbon, label, chips
from i18n import tr
from ai import get_client, no_key_note, MODEL
from data_utils import search_medicines, get_medicine


def page():
    ribbon(tr("Mix Check"), "orange-d")
    st.caption(tr("See if medicines might clash. This is an AI helper for learning, not a replacement for your pharmacist."))

    LEVELS = {
        "none": ("green", "💚", "looks okay"),
        "minor": ("yellow", "💛", "minor"),
        "moderate": ("orange", "🧡", "moderate"),
        "major": ("pink", "❤️", "serious"),
    }

    with st.container(key="card_orange_pick"):
        label(tr("What are you mixing?"), "orange")
        from_box = [m["name"] for m in st.session_state.pillbox]
        chosen = st.multiselect(tr("From your Pill Box"), from_box, default=from_box)
        extra = st.text_input(tr("Anything else? (comma separated)"), placeholder="ibuprofen, grapefruit juice, alcohol, coffee")
        items = chosen + [x.strip() for x in extra.split(",") if x.strip()]
        if items:
            chips(items)
        go = st.button("🧪 " + tr("Check my mix"), type="primary", disabled=len(items) < 2)
        if len(items) < 2:
            st.caption(tr("Add at least two things to check."))

    if go:
        client = get_client()
        if client is None:
            no_key_note()
            return
        prompt = (
            "You check for drug interactions for a consumer education app. "
            "For each meaningful pair in this list, return JSON: "
            '{"pairs":[{"a":"","b":"","level":"none|minor|moderate|major","why":"one or two plain sentences","tip":"short practical tip"}],'
            '"summary":"one friendly sentence"}. Use generic names if you recognize brands. '
            "Be conservative, say when you are unsure. Items: " + ", ".join(items)
        )
        with st.spinner(tr("Mixing it up carefully...")):
            try:
                res = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": prompt}],
                                                     response_format={"type": "json_object"}, temperature=0.2)
                st.session_state.mix = json.loads(res.choices[0].message.content)
            except Exception as e:
                st.error(f"{tr('Could not check right now')}: {e}")
                return

    data = st.session_state.get("mix")
    if data:
        st.html(f'<div class="sx-review" style="text-align:center;font-family:Fredoka;font-size:1.1rem">{data.get("summary", "")}</div>')
        pairs = sorted(data.get("pairs", []), key=lambda p: list(LEVELS).index(p.get("level", "none")) if p.get("level") in LEVELS else 0, reverse=True)
        cols = st.columns(2, gap="medium")
        for i, p in enumerate(pairs):
            color, icon, word = LEVELS.get(p.get("level"), LEVELS["minor"])
            with cols[i % 2], st.container(key=f"card_{color}_mix{i}"):
                st.markdown(f"#### {icon} {p.get('a')} + {p.get('b')}")
                label(tr(word), color)
                st.write(p.get("why", ""))
                if p.get("tip"):
                    st.caption("💡 " + p["tip"])

    # side effects that overlap, straight from the dataset
    known = []
    for name in items:
        hit = search_medicines(name, limit=1)
        if not hit.empty:
            known.append(get_medicine(hit.iloc[0]["name"]))
    if len(known) >= 2:
        from collections import Counter
        counts = Counter(se for m in known for se in set(m["side_effects"]))
        overlap = [se for se, n in counts.items() if n > 1]
        if overlap:
            with st.container(key="card_blue_overlap"):
                label(tr("Side effects they share"), "blue")
                st.caption(tr("When two meds share a side effect, it can feel stronger together.") + " "
                           + tr("Matched to") + ": " + ", ".join(m["name"] for m in known))
                chips([tr(s) for s in overlap], hot=[tr(s) for s in overlap])


page()

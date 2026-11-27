import streamlit as st
from style import hero, ribbon, label, lace
from i18n import tr
import pillbox_state as pb

hero(
    [tr(w) for w in ["confusing", "scary", "a guessing game", "overwhelming", "lonely"]],
    [tr(t) for t in [
        "Take meds with a full glass of water unless told otherwise.",
        "Keep a list of everything you take, even vitamins and supplements.",
        "Never share prescription medicine, even if symptoms look the same.",
        "Store most meds somewhere cool and dry, not the bathroom!",
        "Set reminders so you never double up or miss a dose.",
        "Ask your pharmacist, they're free experts and love questions.",
    ]],
)

with st.container(key="card_yellow_search"):
    label(tr("Quick search"), "yellow")
    c1, c2 = st.columns([5, 1], vertical_alignment="bottom")
    q = c1.text_input(tr("Search any medicine"), placeholder="e.g. dolo 650, azithral, allegra...", label_visibility="collapsed")
    if c2.button(tr("Search") + " 🔎", type="primary", width="stretch") or q:
        if q:
            st.session_state.lookup_q = q
            st.switch_page("app_pages/lookup.py")

m1, m2, m3, m4 = st.columns(4)
m1.metric(tr("medicines"), "220k+")
m2.metric(tr("real reviews"), "160k")
m3.metric(tr("conditions"), "880+")
done, total = pb.progress()
m4.metric(tr("your doses today"), f"{done}/{total}" if total else "—")

ribbon(tr("What's Inside"))

tiles = [
    ("pink", "🔎 " + tr("Medicine Lookup"), tr("Uses, side effects, drug class, habit-forming warnings and cheaper substitutes."), "app_pages/lookup.py"),
    ("orange", "⭐ " + tr("Real Reviews"), tr("See how people actually felt on a drug, with ratings and the most helpful stories."), "app_pages/reviews.py"),
    ("yellow", "🌷 " + tr("Condition Explorer"), tr("Pick a condition and see which treatments people rate the highest."), "app_pages/conditions.py"),
    ("green", "⚖️ " + tr("Compare"), tr("Put two medicines side by side and spot the shared side effects."), "app_pages/compare.py"),
    ("blue", "💊 " + tr("Pill Box"), tr("Daily dose checklist, refill countdown, streaks and calendar reminders."), "app_pages/pillbox.py"),
    ("pink", "🧪 " + tr("Mix Check"), tr("Check if the meds in your pill box might interact with each other."), "app_pages/interactions.py"),
]
for row in range(2):
    cols = st.columns(3, gap="medium")
    for j, (col, (color, title, desc, page)) in enumerate(zip(cols, tiles[row * 3:row * 3 + 3])):
        with col, st.container(key=f"card_{color}_tile{row}{j}", height="stretch"):
            st.markdown(f"#### {title}")
            st.write(desc)
            st.page_link(page, label=tr("open") + " →")

if st.session_state.pillbox:
    lace()
    ribbon(tr("Today's Pills"), "pink-d")
    with st.container(key="card_pink_today"):
        st.progress(done / total if total else 0, text=f"{done} {tr('of')} {total} {tr('doses taken')}")
        for med, slot in pb.doses_today():
            icon = pb.SLOTS[slot][0]
            tick = "✅" if pb.is_taken(med["id"], slot) else "⬜"
            st.write(f"{tick} {icon} **{med['name']}** {med['dose']} · {tr(slot)}")
        st.page_link("app_pages/pillbox.py", label=tr("check off doses") + " →")

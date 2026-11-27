import altair as alt
import pandas as pd
import streamlit as st
from style import ribbon, label, chips, review_card, COLORS
from i18n import tr
from data_utils import drug_names, drug_stats, reviews_for

ribbon(tr("Real Reviews"), "orange-d")

names = drug_names()
default = st.session_state.get("review_drug", "Sertraline")
drug = st.selectbox(tr("Pick a drug"), names, index=names.index(default) if default in names else 0)
st.session_state.review_drug = drug
s = drug_stats(drug)

c1, c2, c3 = st.columns(3)
c1.metric(tr("average rating"), f"{s['avg']} / 10")
c2.metric(tr("reviews"), f"{s['count']:,}")
c3.metric(tr("felt it helped"), f"{s['positive']}%")

left, right = st.columns([1, 1.5], gap="medium")
with left:
    with st.container(key="card_yellow_dist"):
        label(tr("Rating spread"), "yellow")
        dist = s["dist"].rename_axis("rating").reset_index(name="people")
        dist["mood"] = pd.cut(dist["rating"], [0, 3, 6, 10], labels=["😣", "😐", "😊"])
        chart = alt.Chart(dist).mark_bar(cornerRadiusTopLeft=8, cornerRadiusTopRight=8, stroke=COLORS["brown"], strokeWidth=1).encode(
            x=alt.X("rating:O", title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("people:Q", title=None),
            color=alt.Color("mood:N", scale=alt.Scale(domain=["😣", "😐", "😊"],
                            range=[COLORS["pink"], COLORS["yellow"], COLORS["green"]]), legend=None),
            tooltip=["rating", "people"],
        ).properties(height=230).configure(background="transparent", font="Mali").configure_view(stroke=None).configure_axis(grid=False, labelColor=COLORS["brown"])
        st.altair_chart(chart, width="stretch")
    with st.container(key="card_green_conds"):
        label(tr("Used for"), "green")
        chips([f"{c} · {n}" for c, n in s["conditions"].items()])
        if st.button("🌷 " + tr("Explore the top condition"), width="stretch"):
            st.session_state.condition = s["conditions"].index[0]
            st.switch_page("app_pages/conditions.py")

with right:
    with st.container(key="card_orange_list"):
        label(tr("What people say"), "orange")
        a, b = st.columns(2)
        sort = a.radio(tr("Sort by"), ["usefulCount", "rating", "date"], horizontal=True,
                       format_func=lambda x: {"usefulCount": tr("most helpful"), "rating": tr("highest"), "date": tr("newest")}[x])
        mood = b.radio(tr("Show"), ["all", "good", "bad"], horizontal=True, format_func=tr)
        cond = s["conditions"].index.tolist()
        pick = st.selectbox(tr("Condition"), [tr("any")] + cond)
        rv = reviews_for(drug, None if pick == tr("any") else pick, sort, n=400)
        if mood == "good":
            rv = rv[rv["rating"] >= 7]
        elif mood == "bad":
            rv = rv[rv["rating"] <= 4]
        n = st.session_state.get("rv_n", 5)
        if rv.empty:
            st.write(tr("No reviews match those filters."))
        for _, r in rv.head(n).iterrows():
            when = r["date"].strftime("%b %Y") if pd.notna(r["date"]) else ""
            review_card(r["review"], int(r["rating"]), f"{r['condition']} · {when} · 👍 {r['usefulCount']}")
        if len(rv) > n and st.button(tr("show more") + " ✿", width="stretch"):
            st.session_state.rv_n = n + 5
            st.rerun()

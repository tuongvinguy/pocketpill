import altair as alt
import streamlit as st
from style import ribbon, label, review_card, COLORS, PASTELS
from i18n import tr
from data_utils import condition_names, top_drugs_for, reviews_for


def page():
    ribbon(tr("Condition Explorer"), "green-d")

    conds = condition_names()
    default = st.session_state.get("condition", "Depression")
    cond = st.selectbox(tr("What are you looking into?"), conds, index=conds.index(default) if default in conds else 0)
    st.session_state.condition = cond

    top = top_drugs_for(cond)
    if top.empty:
        st.warning(tr("No data for this one yet."))
        return

    with st.container(key="card_green_top"):
        label(tr("Top rated treatments"), "green")
        st.caption(tr("Average patient rating, only drugs with enough reviews to be fair."))
        show = top.head(12).copy()
        show["color"] = [COLORS[PASTELS[i % 5]] for i in range(len(show))]
        chart = alt.Chart(show).mark_bar(cornerRadiusEnd=10, stroke=COLORS["brown"], strokeWidth=1, height=20).encode(
            x=alt.X("avg:Q", title=tr("average rating"), scale=alt.Scale(domain=[0, 10])),
            y=alt.Y("drugName:N", sort="-x", title=None),
            color=alt.Color("color:N", scale=None),
            tooltip=[alt.Tooltip("drugName", title="drug"), "avg", "reviews"],
        )
        text = alt.Chart(show).mark_text(align="left", dx=6, font="Fredoka", color=COLORS["brown"]).encode(
            x="avg:Q", y=alt.Y("drugName:N", sort="-x"), text=alt.Text("avg:Q", format=".1f"))
        st.altair_chart((chart + text).properties(height=34 * len(show)).configure(background="transparent", font="Mali")
                        .configure_view(stroke=None).configure_axis(grid=False, labelColor=COLORS["brown"], labelFontSize=12), width="stretch")

    left, right = st.columns([1.1, 1], gap="medium")
    with left:
        with st.container(key="card_blue_table"):
            label(tr("All treatments"), "blue")
            st.dataframe(top, hide_index=True, width="stretch", height=330, column_config={
                "drugName": tr("Drug"),
                "avg": st.column_config.ProgressColumn(tr("Rating"), min_value=0, max_value=10, format="%.1f"),
                "reviews": tr("Reviews"),
                "useful": tr("Helpful votes"),
            })
            pick = st.selectbox(tr("Read reviews for"), top["drugName"].tolist())
            if st.button("⭐ " + tr("Open full reviews"), width="stretch"):
                st.session_state.review_drug = pick
                st.switch_page("app_pages/reviews.py")
    with right:
        with st.container(key="card_yellow_quotes"):
            label(tr("Most helpful stories"), "yellow")
            for _, r in reviews_for(condition=cond, n=3).iterrows():
                review_card(r["review"], int(r["rating"]), f"{r['drugName']} · 👍 {r['usefulCount']}", limit=260)


page()

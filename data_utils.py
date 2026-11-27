import html
import re
import pandas as pd
import streamlit as st


@st.cache_data(show_spinner="Opening the medicine cabinet...")
def load_medicines():
    df = pd.read_csv("data/medicine_dataset.csv").drop_duplicates(subset=["name"])
    se_cols = [c for c in df.columns if c.startswith("sideEffect")]
    use_cols = [c for c in df.columns if c.startswith("use")]
    sub_cols = [c for c in df.columns if c.startswith("substitute")]
    df = df.reset_index(drop=True)

    def to_lists(cols):
        return [[x for x in row if isinstance(x, str)] for row in df[cols].to_numpy()]

    df["side_effects"] = to_lists(se_cols)
    df["uses"] = to_lists(use_cols)
    df["substitutes"] = to_lists(sub_cols)
    df["name_lower"] = df["name"].str.lower()
    keep = ["name", "name_lower", "side_effects", "uses", "substitutes",
            "Chemical Class", "Habit Forming", "Therapeutic Class", "Action Class"]
    return df[keep].reset_index(drop=True)


def clean_review(text):
    text = html.unescape(str(text)).strip().strip('"')
    return re.sub(r"\s+", " ", text)


@st.cache_data(show_spinner="Reading the reviews...")
def load_reviews():
    df = pd.read_csv("data/drugsComTrain_raw.csv")
    df = df.dropna(subset=["condition"])
    df = df[~df["condition"].str.contains("users found this comment helpful", case=False, na=False)]
    df["review"] = df["review"].map(clean_review)
    df["date"] = pd.to_datetime(df["date"], format="%d-%b-%y", errors="coerce")
    return df.drop(columns=["uniqueID"]).reset_index(drop=True)


def search_medicines(query, limit=30):
    meds = load_medicines()
    q = query.strip().lower()
    if not q:
        return meds.iloc[0:0]
    starts = meds[meds["name_lower"].str.startswith(q)]
    contains = meds[meds["name_lower"].str.contains(q, regex=False) & ~meds.index.isin(starts.index)]
    return pd.concat([starts, contains]).head(limit)


def get_medicine(name):
    meds = load_medicines()
    row = meds[meds["name"] == name]
    return None if row.empty else row.iloc[0]


@st.cache_data
def drug_names():
    return sorted(load_reviews()["drugName"].unique())


@st.cache_data
def condition_names():
    return sorted(load_reviews()["condition"].unique())


@st.cache_data
def drug_stats(drug):
    r = load_reviews()
    d = r[r["drugName"] == drug]
    if d.empty:
        return None
    return {
        "count": len(d),
        "avg": round(d["rating"].mean(), 1),
        "positive": round((d["rating"] >= 7).mean() * 100),
        "dist": d["rating"].value_counts().reindex(range(1, 11), fill_value=0),
        "conditions": d["condition"].value_counts().head(6),
    }


@st.cache_data
def top_drugs_for(condition):
    r = load_reviews()
    d = r[r["condition"] == condition]
    g = d.groupby("drugName").agg(avg=("rating", "mean"), reviews=("rating", "size"), useful=("usefulCount", "sum"))
    # only trust averages with enough reviews behind them
    for floor in (25, 10, 3):
        if (g["reviews"] >= floor).sum() >= 5:
            g = g[g["reviews"] >= floor]
            break
    return g.sort_values(["avg", "reviews"], ascending=False).round(1).reset_index()


def reviews_for(drug=None, condition=None, sort="usefulCount", n=6):
    r = load_reviews()
    if drug:
        r = r[r["drugName"] == drug]
    if condition:
        r = r[r["condition"] == condition]
    return r.sort_values(sort, ascending=False).drop_duplicates(subset="review").head(n)

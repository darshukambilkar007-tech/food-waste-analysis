
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Aurangabad Food Waste Analysis",
    page_icon="♻️",
    layout="wide"
)

st.markdown("""
<style>
.main {background-color: #f7faf8;}
div[data-testid="stMetric"] {
    background: red;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #e1eae4;
}
h1 {color: #176b45;}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data(file):
    if file is not None:
        df = pd.read_csv(file)
    else:
        path = Path("food_waste_data.csv")
        if not path.exists():
            raise FileNotFoundError(
                "CSV file not found. Upload your CSV using the sidebar."
            )
        df = pd.read_csv(path)

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )

    # Map original dataset columns to dashboard columns
    aliases = {
        "record_id": "record_id",
        "date": "date",
        "area_aurangabad": "area",
        "area": "area",
        "city": "area",
        "source": "source",
        "food_type": "food_category",
        "food_category": "food_category",
        "waste_quantity_kg": "waste_kg",
        "quantity_wasted_kg": "waste_kg",
        "estimated_edible_percent": "edible_percent",
        "main_reason": "reason",
        "reason": "reason",
        "disposal_method": "disposal_method"
    }

    df = df.rename(columns={
        col: aliases[col]
        for col in df.columns if col in aliases
    })

    required = [
        "date", "area", "source", "food_category",
        "waste_kg", "reason", "disposal_method"
    ]

    missing = [col for col in required if col not in df.columns]

    if missing:
        raise ValueError(
            "Required columns not found: " + ", ".join(missing)
        )

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["waste_kg"] = pd.to_numeric(df["waste_kg"], errors="coerce")

    if "edible_percent" in df.columns:
        df["edible_percent"] = pd.to_numeric(
            df["edible_percent"], errors="coerce"
        )

    df = df.dropna(subset=["date", "waste_kg"])
    df = df[df["waste_kg"] >= 0].copy()

    for col in ["area", "source", "food_category",
                "reason", "disposal_method"]:
        df[col] = df[col].fillna("Not specified").astype(str)

    df["month"] = df["date"].dt.to_period("M").astype(str)

    return df


st.title("♻️ Aurangabad Food Waste Analysis")
st.caption(
    "Food waste data analysis for selected areas of Aurangabad"
)

with st.sidebar:
    st.header("Dashboard Controls")
    uploaded = st.file_uploader(
        "Upload your Aurangabad CSV",
        type=["csv"]
    )

    try:
        raw = load_data(uploaded)
    except Exception as e:
        st.error(str(e))
        st.stop()

    min_date = raw["date"].min().date()
    max_date = raw["date"].max().date()

    selected_dates = st.date_input(
        "Select Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    areas = sorted(raw["area"].unique())
    selected_areas = st.multiselect(
        "Select Area",
        areas,
        default=areas
    )

    categories = sorted(raw["food_category"].unique())
    selected_categories = st.multiselect(
        "Food Category",
        categories,
        default=categories
    )

    sources = sorted(raw["source"].unique())
    selected_sources = st.multiselect(
        "Source",
        sources,
        default=sources
    )

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date, end_date = min_date, max_date

data = raw[
    raw["date"].dt.date.between(start_date, end_date)
    & raw["area"].isin(selected_areas)
    & raw["food_category"].isin(selected_categories)
    & raw["source"].isin(selected_sources)
].copy()

if data.empty:
    st.warning("No records found for selected filters.")
    st.stop()

# Main metrics
total_waste = data["waste_kg"].sum()
total_records = len(data)
avg_waste = data["waste_kg"].mean()

m1, m2, m3 = st.columns(3)
m1.metric("Total Food Waste", f"{total_waste:,.2f} kg")
m2.metric("Total Records", total_records)
m3.metric("Average Waste per Record", f"{avg_waste:,.2f} kg")

if "edible_percent" in data.columns:
    edible = data["edible_percent"].dropna()
    if not edible.empty:
        st.metric(
            "Average Estimated Edible Percentage",
            f"{edible.mean():.1f}%"
        )

# Monthly trend
st.subheader("1. Monthly Food Waste Trend")

monthly = data.groupby(
    "month", as_index=False
)["waste_kg"].sum()

fig = px.line(
    monthly,
    x="month",
    y="waste_kg",
    markers=True,
    title="Monthly Food Waste (kg)"
)
st.plotly_chart(fig, use_container_width=True)

# Food category
st.subheader("2. Food Category Analysis")

category = data.groupby(
    "food_category", as_index=False
)["waste_kg"].sum().sort_values(
    "waste_kg", ascending=False
)

fig = px.bar(
    category,
    x="food_category",
    y="waste_kg",
    color="food_category",
    title="Waste by Food Category"
)
st.plotly_chart(fig, use_container_width=True)

# Area analysis
st.subheader("3. Area-wise Analysis")

area_data = data.groupby(
    "area", as_index=False
)["waste_kg"].sum().sort_values(
    "waste_kg", ascending=False
)

fig = px.bar(
    area_data,
    x="area",
    y="waste_kg",
    color="area",
    title="Food Waste by Area"
)
st.plotly_chart(fig, use_container_width=True)

# Reason analysis
st.subheader("4. Reasons for Food Waste")

reasons = data.groupby(
    "reason", as_index=False
)["waste_kg"].sum().sort_values(
    "waste_kg", ascending=False
)

fig = px.pie(
    reasons,
    names="reason",
    values="waste_kg",
    hole=0.4,
    title="Food Waste by Reason"
)
st.plotly_chart(fig, use_container_width=True)

# Source analysis
st.subheader("5. Food Waste by Source")

source_data = data.groupby(
    "source", as_index=False
)["waste_kg"].sum()

fig = px.bar(
    source_data,
    x="source",
    y="waste_kg",
    color="source",
    title="Waste by Source"
)
st.plotly_chart(fig, use_container_width=True)

# Disposal analysis
st.subheader("6. Disposal Methods")

disposal = data.groupby(
    "disposal_method", as_index=False
)["waste_kg"].sum()

fig = px.pie(
    disposal,
    names="disposal_method",
    values="waste_kg",
    title="Waste Disposal Methods"
)
st.plotly_chart(fig, use_container_width=True)

# Findings
st.subheader("7. Key Findings")

top_category = category.iloc[0]["food_category"]
top_reason = reasons.iloc[0]["reason"]
top_area = area_data.iloc[0]["area"]

st.write(f"**Highest waste food category:** {top_category}")
st.write(f"**Main recorded waste reason:** {top_reason}")
st.write(f"**Highest waste area:** {top_area}")

st.write("**Suggestions:**")
st.write("- Avoid preparing excess food.")
st.write("- Improve food storage management.")
st.write("- Monitor food waste regularly.")
st.write("- Encourage responsible food consumption.")
st.write("- Follow suitable food disposal practices.")

# Records
st.subheader("8. Food Waste Records")

display_cols = [
    "date", "area", "source", "food_category",
    "waste_kg", "reason", "disposal_method"
]

st.dataframe(
    data[display_cols].sort_values("date", ascending=False),
    use_container_width=True,
    hide_index=True
)

st.download_button(
    "Download Filtered Data CSV",
    data[display_cols].to_csv(index=False).encode("utf-8"),
    "aurangabad_food_waste_filtered.csv",
    "text/csv"
)

st.caption(
    "Academic project demonstration. Results represent the "
    "available project dataset, not an official city-wide survey."
)

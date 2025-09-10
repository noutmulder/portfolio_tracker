import pandas as pd
import streamlit as st
import plotly.express as px

# CSV inladen
file_path = "Portfolio.csv"
df = pd.read_csv(file_path, sep=",")

# Alleen relevante kolommen behouden
df = df[["Product", "Symbool/ISIN", "Aantal", "Slotkoers", "Waarde in EUR"]]

# Komma's in getallen vervangen door punten en naar float converteren
for col in ["Aantal", "Slotkoers", "Waarde in EUR"]:
    df[col] = (
        df[col]
        .astype(str)
        .str.replace(".", "", regex=False)  # duizendtallen weghalen
        .str.replace(",", ".", regex=False) # komma → punt
    )
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Rijen zonder waarde eruit filteren
df = df.dropna(subset=["Waarde in EUR"])

# Totale waarde berekenen
totaal = df["Waarde in EUR"].sum()
df["% van totaal"] = df["Waarde in EUR"] / totaal * 100

# ---------- Frontend ----------
st.set_page_config(page_title="DEGIRO Portfolio", layout="wide")

st.title("📊 DEGIRO Portfolio Dashboard")

st.metric("Totale Waarde", f"€ {totaal:,.2f}")

st.subheader("Overzicht")
st.dataframe(df, use_container_width=True)

# Donut chart
fig_pie = px.pie(
    df,
    values="Waarde in EUR",
    names="Product",
    hole=0.4,
    title="Verdeling Portfolio",
)
st.plotly_chart(fig_pie, use_container_width=True)

# Bar chart
fig_bar = px.bar(
    df.sort_values("Waarde in EUR", ascending=False),
    x="Product",
    y="Waarde in EUR",
    text="Waarde in EUR",
    title="Waarde per positie",
)
fig_bar.update_traces(texttemplate="€ %{text:.2f}", textposition="outside")
st.plotly_chart(fig_bar, use_container_width=True)
g
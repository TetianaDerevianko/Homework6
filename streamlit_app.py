from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Аерофритюрниці", layout="wide")
st.title("Аналіз моделей аерофритюрниць")
st.write("Перегляд характеристик, цін і середньої вартості за кількістю нагрівачів.")

data_path = Path(__file__).resolve().parent / "data" / "airfryers.csv"
df = pd.read_csv(data_path)

required = ["model", "price_uah", "capacity_l", "power_w", "heaters", "max_temp_c"]
missing = [col for col in required if col not in df.columns]
if missing:
    st.error("Немає колонок: " + ", ".join(missing))
    st.stop()

for col in ["price_uah", "capacity_l", "power_w", "heaters", "max_temp_c"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

invalid_rows = df["price_uah"].isna() | df["heaters"].isna()
if invalid_rows.any():
    st.warning(f"Пропущено некоректні рядки в даних: {int(invalid_rows.sum())}")
    df = df.dropna(subset=["price_uah", "heaters"]).copy()

df["heaters"] = df["heaters"].astype(int)

st.sidebar.header("Фільтри")
heaters_options = ["Усі"] + sorted(df["heaters"].dropna().unique().tolist())
selected_heaters = st.sidebar.selectbox("Кількість нагрівачів", heaters_options)

min_price = int(df["price_uah"].min())
max_price = int(df["price_uah"].max())
selected_max_price = st.sidebar.slider(
    "Максимальна ціна, грн",
    min_value=min_price,
    max_value=max_price,
    value=max_price,
)

filtered_df = df[df["price_uah"] <= selected_max_price].copy()
if selected_heaters != "Усі":
    filtered_df = filtered_df[filtered_df["heaters"] == selected_heaters].copy()

if filtered_df.empty:
    st.info("За обраним фільтром немає моделей для відображення.")
    st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Кількість моделей", len(filtered_df))
col2.metric("Середня ціна, грн", f"{filtered_df['price_uah'].mean():,.0f}")
col3.metric("Середній об'єм, л", f"{filtered_df['capacity_l'].mean():.1f}")

st.subheader("Таблиця моделей")
st.dataframe(filtered_df, width="stretch")

st.subheader("Ціни за моделями")
prices_by_model = filtered_df.set_index("model")["price_uah"]
st.bar_chart(prices_by_model, width="stretch")
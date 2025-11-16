import streamlit as st
import pandas as pd
from pathlib import Path

st.title("Stock Market Explorer")

DATA_DIR = Path("data/")
agg_close = pd.read_parquet(DATA_DIR / "agg_daily_close.parquet")
agg_vol = pd.read_parquet(DATA_DIR / "agg_volume_sector.parquet")
agg_ret = pd.read_parquet(DATA_DIR / "agg_daily_return.parquet")

tickers = sorted(agg_close["ticker"].dropna().unique())
date_min = agg_close["trade_date"].min()
date_max = agg_close["trade_date"].max()

ticker_sel = st.selectbox("Select Ticker", tickers)
date_range = st.date_input("Date Range", [])

df_f = agg_close[agg_close["ticker"] == ticker_sel]

if date_range:
    start, end = date_range
    df_f = df_f[(df_f["trade_date"] >= str(start)) & (df_f["trade_date"] <= str(end))]

st.subheader("Daily Average Close Price")
st.line_chart(df_f.set_index("trade_date")["avg_close"])

st.subheader("Average Volume by Sector")
st.bar_chart(agg_vol.set_index("sector")["avg_volume"])


st.subheader("Daily Returns for Selected Ticker")
df_ret = agg_ret[agg_ret["ticker"] == ticker_sel]
st.line_chart(df_ret.set_index("trade_date")["daily_return"])

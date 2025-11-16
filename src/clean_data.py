import pandas as pd
import re
from pathlib import Path

RAW = Path("data/stock_market.csv")
OUT = Path("data/cleaned.parquet")


df = pd.read_csv(RAW)

print("Shape:", df.shape)
print(df.head())
print(df.info())

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace(r"[^a-z0-9_]", "", regex=True)
)

NULL_MAP = ["", "na", "n/a", "null", "-", "NA", "Na", "NaN", " "]

def clean_text(x):
    if pd.isna(x):
        return None
    x = str(x).strip()
    return None if x.lower() in NULL_MAP else x

for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].apply(clean_text)

df["trade_date"] = pd.to_datetime(df["trade_date"], errors="coerce")
df["trade_date"] = df["trade_date"].dt.strftime("%Y-%m-%d")

target_schema = {
    "ticker": "string",
    "open_price": "float",
    "close_price": "float",
    "volume": "Int64",
    "sector": "string",
    "validated": "string",
    "currency": "string",
    "exchange": "string",
    "notes": "string"
}

for col, dtype in target_schema.items():
    if col in df.columns:
        df[col] = df[col].astype(dtype)

df = df.drop_duplicates()

df.to_parquet(OUT, index=False)
print(f"Saved cleaned.parquet → {OUT}")

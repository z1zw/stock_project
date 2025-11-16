import pandas as pd
from pathlib import Path
CLEAN = Path("data/cleaned.parquet")
df = pd.read_parquet(CLEAN)
agg1 = (
    df.groupby(["trade_date", "ticker"])
      .agg(avg_close=("close_price", "mean"))
      .reset_index()
)
agg1.to_parquet("data/agg_daily_close.parquet", index=False)

agg2 = (
    df.groupby("sector")
      .agg(avg_volume=("volume", "mean"))
      .reset_index()
)
agg2.to_parquet("data/agg_volume_sector.parquet", index=False)

df["daily_return"] = (df["close_price"] - df["open_price"]) / df["open_price"]
agg3 = df[["trade_date", "ticker", "daily_return"]]
agg3.to_parquet("data/agg_daily_return.parquet", index=False)

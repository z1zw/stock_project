# Stock Market Cleaning & Visualization

## Overview
This project demonstrates a small end-to-end data pipeline:

1. Load a raw CSV file containing stock market data.
2. Clean and normalize the schema.
3. Produce a cleaned Parquet dataset.
4. Create a few Parquet-based aggregations.
5. Visualize the results with Streamlit (filters + charts).

```bash
uv run python src/clean_data.py
uv run python src/compute_aggs.py
uv run streamlit run src/app.py
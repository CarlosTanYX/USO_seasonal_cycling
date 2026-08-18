import yfinance as yf
from datetime import datetime

TICKERS = ["USO", "BIL"]
START = "2007-01-01"
END = "2026-08-01"

for ticker in TICKERS:
    df = yf.download(ticker, start=START, end=END, auto_adjust=True, progress=False)
    df = df[["Open", "Close"]].copy()
    df.columns = ["open", "close"]
    df.index.name = "date"
    out_path = f"data/{ticker}.csv"
    df.to_csv(out_path)
    print(f"Saved {ticker}: {len(df)} rows, {df.index.min().date()} to {df.index.max().date()} -> {out_path}")

print(f"\nDownload date: {datetime.now().date()}")
print("Run this once before running the notebook. The notebook reads from these CSVs,")
print("so results reproduce without internet access after this step.")

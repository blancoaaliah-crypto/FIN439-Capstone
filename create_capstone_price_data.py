
"""
FIN 43900 — Capstone
Extended Historical Price Dataset

Extends Project 2 historical data to include Ulta Beauty.
Preserves the original historical cutoff.

AI-assisted implementation: Codex/ChatGPT.
Educational use only — not investment advice.
"""

from pathlib import Path
import pandas as pd
import yfinance as yf

TICKERS = {
    "SGOV": "Treasury bills",
    "IEF": "Treasury 10-year note",
    "LQD": "Investment-grade bond fund",
    "VT": "Global equity index fund",
    "ULTA": "Ulta Beauty",
}

START = "2021-01-01"
END_EXCLUSIVE = "2026-04-01"
CUTOFF = pd.Timestamp("2026-03-31")

ROOT = Path(__file__).resolve().parent

OUTPUT = ROOT / "data" / "capstone_monthly_prices.csv"

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

series = []

for ticker, name in TICKERS.items():

    print(f"Downloading {ticker}...")

    data = yf.download(
        ticker,
        start=START,
        end=END_EXCLUSIVE,
        auto_adjust=True,
        progress=False,
        threads=False,
    )

    if data.empty:
        raise RuntimeError(
            f"No data returned for {ticker}"
        )

    close = data["Close"]

    if isinstance(close, pd.DataFrame):
        close = close.iloc[:, 0]

    close.index = pd.to_datetime(close.index)

    if close.index.tz is not None:
        close.index = close.index.tz_localize(None)

    if close.index.max() > CUTOFF:
        raise RuntimeError(
            f"Future observations detected for {ticker}"
        )

    monthly = close.resample("ME").last()
    monthly.name = name

    series.append(monthly)

prices = pd.concat(series, axis=1).dropna()
prices.index.name = "Date"

if prices.empty or len(prices) < 38:
    raise RuntimeError(
        "Insufficient shared monthly history"
    )

if prices.index.max() > CUTOFF:
    raise RuntimeError(
        "Future observations detected"
    )

if prices.index.has_duplicates:
    raise RuntimeError(
        "Duplicate observation dates detected"
    )

if not prices.index.is_monotonic_increasing:
    raise RuntimeError(
        "Dates are not in chronological order"
    )

if (prices <= 0).any().any():
    raise RuntimeError(
        "Nonpositive adjusted prices detected"
    )

if prices.isna().any().any():
    raise RuntimeError(
        "Missing price observations detected"
    )

expected_dates = pd.date_range(
    start="2021-01-31",
    end=CUTOFF,
    freq="ME",
)

if not prices.index.equals(expected_dates):
    raise RuntimeError(
        "Missing or unexpected monthly observations"
    )

prices.to_csv(OUTPUT)

print("\nCAPSTONE HISTORICAL DATA")
print("=" * 45)

print("Source: Yahoo Finance")
print("Frequency: Monthly adjusted prices")
print(f"Saved: {OUTPUT}")
print(f"Number of assets: {len(prices.columns)}")
print(f"Monthly price rows: {len(prices)}")
print(f"First date: {prices.index.min().date()}")
print(f"Last date: {prices.index.max().date()}")

print("\nDATA VALIDATION")

print("Historical cutoff: PASS")
print("Shared observations: PASS")
print("Monthly continuity: PASS")
print("Duplicate dates: PASS")
print("Positive prices: PASS")
print("Missing observations: PASS")

print("\nLast five rows:")
print(prices.tail().round(4).to_string())

print("\nDataset successfully created.")
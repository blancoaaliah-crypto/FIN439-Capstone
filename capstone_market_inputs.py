"""
FIN 43900 — Capstone
Historical Market Input Estimation

Estimates annualized historical returns, volatility
and correlations using aligned monthly adjusted prices.

AI-assisted implementation: Codex/ChatGPT.
Educational use only — not investment advice.
"""

from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent

PRICE_FILE = ROOT / "data" / "capstone_monthly_prices.csv"

OUTPUT = ROOT / "outputs" / "capstone_market_inputs.json"

CUTOFF = pd.Timestamp("2026-03-31")

ASSETS = [
    "Treasury bills",
    "Treasury 10-year note",
    "Investment-grade bond fund",
    "Global equity index fund",
    "Ulta Beauty",
]


def calculate_market_inputs():

    prices = pd.read_csv(
        PRICE_FILE,
        index_col="Date",
        parse_dates=True,
    )

    if list(prices.columns) != ASSETS:
        raise ValueError("Unexpected asset columns.")

    expected_dates = pd.date_range(
        "2021-01-31",
        CUTOFF,
        freq="ME",
    )

    if not prices.index.equals(expected_dates):
        raise ValueError("Invalid historical date window.")

    if not np.isfinite(prices.to_numpy()).all():
        raise ValueError("Invalid price observations.")

    if (prices <= 0).any().any():
        raise ValueError("Nonpositive prices detected.")

    # Calculate monthly simple returns.
    returns = prices.pct_change(
        fill_method=None
    ).dropna()

    if len(returns) != 62:
        raise ValueError("Unexpected return sample size.")

    # Annualized arithmetic historical returns.
    annual_returns = returns.mean() * 12

    # Annualized historical volatility.
    annual_volatility = (
        returns.std(ddof=1) * np.sqrt(12)
    )

    # Geometric annualized historical returns.
    geometric_returns = (
        (1 + returns).prod()
        ** (12 / len(returns)) - 1
    )

    # Correlations using aligned monthly returns.
    correlations = returns.corr()

    if not np.isfinite(
        correlations.to_numpy()
    ).all():
        raise ValueError("Invalid correlations.")

    eigenvalues = np.linalg.eigvalsh(
        correlations.to_numpy()
    )

    if eigenvalues.min() < -1e-8:
        raise ValueError(
            "Correlation matrix is not positive semidefinite."
        )

    ulta_correlations = correlations.loc[
        "Ulta Beauty",
        ASSETS[:4],
    ]

    result = {
        "source": "Yahoo Finance adjusted monthly prices",
        "source_file": "data/capstone_monthly_prices.csv",
        "source_sha256": hashlib.sha256(
            PRICE_FILE.read_bytes()
        ).hexdigest(),
        "first_price_date": str(
            prices.index.min().date()
        ),
        "last_price_date": str(
            prices.index.max().date()
        ),
        "price_observations": len(prices),
        "return_observations": len(returns),
        "asset_order": ASSETS,
        "annualized_arithmetic_returns":
            annual_returns.to_dict(),
        "annualized_geometric_returns":
            geometric_returns.to_dict(),
        "annualized_volatilities":
            annual_volatility.to_dict(),
        "correlation_matrix":
            correlations.to_dict(),
        "ulta_historical_return":
            float(annual_returns["Ulta Beauty"]),
        "ulta_geometric_return":
            float(geometric_returns["Ulta Beauty"]),
        "ulta_volatility":
            float(annual_volatility["Ulta Beauty"]),
        "ulta_correlations":
            ulta_correlations.tolist(),
        "liquidity_validated": False,
        "indirect_exposure_validated": False,
        "expected_return_validated": False,
        "limitations": [
            "Historical returns are not guaranteed future returns.",
            "Adjusted prices were retrieved retrospectively.",
            "Monthly prices do not establish five-day liquidity.",
            "Fund-level indirect issuer exposure remains unknown.",
        ],
    }

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    OUTPUT.write_text(
        json.dumps(
            result,
            indent=2,
            allow_nan=False,
        ),
        encoding="utf-8",
    )

    return result


if __name__ == "__main__":

    result = calculate_market_inputs()

    print("CAPSTONE MARKET INPUTS")
    print("=" * 45)

    print("Source:", result["source"])

    print(
        "Historical cutoff:",
        result["last_price_date"],
    )

    print(
        "Monthly return observations:",
        result["return_observations"],
    )

    print("\nANNUALIZED HISTORICAL RETURNS")

    for asset, value in result[
        "annualized_arithmetic_returns"
    ].items():
        print(f"{asset}: {value:.2%}")

    print("\nANNUALIZED VOLATILITY")

    for asset, value in result[
        "annualized_volatilities"
    ].items():
        print(f"{asset}: {value:.2%}")

    print("\nULTA INVESTMENT INPUTS")

    print(
        f"Arithmetic historical return: "
        f"{result['ulta_historical_return']:.2%}"
    )

    print(
        f"Geometric historical return: "
        f"{result['ulta_geometric_return']:.2%}"
    )

    print(
        f"Historical volatility: "
        f"{result['ulta_volatility']:.2%}"
    )

    print("\nULTA CORRELATIONS")

    for asset, value in zip(
        ASSETS[:4],
        result["ulta_correlations"],
    ):
        print(f"{asset}: {value:.4f}")

    print("\nDATA CHECKS")

    print("Historical date window: PASS")
    print("Return sample size: PASS")
    print("Correlation matrix: PASS")

    print("\nREMAINING LIMITATIONS")

    for item in result["limitations"]:
        print("-", item)

    print(f"\nResults saved to:\n{OUTPUT}")

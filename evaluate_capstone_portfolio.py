
"""
FIN 43900 — Capstone
Proposed Portfolio Evaluation

Combines Project 2 assumptions with historically
estimated Ulta risk inputs.

AI-assisted implementation: ChatGPT.
Educational use only — not investment advice.
"""

from pathlib import Path
import hashlib
import json
import numpy as np
import pandas as pd

from capstone_portfolio import (
    evaluate_proposed_portfolio,
)

from project2_portfolio import (
    EXPECTED_RETURNS,
    VOLATILITIES,
    CORRELATIONS,
    OBJECTIVE_RETURN,
    build_covariance_matrix,
    portfolio_return,
    portfolio_volatility,
)

ROOT = Path(__file__).resolve().parent

INPUT_FILE = (
    ROOT / "outputs" / "capstone_market_inputs.json"
)

PRICE_FILE = (
    ROOT / "data" / "capstone_monthly_prices.csv"
)

ORIGINAL_PRICE_FILE = ROOT / "monthly_prices.csv"

OUTPUT = (
    ROOT / "outputs" / "proposed_portfolio.json"
)

BASE_WEIGHTS = np.array([
    0.00,
    0.20,
    0.25,
    0.55,
])

# Illustrative forward-looking assumption.
# Not a validated forecast.

ULTA_EXPECTED_RETURN = float(EXPECTED_RETURNS[3])

PROPOSED_WEIGHT = 0.05


# ==================================================
# 1. HISTORICAL DATA RECONCILIATION
# ==================================================

def reconcile_price_data():

    original = pd.read_csv(
        ORIGINAL_PRICE_FILE,
        index_col=0,
        parse_dates=True,
    ).sort_index()

    extended = pd.read_csv(
        PRICE_FILE,
        index_col=0,
        parse_dates=True,
    ).sort_index()

    extended = extended[original.columns]

    if not original.index.equals(extended.index):
        raise ValueError(
            "Original and extended dates differ."
        )

    original_returns = original.pct_change(
        fill_method=None
    ).dropna()

    extended_returns = extended.pct_change(
        fill_method=None
    ).dropna()

    max_difference = float(
        np.abs(
            original_returns - extended_returns
        ).to_numpy().max()
    )

    return {
        "monthly_returns_match": bool(
            np.allclose(
                original_returns,
                extended_returns,
                atol=0.0001,
                rtol=0,
            )
        ),
        "maximum_monthly_return_difference":
            max_difference,
        "tolerance": 0.0001,
    }


# ==================================================
# 2. PROPOSED PORTFOLIO EVALUATION
# ==================================================

def evaluate_capstone(
    ulta_weight=PROPOSED_WEIGHT,
    save_output=False,
):

    inputs = json.loads(
        INPUT_FILE.read_text(encoding="utf-8")
    )

    current_hash = hashlib.sha256(
        PRICE_FILE.read_bytes()
    ).hexdigest()

    if current_hash != inputs["source_sha256"]:
        raise ValueError(
            "Historical dataset hash mismatch."
        )

    if inputs["last_price_date"] != "2026-03-31":
        raise ValueError(
            "Historical cutoff mismatch."
        )

    reconciliation = reconcile_price_data()

    baseline_covariance = build_covariance_matrix(
        CORRELATIONS,
        VOLATILITIES,
    )

    baseline_return = portfolio_return(
        BASE_WEIGHTS,
        EXPECTED_RETURNS,
    )

    baseline_volatility = portfolio_volatility(
        BASE_WEIGHTS,
        baseline_covariance,
    )

    proposed = evaluate_proposed_portfolio(
        ulta_weight=ulta_weight,
        ulta_return=ULTA_EXPECTED_RETURN,
        ulta_volatility=inputs["ulta_volatility"],
        ulta_correlations=inputs["ulta_correlations"],
        ulta_liquid=None,
        indirect_ulta_weight=None,
    )

    if ulta_weight > 0:

        minimum_ulta_return = (
            EXPECTED_RETURNS[3]
            + (
                OBJECTIVE_RETURN - baseline_return
            ) / ulta_weight
        )

        proposed["unresolved_items"].append(
            "Ulta expected return is illustrative"
        )

        if proposed["mandate_verdict"] != "FAIL":
            proposed["mandate_verdict"] = (
                "NOT VALIDATED"
            )

    else:

        minimum_ulta_return = None

    if not reconciliation["monthly_returns_match"]:

        proposed["unresolved_items"].append(
            "Historical price reconciliation failed"
        )

        if proposed["mandate_verdict"] != "FAIL":
            proposed["mandate_verdict"] = (
                "NOT VALIDATED"
            )

    result = {
        "baseline_expected_return": baseline_return,

        "baseline_volatility": baseline_volatility,

        "ulta_expected_return_assumption":
            ULTA_EXPECTED_RETURN,

        "ulta_historical_return":
            inputs["ulta_historical_return"],

        "ulta_historical_volatility":
            inputs["ulta_volatility"],

        "minimum_ulta_return":
            minimum_ulta_return,

        "proposed_portfolio": proposed,

        "return_change": (
            proposed["expected_return"]
            - baseline_return
        ),

        "volatility_change": (
            proposed["volatility"]
            - baseline_volatility
        ),

        "data_hash_verified": True,

        "price_reconciliation": reconciliation,

        "model_type": (
            "Project 2 assumptions combined with "
            "historically estimated Ulta risk inputs"
        ),

        "expected_return_validated": False,

        "limitations": [
            "Ulta expected return is illustrative.",
            "Historical risk may not predict future risk.",
            "Hybrid covariance assumptions require review.",
            "Indirect issuer exposure is unresolved.",
            "Ulta liquidity is not independently validated.",
            "Calendar-year loss rule remains unresolved.",
            "Transaction costs remain unvalidated.",
        ],
    }

    # Only save results when explicitly requested.
    # Interactive dashboard calculations must not
    # overwrite saved portfolio evidence.

    if save_output:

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


# ==================================================
# 3. TERMINAL VERIFICATION
# ==================================================

if __name__ == "__main__":

    result = evaluate_capstone(
        save_output=True
    )

    proposed = result["proposed_portfolio"]

    print("CAPSTONE PORTFOLIO COMPARISON")
    print("=" * 45)

    print("\nBASELINE PORTFOLIO")

    print(
        f"Expected return: "
        f"{result['baseline_expected_return']:.2%}"
    )

    print(
        f"Volatility: "
        f"{result['baseline_volatility']:.2%}"
    )

    print("\nPROPOSED PORTFOLIO")

    for asset, weight in zip(
        proposed["assets"],
        proposed["weights"],
    ):
        print(f"{asset}: {weight:.2%}")

    print(
        f"\nIllustrative expected return: "
        f"{proposed['expected_return']:.2%}"
    )

    print(
        f"Estimated volatility: "
        f"{proposed['volatility']:.2%}"
    )

    print(
        f"Return change: "
        f"{result['return_change'] * 100:+.2f} pp"
    )

    print(
        f"Volatility change: "
        f"{result['volatility_change'] * 100:+.2f} pp"
    )

    print(
        f"Reserve allocation: "
        f"{proposed['reserve_weight']:.2%}"
    )

    print(
        f"Confirmed liquid allocation: "
        f"{proposed['confirmed_liquid_weight']:.2%}"
    )

    print("\nULTA RETURN ANALYSIS")

    print(
        f"Historical return: "
        f"{result['ulta_historical_return']:.2%}"
    )

    print(
        f"Expected return assumption: "
        f"{result['ulta_expected_return_assumption']:.2%}"
    )

    if result["minimum_ulta_return"] is not None:

        print(
            f"Minimum required Ulta return: "
            f"{result['minimum_ulta_return']:.2%}"
        )

    else:

        print(
            "Minimum required Ulta return: "
            "Not applicable"
        )

    print("\nDATA VALIDATION")

    print("Dataset hash: PASS")

    print(
        "Original price reconciliation:",
        result["price_reconciliation"],
    )

    print(
        "\nMandate verdict:",
        proposed["mandate_verdict"],
    )

    print(
        "\nFailed rules:",
        proposed["failed_rules"],
    )

    print("\nUnresolved items:")

    for item in proposed["unresolved_items"]:
        print("-", item)

    print(f"\nResults saved to:\n{OUTPUT}")
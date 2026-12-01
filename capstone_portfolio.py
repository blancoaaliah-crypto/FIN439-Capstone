
"""
FIN 43900 — Capstone
Extended Portfolio Analysis

Reuses Project 2 portfolio calculations and extends
the investment universe to include Ulta Beauty.

AI-assisted implementation: ChatGPT.
Educational use only — not investment advice.
"""

import numpy as np

from project2_portfolio import (
    ASSETS,
    EXPECTED_RETURNS,
    VOLATILITIES,
    CORRELATIONS,
    OBJECTIVE_RETURN,
    RESERVE_MINIMUM,
    MINIMUM_LIQUID_SHARE,
    ISSUER_LIMIT,
    build_covariance_matrix,
    portfolio_return,
    portfolio_volatility,
    validate_inputs,
)

CAPSTONE_ASSETS = ASSETS + ["Ulta Beauty"]

BASE_WEIGHTS = np.array([
    0.00,
    0.20,
    0.25,
    0.55,
    0.00,
])


def proposed_weights(ulta_weight=0.05):

    if not np.isfinite(ulta_weight):
        raise ValueError("Allocation must be finite.")

    if not 0 <= ulta_weight <= BASE_WEIGHTS[3]:
        raise ValueError("Invalid Ulta allocation.")

    weights = BASE_WEIGHTS.copy()

    # Fund Ulta by reducing global equity.
    weights[3] -= ulta_weight
    weights[4] = ulta_weight

    if not np.isclose(weights.sum(), 1.0):
        raise ValueError("Weights must sum to 100%.")

    if np.any(weights < 0):
        raise ValueError("Negative weights are not allowed.")

    return weights


def evaluate_proposed_portfolio(
    ulta_weight=0.05,
    ulta_return=None,
    ulta_volatility=None,
    ulta_correlations=None,
    ulta_liquid=None,
    indirect_ulta_weight=None,
):

    weights = proposed_weights(ulta_weight)

    failures = []
    unresolved = []

    reserve = float(weights[0] + weights[1])

    if reserve < RESERVE_MINIMUM:
        failures.append("Reserve minimum")

    if ulta_weight > ISSUER_LIMIT:
        failures.append("Direct issuer concentration")

    # Indirect exposure is measured as a percentage
    # of the entire proposed portfolio.
    total_issuer_exposure = None

    if indirect_ulta_weight is None:
        unresolved.append("Indirect Ulta exposure unknown")
    else:
        if not np.isfinite(indirect_ulta_weight):
            raise ValueError("Invalid indirect exposure.")

        if not 0 <= indirect_ulta_weight <= weights[3]:
            raise ValueError("Invalid indirect exposure.")

        total_issuer_exposure = (
            ulta_weight + indirect_ulta_weight
        )

        if total_issuer_exposure > ISSUER_LIMIT:
            failures.append("Aggregate issuer concentration")

    # All four original assets meet the five-day
    # liquidity requirement under Project 2 assumptions.
    liquid = float(weights[:4].sum())

    if ulta_liquid is True:
        liquid += ulta_weight

    elif ulta_liquid is None and ulta_weight > 0:
        unresolved.append("Ulta liquidity not validated")

    if liquid < MINIMUM_LIQUID_SHARE - 1e-10:
        if ulta_liquid is False:
            failures.append("Five-day liquidity")
        else:
            unresolved.append(
                "Five-day liquidity cannot be confirmed"
            )

    expected_return = None
    volatility = None

    if ulta_weight == 0:

        covariance = build_covariance_matrix(
            CORRELATIONS,
            VOLATILITIES,
        )

        expected_return = portfolio_return(
            weights[:4],
            EXPECTED_RETURNS,
        )

        volatility = portfolio_volatility(
            weights[:4],
            covariance,
        )

    elif any(
        value is None
        for value in [
            ulta_return,
            ulta_volatility,
            ulta_correlations,
        ]
    ):

        unresolved.append(
            "Ulta return, volatility or correlations missing"
        )

    else:

        returns = np.append(
            EXPECTED_RETURNS,
            ulta_return,
        )

        vols = np.append(
            VOLATILITIES,
            ulta_volatility,
        )

        correlations = np.asarray(
            ulta_correlations,
            dtype=float,
        )

        if correlations.shape != (4,):
            raise ValueError(
                "Four Ulta correlations are required."
            )

        corr = np.eye(5)

        corr[:4, :4] = CORRELATIONS
        corr[:4, 4] = correlations
        corr[4, :4] = correlations

        validate_inputs(
            returns,
            vols,
            corr,
        )

        covariance = build_covariance_matrix(
            corr,
            vols,
        )

        expected_return = portfolio_return(
            weights,
            returns,
        )

        volatility = portfolio_volatility(
            weights,
            covariance,
        )

    if expected_return is not None:
        if expected_return < OBJECTIVE_RETURN - 1e-10:
            failures.append("Return objective")

    if failures:
        verdict = "FAIL"

    elif unresolved:
        verdict = "NOT VALIDATED"

    else:
        verdict = "PASS CHECKABLE RULES"

    return {
        "assets": CAPSTONE_ASSETS,
        "weights": weights.tolist(),
        "expected_return": expected_return,
        "volatility": volatility,
        "reserve_weight": reserve,
        "confirmed_liquid_weight": liquid,
        "direct_ulta_weight": ulta_weight,
        "total_issuer_exposure": total_issuer_exposure,
        "failed_rules": failures,
        "unresolved_items": unresolved,
        "mandate_verdict": verdict,
        "loss_rule_status": "Requires CIO clarification",
        "transaction_cost_status": "Not validated",
    }


if __name__ == "__main__":

    result = evaluate_proposed_portfolio()

    print("CAPSTONE PROPOSED PORTFOLIO")
    print("=" * 45)

    for asset, weight in zip(
        result["assets"],
        result["weights"],
    ):
        print(f"{asset}: {weight:.2%}")

    print("\nExpected return:", result["expected_return"])
    print("Volatility:", result["volatility"])

    print(
        f"Reserve allocation: "
        f"{result['reserve_weight']:.2%}"
    )

    print(
        f"Confirmed liquid allocation: "
        f"{result['confirmed_liquid_weight']:.2%}"
    )

    print("\nMandate verdict:", result["mandate_verdict"])

    print("\nFailed rules:", result["failed_rules"])

    print("\nUnresolved items:")

    for item in result["unresolved_items"]:
        print("-", item)
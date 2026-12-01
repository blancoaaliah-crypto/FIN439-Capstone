
"""
FIN 43900 — Integrated Financial Analysis Capstone

Reuses Project 1 corporate valuation and Project 2
portfolio analysis for Meridian Foundation.

Integrates proposed portfolio calculations and Purdue
GenAI Studio financial risk assessment.

AI-assisted development: Codex/ChatGPT.
Educational use only — not investment advice.
"""

import math
import json
import numpy as np

from pathlib import Path
from ai_analysis import validate_response, build_prompt

from project1_ulta import (
    BASE,
    MARKET_PRICE,
    MARKET_DATE,
    model,
    dcf,
    scenario_book,
)

from project2_portfolio import (
    ISSUER_LIMIT,
    OBJECTIVE_RETURN,
    check_mandate,
)

from evaluate_capstone_portfolio import (
    evaluate_capstone,
)

ROOT = Path(__file__).resolve().parent

MARGIN_OF_SAFETY = 0.15

BASE_WEIGHTS = np.array([
    0.00,
    0.20,
    0.25,
    0.55,
])


# ==================================================
# 1. CORPORATE FINANCE ANALYSIS
# ==================================================

def corporate_analysis(market_price=MARKET_PRICE):

    if not math.isfinite(market_price) or market_price <= 0:
        raise ValueError(
            "Market price must be positive and finite."
        )

    forecasts = model(BASE)
    valuation = dcf(forecasts, BASE)

    intrinsic_value = valuation["value_per_share"]

    if not math.isfinite(intrinsic_value) or intrinsic_value <= 0:
        raise ValueError("Invalid intrinsic value.")

    scenarios = {
        name: result[2]["value_per_share"]
        for name, result in scenario_book().items()
    }

    implied_upside = intrinsic_value / market_price - 1

    margin_of_safety = 1 - market_price / intrinsic_value

    maximum_entry_price = (
        intrinsic_value * (1 - MARGIN_OF_SAFETY)
    )

    eligible = market_price <= maximum_entry_price

    return {
        "market_price": market_price,
        "reference_date": MARKET_DATE,
        "intrinsic_value": intrinsic_value,
        "implied_upside": implied_upside,
        "margin_of_safety": margin_of_safety,
        "maximum_entry_price": maximum_entry_price,
        "valuation_eligible": eligible,
        "scenarios": scenarios,
    }


# ==================================================
# 2. AI FINANCIAL RISK ASSESSMENT
# ==================================================

def load_ai_assessment():

    ai_file = ROOT / "outputs" / "ai_ulta_disclosure.json"

    disclosure_file = ROOT / "data" / "ulta_disclosure.txt"

    try:

        saved_result = json.loads(
            ai_file.read_text(encoding="utf-8")
        )

        disclosure = disclosure_file.read_text(
            encoding="utf-8"
        )

        if saved_result.get("prompt") != build_prompt(disclosure):
            raise ValueError(
                "Saved AI prompt does not match current input."
            )

        result = validate_response(
            saved_result["raw_output"],
            disclosure,
            saved_result.get("model", "unknown"),
        )

        analysis = result.get("analysis", {})

        if not isinstance(analysis, dict):
            analysis = {}

        return {
            "available": True,
            "valid": result["valid"],
            "errors": result["errors"],
            "model": result.get("model", "unknown"),
            "risk_category": analysis.get(
                "risk_category", "unknown"
            ),
            "risk_level": analysis.get(
                "risk_level", "INSUFFICIENT"
            ),
            "evidence": analysis.get("evidence", ""),
            "financial_impact": analysis.get(
                "financial_impact", ""
            ),
            "review_required": result["review_required"],
            "source_file": "data/ulta_disclosure.txt",
            "execution_time_utc": saved_result.get(
                "execution_time_utc", "unknown"
            ),
        }

    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
    ) as error:

        return {
            "available": False,
            "valid": False,
            "errors": [str(error)],
            "model": "unavailable",
            "risk_category": "unknown",
            "risk_level": "INSUFFICIENT",
            "evidence": "",
            "financial_impact": (
                "AI assessment unavailable or invalid."
            ),
            "review_required": True,
            "source_file": "data/ulta_disclosure.txt",
            "execution_time_utc": "unknown",
        }


def ai_decision_gate(ai_assessment):

    reasons = []

    if not ai_assessment["available"]:

        reasons.append(
            "AI assessment unavailable"
        )

    elif not ai_assessment["valid"]:

        reasons.append(
            "AI assessment failed validation"
        )

    elif (
        ai_assessment["review_required"]
        or ai_assessment["risk_level"] != "LOW"
    ):

        reasons.append(
            "AI financial risk requires human review"
        )

    return {
        "passed": len(reasons) == 0,
        "reasons": reasons,
    }


# ==================================================
# 3. INTEGRATED INVESTMENT ANALYSIS
# ==================================================

def investment_analysis(
    corporate,
    proposed_weight=0.05,
    ai_assessment=None,
):

    if not math.isfinite(proposed_weight):
        raise ValueError("Allocation must be finite.")

    if not 0 <= proposed_weight <= BASE_WEIGHTS[3]:
        raise ValueError("Invalid proposed allocation.")

    if ai_assessment is None:
        ai_assessment = load_ai_assessment()

    evaluation = evaluate_capstone(
        ulta_weight=proposed_weight
    )

    proposed = evaluation["proposed_portfolio"]

    baseline_return = evaluation[
        "baseline_expected_return"
    ]

    baseline_volatility = evaluation[
        "baseline_volatility"
    ]

    baseline_mandate = check_mandate(
        BASE_WEIGHTS,
        baseline_return,
    )

    financial_failures = list(
        proposed["failed_rules"]
    )

    unresolved_items = list(
        proposed["unresolved_items"]
    )

    # Corporate valuation is a material input
    # to the investment eligibility decision.

    if proposed_weight > 0:

        if not corporate["valuation_eligible"]:

            financial_failures.append(
                "Corporate valuation eligibility"
            )

    financial_rules_passed = (
        len(financial_failures) == 0
    )

    financial_validation_complete = (
        financial_rules_passed
        and len(unresolved_items) == 0
    )

    # Original Project 2 limitations remain open.

    governance_limitations = [
        "Calendar-year loss rule requires CIO clarification",
        "Transaction costs not validated",
    ]

    ai_gate = ai_decision_gate(ai_assessment)

    failed_rules = financial_failures.copy()

    if proposed_weight > 0:
        failed_rules.extend(ai_gate["reasons"])

    approved_weight = 0.0

    # Decision hierarchy:
    # Hard mandate breaches take priority.
    # AI review can block progression to further
    # investment due diligence.
    # Unresolved evidence prevents capital approval.

    if (
        "Direct issuer concentration"
        in financial_failures
        or "Aggregate issuer concentration"
        in financial_failures
    ):

        action = (
            "Reject proposed Ulta allocation; "
            "issuer concentration limit exceeded"
        )

        system_recommendation = "REJECT"

        next_step = (
            "Reduce proposed issuer exposure."
        )

    elif proposed_weight == 0:

        action = (
            "Maintain existing allocation for review"
        )

        system_recommendation = "DEFER"

        next_step = (
            "Resolve outstanding portfolio governance issues."
        )

    elif not financial_rules_passed:

        action = "Do not add Ulta at this time"

        system_recommendation = "DEFER"

        next_step = (
            "Resolve failed financial eligibility rules "
            "before reconsidering the investment."
        )

    elif not ai_gate["passed"]:

        action = (
            "Do not add Ulta pending AI financial risk review"
        )

        system_recommendation = "DEFER"

        next_step = (
            "Review operating margin and cash-flow risks "
            "before progressing to investment due diligence."
        )

    else:

        action = (
            "Do not allocate capital yet; "
            "advance proposal to further due diligence"
        )

        system_recommendation = "REVISE"

        next_step = (
            "Resolve remaining financial evidence and "
            "governance requirements before approval."
        )

    return {
        "baseline_expected_return": baseline_return,
        "baseline_volatility": baseline_volatility,

        # Preserve original dashboard fields.
        "reserve_weight":
            baseline_mandate["reserve_weight"],
        "liquid_weight":
            baseline_mandate["liquid_weight"],

        # New proposed portfolio fields.
        "proposed_expected_return":
            proposed["expected_return"],
        "proposed_volatility":
            proposed["volatility"],
        "proposed_reserve_weight":
            proposed["reserve_weight"],
        "proposed_liquid_weight":
            proposed["confirmed_liquid_weight"],
        "proposed_assets":
            proposed["assets"],
        "proposed_weights":
            proposed["weights"],
        "proposed_mandate_verdict":
            proposed["mandate_verdict"],

        "return_change":
            evaluation["return_change"],
        "volatility_change":
            evaluation["volatility_change"],

        "ulta_expected_return_assumption":
            evaluation["ulta_expected_return_assumption"],
        "ulta_historical_return":
            evaluation["ulta_historical_return"],
        "ulta_historical_volatility":
            evaluation["ulta_historical_volatility"],
        "minimum_ulta_return":
            evaluation["minimum_ulta_return"],

        "data_hash_verified":
            evaluation["data_hash_verified"],
        "price_reconciliation":
            evaluation["price_reconciliation"],

        "return_objective": OBJECTIVE_RETURN,
        "proposed_ulta_weight": proposed_weight,
        "approved_ulta_weight": approved_weight,
        "issuer_limit": ISSUER_LIMIT,

        "financial_rules_passed":
            financial_rules_passed,
        "financial_validation_complete":
            financial_validation_complete,
        "financial_failures":
            financial_failures,
        "unresolved_items":
            unresolved_items,
        "governance_limitations":
            governance_limitations,

        "ai_gate_passed": ai_gate["passed"],
        "ai_gate_reasons": ai_gate["reasons"],

        "failed_rules": failed_rules,
        "action": action,
        "system_recommendation":
            system_recommendation,
        "next_step": next_step,
    }


# ==================================================
# 4. COMPLETE INTEGRATED DECISION
# ==================================================

def integrated_decision(
    market_price=MARKET_PRICE,
    proposed_weight=0.05,
):

    corporate = corporate_analysis(market_price)

    ai_assessment = load_ai_assessment()

    investment = investment_analysis(
        corporate,
        proposed_weight,
        ai_assessment,
    )

    return {
        "corporate": corporate,
        "investment": investment,
        "ai_assessment": ai_assessment,
    }


# ==================================================
# 5. TERMINAL VERIFICATION
# ==================================================

if __name__ == "__main__":

    result = integrated_decision()

    corporate = result["corporate"]
    investment = result["investment"]
    ai = result["ai_assessment"]

    print("INTEGRATED FINANCIAL ANALYSIS")
    print("=" * 50)

    print("\nCORPORATE ANALYSIS")

    print(
        f"Market price: "
        f"${corporate['market_price']:.2f}"
    )

    print(
        f"Intrinsic value: "
        f"${corporate['intrinsic_value']:.2f}"
    )

    print(
        f"Implied upside: "
        f"{corporate['implied_upside']:.2%}"
    )

    print(
        f"Maximum entry price: "
        f"${corporate['maximum_entry_price']:.2f}"
    )

    print(
        "Valuation eligible:",
        corporate["valuation_eligible"],
    )

    print("\nBASELINE PORTFOLIO")

    print(
        f"Expected return: "
        f"{investment['baseline_expected_return']:.2%}"
    )

    print(
        f"Volatility: "
        f"{investment['baseline_volatility']:.2%}"
    )

    print("\nPROPOSED PORTFOLIO")

    for asset, weight in zip(
        investment["proposed_assets"],
        investment["proposed_weights"],
    ):
        print(f"{asset}: {weight:.2%}")

    print(
        f"Illustrative expected return: "
        f"{investment['proposed_expected_return']:.2%}"
    )

    print(
        f"Estimated volatility: "
        f"{investment['proposed_volatility']:.2%}"
    )

    print(
        f"Reserve allocation: "
        f"{investment['proposed_reserve_weight']:.2%}"
    )

    print(
        f"Confirmed liquidity: "
        f"{investment['proposed_liquid_weight']:.2%}"
    )

    print(
        f"Approved Ulta allocation: "
        f"{investment['approved_ulta_weight']:.2%}"
    )

    print(
        "Proposed mandate verdict:",
        investment["proposed_mandate_verdict"],
    )

    print("\nDATA VALIDATION")

    print(
        "Dataset hash verified:",
        investment["data_hash_verified"],
    )

    print(
        "Original price reconciliation:",
        investment["price_reconciliation"],
    )

    print("\nAI FINANCIAL RISK ASSESSMENT")

    print("Model:", ai["model"])
    print("Available:", ai["available"])
    print("Validation passed:", ai["valid"])
    print("Risk category:", ai["risk_category"])
    print("Risk severity:", ai["risk_level"])
    print("Human review required:", ai["review_required"])
    print("Financial impact:", ai["financial_impact"])

    print("\nDECISION GATES")

    print(
        "Financial rules passed:",
        investment["financial_rules_passed"],
    )

    print(
        "Financial validation complete:",
        investment["financial_validation_complete"],
    )

    print(
        "AI gate passed:",
        investment["ai_gate_passed"],
    )

    print("\nFAILED RULES")

    for rule in investment["failed_rules"]:
        print("-", rule)

    print("\nUNRESOLVED FINANCIAL ITEMS")

    for item in investment["unresolved_items"]:
        print("-", item)

    print("\nGOVERNANCE LIMITATIONS")

    for item in investment["governance_limitations"]:
        print("-", item)

    print("\nCOMMITTEE DECISION")

    print("Action:", investment["action"])

    print(
        "System:",
        investment["system_recommendation"],
    )

    print(
        "Next step:",
        investment["next_step"],
    )
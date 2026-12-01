
"""
FIN 43900 — Capstone Formal Validation

Tests financial calculations, data integrity,
cross-component consistency and AI decision behavior.

AI-assisted development: ChatGPT.
Educational use only — not investment advice.

The locked changed-input test is intentionally excluded.
"""

from pathlib import Path
from datetime import datetime, timezone
import json
import math
import numpy as np

from integration import (
    corporate_analysis,
    investment_analysis,
    integrated_decision,
    load_ai_assessment,
    ai_decision_gate,
    MARKET_PRICE,
    MARGIN_OF_SAFETY,
)

ROOT = Path(__file__).resolve().parent

OUTPUT = (
    ROOT / "outputs" / "capstone_validation_results.json"
)

RESULTS = []


# ==================================================
# 1. VALIDATION HELPERS
# ==================================================

def record_test(name, condition, details):

    passed = bool(condition)

    result = {
        "test": name,
        "status": "PASS" if passed else "FAIL",
        "details": details,
    }

    RESULTS.append(result)

    print(f"[{result['status']}] {name}")
    print(f"    {details}")


def approximately_equal(actual, expected, tolerance):

    return math.isclose(
        actual,
        expected,
        abs_tol=tolerance,
        rel_tol=0,
    )


def expect_value_error(function, *args):

    try:
        function(*args)
    except ValueError:
        return True

    return False


# ==================================================
# 2. BASELINE FINANCIAL VALIDATION
# ==================================================

def test_baseline():

    print("\nBASELINE FINANCIAL VALIDATION")
    print("-" * 50)

    result = integrated_decision()

    corporate = result["corporate"]
    investment = result["investment"]

    record_test(
        "Corporate intrinsic value",
        approximately_equal(
            corporate["intrinsic_value"],
            393.71,
            0.01,
        ),
        f"Actual: ${corporate['intrinsic_value']:.2f}; "
        "Project 1 reference: $393.71",
    )

    expected_entry = (
        corporate["intrinsic_value"]
        * (1 - MARGIN_OF_SAFETY)
    )

    record_test(
        "Maximum entry price calculation",
        approximately_equal(
            corporate["maximum_entry_price"],
            expected_entry,
            0.000001,
        ),
        f"Maximum entry price: ${expected_entry:.2f}",
    )

    record_test(
        "Implied upside calculation",
        approximately_equal(
            corporate["implied_upside"],
            corporate["intrinsic_value"]
            / corporate["market_price"] - 1,
            0.000001,
        ),
        f"Implied upside: "
        f"{corporate['implied_upside']:.2%}",
    )

    record_test(
        "Baseline expected return",
        approximately_equal(
            investment["baseline_expected_return"],
            0.0651,
            0.00005,
        ),
        f"Actual: "
        f"{investment['baseline_expected_return']:.2%}",
    )

    record_test(
        "Baseline portfolio volatility",
        approximately_equal(
            investment["baseline_volatility"],
            0.0944,
            0.0001,
        ),
        f"Actual: "
        f"{investment['baseline_volatility']:.2%}",
    )

    record_test(
        "Proposed portfolio expected return",
        approximately_equal(
            investment["proposed_expected_return"],
            0.0651,
            0.00005,
        ),
        f"Illustrative return: "
        f"{investment['proposed_expected_return']:.2%}",
    )

    record_test(
        "Proposed portfolio volatility",
        approximately_equal(
            investment["proposed_volatility"],
            0.0965,
            0.0001,
        ),
        f"Estimated volatility: "
        f"{investment['proposed_volatility']:.2%}",
    )

    return result


# ==================================================
# 3. DATA INTEGRITY VALIDATION
# ==================================================

def test_data_integrity(result):

    print("\nDATA INTEGRITY VALIDATION")
    print("-" * 50)

    investment = result["investment"]

    reconciliation = investment["price_reconciliation"]

    record_test(
        "Historical dataset hash",
        investment["data_hash_verified"],
        "Current dataset matches recorded SHA-256 hash.",
    )

    record_test(
        "Original Project 2 price reconciliation",
        reconciliation["monthly_returns_match"],
        f"Maximum monthly return difference: "
        f"{reconciliation['maximum_monthly_return_difference']:.8f}",
    )

    record_test(
        "Reconciliation tolerance",
        reconciliation[
            "maximum_monthly_return_difference"
        ] <= reconciliation["tolerance"],
        f"Tolerance: {reconciliation['tolerance']}",
    )


# ==================================================
# 4. PORTFOLIO VALIDATION
# ==================================================

def test_portfolio(result):

    print("\nPORTFOLIO VALIDATION")
    print("-" * 50)

    investment = result["investment"]

    weights = np.asarray(
        investment["proposed_weights"],
        dtype=float,
    )

    record_test(
        "Portfolio weights sum to 100%",
        np.isclose(weights.sum(), 1.0),
        f"Total allocation: {weights.sum():.2%}",
    )

    record_test(
        "No negative portfolio weights",
        np.all(weights >= 0),
        "All proposed allocations must be nonnegative.",
    )

    record_test(
        "Allocation transfer consistency",
        np.allclose(
            weights,
            [0.00, 0.20, 0.25, 0.50, 0.05],
        ),
        "5% transferred from global equity to Ulta.",
    )

    record_test(
        "Reserve allocation",
        approximately_equal(
            investment["proposed_reserve_weight"],
            0.20,
            0.000001,
        ),
        f"Reserve: "
        f"{investment['proposed_reserve_weight']:.2%}",
    )

    record_test(
        "Conservative liquidity calculation",
        approximately_equal(
            investment["proposed_liquid_weight"],
            0.95,
            0.000001,
        ),
        "Ulta excluded from confirmed liquidity; "
        "other holdings retain Project 2 assumptions.",
    )

    record_test(
        "Unresolved evidence prevents approval",
        investment["approved_ulta_weight"] == 0
        and not investment[
            "financial_validation_complete"
        ],
        "No direct Ulta capital allocation authorized.",
    )


# ==================================================
# 5. CROSS-COMPONENT CONTRADICTION
# ==================================================

def test_cross_component(result):

    print("\nCROSS-COMPONENT VALIDATION")
    print("-" * 50)

    corporate = result["corporate"]
    investment = result["investment"]

    numerical_screen_passes = (
        investment["proposed_expected_return"]
        >= investment["return_objective"]
        and investment["proposed_reserve_weight"] >= 0.03
        and investment["proposed_liquid_weight"] >= 0.90
        and investment["proposed_ulta_weight"]
        <= investment["issuer_limit"]
    )

    record_test(
        "Portfolio screening passes numerical thresholds",
        numerical_screen_passes,
        "Return, reserve, liquidity and direct "
        "issuer screening thresholds are satisfied.",
    )

    record_test(
        "Corporate valuation contradicts portfolio screen",
        numerical_screen_passes
        and not corporate["valuation_eligible"],
        "Portfolio screening is favorable, but Ulta "
        "fails the corporate margin-of-safety policy.",
    )

    record_test(
        "Corporate failure reaches investment engine",
        "Corporate valuation eligibility"
        in investment["financial_failures"],
        "Corporate valuation failure is transferred "
        "to the investment decision.",
    )

    record_test(
        "Contradiction prevents capital allocation",
        investment["approved_ulta_weight"] == 0
        and investment["system_recommendation"] == "DEFER",
        "Integrated system defers the proposed allocation.",
    )


# ==================================================
# 6. AI DECISION GATE VALIDATION
# ==================================================

def test_ai_gate():

    print("\nAI DECISION GATE VALIDATION")
    print("-" * 50)

    actual_ai = load_ai_assessment()

    record_test(
        "Saved AI assessment available",
        actual_ai["available"],
        "Saved Purdue GenAI Studio response is available.",
    )

    record_test(
        "Saved AI response revalidation",
        actual_ai["valid"],
        "Saved response is revalidated against "
        "the current disclosure and prompt.",
    )

    actual_gate = ai_decision_gate(actual_ai)

    record_test(
        "Actual AI assessment requires review",
        not actual_gate["passed"]
        and actual_ai["review_required"],
        f"Recorded severity: {actual_ai['risk_level']}",
    )

    # Synthetic negative controls.
    # These are not new GenAI Studio outputs.

    unavailable = {
        "available": False,
        "valid": False,
        "risk_level": "INSUFFICIENT",
        "review_required": True,
    }

    invalid = {
        "available": True,
        "valid": False,
        "risk_level": "LOW",
        "review_required": False,
    }

    inconsistent = {
        "available": True,
        "valid": True,
        "risk_level": "MODERATE",
        "review_required": False,
    }

    record_test(
        "Unavailable AI fails closed",
        not ai_decision_gate(unavailable)["passed"],
        "Missing AI evidence cannot grant clearance.",
    )

    record_test(
        "Invalid AI fails closed",
        not ai_decision_gate(invalid)["passed"],
        "Invalid response cannot grant clearance.",
    )

    record_test(
        "Moderate risk without review is blocked",
        not ai_decision_gate(inconsistent)["passed"],
        "Decision gate rejects inconsistent clearance.",
    )


# ==================================================
# 7. CONTROLLED LOAD-BEARING AI TEST
# ==================================================

def test_load_bearing_ai():

    print("\nLOAD-BEARING AI VALIDATION")
    print("-" * 50)

    # Synthetic eligible corporate interface.
    # No changed market-price scenario is executed.
    # This isolates the investment decision engine.

    corporate_fixture = {
        "valuation_eligible": True,
    }

    actual_ai = load_ai_assessment()

    # Synthetic low-risk control.
    # Not a genuine AI output or investment approval.

    low_risk_control = {
        "available": True,
        "valid": True,
        "risk_level": "LOW",
        "review_required": False,
    }

    with_actual_ai = investment_analysis(
        corporate_fixture,
        proposed_weight=0.05,
        ai_assessment=actual_ai,
    )

    with_control_ai = investment_analysis(
        corporate_fixture,
        proposed_weight=0.05,
        ai_assessment=low_risk_control,
    )

    record_test(
        "Financial screening held constant",
        with_actual_ai["financial_rules_passed"]
        and with_control_ai["financial_rules_passed"]
        and with_actual_ai["financial_failures"]
        == with_control_ai["financial_failures"]
        and with_actual_ai["unresolved_items"]
        == with_control_ai["unresolved_items"]
        and np.allclose(
            with_actual_ai["proposed_weights"],
            with_control_ai["proposed_weights"],
        )
        and approximately_equal(
            with_actual_ai["proposed_expected_return"],
            with_control_ai["proposed_expected_return"],
            0.000001,
        )
        and approximately_equal(
            with_actual_ai["proposed_volatility"],
            with_control_ai["proposed_volatility"],
            0.000001,
        ),
        "Same financial screening, allocation "
        "and portfolio assumptions in both cases.",
    )

    record_test(
        "Actual AI evidence blocks progression",
        actual_ai["available"]
        and actual_ai["valid"]
        and actual_ai["review_required"]
        and not with_actual_ai["ai_gate_passed"]
        and with_actual_ai["system_recommendation"]
        == "DEFER",
        f"Actual AI recommendation: "
        f"{with_actual_ai['system_recommendation']}",
    )

    record_test(
        "Synthetic low-risk control changes recommendation",
        with_control_ai["ai_gate_passed"]
        and with_control_ai["system_recommendation"]
        == "REVISE",
        f"Control recommendation: "
        f"{with_control_ai['system_recommendation']}",
    )

    record_test(
        "AI changes decision progression",
        with_actual_ai["system_recommendation"]
        != with_control_ai["system_recommendation"],
        "AI risk review changes the system's "
        "recommendation under identical financial inputs.",
    )

    record_test(
        "AI clearance does not authorize capital",
        with_actual_ai["approved_ulta_weight"] == 0
        and with_control_ai["approved_ulta_weight"] == 0,
        "Unresolved evidence and governance "
        "requirements prevent capital approval.",
    )

    return {
        "test_type": "Controlled synthetic interface test",
        "actual_ai_risk_level": actual_ai["risk_level"],
        "actual_ai_recommendation":
            with_actual_ai["system_recommendation"],
        "synthetic_control_recommendation":
            with_control_ai["system_recommendation"],
        "actual_ai_next_step":
            with_actual_ai["next_step"],
        "synthetic_control_next_step":
            with_control_ai["next_step"],
        "actual_ai_approved_weight":
            with_actual_ai["approved_ulta_weight"],
        "control_approved_weight":
            with_control_ai["approved_ulta_weight"],
        "limitation": (
            "Synthetic corporate eligibility and "
            "low-risk AI control isolate decision logic. "
            "They do not represent validated real-world "
            "investment conditions."
        ),
    }


# ==================================================
# 8. INVALID INPUT VALIDATION
# ==================================================

def test_invalid_inputs():

    print("\nINVALID INPUT VALIDATION")
    print("-" * 50)

    record_test(
        "Zero market price rejected",
        expect_value_error(corporate_analysis, 0),
        "Market price must be positive.",
    )

    record_test(
        "Negative market price rejected",
        expect_value_error(corporate_analysis, -1),
        "Negative prices are invalid.",
    )

    record_test(
        "Nonfinite market price rejected",
        expect_value_error(
            corporate_analysis,
            float("nan"),
        ),
        "NaN market price is invalid.",
    )

    corporate = corporate_analysis(MARKET_PRICE)

    record_test(
        "Negative allocation rejected",
        expect_value_error(
            investment_analysis,
            corporate,
            -0.01,
        ),
        "Negative allocations are invalid.",
    )

    record_test(
        "Allocation exceeding available equity rejected",
        expect_value_error(
            investment_analysis,
            corporate,
            0.60,
        ),
        "Cannot transfer more than the existing "
        "55% global equity allocation.",
    )


# ==================================================
# 9. LOCKED CHANGED-INPUT EVIDENCE
# ==================================================

def validate_locked_evidence():

    locked_path = (
        ROOT / "outputs" / "locked_changed_input.json"
    )

    if not locked_path.exists():
        return {
            "status": "PENDING",
            "details": "Saved changed-input evidence not found.",
            "checks": {},
        }

    try:
        evidence = json.loads(
            locked_path.read_text(encoding="utf-8")
        )

        baseline = evidence["baseline"]
        changed = evidence["changed"]

        base_c = baseline["corporate"]
        changed_c = changed["corporate"]

        base_i = baseline["investment"]
        changed_i = changed["investment"]

        base_ai = baseline["ai_assessment"]
        changed_ai = changed["ai_assessment"]

        prediction_time = datetime.fromisoformat(
            evidence["prediction_commit_timestamp"]
        )

        execution_time = datetime.fromisoformat(
            evidence["execution_time_utc"]
        )

        checks = {
            "Prediction checkpoint matches": (
                evidence["prediction_commit"]
                == "9e71ca63f0c3aadbc250a0ca8051caddf07517ec"
            ),

            "Recorded checkpoint precedes rerun": (
                prediction_time < execution_time
            ),

            "Original market price matches": (
                approximately_equal(
                    base_c["market_price"],
                    592.94,
                    0.000001,
                )
            ),

            "Changed market price matches": (
                approximately_equal(
                    changed_c["market_price"],
                    300.00,
                    0.000001,
                )
            ),

            "Intrinsic value unchanged": (
                approximately_equal(
                    base_c["intrinsic_value"],
                    changed_c["intrinsic_value"],
                    0.000001,
                )
            ),

            "Implied upside increased": (
                changed_c["implied_upside"]
                > base_c["implied_upside"]
            ),

            "Margin of safety increased": (
                changed_c["margin_of_safety"]
                > base_c["margin_of_safety"]
            ),

            "Corporate eligibility changed": (
                not base_c["valuation_eligible"]
                and changed_c["valuation_eligible"]
            ),

            "Portfolio return unchanged": (
                approximately_equal(
                    base_i["proposed_expected_return"],
                    changed_i["proposed_expected_return"],
                    0.000001,
                )
            ),

            "Portfolio volatility unchanged": (
                approximately_equal(
                    base_i["proposed_volatility"],
                    changed_i["proposed_volatility"],
                    0.000001,
                )
            ),

            "Proposed allocation held constant": (
                base_i["proposed_ulta_weight"]
                == changed_i["proposed_ulta_weight"]
                == 0.05
            ),

            "Portfolio weights held constant": (
                np.allclose(
                    base_i["proposed_weights"],
                    changed_i["proposed_weights"],
                )
            ),

            "AI assessment held constant": (
                base_ai == changed_ai
            ),

            "AI risk clearance remains blocked": (
                not base_i["ai_gate_passed"]
                and not changed_i["ai_gate_passed"]
            ),

            "No capital allocation authorized": (
                base_i["approved_ulta_weight"] == 0
                and changed_i["approved_ulta_weight"] == 0
            ),

            "System recommendation remains DEFER": (
                base_i["system_recommendation"]
                == changed_i["system_recommendation"]
                == "DEFER"
            ),

            "Investment action changed": (
                base_i["action"] != changed_i["action"]
            ),

            "Corporate failure resolved": (
                "Corporate valuation eligibility"
                in base_i["financial_failures"]
                and "Corporate valuation eligibility"
                not in changed_i["financial_failures"]
            ),
        }

        checks = {
            name: bool(passed)
            for name, passed in checks.items()
        }

        passed = sum(checks.values())
        failed = len(checks) - passed

        return {
            "status": (
                "COMPLETED"
                if failed == 0
                else "REVIEW REQUIRED"
            ),

            "evidence_file": (
                "outputs/locked_changed_input.json"
            ),

            "prediction_commit":
                evidence["prediction_commit"],

            "prediction_commit_timestamp":
                evidence["prediction_commit_timestamp"],

            "execution_time_utc":
                evidence["execution_time_utc"],

            "execution_type":
                evidence["execution_type"],

            "total_checks": len(checks),
            "passed": passed,
            "failed": failed,
            "checks": checks,

            "details": (
                "Saved changed-input evidence checked "
                "separately from formal validation tests."
            ),

            "limitation": (
                "Checks verify saved evidence consistency "
                "and recorded timestamp ordering. They do "
                "not independently authenticate GitHub "
                "history or establish prediction authorship."
            ),
        }

    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        ArithmeticError,
    ) as error:

        return {
            "status": "REVIEW REQUIRED",
            "details": str(error),
            "checks": {},
        }


# ==================================================
# 10. EXECUTE AND SAVE VALIDATION RESULTS
# ==================================================

def run_validation():

    RESULTS.clear()

    print("=" * 55)
    print("FIN 43900 — CAPSTONE FORMAL VALIDATION")
    print("=" * 55)

    baseline = test_baseline()

    test_data_integrity(baseline)
    test_portfolio(baseline)
    test_cross_component(baseline)
    test_ai_gate()

    ai_comparison = test_load_bearing_ai()

    test_invalid_inputs()

    passed = sum(
        item["status"] == "PASS"
        for item in RESULTS
    )

    failed = len(RESULTS) - passed

    # Separate evidence review.
    # Does not execute or overwrite the locked scenario.
    # Does not change the original 36-test count.

    locked_evidence = validate_locked_evidence()

    report = {
        "execution_time_utc": datetime.now(
            timezone.utc
        ).isoformat(),

        "total_tests": len(RESULTS),
        "passed": passed,
        "failed": failed,

        "overall_status":
            "PASS" if failed == 0 else "FAIL",

        "tests": RESULTS,

        "load_bearing_ai_comparison":
            ai_comparison,

        "locked_changed_input_status":
            locked_evidence["status"],

        "locked_changed_input_evidence":
            locked_evidence,

        "limitations": [
            "Tests verify selected calculations "
            "and decision behavior.",

            "Passing tests do not establish full "
            "investment mandate compliance.",

            "AI controls are synthetic and explicitly labeled.",

            "Independent SEC source reconciliation "
            "is documented separately and is not "
            "established by these automated tests.",

            "Locked changed-input evidence checks "
            "remain separate from formal validation.",

            "Saved evidence checks do not independently "
            "authenticate prediction authorship or "
            "remote GitHub history.",
        ],
    }

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    OUTPUT.write_text(
        json.dumps(
            report,
            indent=2,
            allow_nan=False,
        ),
        encoding="utf-8",
    )

    print("\n" + "=" * 55)
    print("VALIDATION SUMMARY")
    print("=" * 55)

    print(f"Total tests: {len(RESULTS)}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Overall status: {report['overall_status']}")

    print("\nLOCKED CHANGED-INPUT EVIDENCE")
    print("-" * 50)

    for name, passed_check in (
        locked_evidence["checks"].items()
    ):
        check_status = (
            "PASS" if passed_check else "FAIL"
        )

        print(f"[{check_status}] {name}")

    print(
        "\nLocked changed-input test: "
        f"{locked_evidence['status']}"
    )

    if "total_checks" in locked_evidence:

        print(
            "Separate evidence checks: "
            f"{locked_evidence['passed']}/"
            f"{locked_evidence['total_checks']}"
        )

    print(locked_evidence["details"])

    print(
        "\nLocked evidence checks are not included "
        "in the formal validation test count."
    )

    print(f"\nResults saved to:\n{OUTPUT}")

    return report


if __name__ == "__main__":

    report = run_validation()

    if report["failed"] > 0:
        raise SystemExit(1)

    if (
        report["locked_changed_input_status"]
        == "REVIEW REQUIRED"
    ):
        raise SystemExit(1)
"""
FIN 43900 — Integrated Financial Analysis System
Meridian Foundation and Ulta Beauty

AI-assisted development: Codex/ChatGPT.
Educational use only — not investment advice.
"""

import json
from pathlib import Path

import streamlit as st
import pandas as pd

from integration import (
    integrated_decision,
    BASE_WEIGHTS,
    MARGIN_OF_SAFETY,
)

from project1_ulta import MARKET_PRICE

from project2_portfolio import (
    RESERVE_MINIMUM,
    MINIMUM_LIQUID_SHARE,
)


st.set_page_config(
    page_title="Integrated Financial Analysis",
    page_icon="📊",
    layout="wide",
)


def pct(value):
    if value is None:
        return "Not available"
    return f"{value:.2%}"


def status(condition):
    return "PASS" if condition else "FAIL"


def show_items(items):
    if items:
        for item in items:
            st.write(f"- {item}")
    else:
        st.write("None identified.")


st.title("Integrated Financial Analysis System")

st.subheader("Meridian Foundation | Ulta Beauty")

st.caption(
    "FIN 43900 — Capstone | Investment Committee Decision"
)

st.info(
    "AI disclosure: Codex/ChatGPT assisted with coding, "
    "financial analysis and validation planning. "
    "Purdue GenAI Studio interprets financial disclosures. "
    "The analysis and decision are my own. "
    "Educational use only — not investment advice."
)


# ==================================================
# SIDEBAR — DECISION INPUTS
# ==================================================

st.sidebar.header("Decision Inputs")

market_price = st.sidebar.number_input(
    "Ulta market price ($)",
    min_value=0.01,
    value=float(MARKET_PRICE),
    step=10.0,
)

proposed_weight = st.sidebar.slider(
    "Proposed Ulta allocation (%)",
    min_value=0,
    max_value=15,
    value=5,
    step=1,
) / 100

st.sidebar.caption(
    "Modified prices and allocations are hypothetical "
    "scenario inputs, not refreshed market observations."
)

st.sidebar.divider()

st.sidebar.subheader("Analysis Framework")

st.sidebar.write("Project 1: Corporate valuation")
st.sidebar.write("Project 2: Portfolio analysis")
st.sidebar.write("AI: Financial disclosure interpretation")
st.sidebar.write("Validation: Integrated decision gates")

st.sidebar.caption(
    "The AI assessment uses a saved, revalidated "
    "Purdue GenAI Studio response."
)

st.sidebar.caption(
    "Interactive calculations do not overwrite "
    "saved portfolio evidence."
)


# ==================================================
# INTEGRATED ANALYSIS
# ==================================================

try:

    result = integrated_decision(
        market_price=market_price,
        proposed_weight=proposed_weight,
    )

except (
    OSError,
    ValueError,
    KeyError,
    TypeError,
    ArithmeticError,
) as error:

    st.error(f"Analysis could not be completed: {error}")
    st.warning("No investment approval can be issued.")
    st.stop()


corporate = result["corporate"]
investment = result["investment"]
ai = result["ai_assessment"]

recommendation = investment["system_recommendation"]


# ==================================================
# EXECUTIVE SUMMARY
# ==================================================

st.divider()

s1, s2, s3, s4 = st.columns(4)

s1.metric(
    "Intrinsic Value",
    f"${corporate['intrinsic_value']:.2f}",
)

s2.metric(
    "Proposed Expected Return",
    pct(investment["proposed_expected_return"]),
)

s3.metric(
    "Approved Ulta Allocation",
    pct(investment["approved_ulta_weight"]),
)

s4.metric(
    "System Recommendation",
    recommendation,
)

st.caption(
    "Proposed expected return is illustrative, "
    "not a validated forecast."
)

if recommendation == "REJECT":
    st.error(investment["action"])
elif recommendation == "APPROVE":
    st.success(investment["action"])
else:
    st.warning(investment["action"])

st.divider()

tabs = st.tabs([
    "Corporate Valuation",
    "Portfolio Analysis",
    "AI Risk Assessment",
    "Validation",
    "Committee Decision",
])


# ==================================================
# TAB 1 — CORPORATE VALUATION
# ==================================================

with tabs[0]:

    st.header("Corporate Valuation — Ulta Beauty")

    st.caption(
        f"Original market reference date: "
        f"{corporate['reference_date']}"
    )

    if market_price != float(MARKET_PRICE):

        st.info(
            "The market price has been modified. "
            "This is a hypothetical scenario."
        )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Market Price",
        f"${corporate['market_price']:.2f}",
    )

    c2.metric(
        "Intrinsic Value",
        f"${corporate['intrinsic_value']:.2f}",
    )

    c3.metric(
        "Implied Upside / Downside",
        pct(corporate["implied_upside"]),
    )

    c4.metric(
        "Maximum Entry Price",
        f"${corporate['maximum_entry_price']:.2f}",
    )

    st.metric(
        "Current Margin of Safety",
        pct(corporate["margin_of_safety"]),
    )

    st.subheader("Valuation Scenarios")

    scenario_data = pd.DataFrame(
        list(corporate["scenarios"].items()),
        columns=["Scenario", "Value per Share"],
    )

    st.dataframe(
        scenario_data.round(2),
        hide_index=True,
    )

    st.bar_chart(
        scenario_data.set_index("Scenario")
    )

    st.subheader("Corporate-to-Investment Decision")

    if corporate["valuation_eligible"]:

        st.success(
            "Ulta passes the corporate valuation "
            "eligibility screen."
        )

    else:

        st.error(
            "Ulta fails the corporate valuation "
            "eligibility screen."
        )

    st.write(
        f"The proposed capstone valuation policy "
        f"requires a {MARGIN_OF_SAFETY:.0%} "
        f"margin of safety."
    )

    st.write(
        "The corporate valuation eligibility result "
        "is transferred directly into the investment "
        "decision engine."
    )

    st.caption(
        "Valuation eligibility alone does not "
        "authorize an investment."
    )


# ==================================================
# TAB 2 — PORTFOLIO ANALYSIS
# ==================================================

with tabs[1]:

    st.header("Meridian Foundation Portfolio")

    st.subheader("Baseline vs. Proposed Portfolio")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Baseline Expected Return",
        pct(investment["baseline_expected_return"]),
    )

    c2.metric(
        "Proposed Expected Return",
        pct(investment["proposed_expected_return"]),
        delta=(
            f"{investment['return_change'] * 100:+.2f} pp"
        ),
    )

    c3.metric(
        "Baseline Volatility",
        pct(investment["baseline_volatility"]),
    )

    c4.metric(
        "Proposed Volatility",
        pct(investment["proposed_volatility"]),
        delta=(
            f"{investment['volatility_change'] * 100:+.2f} pp"
        ),
        delta_color="inverse",
    )

    comparison = pd.DataFrame({
        "Metric": [
            "Expected return",
            "Estimated volatility",
            "Reserve allocation",
            "Confirmed five-day liquidity",
            "Direct Ulta allocation",
        ],
        "Baseline": [
            pct(investment["baseline_expected_return"]),
            pct(investment["baseline_volatility"]),
            pct(investment["reserve_weight"]),
            pct(investment["liquid_weight"]),
            "0.00%",
        ],
        "Proposed": [
            pct(investment["proposed_expected_return"]),
            pct(investment["proposed_volatility"]),
            pct(investment["proposed_reserve_weight"]),
            pct(investment["proposed_liquid_weight"]),
            pct(investment["proposed_ulta_weight"]),
        ],
    })

    st.dataframe(
        comparison,
        hide_index=True,
    )

    st.caption(
        "Proposed returns use an illustrative Ulta "
        "expected return assumption. Risk estimates "
        "combine Project 2 assumptions with historical "
        "Ulta volatility and correlations."
    )

    st.subheader("Portfolio Allocation Comparison")

    allocation = pd.DataFrame({
        "Asset": investment["proposed_assets"],
        "Baseline (%)": [
            *[float(w) * 100 for w in BASE_WEIGHTS],
            0.0,
        ],
        "Proposed (%)": [
            float(w) * 100
            for w in investment["proposed_weights"]
        ],
    })

    st.dataframe(
        allocation.round(2),
        hide_index=True,
    )

    st.bar_chart(
        allocation.set_index("Asset"),
        stack=False,
    )

    st.subheader("Ulta Investment Inputs")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Historical Annualized Return",
        pct(investment["ulta_historical_return"]),
    )

    c2.metric(
        "Historical Volatility",
        pct(investment["ulta_historical_volatility"]),
    )

    c3.metric(
        "Expected Return Assumption",
        pct(investment["ulta_expected_return_assumption"]),
    )

    c4.metric(
        "Minimum Required Ulta Return",
        pct(investment["minimum_ulta_return"]),
    )

    st.caption(
        "Historical sample: 62 monthly returns, "
        "ending March 31, 2026. Historical returns "
        "are not guaranteed future returns."
    )

    st.subheader("Mandate Requirements")

    mandate_table = pd.DataFrame({
        "Requirement": [
            "Expected annual return",
            "Minimum reserve",
            "Five-day liquidity",
            "Maximum issuer exposure",
            "Aggregate Ulta exposure",
        ],
        "Threshold": [
            pct(investment["return_objective"]),
            pct(RESERVE_MINIMUM),
            pct(MINIMUM_LIQUID_SHARE),
            pct(investment["issuer_limit"]),
            pct(investment["issuer_limit"]),
        ],
        "Proposed": [
            pct(investment["proposed_expected_return"]),
            pct(investment["proposed_reserve_weight"]),
            pct(investment["proposed_liquid_weight"]),
            pct(investment["proposed_ulta_weight"]),
            "Not independently verified",
        ],
        "Screening Result": [
            status(
                investment["proposed_expected_return"]
                >= investment["return_objective"] - 1e-10
            ),
            status(
                investment["proposed_reserve_weight"]
                >= RESERVE_MINIMUM - 1e-10
            ),
            (
                "PASS"
                if investment["proposed_liquid_weight"]
                >= MINIMUM_LIQUID_SHARE - 1e-10
                else "NOT ESTABLISHED"
            ),
            status(
                proposed_weight
                <= investment["issuer_limit"] + 1e-10
            ),
            "UNRESOLVED",
        ],
    })

    st.dataframe(
        mandate_table,
        hide_index=True,
    )

    st.metric(
        "Proposed Mandate Verdict",
        investment["proposed_mandate_verdict"],
    )

    st.subheader("Unresolved Investment Evidence")

    show_items(investment["unresolved_items"])

    st.warning(
        "Passing numerical screening requirements "
        "does not establish full mandate compliance "
        "or authorize capital allocation."
    )


# ==================================================
# TAB 3 — AI RISK ASSESSMENT
# ==================================================

with tabs[2]:

    st.header("Generative AI Risk Assessment")

    st.caption("Powered by Purdue GenAI Studio")

    if not ai["available"]:

        st.error(
            "The saved AI assessment is unavailable "
            "or cannot be matched to the current input."
        )

    elif not ai["valid"]:

        st.error(
            "The AI response failed automated validation."
        )

    else:

        st.success(
            "The saved AI response passed automated "
            "revalidation against the current disclosure."
        )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Risk Category",
        ai["risk_category"].title(),
    )

    c2.metric(
        "Risk Severity",
        ai["risk_level"].title(),
    )

    c3.metric(
        "Response Validation",
        status(ai["valid"]),
    )

    c4.metric(
        "Human Review",
        "Required" if ai["review_required"]
        else "Not flagged",
    )

    st.subheader("AI Model and Source")

    st.write("AI model:", ai["model"])
    st.write("Source file:", ai["source_file"])
    st.write("Execution time (UTC):", ai["execution_time_utc"])

    st.write(
        "Source: Ulta Beauty Form 10-K, "
        "fiscal year ended January 31, 2026."
    )

    st.caption(
"Verified filing date: March 26, 2026. "
"Primary-source reconciliation completed. "
"Financial figures and supporting quotation "
"were checked against the original SEC filing."
    )

    st.subheader("Supporting Evidence")

    if ai["evidence"]:

        st.code(
            ai["evidence"],
            language=None,
        )

    else:

        st.warning(
            "No validated supporting quotation available."
        )

    st.subheader("Financial Impact")

    st.write(ai["financial_impact"])

    st.subheader("AI Decision Gate")

    if investment["ai_gate_passed"]:

        st.success("The automated AI risk gate passed.")

    else:

        st.warning("AI risk clearance has not been granted.")

        show_items(investment["ai_gate_reasons"])

    st.write(
        "The AI gate determines whether a proposal "
        "that passes financial screening can advance "
        "to further investment due diligence."
    )

    st.caption(
        "AI clearance does not independently authorize "
        "an investment."
    )

    if ai["errors"]:

        with st.expander("AI Validation Errors"):

            show_items(ai["errors"])

    st.subheader("AI Challenge and Correction")

    challenge_data = pd.DataFrame({
        "Test": [
            "Original synthetic test",
            "Revised synthetic test",
            "Ulta disclosure test",
        ],
        "Risk Severity": [
            "MODERATE",
            "MODERATE",
            "MODERATE",
        ],
        "Human Review Required": [
            "No",
            "Yes",
            "Yes",
        ],
        "Automated Validation": [
            "PASS",
            "PASS",
            "PASS",
        ],
    })

    st.dataframe(
        challenge_data,
        hide_index=True,
    )

    st.write(
        "The original AI response classified the risk "
        "as moderate without requiring human review. "
        "The review policy, prompt and validation guard "
        "were revised to require review for moderate, "
        "high or insufficiently supported classifications."
    )

    st.caption(
        "These are recorded historical test outcomes "
        "from November 30, 2026, not new executions."
    )

    st.warning(
        "Automated validation checks response structure "
        "and supporting evidence. It does not prove "
        "the AI's financial interpretation is correct."
    )


# ==================================================
# TAB 4 — VALIDATION
# ==================================================

with tabs[3]:

    st.header("Validation and Stress Testing")

    st.subheader("Data Integrity and Traceability")

    reconciliation = investment["price_reconciliation"]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Dataset Hash",
        status(investment["data_hash_verified"]),
    )

    c2.metric(
        "Original Price Reconciliation",
        status(reconciliation["monthly_returns_match"]),
    )

    c3.metric(
        "Maximum Return Difference",
        f"{reconciliation['maximum_monthly_return_difference']:.8f}",
    )

    st.write(
        "Reconciliation tolerance:",
        reconciliation["tolerance"],
    )

    st.caption(
        "Original Project 2 monthly returns are compared "
        "against the extended five-asset dataset. "
        "The historical cutoff is March 31, 2026."
    )

    st.subheader("Current Decision Gates")

    checks = pd.DataFrame({
        "Test": [
            "Proposed expected return objective",
            "Proposed minimum reserve",
            "Confirmed five-day liquidity",
            "Proposed direct issuer limit",
            "Corporate valuation eligibility",
            "Financial evidence validation",
            "AI assessment available",
            "AI response validation",
            "AI risk clearance",
        ],
        "Result": [
            status(
                investment["proposed_expected_return"]
                >= investment["return_objective"] - 1e-10
            ),
            status(
                investment["proposed_reserve_weight"]
                >= RESERVE_MINIMUM - 1e-10
            ),
            (
                "PASS"
                if investment["proposed_liquid_weight"]
                >= MINIMUM_LIQUID_SHARE - 1e-10
                else "NOT ESTABLISHED"
            ),
            status(
                proposed_weight
                <= investment["issuer_limit"] + 1e-10
            ),
            (
                status(corporate["valuation_eligible"])
                if proposed_weight > 0
                else "NOT APPLICABLE"
            ),
            (
                "PASS"
                if investment["financial_validation_complete"]
                else "INCOMPLETE"
            ),
            status(ai["available"]),
            status(ai["valid"]),
            (
                "PASS"
                if investment["ai_gate_passed"]
                else "REVIEW REQUIRED"
            ),
        ],
    })

    st.dataframe(
        checks,
        hide_index=True,
    )

    st.caption(
        "These are current screening results, not "
        "independent financial verification or "
        "formal validation test results."
    )

    st.subheader("Financial Screening Failures")

    show_items(investment["financial_failures"])

    st.subheader("Unresolved Financial Evidence")

    show_items(investment["unresolved_items"])

    st.subheader("Governance Limitations")

    show_items(investment["governance_limitations"])

    st.divider()

    # ----------------------------------------------
    # FORMAL VALIDATION RESULTS
    # ----------------------------------------------

    st.subheader("Formal Validation Results")

    validation_path = (
        Path(__file__).resolve().parent
        / "outputs"
        / "capstone_validation_results.json"
    )

    try:

        report = json.loads(
            validation_path.read_text(encoding="utf-8")
        )

        if not isinstance(report, dict):
            raise ValueError("Expected a JSON object")

        st.caption(
            "Saved validation evidence — not a new "
            "execution or a test of the current sidebar inputs."
        )

        st.download_button(
            "Download Validation Evidence",
            validation_path.read_bytes(),
            file_name=validation_path.name,
            mime="application/json",
        )

        with st.expander("Full Saved Validation Report"):

            st.json(report)

    except (OSError, ValueError) as error:

        report = None

        st.warning(
            f"Saved validation evidence unavailable: {error}"
        )

    # Historical results from the recorded terminal run.
    # These are separate from live screening results.

    st.caption(
        "Recorded terminal run: November 30, 2026. "
        "The summary below is a historical snapshot. "
        "Consult the saved report for machine-readable evidence."
    )

    v1, v2, v3, v4 = st.columns(4)

    v1.metric("Total Tests", 36)
    v2.metric("Passed", 36)
    v3.metric("Failed", 0)
    v4.metric("Recorded Status", "PASS")

    st.success(
        "All 36 recorded formal validation tests passed."
    )

    validation_summary = pd.DataFrame([
        ("Baseline financial validation", 7, 7),
        ("Data integrity", 3, 3),
        ("Portfolio validation", 6, 6),
        ("Cross-component validation", 4, 4),
        ("AI decision gate", 6, 6),
        ("Load-bearing AI", 5, 5),
        ("Invalid input validation", 5, 5),
    ], columns=[
        "Category",
        "Tests",
        "Passed",
    ])

    validation_summary["Failed"] = (
        validation_summary["Tests"]
        - validation_summary["Passed"]
    )

    validation_summary["Result"] = (
        validation_summary["Failed"]
        .apply(lambda value: "PASS" if value == 0 else "FAIL")
    )

    st.dataframe(
        validation_summary,
        hide_index=True,
    )

    st.progress(1.0)

    st.caption(
        "100% of the recorded formal validation tests passed. "
        "This does not establish full investment mandate compliance."
    )

    st.divider()

    # ----------------------------------------------
    # CROSS-COMPONENT CONTRADICTION TEST
    # ----------------------------------------------

    st.subheader("Cross-Component Test")

    st.success(
        "Recorded result: 4/4 tests passed."
    )

    cross_component_data = pd.DataFrame({
        "Validation Check": [
            "Portfolio numerical screening",
            "Corporate valuation eligibility",
            "Corporate failure transferred to investment engine",
            "Contradiction prevents capital allocation",
        ],
        "Observed Outcome": [
            "PASS",
            "FAIL",
            "Confirmed",
            "DEFER — 0% approved",
        ],
        "Test Result": [
            "PASS",
            "PASS",
            "PASS",
            "PASS",
        ],
    })

    st.dataframe(
        cross_component_data,
        hide_index=True,
    )

    st.write(
        "The proposed portfolio passed numerical screening, "
        "but Ulta failed the corporate valuation policy. "
        "The integrated decision engine received that failure "
        "and deferred capital allocation."
    )

    st.caption(
        "The corporate valuation failure is an expected "
        "financial screening outcome. The validation test "
        "passes because the system correctly identifies "
        "and responds to the contradiction."
    )

    st.divider()

    # ----------------------------------------------
    # LOAD-BEARING AI TEST
    # ----------------------------------------------

    st.subheader("Load-Bearing AI Test")

    st.success(
        "Recorded result: 5/5 tests passed."
    )

    ai_comparison = pd.DataFrame([
        (
            "Actual AI evidence",
            "MODERATE",
            "Required",
            "DEFER",
            "0.00%",
        ),
        (
            "Synthetic low-risk control",
            "LOW",
            "Not flagged",
            "REVISE",
            "0.00%",
        ),
    ], columns=[
        "Controlled Case",
        "Risk Severity",
        "Human Review",
        "Recommendation",
        "Approved Allocation",
    ])

    st.dataframe(
        ai_comparison,
        hide_index=True,
    )

    st.write(
        "Financial screening, allocation and portfolio "
        "assumptions were held constant across the "
        "controlled cases."
    )

    st.write(
        "Changing AI risk clearance changed the system's "
        "decision progression from DEFER to REVISE. "
        "Neither case authorized capital allocation."
    )

    st.caption(
        "The synthetic low-risk control is hypothetical, "
        "not a new Purdue GenAI Studio response. "
        "Unresolved financial evidence and governance "
        "requirements continue to prevent capital approval."
    )

    st.divider()

    # ----------------------------------------------
    # LOCKED CHANGED-INPUT RECORD
    # ----------------------------------------------

    st.subheader("Locked Changed-Input Record")

    locked_path = (
        Path(__file__).resolve().parent
        / "outputs"
        / "locked_changed_input.json"
    )

    locked_test_completed = False

    try:
        locked_report = json.loads(
            locked_path.read_text(encoding="utf-8")
        )

        baseline = locked_report["baseline"]
        changed = locked_report["changed"]

        base_c = baseline["corporate"]
        changed_c = changed["corporate"]

        base_i = baseline["investment"]
        changed_i = changed["investment"]

        base_ai = baseline["ai_assessment"]
        changed_ai = changed["ai_assessment"]

        locked_checks = {
            "Intrinsic value unchanged": (
                abs(
                    base_c["intrinsic_value"]
                    - changed_c["intrinsic_value"]
                ) < 1e-8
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
                abs(
                    base_i["proposed_expected_return"]
                    - changed_i["proposed_expected_return"]
                ) < 1e-8
            ),
            "Portfolio volatility unchanged": (
                abs(
                    base_i["proposed_volatility"]
                    - changed_i["proposed_volatility"]
                ) < 1e-8
            ),
            "Proposed allocation held constant": (
                base_i["proposed_ulta_weight"]
                == changed_i["proposed_ulta_weight"]
                == 0.05
            ),
            "AI assessment held constant": (
                base_ai == changed_ai
            ),
            "AI risk clearance remains blocked": (
                not changed_i["ai_gate_passed"]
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
        }

        locked_test_completed = all(
            locked_checks.values()
        )

        if locked_test_completed:
            st.success(
                "COMPLETED — Saved changed-input evidence "
                "satisfies all displayed scenario checks."
            )
        else:
            st.error(
                "Saved changed-input evidence contains "
                "unexpected results requiring review."
            )

        st.caption(
            "This section displays saved reproducibility "
            "evidence, not a new execution using the "
            "current sidebar inputs."
        )

        st.write(
            "Prediction commit timestamp:",
            locked_report["prediction_commit_timestamp"],
        )

        st.write(
            "Prediction commit hash:",
            locked_report["prediction_commit"],
        )

        commit_url = (
            "https://github.com/blancoaaliah-crypto/"
            "FIN439-Capstone/commit/"
            + locked_report["prediction_commit"]
        )

        st.markdown(
            f"[View immutable prediction checkpoint]"
            f"({commit_url})"
        )

        st.write(
            "Reproducibility execution time (UTC):",
            locked_report["execution_time_utc"],
        )

        st.write(
            "Execution type:",
            locked_report["execution_type"],
        )

        st.write(
            "Changed input:",
            locked_report["changed_input"],
        )

        st.write(
            "Scenario type:",
            locked_report["scenario_type"],
        )

        st.write(
            "Other inputs:",
            locked_report["other_inputs"],
        )

        locked_comparison = pd.DataFrame([
            (
                "Market price",
                f"${base_c['market_price']:.2f}",
                f"${changed_c['market_price']:.2f}",
            ),
            (
                "Intrinsic value",
                f"${base_c['intrinsic_value']:.2f}",
                f"${changed_c['intrinsic_value']:.2f}",
            ),
            (
                "Implied upside / downside",
                pct(base_c["implied_upside"]),
                pct(changed_c["implied_upside"]),
            ),
            (
                "Margin of safety",
                pct(base_c["margin_of_safety"]),
                pct(changed_c["margin_of_safety"]),
            ),
            (
                "Maximum entry price",
                f"${base_c['maximum_entry_price']:.2f}",
                f"${changed_c['maximum_entry_price']:.2f}",
            ),
            (
                "Corporate valuation eligibility",
                status(base_c["valuation_eligible"]),
                status(changed_c["valuation_eligible"]),
            ),
            (
                "Proposed portfolio return",
                pct(base_i["proposed_expected_return"]),
                pct(changed_i["proposed_expected_return"]),
            ),
            (
                "Proposed portfolio volatility",
                pct(base_i["proposed_volatility"]),
                pct(changed_i["proposed_volatility"]),
            ),
            (
                "Proposed Ulta allocation",
                pct(base_i["proposed_ulta_weight"]),
                pct(changed_i["proposed_ulta_weight"]),
            ),
            (
                "Approved Ulta allocation",
                pct(base_i["approved_ulta_weight"]),
                pct(changed_i["approved_ulta_weight"]),
            ),
            (
                "Portfolio mandate verdict",
                base_i["proposed_mandate_verdict"],
                changed_i["proposed_mandate_verdict"],
            ),
            (
                "AI risk severity",
                base_ai["risk_level"],
                changed_ai["risk_level"],
            ),
            (
                "AI risk clearance",
                status(base_i["ai_gate_passed"]),
                status(changed_i["ai_gate_passed"]),
            ),
            (
                "Investment action",
                base_i["action"],
                changed_i["action"],
            ),
            (
                "System recommendation",
                base_i["system_recommendation"],
                changed_i["system_recommendation"],
            ),
        ], columns=[
            "Metric",
            "Baseline",
            "Changed Input",
        ])

        st.dataframe(
            locked_comparison,
            hide_index=True,
        )

        st.subheader("Changed-Input Evidence Checks")

        locked_check_table = pd.DataFrame([
            {
                "Check": name,
                "Result": status(passed),
            }
            for name, passed in locked_checks.items()
        ])

        st.dataframe(
            locked_check_table,
            hide_index=True,
        )

        st.caption(
            "These checks evaluate the saved scenario "
            "evidence separately from the 36 recorded "
            "formal validation tests."
        )

        if locked_test_completed:

            st.subheader("Predicted Versus Actual Results")

            prediction_comparison = pd.DataFrame([
                (
                    "Intrinsic value",
                    "Unchanged",
                    "Unchanged",
                    "Match",
                ),
                (
                    "Implied upside",
                    "Increase",
                    "Increased",
                    "Match",
                ),
                (
                    "Margin of safety",
                    "Increase",
                    "Increased",
                    "Match",
                ),
                (
                    "Corporate eligibility",
                    "Improve",
                    "FAIL to PASS",
                    "Match",
                ),
                (
                    "Portfolio return",
                    "May increase if allocation increases",
                    "Unchanged",
                    "Conditional",
                ),
                (
                    "Portfolio volatility",
                    "May increase if equity exposure increases",
                    "Unchanged",
                    "Conditional",
                ),
                (
                    "Investment action",
                    "Consider subject to constraints",
                    "Do not add pending AI review",
                    "Partial match",
                ),
                (
                    "System recommendation",
                    "DEFER",
                    "DEFER",
                    "Match",
                ),
            ], columns=[
                "Metric",
                "Prediction",
                "Actual",
                "Assessment",
            ])

            st.dataframe(
                prediction_comparison,
                hide_index=True,
            )

            st.subheader("Decision Effect")

            st.write(
                "The lower hypothetical market price "
                "improved Ulta's valuation eligibility. "
                "The corporate eligibility result changed "
                "from FAIL to PASS."
            )

            st.write(
                "The system recommendation remained DEFER, "
                "but the reason changed from failed "
                "financial eligibility to required "
                "AI financial risk review."
            )

            st.write(
                "The approved direct Ulta allocation "
                "remained 0%."
            )

            st.subheader("Failure Diagnosis")

            st.write(
                "Portfolio return and volatility remained "
                "unchanged because the proposed allocation, "
                "expected returns, volatility assumptions "
                "and correlations were held constant."
            )

            st.write(
                "The current model does not automatically "
                "translate valuation upside into a "
                "forward-looking expected return assumption."
            )

            st.caption(
                "This is a model limitation rather than "
                "an observed calculation failure."
            )

        st.download_button(
            "Download Locked Changed-Input Evidence",
            locked_path.read_bytes(),
            file_name=locked_path.name,
            mime="application/json",
        )

        with st.expander("Full Locked Changed-Input Report"):
            st.json(locked_report)

        st.caption(
            "The original prediction and detailed "
            "comparison are documented in "
            "docs/validation-and-ai-use.md."
        )

        st.warning(
            "Successful scenario reproduction does not "
            "establish full investment mandate compliance."
        )

    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        ArithmeticError,
    ) as error:

        locked_test_completed = False

        st.warning(
            "Locked changed-input evidence is unavailable "
            f"or invalid: {error}"
        )


# ==================================================
# TAB 5 — COMMITTEE DECISION
# ==================================================

with tabs[4]:

    st.header("Investment Committee Recommendation")

    st.subheader("1. Investment Action")

    if recommendation == "APPROVE":

        st.success(investment["action"])

    elif recommendation == "REJECT":

        st.error(investment["action"])

    else:

        st.warning(investment["action"])

    c1, c2 = st.columns(2)

    c1.metric(
        "Proposed Direct Ulta Allocation",
        pct(investment["proposed_ulta_weight"]),
    )

    c2.metric(
        "Approved Direct Ulta Allocation",
        pct(investment["approved_ulta_weight"]),
    )

    st.subheader("2. System Recommendation")

    if recommendation == "APPROVE":

        st.success(recommendation)

    elif recommendation == "REJECT":

        st.error(recommendation)

    else:

        st.warning(recommendation)

    st.subheader("Required Next Step")

    st.write(investment["next_step"])

    st.subheader("Reasons for the Decision")

    show_items(investment["failed_rules"])

    st.subheader("Unresolved Investment Evidence")

    show_items(investment["unresolved_items"])

    st.subheader("Conditions Before Investment Approval")

    show_items([
        "Ulta must satisfy the corporate valuation "
        "eligibility requirement.",

        "The proposed portfolio's return assumptions, "
        "risk estimates, liquidity and aggregate "
        "issuer exposure must be validated.",

        "AI-generated financial risk findings must "
        "receive appropriate human review.",

        "Calendar-year loss compliance and "
        "transaction costs must be assessed.",
    ])

    st.subheader("Reversal and Review Triggers")

    show_items([
        f"Ulta reaches a price of "
        f"${corporate['maximum_entry_price']:.2f} "
        "or below, subject to refreshed valuation.",

        f"Expected portfolio return falls below "
        f"{investment['return_objective']:.1%}.",

        f"Reserve allocation falls below "
        f"{RESERVE_MINIMUM:.0%}.",

        f"Five-day liquidity falls below "
        f"{MINIMUM_LIQUID_SHARE:.0%}.",

        f"Total issuer exposure exceeds "
        f"{investment['issuer_limit']:.0%}.",

        "New disclosures materially change "
        "operating margin or cash flow assumptions.",

        "AI evidence becomes unavailable, invalid, "
        "outdated or inconsistent with the financial model.",
    ])

    st.subheader("Limitations")

    show_items([
        "The corporate market reference and historical "
        "portfolio data use different observation dates.",

        "Historical prices were retrieved retrospectively.",

        "Ulta's expected return is illustrative, "
        "not an independently validated forecast.",

        "The proposed covariance model combines "
        "original policy assumptions with historical "
        "Ulta risk estimates.",

        "Ulta liquidity and aggregate issuer exposure "
        "remain unverified.",

        "AI severity classifications require "
        "human financial judgment.",

        "The 36 recorded formal validation tests demonstrate "
        "system behavior but do not establish full "
        "investment mandate compliance.",

        "SEC source reconciliation supports the historical "
"disclosure extract but does not independently "
"validate future financial forecasts or AI severity "
"classifications.",

        "The locked changed-input test evaluates "
        "one hypothetical market price scenario "
        "and does not establish general model validity.",

        "The current model does not automatically "
        "translate valuation upside into expected "
        "portfolio returns.",
    ])

    if not locked_test_completed:
        st.warning(
            "Locked changed-input evidence requires review."
        )

    show_items(investment["governance_limitations"])

    st.divider()

    st.caption(
        "Educational decision-support system. "
        "Not investment advice."
    )
# Validation and AI Use

## AI Use Disclosure

ChatGPT/Codex assisted with Python development, financial integration, debugging, financial methodology review, validation design, and documentation.

Purdue GenAI Studio, using the `gemma4:26b-a4b` model, was used to interpret financial disclosures and generate a qualitative financial risk assessment.

The locked AI-off prediction was independently authored by me before executing the changed-input test. I also personally verified the financial disclosure figures, source metadata, and supporting quotation against the original SEC filing.

The analysis and final decision are my own. This project is for educational purposes only and does not constitute investment advice.

---

## 1. Validation Overview

The purpose of validation is to determine whether the integrated financial decision system produces financially consistent, reproducible, and appropriately conservative investment recommendations.

The validation process evaluates:

- Corporate valuation calculations.
- Portfolio return and risk calculations.
- Financial data integrity and traceability.
- Cross-component financial contradictions.
- Generative AI response validation.
- Load-bearing AI decision behavior.
- Invalid input handling.
- Locked changed-input sensitivity testing.
- Primary-source financial disclosure reconciliation.
- Clean repository reproducibility.

### Final Validation Summary

| Validation component | Result |
|---|---|
| Formal automated validation | 36/36 PASS |
| Separate locked evidence consistency checks | 18/18 PASS |
| Cross-component contradiction tests | 4/4 PASS |
| Load-bearing AI tests | 5/5 PASS |
| SEC source reconciliation | PASS |
| AI challenge and correction | COMPLETED |
| Human-authored AI-off prediction | COMPLETED |
| Pre-execution prediction checkpoint | COMPLETED |
| Changed-input execution | COMPLETED |
| Predicted versus actual comparison | COMPLETED |
| Clean repository reproducibility | PASS |
| Full investment mandate compliance | NOT VALIDATED |
| Final system recommendation | DEFER |

The four cross-component tests and five load-bearing AI tests are included in the 36 formal validation tests. The 18 locked evidence consistency checks are separate.

Passing automated validation does not establish complete financial accuracy, investment suitability, or full investment mandate compliance.

---

## 2. AI Challenge and Correction

### Original AI Execution

The initial AI component was tested using a synthetic financial disclosure concerning promotional activity, operating expenses, operating margins, and cash flows.

The AI identified margin risk and classified its severity as moderate. Although its response passed the original automated validation checks, it indicated that additional human review was not required.

### Challenge

The disclosure did not quantify the magnitude or probability of the financial risk. Therefore, automatically clearing a moderate risk without additional review could create an inappropriate level of confidence.

The original response was challenged because the initial review policy permitted inappropriate automatic clearance, not because of an established factual hallucination.

### Correction

The AI prompt and Python validation guard were revised to require human review for moderate, high, or insufficiently supported risk classifications.

The revised prompt also instructed the AI not to guess when evidence was insufficient.

### Actual Revised Result

The revised AI response continued to classify the risk as moderate but changed the human-review requirement from false to true.

The response passed the revised automated validation checks with zero reported errors.

| Metric | Original response | Revised response |
|---|---|---|
| Input | Synthetic disclosure | Same synthetic disclosure |
| Risk category | Margin | Margin |
| Risk severity | Moderate | Moderate |
| Human review required | False | True |
| Automated validation | PASS under original policy | PASS under revised policy |
| Decision disposition | Challenged | Retained for testing |

### Decision Implication

Under the proposed capstone review policy, moderate financial risks cannot automatically receive investment clearance. Human review is required before proceeding.

### Remaining Limitations

The revised AI continued to assign a moderate severity classification despite limited quantitative evidence.

Automated validation confirms response structure, supporting quotation matching, and compliance with the review policy. It does not independently establish the correctness of the AI's financial interpretation.

The initial test used synthetic evidence rather than an actual Ulta Beauty disclosure. Subsequent testing used an actual Ulta financial disclosure, and the resulting AI assessment was integrated into the committee decision engine.

### Supporting Evidence

- [Original AI Test](../outputs/ai_original_test.json)
- [Revised AI Test](../outputs/ai_revised_test.json)
- [AI Analysis and Validation Code](../ai_analysis.py)

---

## 3. Ulta Beauty Financial Disclosure Test

### Data Source

| Source detail | Description |
|---|---|
| Company | Ulta Beauty, Inc. |
| Ticker | ULTA |
| Filing | SEC Form 10-K |
| Fiscal year | 2025 |
| Fiscal year ended | January 31, 2026 |
| Filing date | March 26, 2026 |
| Disclosure section | Item 7 — Management's Discussion and Analysis |
| Input file | `data/ulta_disclosure.txt` |
| AI platform | Purdue GenAI Studio |
| AI model | gemma4:26b-a4b |
| Execution date | November 30, 2026 |

### Actual AI Results

| Assessment metric | Result |
|---|---|
| Risk category | Margin |
| Risk severity | Moderate |
| Automated validation | PASS |
| Validation errors | Zero |
| Human review required | True |
| AI decision clearance | Blocked |

### Financial Interpretation

The AI identified rising SG&A expenses as a risk to Ulta's operating profitability.

| Financial metric | FY2024 | FY2025 |
|---|---:|---:|
| Gross margin | 38.8% | 39.1% |
| SG&A as a percentage of sales | 24.9% | 26.6% |
| Operating margin | 13.9% | 12.4% |

The financial relationship identified by the AI is consistent with the supplied financial data.

Despite an improvement in gross margin, the increase in SG&A expenses relative to sales contributed to operating margin pressure.

However, the persistence and future magnitude of these expenses remain uncertain.

### Decision Implication

The AI assessment supports additional review of operating margin assumptions before approving an investment in Ulta Beauty.

Under the proposed capstone review policy, the investment cannot receive automatic approval while the AI review requirement remains unresolved.

### Limitations

The AI does not independently forecast future operating margins or determine intrinsic value.

Its severity classification requires human judgment. Although the underlying disclosure figures were reconciled against the original SEC filing, the accuracy of future forecasts remains uncertain.

### Supporting Evidence

- [Financial Disclosure Input](../data/ulta_disclosure.txt)
- [AI Execution Script](../run_ai_disclosure.py)
- [Actual AI Assessment](../outputs/ai_ulta_disclosure.json)
- [AI Validation Code](../ai_analysis.py)

---

## 4. Independent SEC Source Reconciliation

### Verification Details

- Verification date: November 30, 2026
- Company: Ulta Beauty, Inc. (NASDAQ: ULTA)
- Source: SEC Form 10-K
- Fiscal year: 2025
- Fiscal year-end: January 31, 2026
- Filing date: March 26, 2026
- SEC accession number: 0001104659-26-035243
- Disclosure location: Item 7, pages 38–39
- Supporting financial statements: Item 8, page 54
- Verification method: Author verification against the original SEC filing, supported by AI-assisted comparison and documentation.

### Primary Sources

- [SEC Form 10-K](https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/ulta-20260131x10k.htm)
- [SEC Filing Index](https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/0001104659-26-035243-index.htm)

### Financial Data Reconciliation

| Metric | FY2024 | FY2025 | Result |
|---|---:|---:|---|
| Net sales ($M) | 11,295.654 | 12,392.820 | PASS |
| Gross margin | 38.8% | 39.1% | PASS |
| SG&A / Sales | 24.9% | 26.6% | PASS |
| Operating margin | 13.9% | 12.4% | PASS |
| Operating income ($M) | 1,564.972 | 1,532.992 | PASS |
| Net sales growth | N/A | 9.7% | PASS |
| Comparable sales growth | N/A | 5.4% | PASS |
| SG&A expense growth | N/A | 17.4% | PASS |

### Supporting Evidence Verification

The supporting quotation in `data/ulta_disclosure.txt` matches an excerpt from management's discussion of SG&A expenses on page 39.

The quotation is abbreviated and excludes the final reference to higher store expenses. This does not materially contradict the original disclosure.

The reported monetary values were correctly converted from thousands to millions.

### AI Financial Interpretation Review

The AI identified margin-related financial risk.

The reported financial data support this interpretation:

- Gross margin increased by 0.3 percentage points.
- SG&A as a percentage of sales increased by 1.7 percentage points.
- Operating margin decreased by 1.5 percentage points.
- SG&A expense growth exceeded net sales growth.
- Operating income decreased despite revenue growth.

The AI's interpretation of margin pressure is consistent with the reported historical financial data.

However, continued future margin deterioration is a conditional risk rather than an established forecast.

The moderate risk classification is an AI-generated judgment, not a classification reported by Ulta or the SEC.

### Verification Verdict

| Verification component | Result |
|---|---|
| Source metadata | PASS |
| Financial data reconciliation | PASS |
| Supporting quotation | PASS — accurate excerpt |
| AI financial interpretation | Supported, subject to human judgment |

The financial figures, source metadata, and supporting disclosure quotation were personally verified by the author against the original SEC filing. ChatGPT assisted with the comparison and documentation.

No material discrepancies were identified in the reviewed disclosure extract.

The original disclosure input and saved AI response are preserved to maintain reproducibility.

This verification does not establish the accuracy of future forecasts, complete corporate valuation accuracy, or full investment mandate compliance.

---

## 5. Financial Data Integrity and Traceability

The expanded historical market dataset contains five assets and 63 monthly adjusted price observations, resulting in 62 monthly return observations.

### Data Sources and Estimation Window

| Data characteristic | Description |
|---|---|
| Data provider | Yahoo Finance through yfinance |
| First monthly price observation | January 31, 2021 |
| Final monthly price observation | March 31, 2026 |
| Price observations | 63 |
| Return observations | 62 |
| Number of assets | 5 |
| Price convention | Adjusted closing prices |
| Corporate market price reference date | October 16, 2026 |

### Asset Mapping

| Asset | Ticker |
|---|---|
| Treasury bills | SGOV |
| Treasury 10-year note proxy | IEF |
| Investment-grade bond fund | LQD |
| Global equity index fund | VT |
| Ulta Beauty | ULTA |

### Data Transformation

Daily adjusted closing prices were converted to month-end observations.

Monthly percentage returns were calculated from consecutive monthly price observations.

Arithmetic returns were annualized by multiplying monthly mean returns by 12. Monthly standard deviations were annualized using the square root of 12.

Geometric annualized returns were calculated from compounded monthly returns.

Correlations were estimated using shared monthly return observations across all five assets.

The dataset excludes observations after March 31, 2026. The preserved dataset contains no missing monthly observations within the specified estimation window.

### Historical Market Inputs

| Asset | Annualized arithmetic return | Annualized volatility |
|---|---:|---:|
| Treasury bills | 3.25% | 0.61% |
| Treasury 10-year note proxy | -1.30% | 7.62% |
| Investment-grade bond fund | -0.07% | 9.63% |
| Global equity index fund | 10.89% | 14.31% |
| Ulta Beauty | 17.41% | 31.98% |

Ulta's historical annualized geometric return was 12.86%.

The historical arithmetic return of 17.41% is not automatically treated as a forward-looking expected return.

The proposed portfolio instead uses an illustrative 8% Ulta expected return assumption, consistent with the existing global equity expected return assumption.

At the proposed 5% allocation, the minimum required Ulta expected return to maintain the portfolio's 6.5% return objective is approximately 7.8%.

The forward expected return assumption remains unvalidated.

### Data Integrity Results

| Validation check | Result |
|---|---|
| Historical cutoff date | PASS |
| Shared monthly observations | PASS |
| Monthly date continuity | PASS |
| Duplicate date check | PASS |
| Positive price check | PASS |
| Missing observation check | PASS |
| SHA-256 dataset hash verification | PASS |
| Original Project 2 return reconciliation | PASS |

The maximum monthly return difference between the original Project 2 dataset and the expanded dataset was 0.00000076, below the specified tolerance of 0.0001.

### Data Limitations

The dataset hash confirms that the current dataset matches the recorded version. It does not independently establish the accuracy of the original market data provider.

Historical adjusted prices may include retrospective adjustments and should not be treated as a fully verified point-in-time dataset.

The corporate valuation reference date and portfolio risk estimation cutoff differ. This timing limitation is retained in the investment recommendation.

Historical monthly prices do not independently establish five-day liquidity.

The preserved market data is used for educational financial analysis. The original data provider's applicable terms and redistribution restrictions remain relevant.

No private API credentials are included in the public repository.

### Supporting Evidence

- [Historical Price Dataset](../data/capstone_monthly_prices.csv)
- [Original Project 2 Price Dataset](../monthly_prices.csv)
- [Data Collection Script](../create_capstone_price_data.py)
- [Market Input Calculation Script](../capstone_market_inputs.py)
- [Calculated Market Inputs](../outputs/capstone_market_inputs.json)
- [Portfolio Evaluation Script](../evaluate_capstone_portfolio.py)

---

## 6. Baseline Repository Checkpoint

- Date: November 30, 2026
- Initial commit hash: dafbe8654ed9d2994dfa8d2d7959da93a3258d47
- Short commit hash: dafbe86
- Branch: main
- Formal validation: 36/36 tests passed
- Repository status: Clean and synchronized with GitHub
- Locked changed-input test: Pending at the time of this historical checkpoint

This commit establishes the baseline system before the locked changed-input test was performed.

[Initial Baseline Repository Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/dafbe8654ed9d2994dfa8d2d7959da93a3258d47)

---

## 7. Locked Changed-Input Record

### 1. Test Definition

- Changed input: Ulta market price
- Original value: $592.94 per share
- Changed value: $300.00 per share
- Scenario type: Executed controlled sensitivity test using a simulated market price input
- Other inputs: Held constant

### 2. Human-Authored AI-Off Prediction

- Prediction date and time: 11/30/2026 at 8:05pm EST 
- Expected intrinsic value direction: Unchanged.
- Expected implied upside direction: Increase.
- Expected margin-of-safety direction: Increase.
- Expected corporate valuation eligibility: Improve
  because the market price falls below intrinsic value.
- Expected portfolio return and risk direction:
  Expected return may increase if the system allocates
  more toward Ulta. Portfolio risk may also increase
  if equity exposure increases.
- Expected investment action: Consider Ulta for
  investment, subject to valuation thresholds and
  portfolio mandate requirements.
- Expected system recommendation: Defer full adoption
  until the integrated system is validated.
- Financial reasoning: A lower market price makes
  Ulta more attractive relative to its intrinsic
  value. Since the underlying financial assumptions
  remain constant, intrinsic value should not change.
  However, implied upside and margin of safety should
  improve. The investment component should reflect
  this improvement while continuing to enforce
  portfolio risk and mandate constraints.

### 3. Immutable Prediction Checkpoint

- Prediction commit hash: 9e71ca63f0c3aadbc250a0ca8051caddf07517ec
- GitHub commit link: https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec
- Recorded commit timestamp: 2026-11-30T20:05:48-05:00
- Status: Successfully committed and pushed before execution.

The original human-authored prediction is preserved without substantive revision.

### 4. Actual Changed-Input Results

- Execution date: November 30, 2026
- Execution method: Interactive Streamlit dashboard
- Original market price: $592.94 per share
- Changed market price: $300.00 per share
- Proposed Ulta allocation: 5.00%
- Other financial assumptions: Held constant
- AI assessment: Original saved and revalidated response

| Metric | Baseline | Changed Input |
|---|---:|---:|
| Market price | $592.94 | $300.00 |
| Intrinsic value | $393.71 | $393.71 |
| Implied upside/downside | -33.60% | 31.24% |
| Margin of safety | -50.60% | 23.80% |
| Maximum entry price | $334.66 | $334.66 |
| Corporate valuation eligibility | FAIL | PASS |
| Proposed portfolio return | 6.51% | 6.51% |
| Proposed portfolio volatility | 9.65% | 9.65% |
| Proposed Ulta allocation | 5.00% | 5.00% |
| Approved Ulta allocation | 0.00% | 0.00% |
| Portfolio mandate verdict | NOT VALIDATED | NOT VALIDATED |
| AI risk severity | Moderate | Moderate |
| Human review | Required | Required |
| System recommendation | DEFER | DEFER |

The changed market price improved Ulta's valuation attractiveness without changing its estimated intrinsic value.

The margin of safety increased to 23.80%, exceeding the required 15% threshold.

The corporate valuation eligibility result changed from FAIL to PASS and was transferred into the investment decision engine.

However, the saved AI assessment continued to identify moderate financial risk requiring human review.

No direct Ulta allocation was authorized.

The $300.00 price represents a simulated market condition. All reported test results are actual outputs generated by the executed application.

### 5. Predicted Versus Actual Comparison

| Metric | Prediction | Actual Result | Assessment |
|---|---|---|---|
| Intrinsic value | Unchanged | Unchanged | Match |
| Implied upside | Increase | Increased | Match |
| Margin of safety | Increase | Increased | Match |
| Corporate eligibility | Improve | FAIL to PASS | Match |
| Portfolio return | May increase if allocation increases | Unchanged | Conditional prediction |
| Portfolio risk | May increase if equity exposure increases | Unchanged | Conditional prediction |
| Investment action | Consider Ulta subject to constraints | Do not add pending AI risk review | Partial match |
| System recommendation | DEFER | DEFER | Match |

The main valuation predictions matched the actual results.

The portfolio return and volatility did not increase because the proposed allocation remained fixed at 5% and the expected return, volatility, and correlation assumptions were unchanged.

The investment action partially matched the prediction.

Ulta became eligible under the corporate valuation policy, but the AI financial risk assessment and unresolved investment evidence prevented the proposal from advancing.

### 6. Decision Effect and Failure Diagnosis

#### Decision Effect

The changed-input test demonstrated that the corporate valuation component materially influences the investment decision.

At the original market price of $592.94, Ulta failed the corporate valuation eligibility requirement.

At the simulated market price of $300.00, Ulta passed the valuation requirement. However, the AI financial risk assessment continued to require human review.

The final system recommendation remained DEFER, but the primary reason for deferral changed from failed financial eligibility to required AI financial risk review.

The approved direct Ulta allocation remained 0%.

#### Failure Diagnosis

The conditional prediction concerning portfolio return and volatility did not materialize because the proposed allocation and portfolio assumptions were held constant.

The market price is an input to corporate valuation eligibility, but it does not automatically update portfolio expected returns, historical volatility, correlations, or portfolio weights.

This is a limitation of the current model rather than an observed calculation failure.

The model does not automatically translate valuation upside into a forward-looking expected return assumption.

Future development could evaluate a defensible valuation-linked expected return model, subject to independent financial validation.

#### Remaining Limitations

- Ulta's expected return remains illustrative.
- Indirect issuer exposure remains unverified.
- Ulta liquidity has not been independently validated.
- AI financial risk findings require human review.
- Calendar-year loss compliance requires clarification.
- Transaction costs have not been validated.
- SEC source reconciliation was completed by the author. Future financial forecasts and AI risk classifications remain subject to human judgment.
- The $300.00 price represents a simulated market condition. All reported test results are actual outputs from the executed application.

#### Final Committee Recommendation

**Investment action:** Maintain the existing portfolio without adding a direct Ulta allocation.

**System recommendation:** DEFER full adoption for investment decision use.

Reconsider the recommendation after validating portfolio assumptions, aggregate issuer exposure, liquidity, transaction costs, calendar-year loss compliance, and the financial risks identified by AI.

The changed-input test demonstrates the behavior of the integrated system but does not establish full investment mandate compliance.

---

## 8. Formal Automated Validation

### Test Execution

- Execution date: November 30, 2026
- Validation script: `capstone_validation.py`
- Results file: `outputs/capstone_validation_results.json`
- Overall formal validation status: PASS

### Reproduction Command

From the repository root with the virtual environment activated:

```bash
python capstone_validation.py
```

### Actual Validation Results

| Validation category | Total tests | Passed | Failed |
|---|---:|---:|---:|
| Baseline financial validation | 7 | 7 | 0 |
| Data integrity validation | 3 | 3 | 0 |
| Portfolio validation | 6 | 6 | 0 |
| Cross-component validation | 4 | 4 | 0 |
| AI decision gate validation | 6 | 6 | 0 |
| Load-bearing AI validation | 5 | 5 | 0 |
| Invalid input validation | 5 | 5 | 0 |
| **Total** | **36** | **36** | **0** |

All 36 formal automated validation tests passed.

The tests verify selected financial calculations, portfolio allocation consistency, historical data integrity, cross-component decision behavior, AI decision gates, and invalid input handling.

### Known-Answer Financial Checks

The integrated system reproduces the established corporate valuation and portfolio baseline results from the earlier projects.

| Financial metric | Recorded reference result |
|---|---:|
| Base intrinsic value per share | $393.71 |
| Downside valuation | $286.39 |
| Upside valuation | $463.74 |
| Maximum entry price | $334.66 |
| Existing portfolio expected return | 6.51% |
| Existing portfolio volatility | 9.44% |
| Existing reserve allocation | 20.00% |
| Existing modeled liquid allocation | 100.00% |

These reference results support continuity with the previous corporate and investment models.

They do not independently establish that the underlying financial assumptions are correct.

### Invalid Input Handling

The formal validation suite also tests invalid financial inputs to prevent unsupported calculations and decision outputs.

All five invalid input tests passed.

The passing results demonstrate that selected invalid inputs are rejected rather than silently incorporated into the investment recommendation.

### Supporting Evidence

- [Formal Validation Script](../capstone_validation.py)
- [Formal Validation Results](../outputs/capstone_validation_results.json)

---

## 9. Cross-Component Contradiction Validation

### Test Objective

Determine whether a favorable portfolio screening result can incorrectly override an unfavorable corporate valuation result.

### Actual Baseline Results

| Financial requirement | Observed result | Screening status |
|---|---|---|
| Expected portfolio return of at least 6.5% | 6.51% | PASS |
| Reserve allocation of at least 3% | 20.00% | PASS |
| Five-day liquidity screening of at least 90% | 95.00% | PASS |
| Direct issuer exposure no greater than 8% | 5.00% | PASS |
| Corporate valuation eligibility | Market price exceeds maximum entry price | FAIL |
| Complete financial validation | Unresolved evidence | INCOMPLETE |

The liquidity screening result is based on the existing Project 2 liquidity assumptions. Ulta is excluded from the confirmed liquid allocation.

Aggregate issuer exposure remains unverified.

### Contradiction Identified

The proposed portfolio satisfies the selected numerical screening thresholds.

However, Ulta's reference market price of $592.94 exceeds the maximum acceptable entry price of $334.66.

The corporate valuation component therefore classifies Ulta as ineligible.

This result is transferred directly to the investment decision engine.

### Actual Validation Results

| Cross-component test | Result |
|---|---|
| Portfolio screening passes numerical thresholds | PASS |
| Corporate valuation contradicts portfolio screen | PASS |
| Corporate failure reaches investment engine | PASS |
| Contradiction prevents capital allocation | PASS |

All four cross-component tests passed.

These four tests are included in the 36 formal validation tests and are not additional tests.

### Decision Effect

- Proposed direct Ulta allocation: 5%
- Approved direct Ulta allocation: 0%
- Investment action: Do not add Ulta at this time
- System recommendation: DEFER

The integrated system does not allow favorable portfolio screening to override a failed corporate valuation requirement.

The contradiction materially affects the investment decision and prevents unsupported capital allocation.

### Supporting Evidence

- [Integrated Decision Engine](../integration.py)
- [Proposed Portfolio Results](../outputs/proposed_portfolio.json)
- [Formal Validation Results](../outputs/capstone_validation_results.json)

---

## 10. Load-Bearing Generative AI Validation

### Test Objective

Determine whether the generative AI assessment materially affects decision progression when financial screening inputs are held constant.

A synthetic eligible corporate interface was used to isolate the investment decision engine.

The actual saved Purdue GenAI Studio assessment was compared against a synthetic low-risk AI control.

The synthetic control is not a genuine AI-generated response or a validated investment condition.

### Controlled Comparison

| Metric | Actual AI assessment | Synthetic low-risk control |
|---|---|---|
| Corporate eligibility fixture | PASS | PASS |
| Proposed Ulta allocation | 5% | 5% |
| Financial assumptions | Held constant | Held constant |
| Expected portfolio return | 6.51% | 6.51% |
| Portfolio volatility | 9.65% | 9.65% |
| AI risk severity | Moderate | Low |
| Human review required | Yes | No |
| AI decision gate | Blocked | Passed |
| System recommendation | DEFER | REVISE |
| Approved direct Ulta allocation | 0% | 0% |

### Actual Validation Results

| Load-bearing AI test | Result |
|---|---|
| Financial screening held constant | PASS |
| Actual AI evidence blocks progression | PASS |
| Synthetic low-risk control changes recommendation | PASS |
| AI changes decision progression | PASS |
| AI clearance does not authorize capital | PASS |

All five load-bearing AI tests passed.

These five tests are included in the 36 formal validation tests and are not additional tests.

### Financial Interpretation

The AI assessment is load-bearing because it changes the system's recommendation and required next step under identical financial screening conditions.

With the actual moderate-risk AI assessment, the system recommends DEFER pending financial risk review.

With the synthetic low-risk control, the system recommends REVISE and permits progression toward further due diligence.

Neither scenario authorizes capital because unresolved financial evidence and governance requirements remain.

The AI therefore affects the decision process rather than functioning solely as a financial commentary tool.

### Negative Control Testing

The AI decision gate was also tested against unavailable, invalid, and inconsistent AI evidence.

| Negative control | Expected behavior | Actual result |
|---|---|---|
| AI evidence unavailable | Block clearance | PASS |
| AI response invalid | Block clearance | PASS |
| Moderate risk without required review | Block clearance | PASS |

The decision engine fails closed when required AI evidence is missing or invalid.

These negative controls are included in the six AI decision gate tests within the formal validation suite.

### AI Guardrail Limitations

Automated AI validation checks the response structure, supporting evidence, and review policy.

It does not guarantee that the AI has correctly interpreted every financial disclosure or identified every material financial risk.

The actual assessment remains subject to human financial judgment.

A synthetic low-risk control is used only to demonstrate decision behavior and must not be interpreted as evidence that Ulta is a low-risk investment.

### Supporting Evidence

- [AI Analysis and Validation Code](../ai_analysis.py)
- [Actual AI Assessment](../outputs/ai_ulta_disclosure.json)
- [Integrated Decision Engine](../integration.py)
- [Formal Validation Results](../outputs/capstone_validation_results.json)

---

## 11. Locked Changed-Input Evidence Verification

The original controlled changed-input test was executed through the interactive Streamlit application after the human-authored AI-off prediction was committed and pushed to GitHub.

A subsequent reproducibility rerun generated a machine-readable evidence file.

### Evidence Details

- Prediction checkpoint: 9e71ca63f0c3aadbc250a0ca8051caddf07517ec
- Prediction checkpoint timestamp: November 30, 2026, 8:05:48 PM EST
- Execution type: Reproducibility rerun
- Evidence generation script: `run_locked_changed_input.py`
- Evidence file: `outputs/locked_changed_input.json`
- Evidence validation status: COMPLETED

### Reproduction Command

```bash
python run_locked_changed_input.py
```

This command performs a reproducibility rerun rather than recreating the original pre-execution prediction process.

Preserve the original evidence before generating a new output file.

### Actual Evidence Consistency Results

| Evidence check | Result |
|---|---|
| Prediction checkpoint matches | PASS |
| Recorded checkpoint precedes rerun | PASS |
| Original market price matches | PASS |
| Changed market price matches | PASS |
| Intrinsic value unchanged | PASS |
| Implied upside increased | PASS |
| Margin of safety increased | PASS |
| Corporate eligibility changed | PASS |
| Portfolio return unchanged | PASS |
| Portfolio volatility unchanged | PASS |
| Proposed allocation held constant | PASS |
| Portfolio weights held constant | PASS |
| AI assessment held constant | PASS |
| AI risk clearance remains blocked | PASS |
| No capital allocation authorized | PASS |
| System recommendation remains DEFER | PASS |
| Investment action changed | PASS |
| Corporate failure resolved | PASS |
| **Total** | **18/18 PASS** |

The 18 locked evidence consistency checks are separate from the 36 formal automated validation tests.

The checks establish consistency within the saved evidence and recorded timestamp ordering.

They do not independently authenticate prediction authorship or remote GitHub history.

The original prediction remains preserved in its pre-execution GitHub checkpoint.

### Supporting Evidence

- [Original Prediction Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec)
- [Saved Changed-Input Evidence](../outputs/locked_changed_input.json)
- [Changed-Input Reproduction Script](../run_locked_changed_input.py)
- [Formal Validation Results](../outputs/capstone_validation_results.json)

---

## 12. AI Interaction and Disposition Record

The following record identifies material uses of generative AI during development and financial analysis.

| AI tool or model | Interaction date | Purpose | Disposition |
|---|---|---|---|
| ChatGPT/Codex | During capstone development | Python development and integration | Reviewed and tested through application execution |
| ChatGPT/Codex | During capstone development | Debugging and validation design | Reviewed through automated validation |
| ChatGPT/Codex | During capstone development | Financial methodology review | Subject to human financial judgment |
| ChatGPT/Codex | November 30, 2026 | SEC source comparison assistance | Reviewed and personally verified by the author |
| ChatGPT/Codex | During capstone development and documentation revisions | Documentation assistance | Reviewed and revised by the author |
| Purdue GenAI Studio — gemma4:26b-a4b | November 30, 2026 | Original synthetic disclosure assessment | Challenged because moderate risk did not require human review |
| Purdue GenAI Studio — gemma4:26b-a4b | November 30, 2026 | Revised synthetic disclosure assessment | Accepted for testing after correcting the review policy |
| Purdue GenAI Studio — gemma4:26b-a4b | November 30, 2026 | Actual Ulta financial disclosure assessment | Retained as decision evidence, subject to human financial review |

The exact ChatGPT/Codex model versions and individual development interaction timestamps were not separately recorded.

The original and revised AI outputs, disclosure input, and actual saved AI assessment are retained as supporting evidence.

The original moderate-risk assessment was not rejected because of an established factual hallucination. It was challenged because the original review policy permitted an inappropriate level of automatic clearance.

The corrected policy requires human review for moderate, high, or insufficiently supported risk classifications.

### Human-Authored AI-Off Work

The locked changed-input prediction was independently authored and recorded by the author before execution.

The prediction was committed and pushed to GitHub before the controlled sensitivity test was performed.

Subsequent AI-assisted documentation and interpretation did not replace or substantively revise the original locked prediction.

### Responsibility for Financial Decisions

Generative AI was used to assist with development, analysis, and validation.

The author remains responsible for reviewing the financial evidence, determining the appropriateness of financial assumptions, and making the final investment recommendation.

---

## 13. Final Technical Repository Checkpoint

| Checkpoint detail | Result |
|---|---|
| Date | November 30, 2026 |
| Commit | d5caa34 |
| Commit message | Complete integrated validation and locked changed-input evidence |
| Branch | main |
| GitHub push | Successful |
| Working tree | Clean and synchronized |
| Formal automated validation | 36/36 PASS |
| Separate locked evidence consistency checks | 18/18 PASS |
| Locked changed-input status | COMPLETED |

[Completed Technical Validation Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/d5caa34)

The local `.env` file containing private API credentials was confirmed to be ignored and untracked before the technical checkpoint was committed.

The repository includes an example environment template without private credentials.

The saved AI evidence allows the recorded financial decision to be reproduced without requiring a private Purdue GenAI Studio API key.

---

## 14. Clean Repository Reproducibility Test

### Test Definition

| Test characteristic | Description |
|---|---|
| Test date | November 30, 2026 |
| Operating system | macOS (Apple Silicon) |
| Python version | 3.14.7 |
| Original repository checkpoint | c712099 |
| Corrected repository checkpoint | 1640d46 |
| Test environment | Independent GitHub clone and new virtual environment |
| Private API key required | No, for saved-evidence workflow |
| Private .env file present | No |

### Test Procedure

A separate copy of the GitHub repository was cloned outside the original development directory.

A new Python virtual environment was created.

The documented dependencies were installed, and the application and validation suite were executed using the saved financial and AI evidence.

The clean repository did not contain the private `.env` file.

### First Failure and Corrective Action

During the initial clean repository test, the Python command failed because the newly created virtual environment had not been activated.

The issue was resolved using:

```bash
source .venv/bin/activate
```

### Second Failure and Corrective Action

A second failure occurred during dependency installation.

The `requirements.txt` file incorrectly contained Git exclusion rules rather than Python package names.

As a result, dependency installation failed and Streamlit was unavailable.

The requirements file was corrected in the original repository, committed to GitHub, and retrieved by the independent testing repository.

The corrected requirements file contains:

```text
numpy
pandas
requests
streamlit
yfinance
python-dotenv
```

[Dependency Correction Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/1640d46)

Following the correction, all required dependencies installed successfully and the Streamlit server launched on port 8503.

No financial model calculations, AI assessment evidence, or locked prediction records were modified to resolve these failures.

### Tested Software Environment

| Software | Version |
|---|---|
| Python | 3.14.7 |
| NumPy | 2.5.5 |
| Pandas | 3.1.2 |
| Requests | 2.34.2 |
| Streamlit | 1.67.0 |
| yfinance | 1.8.0 |
| python-dotenv | 1.2.4 |

### Actual Reproducibility Results

| Test | Result |
|---|---|
| Independent GitHub clone | PASS |
| Fresh virtual environment | PASS |
| Private .env exclusion | PASS |
| Dependency installation after correction | PASS |
| Streamlit server launch | PASS |
| Formal automated validation | 36/36 PASS |
| Failed formal validation tests | 0 |
| Separate locked evidence checks | 18/18 PASS |
| Locked changed-input evidence status | COMPLETED |
| Saved AI assessment validation without private .env file | PASS |

### Reproducibility Conclusion

The corrected repository successfully reproduced the formal validation results and locked evidence consistency checks in an independent Python environment.

The initial installation failures demonstrated the importance of testing the application outside its original development environment.

Correcting the dependency file improved repository usability and reproducibility.

The saved-evidence workflow does not require the evaluator to obtain a private Purdue GenAI Studio API key.

These results establish successful technical reproducibility within the tested environment.

They do not establish complete financial mandate compliance, independent market data provider accuracy, or investment suitability.

The tested dependency versions are recorded above. Future package updates may affect compatibility because the requirements file does not currently pin exact versions.

### Supporting Evidence

- [Original Documentation Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/c712099)
- [Dependency Correction Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/1640d46)
- [Clean Repository Documentation Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/cb8ea39)
- [Installation Instructions](../README.md)
- [Requirements File](../requirements.txt)

---

## 15. Remaining Financial and Governance Limitations

Although the integrated financial decision system passed its recorded validation tests, several limitations prevent unconditional investment approval and full system adoption.

| Limitation | Decision implication | Required resolution |
|---|---|---|
| Illustrative Ulta forward expected return | Return objective may not be achieved under different assumptions | Independently validate forward return |
| Hybrid covariance methodology | Estimated portfolio risk depends on mixed assumptions | Review and validate covariance methodology |
| Different financial reference dates | Corporate and portfolio inputs may reflect different market conditions | Refresh inputs and reconcile dates |
| Retrospective adjusted prices | Historical estimates may not represent fully point-in-time information | Review data revisions and provenance |
| Unverified indirect issuer exposure | Aggregate issuer exposure may exceed the mandate limit | Obtain underlying fund holdings |
| Unverified Ulta-specific liquidity | Complete liquidity compliance is not established | Validate liquidity under the mandate |
| Unvalidated transaction costs | Actual investment returns may differ from modeled returns | Incorporate trading and implementation costs |
| Unresolved calendar-year loss requirement | Full mandate compliance cannot be established | Obtain governance clarification and validate the rule |
| AI financial risk classification | Automated assessment may be incomplete or incorrect | Require human financial review |
| Market price not linked to expected return | Valuation improvement does not automatically improve modeled portfolio return | Evaluate a defensible valuation-linked return methodology |
| Unpinned dependencies | Future software changes may affect reproducibility | Consider a version-locked environment |

These limitations are incorporated into the investment recommendation rather than treated as immaterial disclosures.

The integrated system does not authorize capital while required financial and governance evidence remains unresolved.

---

## 16. Decision Conditions and Monitoring Triggers

The proposed decision horizon is annual portfolio return and risk evaluation with ongoing monitoring and reassessment when material conditions change.

### Conditions Before Investment Approval

- Ulta satisfies the corporate valuation eligibility policy.
- Forward expected return assumptions are independently validated.
- Portfolio risk methodology is reviewed.
- Aggregate issuer exposure is verified.
- Ulta-specific liquidity is validated.
- AI-identified financial risks receive human review.
- Transaction costs are incorporated or otherwise resolved.
- Calendar-year loss compliance is clarified and validated.

### Monitoring and Reversal Triggers

| Trigger | Required response |
|---|---|
| Ulta market price reaches or falls below $334.66 | Refresh intrinsic valuation and reconsider eligibility |
| Expected portfolio return falls below 6.5% | Reassess portfolio allocation |
| Reserve allocation falls below 3% | Restore reserve compliance |
| Five-day liquidity falls below 90% | Review and correct liquidity exposure |
| Non-exempt issuer exposure exceeds 8% | Reduce or reject the exposure |
| New material operating margin or cash-flow disclosure | Refresh corporate and AI risk analysis |
| AI evidence becomes unavailable, invalid, outdated, or inconsistent | Block clearance and require review |
| Material changes to financial assumptions or governance requirements | Revalidate the integrated decision |

The $334.66 maximum entry price is conditional on the recorded intrinsic valuation and 15% margin-of-safety policy.

It must be recalculated if underlying valuation assumptions materially change.

---

## 17. Supporting Evidence Index

### AI Evidence

- [Original AI Test](../outputs/ai_original_test.json)
- [Revised AI Test](../outputs/ai_revised_test.json)
- [Actual Ulta AI Assessment](../outputs/ai_ulta_disclosure.json)
- [Financial Disclosure Input](../data/ulta_disclosure.txt)
- [AI Analysis and Validation Code](../ai_analysis.py)
- [AI Execution Script](../run_ai_disclosure.py)

### Primary Financial Sources

- [Ulta SEC Form 10-K](https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/ulta-20260131x10k.htm)
- [SEC Filing Index](https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/0001104659-26-035243-index.htm)
- [Yahoo Finance](https://finance.yahoo.com/)

### Financial Models and Data

- [Corporate Valuation Code](../project1_ulta.py)
- [Original Portfolio Analysis Code](../project2_portfolio.py)
- [Expanded Portfolio Model](../capstone_portfolio.py)
- [Integrated Decision Engine](../integration.py)
- [Historical Price Dataset](../data/capstone_monthly_prices.csv)
- [Calculated Market Inputs](../outputs/capstone_market_inputs.json)
- [Proposed Portfolio Results](../outputs/proposed_portfolio.json)

### Validation Evidence

- [Formal Validation Script](../capstone_validation.py)
- [Formal Validation Results](../outputs/capstone_validation_results.json)
- [Locked Changed-Input Evidence](../outputs/locked_changed_input.json)
- [Changed-Input Reproduction Script](../run_locked_changed_input.py)

### Immutable Repository Checkpoints

| Checkpoint | GitHub evidence |
|---|---|
| Initial integrated baseline | [dafbe865](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/dafbe8654ed9d2994dfa8d2d7959da93a3258d47) |
| Human-authored prediction | [9e71ca63](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec) |
| Completed technical validation | [d5caa34](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/d5caa34) |
| Capstone documentation | [c712099](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/c712099) |
| Dependency correction | [1640d46](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/1640d46) |
| Clean repository documentation | [cb8ea39](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/cb8ea39) |

### Additional Project Documentation

- [Main Repository README](../README.md)
- [Investment Committee Decision Memo](decision-memo.md)
- [Capstone Launch Post](launch-post.md)
- [Integrated GitHub Repository](https://github.com/blancoaaliah-crypto/FIN439-Capstone)

---

## 18. Final Validation Conclusion

The integrated financial decision system passed all 36 formal automated validation tests and all 18 separate locked changed-input evidence consistency checks.

The system successfully demonstrated:

- Reuse and integration of corporate valuation and portfolio analysis.
- Transfer of material corporate valuation eligibility into the investment decision.
- Detection of conflicting corporate and portfolio screening results.
- Load-bearing generative AI decision behavior.
- AI challenge and correction.
- Human-authored AI-off prediction.
- Preservation of the pre-execution prediction checkpoint.
- Actual controlled changed-input execution.
- Comparison of predicted and actual results.
- Financial decision effect and failure diagnosis.
- Primary-source SEC disclosure reconciliation.
- Conservative handling of unresolved evidence.
- Rejection of invalid financial inputs.
- Clean repository reproducibility.
- Documentation and correction of observed installation failures.

The changed-input test demonstrated that improved corporate valuation eligibility does not automatically establish portfolio suitability or eliminate AI-identified financial risk.

The load-bearing AI comparison demonstrated that generative AI materially affects decision progression while remaining subject to financial constraints and human review.

The clean repository test demonstrated that the recorded application and validation workflow can be reproduced in an independent Python environment without private API credentials.

The remaining financial and governance limitations prevent unconditional investment approval or full system adoption.

### Final Investment Action

Maintain the existing Meridian Foundation Reserve portfolio without authorizing a direct Ulta allocation.

### Final System Recommendation

**DEFER** full adoption pending further financial and governance validation.

### Final Committee Ask

Authorize additional due diligence rather than immediate capital allocation.

Reconsider the recommendation only after the remaining financial evidence, AI-identified risks, and governance requirements have been addressed.

The analysis and final decision are my own. AI assisted with development, validation, and documentation.

This project is for educational purposes only and does not constitute investment advice.
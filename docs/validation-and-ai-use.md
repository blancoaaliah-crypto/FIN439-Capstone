Validation and AI Use

AI Tools Used

ChatGPT: Python development, financial integration, debugging, and validation planning.

Purdue GenAI Studio — gemma4:26b-a4b: Interpretation of financial disclosures and qualitative financial risk assessment.

Interaction date: November 30, 2026.

The analysis and final decision are my own. This project is for educational purposes and does not constitute investment advice.

AI Challenge and Correction

Original AI Execution

The initial AI component was tested using a synthetic financial disclosure concerning promotional activity, operating expenses, operating margins, and cash flows.

The AI identified margin risk and classified its severity as moderate. Although its response passed the original automated validation checks, it indicated that additional human review was not required.

Challenge

The disclosure did not quantify the magnitude or probability of the financial risk. Therefore, automatically clearing a moderate risk without additional review could create an inappropriate level of confidence.

Correction

The AI prompt and Python validation guard were revised to require human review for moderate, high, or insufficiently supported risk classifications. The revised prompt also instructed the AI not to guess when evidence was insufficient.

Actual Revised Result

The revised AI response continued to classify the risk as moderate but changed the human-review requirement from false to true. The response passed the revised automated validation checks with zero reported errors.

Decision Implication

Under the proposed capstone review policy, moderate financial risks cannot automatically receive investment clearance. Human review is required before proceeding.

Remaining Limitations

The revised AI continued to assign a moderate severity classification despite limited quantitative evidence. Automated validation confirms response structure and quotation matching but does not independently establish the correctness of the AI's financial interpretation.

The initial test used synthetic evidence rather than an actual Ulta Beauty disclosure. Authentic disclosure testing and integration into the committee decision remain pending.

Supporting Evidence

outputs/ai_original_test.json

outputs/ai_revised_test.json

ai_analysis.py

Additional Validation

Pending further financial, integration, sensitivity, and reproducibility testing.

Ulta Beauty Financial Disclosure Test

Data Source

Company: Ulta Beauty, Inc.

Filing: Form 10-K

Filing date: March 26, 2026

Fiscal year ended: January 31, 2026

Section: Item 7 — Management's Discussion and Analysis

Input file: data/ulta_disclosure.txt

AI model: gemma4:26b-a4b

Execution date: November 30, 2026

Actual AI Results

Risk category: Margin

Risk severity: Moderate

Automated validation: PASS

Validation errors: Zero

Human review required: True

Financial Interpretation

The AI identified rising SG&A expenses as a risk to Ulta's operating profitability. SG&A increased from 24.9% to 26.6% of sales, while operating margin declined from 13.9% to 12.4%.

The financial relationship identified by the AI is consistent with the supplied financial data. However, the persistence and future magnitude of these expenses remain uncertain.

Decision Implication

The AI assessment supports additional review of operating margin assumptions before approving an investment in Ulta Beauty.

Under the proposed capstone review policy, the investment cannot receive automatic approval while the AI review requirement remains unresolved.

Limitations

The AI does not independently forecast future operating margins or determine intrinsic value. Its severity classification requires human judgment. The extracted financial figures also require independent reconciliation against the original SEC filing.

Supporting Evidence

data/ulta_disclosure.txt

run_ai_disclosure.py

outputs/ai_ulta_disclosure.json

ai_analysis.py

## Baseline Repository Checkpoint

- Date: November 30, 2026
- Initial commit hash: dafbe8654ed9d2994dfa8d2d7959da93a3258d47
- Short commit hash: dafbe86
- Branch: main
- Formal validation: 36/36 tests passed
- Repository status: Clean and synchronized with GitHub
- Locked changed-input test: Pending

This commit establishes the baseline system before
the locked changed-input test is performed.

## Locked Changed-Input Record

### 1. Test Definition

- Changed input: Ulta market price
- Original value: $592.94 per share
- Changed value: $300.00 per share
- Scenario type: Hypothetical sensitivity test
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

The changed market price improved Ulta's valuation
attractiveness without changing its estimated intrinsic
value. The margin of safety increased to 23.80%,
exceeding the required 15% threshold.

The corporate valuation eligibility result changed
from FAIL to PASS and was transferred into the
investment decision engine.

However, the saved AI assessment continued to identify
moderate financial risk requiring human review.
No direct Ulta allocation was authorized.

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

The main valuation predictions matched the actual
results. The portfolio return and volatility did not
increase because the proposed allocation remained
fixed at 5% and the expected return, volatility and
correlation assumptions were unchanged.

The investment action partially matched the prediction.
Ulta became eligible under the corporate valuation
policy, but the AI financial risk assessment and
unresolved investment evidence prevented the proposal
from advancing.

### 6. Decision Effect and Failure Diagnosis

#### Decision Effect

The changed-input test demonstrated that the corporate
valuation component materially influences the
investment decision.

At the original market price of $592.94, Ulta failed
the corporate valuation eligibility requirement.

At the hypothetical market price of $300.00, Ulta
passed the valuation requirement. However, the AI
financial risk assessment continued to require human
review.

The final system recommendation remained DEFER, but
the primary reason for deferral changed from failed
financial eligibility to required AI financial risk
review.

The approved direct Ulta allocation remained 0%.

#### Failure Diagnosis

The conditional prediction concerning portfolio return
and volatility did not materialize because the proposed
allocation and portfolio assumptions were held constant.

The market price is an input to corporate valuation
eligibility, but it does not automatically update
portfolio expected returns, historical volatility,
correlations or portfolio weights.

This is a limitation of the current model rather than
an observed calculation failure. The model does not
automatically translate valuation upside into a
forward-looking expected return assumption.

Future development could evaluate a defensible
valuation-linked expected return model, subject to
independent financial validation.

#### Remaining Limitations

- Ulta's expected return remains illustrative.
- Indirect issuer exposure remains unverified.
- Ulta liquidity has not been independently validated.
- AI financial risk findings require human review.
- Calendar-year loss compliance requires clarification.
- Transaction costs have not been validated.
- Independent SEC source reconciliation remains pending.
- The hypothetical price is not a refreshed market quote.

#### Final Committee Recommendation

Investment action: Maintain the existing portfolio
without adding a direct Ulta allocation.

System recommendation: DEFER full adoption for
investment decision use.

Reconsider the recommendation after validating
portfolio assumptions, aggregate issuer exposure,
liquidity, transaction costs, calendar-year loss
compliance and the financial risks identified by AI.

The changed-input test demonstrates the behavior of
the integrated system but does not establish full
investment mandate compliance.

## Independent SEC Source Reconciliation

- Verification date: November 30, 2026
- Company: Ulta Beauty, Inc. (NASDAQ: ULTA)
- Source: SEC Form 10-K
- Fiscal year: 2025
- Fiscal year-end: January 31, 2026
- Filing date: March 26, 2026
- SEC accession number: 0001104659-26-035243
- Disclosure location: Item 7, pages 38–39
- Supporting financial statements: Item 8, page 54
- Verification method: AI-assisted comparison against
  the original SEC filing and EDGAR filing index.

### Primary Sources

SEC Form 10-K:
https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/ulta-20260131x10k.htm

SEC Filing Index:
https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/0001104659-26-035243-index.htm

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

The supporting quotation in data/ulta_disclosure.txt
matches an excerpt from management's discussion of
SG&A expenses on page 39.

The quotation is abbreviated and excludes the final
reference to higher store expenses. This does not
materially contradict the original disclosure.

The reported monetary values were correctly converted
from thousands to millions.

### AI Financial Interpretation Review

The AI identified margin-related financial risk.

The reported financial data support this interpretation:

- Gross margin increased by 0.3 percentage points.
- SG&A as a percentage of sales increased by
  1.7 percentage points.
- Operating margin decreased by 1.5 percentage points.
- SG&A expense growth exceeded net sales growth.
- Operating income decreased despite revenue growth.

The AI's interpretation of margin pressure is
consistent with the reported historical financial data.

However, continued future margin deterioration is
a conditional risk rather than an established forecast.
The moderate risk classification is an AI-generated
judgment, not a classification reported by Ulta or
the SEC.

### Verification Verdict

Source metadata: PASS
Financial data reconciliation: PASS
Supporting quotation: PASS — accurate excerpt
AI interpretation: Supported, subject to human review

No material discrepancies were identified in the
reviewed disclosure extract.

The original disclosure input and saved AI response
are preserved to maintain reproducibility.

This verification does not establish the accuracy
of future forecasts, the complete corporate valuation,
or full investment mandate compliance.

### AI Use Disclosure

ChatGPT assisted with comparing the disclosure
extract against the original SEC filing and
documenting the reconciliation.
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

The initial test used synthetic evidence rather than an actual Ulta Beauty disclosure. Subsequent testing used an actual Ulta financial disclosure, and the resulting AI assessment was integrated into the committee decision engine.

Supporting Evidence

outputs/ai_original_test.json

outputs/ai_revised_test.json

ai_analysis.py

Additional Validation

Subsequent financial, integration, sensitivity, and AI decision validation was completed. All 36 formal automated tests and 18 separate locked changed-input evidence checks passed.

Clean repository reproducibility testing remains pending.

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
- The $300.00 price represents a simulated market condition. All reported test results are actual outputs from the executed application.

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

Formal Automated Validation

Test Execution

Execution date: November 30, 2026

Validation script: capstone_validation.py

Results file: outputs/capstone_validation_results.json

Overall formal validation status: PASS

Reproduction Command

python capstone_validation.py

Actual Validation Results

Validation category

Total tests

Passed

Failed

Baseline financial validation

7

7

0

Data integrity validation

3

3

0

Portfolio validation

6

6

0

Cross-component validation

4

4

0

AI decision gate validation

6

6

0

Load-bearing AI validation

5

5

0

Invalid input validation

5

5

0

Total

36

36

0

All 36 formal automated validation tests passed.

The tests verify selected financial calculations, portfolio allocation consistency, historical data integrity, cross-component decision behavior, AI decision gates, and invalid input handling.

The passing results do not establish complete financial accuracy or full investment mandate compliance.

Formal validation evidence

Financial Data Integrity and Traceability

The expanded historical market dataset contains five assets and 63 monthly adjusted price observations, resulting in 62 monthly return observations.

Data provider: Yahoo Finance through yfinance

First price observation: January 31, 2021

Final price observation: March 31, 2026

Dataset: data/capstone_monthly_prices.csv

Market input calculations: capstone_market_inputs.py

Recorded market inputs: outputs/capstone_market_inputs.json

Data Integrity Results

Validation check

Result

Historical cutoff date

PASS

Shared monthly observations

PASS

Monthly date continuity

PASS

Duplicate date check

PASS

Positive price check

PASS

Missing observation check

PASS

SHA-256 dataset hash verification

PASS

Original Project 2 return reconciliation

PASS

The maximum monthly return difference between the original Project 2 dataset and the expanded dataset was 0.00000076, below the specified tolerance of 0.0001.

The dataset hash confirms that the current dataset matches the recorded version. It does not independently establish the accuracy of the original market data provider.

Historical adjusted prices may include retrospective adjustments and should not be treated as a fully verified point-in-time dataset.

The corporate valuation reference date and portfolio risk estimation cutoff differ. This timing limitation is retained in the investment recommendation.

Cross-Component Contradiction Validation

Test Objective

Determine whether a favorable portfolio screening result can incorrectly override an unfavorable corporate valuation result.

Actual Baseline Results

Financial requirement

Observed result

Screening status

Expected portfolio return of at least 6.5%

6.51%

PASS

Reserve allocation of at least 3%

20.00%

PASS

Five-day liquidity screening of at least 90%

95.00%

PASS

Direct issuer exposure no greater than 8%

5.00%

PASS

Corporate valuation eligibility

Market price exceeds maximum entry price

FAIL

Complete financial validation

Unresolved evidence

INCOMPLETE

The liquidity screening result is based on the existing Project 2 liquidity assumptions. Ulta is excluded from the confirmed liquid allocation.

Aggregate issuer exposure remains unverified.

Contradiction Identified

The proposed portfolio satisfies the selected numerical screening thresholds. However, Ulta's reference market price of $592.94 exceeds the maximum acceptable entry price of $334.66.

The corporate valuation component therefore classifies Ulta as ineligible.

This result is transferred directly to the investment decision engine.

Actual Validation Results

Cross-component test

Result

Portfolio screening passes numerical thresholds

PASS

Corporate valuation contradicts portfolio screen

PASS

Corporate failure reaches investment engine

PASS

Contradiction prevents capital allocation

PASS

All four cross-component tests passed.

These four tests are included in the 36 formal validation tests and are not additional tests.

Decision Effect

Proposed direct Ulta allocation: 5%

Approved direct Ulta allocation: 0%

Investment action: Do not add Ulta at this time

System recommendation: DEFER

The integrated system does not allow favorable portfolio screening to override a failed corporate valuation requirement.

Load-Bearing Generative AI Validation

Test Objective

Determine whether the generative AI assessment materially affects decision progression when financial screening inputs are held constant.

A synthetic eligible corporate interface was used to isolate the investment decision engine. The actual saved Purdue GenAI Studio assessment was compared against a synthetic low-risk AI control.

The synthetic control is not a genuine AI-generated response or a validated investment condition.

Controlled Comparison

Metric

Actual AI assessment

Synthetic low-risk control

Corporate eligibility fixture

Pass

Pass

Proposed Ulta allocation

5%

5%

Financial assumptions

Held constant

Held constant

Expected portfolio return

6.51%

6.51%

Portfolio volatility

9.65%

9.65%

AI risk severity

Moderate

Low

Human review required

Yes

No

AI decision gate

Blocked

Passed

System recommendation

DEFER

REVISE

Approved direct Ulta allocation

0%

0%

Actual Validation Results

Load-bearing AI test

Result

Financial screening held constant

PASS

Actual AI evidence blocks progression

PASS

Synthetic low-risk control changes recommendation

PASS

AI changes decision progression

PASS

AI clearance does not authorize capital

PASS

All five load-bearing AI tests passed.

These five tests are included in the 36 formal validation tests and are not additional tests.

Financial Interpretation

The AI assessment is load-bearing because it changes the system's recommendation and required next step under identical financial screening conditions.

With the actual moderate-risk AI assessment, the system recommends DEFER pending financial risk review.

With the synthetic low-risk control, the system recommends REVISE and permits progression toward further due diligence.

Neither scenario authorizes capital because unresolved financial evidence and governance requirements remain.

Negative Control Testing

The AI decision gate was also tested against unavailable, invalid, and inconsistent AI evidence.

Negative control

Expected behavior

Actual result

AI evidence unavailable

Block clearance

PASS

AI response invalid

Block clearance

PASS

Moderate risk without required review

Block clearance

PASS

The decision engine fails closed when required AI evidence is missing or invalid.

These negative controls are included in the six AI decision gate tests within the formal validation suite.

Locked Changed-Input Evidence Verification

The original controlled changed-input test was executed through the interactive Streamlit application after the human-authored AI-off prediction was committed and pushed to GitHub.

A subsequent reproducibility rerun generated a machine-readable evidence file.

Prediction checkpoint: 9e71ca63f0c3aadbc250a0ca8051caddf07517ec

Prediction checkpoint timestamp: November 30, 2026, 8:05:48 PM EST

Execution type: Reproducibility rerun

Evidence generation script: run_locked_changed_input.py

Evidence file: outputs/locked_changed_input.json

Evidence validation status: COMPLETED

Actual Evidence Consistency Results

Evidence check

Result

Prediction checkpoint matches

PASS

Recorded checkpoint precedes rerun

PASS

Original market price matches

PASS

Changed market price matches

PASS

Intrinsic value unchanged

PASS

Implied upside increased

PASS

Margin of safety increased

PASS

Corporate eligibility changed

PASS

Portfolio return unchanged

PASS

Portfolio volatility unchanged

PASS

Proposed allocation held constant

PASS

Portfolio weights held constant

PASS

AI assessment held constant

PASS

AI risk clearance remains blocked

PASS

No capital allocation authorized

PASS

System recommendation remains DEFER

PASS

Investment action changed

PASS

Corporate failure resolved

PASS

Total

18/18 PASS

The 18 locked evidence consistency checks are separate from the 36 formal automated validation tests.

The checks establish consistency within the saved evidence and recorded timestamp ordering. They do not independently authenticate prediction authorship or remote GitHub history.

The original prediction remains preserved in its pre-execution GitHub checkpoint.

Original prediction checkpoint

Saved changed-input evidence

AI Interaction and Disposition Record

AI tool or model

Purpose

Disposition

ChatGPT

Python development and integration

Reviewed and tested through application execution

ChatGPT

Debugging and validation design

Reviewed through automated validation

ChatGPT

Financial methodology review

Subject to human financial judgment

ChatGPT

Documentation assistance

Reviewed and revised by the author

Purdue GenAI Studio — gemma4:26b-a4b

Original synthetic disclosure assessment

Challenged because moderate risk did not require human review

Purdue GenAI Studio — gemma4:26b-a4b

Revised synthetic disclosure assessment

Accepted for testing after the review policy was corrected

Purdue GenAI Studio — gemma4:26b-a4b

Actual Ulta financial disclosure assessment

Retained as decision evidence, subject to human financial review

The exact ChatGPT model version used during each development interaction was not separately recorded.

The original and revised AI outputs, disclosure input, and actual saved AI assessment are retained as supporting evidence.

The original moderate-risk assessment was not rejected because of an established factual hallucination. It was challenged because the original review policy permitted an inappropriate level of automatic clearance.

The corrected policy requires human review for moderate, high, or insufficiently supported risk classifications.

The AI-off changed-input prediction was independently authored and recorded by the author before execution.

Final Technical Repository Checkpoint

Date: November 30, 2026

Commit: d5caa34

Commit message: Complete integrated validation and locked changed-input evidence

Branch: main

GitHub push: Successful

Working tree: Clean and synchronized

Formal automated validation: 36/36 PASS

Separate locked evidence consistency checks: 18/18 PASS

Locked changed-input status: COMPLETED

Technical repository checkpoint

The local .env file containing private API credentials was confirmed to be ignored and untracked before the technical checkpoint was committed.

Clean Repository Reproducibility

Status: Pending.

The final clean repository test will evaluate whether a new user can clone the repository, install the documented dependencies, launch the application, reproduce the baseline decision, and execute the validation suite using the saved AI evidence.

The test will document the execution environment, observed results, any initial failure, corrective action, and final reproducibility status.

No clean repository execution result is claimed until this test is completed.

Final Validation Conclusion

The integrated financial decision system passed all 36 formal automated validation tests and all 18 separate locked changed-input evidence consistency checks.

The system successfully demonstrated:

Reuse and integration of corporate valuation and portfolio analysis.

Transfer of material corporate valuation eligibility into the investment decision.

Detection of conflicting corporate and portfolio screening results.

Load-bearing generative AI decision behavior.

AI challenge and correction.

Controlled changed-input execution.

Preservation of the pre-execution prediction checkpoint.

Comparison of predicted and actual results.

Conservative handling of unresolved evidence.

Rejection of invalid financial inputs.

The remaining limitations prevent unconditional investment approval or full system adoption.

Final Investment Action

Maintain the existing Meridian Foundation Reserve portfolio without authorizing a direct Ulta allocation.

Final System Recommendation

DEFER full adoption pending further financial and governance validation.

The investment committee should authorize additional due diligence rather than immediate capital allocation.

The analysis and final decision are my own. AI assisted with development, validation, and documentation. This project is for educational purposes only and does not constitute investment advice.

Clean Repository Reproducibility Test

Test Definition

Test date: November 30, 2026

Operating system: macOS (Apple Silicon)

Python version: 3.14.7

Original repository checkpoint: c712099

Corrected repository checkpoint: 1640d46

Test environment: Independent GitHub clone and newly created Python virtual environment

Private API key required: No, for the saved-evidence workflow

Private .env file present: No

First Failure and Corrective Action

During the initial clean repository test, the Python command failed because the newly created virtual environment had not been activated.

The issue was resolved using source .venv/bin/activate.

A second failure occurred during dependency installation. The requirements.txt file incorrectly contained Git exclusion rules rather than Python package names. As a result, dependency installation failed and Streamlit was unavailable.

The requirements file was corrected in the original repository, committed to GitHub, and retrieved by the independent testing repository.

Correction checkpoint:

https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/1640d46

Following the correction, all required dependencies installed successfully and the Streamlit server launched on port 8503.

No financial model calculations, AI assessment evidence, or locked prediction records were modified to resolve these failures.

Tested Software Environment

Software

Version

Python

3.14.7

NumPy

2.5.5

Pandas

3.1.2

Requests

2.34.2

Streamlit

1.67.0

yfinance

1.8.0

python-dotenv

1.2.4

Actual Reproducibility Results

Test

Result

Independent GitHub clone

PASS

Fresh virtual environment

PASS

Private .env exclusion

PASS

Dependency installation after correction

PASS

Streamlit server launch

PASS

Formal automated validation

36/36 PASS

Failed formal validation tests

0

Separate locked evidence checks

18/18 PASS

Locked changed-input evidence status

COMPLETED

Saved AI assessment validation without private .env file

PASS

Reproducibility Conclusion

The corrected repository successfully reproduced the formal validation results and locked evidence consistency checks in an independent Python environment.

The initial installation failures demonstrated the importance of testing the application outside its original development environment. Correcting the dependency file improved repository usability and reproducibility.

The saved-evidence workflow does not require the evaluator to obtain a private Purdue GenAI Studio API key.

These results establish successful technical reproducibility within the tested environment. They do not establish complete financial mandate compliance, independent source accuracy, or investment suitability.

The tested dependency versions are recorded above. Future package updates may affect compatibility because the requirements file does not currently pin exact versions.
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

- Prediction date and time: [Actual date and time]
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

- Prediction commit hash: Pending
- GitHub commit link: Pending

### 4. Actual Changed-Input Results

Pending execution.

### 5. Predicted Versus Actual Comparison

Pending execution.

### 6. Decision Effect and Failure Diagnosis

Pending execution.
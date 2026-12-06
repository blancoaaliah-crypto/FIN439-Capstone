# FIN 43900 — Integrated Financial Decision System

## AI Use Disclosure

Codex/ChatGPT assisted with code development, debugging, financial methodology review, validation design, and documentation. Purdue GenAI Studio, using the `gemma4:26b-a4b` model, generated the financial disclosure risk assessment.

The locked AI-off prediction was independently authored before execution. The financial analysis and final decision are my own. This project is for educational purposes only and does not constitute investment advice.

**Course:** FIN 43900 — AI-Augmented Finance  
**Institution:** Purdue University  
**Semester:** Fall 2026

---

## 1. Project Overview

This capstone integrates corporate valuation, portfolio management, and generative AI into one interactive financial decision system.

The application combines my Project 1 analysis of Ulta Beauty, Inc. (NASDAQ: ULTA) with my Project 2 portfolio analysis for the Meridian Foundation Reserve.

**Intended user:** Meridian Foundation Reserve Investment Committee.

**Decision:** Determine whether Ulta should receive a direct allocation within the foundation's existing portfolio.

**Decision horizon:** Annual portfolio return and risk evaluation with ongoing monitoring and reassessment when material financial or market conditions change.

The application provides two distinct outputs:

1. An investment action concerning the proposed Ulta allocation.
2. A system recommendation concerning adoption of the integrated financial decision system.

## 2. Executive Decision

| Decision metric | Baseline result |
|---|---:|
| Ulta reference market price | $592.94 |
| Estimated intrinsic value | $393.71 |
| Implied upside/downside | -33.60% |
| Margin of safety | -50.60% |
| Maximum entry price | $334.66 |
| Existing portfolio expected return | 6.51% |
| Existing portfolio volatility | 9.44% |
| Proposed portfolio expected return | 6.51% |
| Proposed portfolio volatility | 9.65% |
| Proposed direct Ulta allocation | 5.00% |
| Approved direct Ulta allocation | 0.00% |
| AI financial risk classification | Moderate |
| Investment action | Do not add Ulta |
| System recommendation | DEFER |

**Investment action:** Maintain the existing portfolio without adding direct exposure to Ulta.

**System recommendation:** DEFER full adoption pending additional financial and governance validation.

Although the proposed portfolio satisfies selected numerical screening thresholds, Ulta fails the corporate valuation eligibility requirement. Additional financial evidence and human review are also required.

## 3. Project Integration

### Project 1 — Corporate Finance

The corporate component reuses the discounted cash flow methodology developed in Project 1.

The application calculates:

- Intrinsic value per share.
- Downside, base, and upside valuation scenarios.
- Implied upside or downside.
- Margin of safety.
- Maximum acceptable entry price.
- Corporate valuation eligibility.

A 15% margin-of-safety requirement is introduced as an additional capstone screening policy.

Corporate valuation eligibility is transferred directly to the investment decision engine. A positive proposed Ulta allocation cannot receive approval when this requirement fails.

[Original Project 1 Repository](https://github.com/blancoaaliah-crypto/Project-1)

### Project 2 — Investment Management

The investment component reuses the Meridian Foundation Reserve portfolio, expected return assumptions, risk assumptions, and mandate screening methodology developed in Project 2.

The proposed portfolio reallocates five percentage points from the global equity index fund to Ulta.

| Asset | Existing portfolio | Proposed portfolio |
|---|---:|---:|
| Treasury bills | 0% | 0% |
| Treasury 10-year note | 20% | 20% |
| Investment-grade bond fund | 25% | 25% |
| Global equity index fund | 55% | 50% |
| Ulta Beauty | 0% | 5% |
| Total | 100% | 100% |

[Original Project 2 Repository](https://github.com/blancoaaliah-crypto/FIN43900-Project2/tree/main/burry/Project%202)

### Integrated Decision Process

1. Calculate corporate intrinsic value and valuation eligibility.
2. Transfer corporate eligibility to the investment component.
3. Calculate proposed portfolio return, volatility, and mandate screening results.
4. Load and validate the generative AI financial risk assessment.
5. Evaluate financial contradictions and unresolved evidence.
6. Produce an investment action and system recommendation.

The corporate and investment components are connected through a material financial decision input rather than operating as independent applications.

## 4. Investment Mandate

The following requirements are carried forward from Project 2.

| Requirement | Threshold |
|---|---:|
| Expected annual portfolio return | At least 6.5% |
| Reserve-eligible allocation | At least 3% |
| Five-day liquidity | At least 90% |
| Non-exempt issuer exposure | No more than 8% |

The proposed portfolio satisfies selected numerical screening thresholds under the recorded assumptions.

However, aggregate issuer exposure, Ulta-specific liquidity, forward expected return, transaction costs, and the calendar-year loss requirement remain unresolved.

Passing numerical screening thresholds does not establish complete mandate compliance.

## 5. Installation and Setup

### Requirements

- Python 3
- Git
- Internet access for initial dependency installation
- Purdue GenAI Studio API access only if generating a fresh AI assessment

The clean repository test was completed using Python 3.14.7 on macOS.

### Clone the Repository

```bash
git clone https://github.com/blancoaaliah-crypto/FIN439-Capstone.git
cd FIN439-Capstone
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Required packages are listed in [requirements.txt](requirements.txt).

## 6. Launch the Application

From the main repository directory, run:

```bash
python -m streamlit run capstone_app.py
```

Open the local URL displayed in the terminal.

The application contains five primary sections:

1. Executive decision summary.
2. Corporate valuation.
3. Portfolio analysis.
4. Validation and AI evidence.
5. Investment committee recommendation.

The sidebar allows the user to change Ulta's market price input and proposed portfolio allocation.

### Reproduce the Baseline

Set the application inputs to:

- Ulta market price: $592.94
- Proposed Ulta allocation: 5%

The expected system recommendation is DEFER, with an approved direct Ulta allocation of 0%.

The application uses the saved AI assessment included in the repository. A private API key is not required to reproduce the recorded decision.

## 7. Generative AI Configuration

| Configuration | Value |
|---|---|
| Platform | Purdue GenAI Studio |
| Model | gemma4:26b-a4b |
| API base URL | https://genai.rcac.purdue.edu/api |
| Input | Ulta fiscal 2025 financial disclosure extract |
| Output | Structured financial risk assessment |

[Purdue GenAI Studio](https://genai.rcac.purdue.edu/)

[Purdue RCAC API Documentation](https://docs.rcac.purdue.edu/services/genai/api/)

### Optional Fresh AI Execution

Users with authorized Purdue GenAI Studio access may generate a fresh assessment.

Create a local `.env` file using [.env.example](.env.example) as a template.

```env
GENAI_API_KEY=your_own_api_key
GENAI_BASE_URL=https://genai.rcac.purdue.edu/api
GENAI_MODEL=gemma4:26b-a4b
```

Test the API connection:

```bash
python test_ai_connection.py
```

Generate a financial disclosure assessment:

```bash
python run_ai_disclosure.py
```

The API key must remain private. The `.env` file is excluded from version control through `.gitignore`.

Fresh AI execution may produce different outputs and replace the saved assessment. Preserve the original evidence before generating a new response.

## 8. Load-Bearing Generative AI

Generative AI interprets financial disclosure language and identifies financial risks that are not directly established by numerical portfolio calculations.

The assessment evaluates:

- Financial risk category.
- Risk severity.
- Supporting disclosure evidence.
- Potential financial impact.
- Human review requirements.

The AI component is implemented in [ai_analysis.py](ai_analysis.py), including the `build_prompt()` and `validate_response()` functions.

The assessment is generated through [run_ai_disclosure.py](run_ai_disclosure.py).

The validated output is incorporated into [integration.py](integration.py) through `load_ai_assessment()` and `ai_decision_gate()`.

### Financial Disclosure Assessment

The AI identified moderate margin-related financial risk based on Ulta's reported operating performance.

| Financial metric | FY2024 | FY2025 |
|---|---:|---:|
| Gross margin | 38.8% | 39.1% |
| SG&A as a percentage of sales | 24.9% | 26.6% |
| Operating margin | 13.9% | 12.4% |

The increase in SG&A expenses relative to sales contributed to operating margin pressure despite an improvement in gross margin.

The AI assessment requires human review before the investment can progress.

### AI Challenge and Correction

An initial controlled AI assessment classified financial risk as moderate without requiring human review.

The prompt and validation policy were revised to require review for moderate, high, or insufficiently supported risk assessments.

The revised assessment required human review. The actual Ulta disclosure assessment also classified the risk as moderate and required review.

### Controlled AI Comparison

| Metric | Actual AI assessment | Synthetic low-risk control |
|---|---|---|
| Financial screening inputs | Held constant | Held constant |
| AI risk severity | Moderate | Low |
| AI clearance | Blocked | Passed |
| System recommendation | DEFER | REVISE |
| Approved Ulta allocation | 0% | 0% |

This controlled comparison demonstrates that the AI assessment changes decision progression under identical financial screening inputs.

The synthetic control is not an actual AI-generated assessment or an investment approval.

Missing, invalid, or inconsistent AI evidence cannot grant investment clearance.

[Saved AI Disclosure Assessment](outputs/ai_ulta_disclosure.json)

## 9. Financial Methodology

### Corporate Valuation

The corporate component reuses the discounted cash flow methodology developed in Project 1.

| Scenario | Estimated value per share |
|---|---:|
| Downside | $286.39 |
| Base | $393.71 |
| Upside | $463.74 |

The following conventions are used:

- Implied upside = Intrinsic value / Market price - 1
- Margin of safety = 1 - Market price / Intrinsic value
- Maximum entry price = Intrinsic value × (1 - 15%)

### Portfolio Analysis

Expected portfolio return is calculated as the weighted average of asset expected returns.

Portfolio volatility is calculated using portfolio weights and a covariance matrix.

The model retains the original Project 2 expected return and risk assumptions for the four existing asset classes.

Ulta's risk inputs are estimated from historical monthly adjusted prices.

| Ulta input | Value |
|---|---:|
| Historical annualized arithmetic return | 17.41% |
| Historical annualized geometric return | 12.86% |
| Historical annualized volatility | 31.98% |
| Illustrative forward expected return | 8.00% |
| Minimum required Ulta return at proposed weight | 7.80% |

The illustrative 8% forward return assumption matches the existing global equity expected return assumption. This avoids automatically treating Ulta's higher historical return as a reliable forward forecast.

The assumption remains unvalidated.

The proposed portfolio uses a hybrid covariance approach combining Project 2 assumptions with historically estimated Ulta risk inputs.

## 10. Data Sources and Provenance

### Corporate Financial Data

| Source detail | Description |
|---|---|
| Company | Ulta Beauty, Inc. |
| Ticker | ULTA |
| Source | SEC Form 10-K |
| Fiscal year | 2025 |
| Fiscal year ended | January 31, 2026 |
| Recorded filing date | March 26, 2026 |
| Disclosure section | Item 7 — Management's Discussion and Analysis |
| Reference market price date | October 16, 2026 |

[SEC Form 10-K](https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/ulta-20260131x10k.htm)

[Preserved Financial Disclosure Extract](data/ulta_disclosure.txt)

The disclosure extract is used as evidence for the AI assessment. AI validation does not independently establish the accuracy of every source claim or financial interpretation.

### Portfolio Market Data

Historical adjusted prices were obtained through Yahoo Finance using the `yfinance` Python package.

| Asset | Ticker |
|---|---|
| Treasury bills | SGOV |
| Treasury 10-year note proxy | IEF |
| Investment-grade bond fund | LQD |
| Global equity index fund | VT |
| Ulta Beauty | ULTA |

Historical estimation window:

- First monthly price observation: January 31, 2021
- Last monthly price observation: March 31, 2026
- Monthly price observations: 63
- Monthly return observations: 62

Daily adjusted closing prices were converted to month-end observations. Monthly percentage returns were calculated from consecutive observations.

Arithmetic returns were annualized by multiplying monthly mean returns by 12. Monthly standard deviations were annualized using the square root of 12. Correlations were estimated from the shared monthly return observations.

The dataset was checked for missing observations, duplicate dates, continuity, positive prices, and the specified cutoff.

[Historical Price Dataset](data/capstone_monthly_prices.csv)

[Calculated Historical Market Inputs](outputs/capstone_market_inputs.json)

The historical dataset is checked against its recorded SHA-256 hash.

The original Project 2 monthly returns were reconciled against the expanded dataset. The maximum observed monthly return difference was 0.00000076, below the permitted tolerance of 0.0001.

Corporate valuation and portfolio risk estimation use different reference dates. Historical adjusted prices may also contain retrospective adjustments.

## 11. Validation and Reproducibility

Run the formal validation suite:

```bash
python capstone_validation.py
```

### Formal Validation Results

| Validation category | Passed |
|---|---:|
| Baseline financial validation | 7/7 |
| Data integrity validation | 3/3 |
| Portfolio validation | 6/6 |
| Cross-component validation | 4/4 |
| AI decision gate validation | 6/6 |
| Load-bearing AI validation | 5/5 |
| Invalid input validation | 5/5 |
| **Total formal validation** | **36/36** |

The locked changed-input evidence was reviewed separately using 18 additional consistency checks. All 18 passed.

These checks are not included in the original 36-test count.

### Clean Repository Reproducibility

A separate clean repository was downloaded and tested using a new virtual environment without the private `.env` file.

Two setup issues were identified and corrected:

1. The virtual environment was not initially activated. Activating the environment resolved the Python command issue.
2. The dependency file initially contained invalid entries. The requirements file was corrected and committed to GitHub.

After these corrections:

| Reproducibility check | Result |
|---|---|
| Clean repository clone | PASS |
| New virtual environment | PASS |
| Private .env absent | PASS |
| Dependency installation | PASS |
| Streamlit server launch | PASS |
| Formal validation | 36/36 PASS |
| Locked evidence validation | 18/18 PASS |
| Locked record status | COMPLETED |

[Dependency Correction Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/1640d46)

The dependencies are not pinned to exact versions, so future package changes may affect reproducibility.

### Saved Validation Evidence

- [Formal Validation Results](outputs/capstone_validation_results.json)
- [Locked Changed-Input Evidence](outputs/locked_changed_input.json)
- [Saved AI Disclosure Assessment](outputs/ai_ulta_disclosure.json)
- [Historical Market Inputs](outputs/capstone_market_inputs.json)
- [Proposed Portfolio Analysis](outputs/proposed_portfolio.json)

Passing these tests establishes selected calculation and decision behavior. It does not establish full investment mandate compliance.

## 12. Cross-Component Contradiction

The proposed portfolio satisfies selected expected return, reserve, liquidity, and direct issuer screening thresholds.

However, the corporate valuation component identifies Ulta as ineligible because its reference market price exceeds the maximum acceptable entry price.

The integrated decision engine identifies this contradiction and prevents capital allocation.

A favorable portfolio screen cannot override an unfavorable corporate valuation decision.

## 13. Locked Changed-Input Test

A controlled changed-input sensitivity test was executed by reducing Ulta's market price input from $592.94 to $300.00 while holding the proposed allocation and all other modeled inputs constant.

Before executing the test, I independently developed and recorded my human-authored, AI-off prediction. The prediction was committed and pushed to GitHub before the changed-input scenario was executed.

The test was then performed using the integrated Streamlit application. Actual results were observed, recorded, and compared against my original prediction.

A subsequent reproducibility rerun generated a permanent JSON evidence file, which passed all 18 separate automated evidence consistency checks.

**Prediction checkpoint:**

[9e71ca63f0c3aadbc250a0ca8051caddf07517ec](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec)

**Recorded checkpoint timestamp:** November 30, 2026, 8:05:48 PM EST.

### Actual Results

The $300.00 market price represents a simulated market condition, while all reported results are actual outputs generated by the executed application.

| Metric | Baseline | Changed input |
|---|---:|---:|
| Market price | $592.94 | $300.00 |
| Intrinsic value | $393.71 | $393.71 |
| Implied upside | -33.60% | 31.24% |
| Margin of safety | -50.60% | 23.80% |
| Corporate eligibility | FAIL | PASS |
| Proposed portfolio return | 6.51% | 6.51% |
| Proposed portfolio volatility | 9.65% | 9.65% |
| Approved Ulta allocation | 0% | 0% |
| System recommendation | DEFER | DEFER |

The lower market price improves corporate valuation eligibility without changing intrinsic value.

Portfolio return and volatility remain unchanged because the proposed allocation and portfolio assumptions are held constant.

The investment action changes from not adding Ulta due to failed financial eligibility to not adding Ulta pending AI financial risk review.

Resolving one financial constraint does not automatically resolve other financial or governance requirements.

### Reproduce the Scenario

```bash
python run_locked_changed_input.py
```

This command performs a reproducibility rerun and writes results to `outputs/locked_changed_input.json`.

Preserve the original evidence before executing a new rerun.

The complete original prediction, comparison, decision effect, and failure diagnosis are documented in the [Validation and AI Use Record](docs/validation-and-ai-use.md).

## 14. Repository Structure

```text
FIN439-Capstone/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── capstone_app.py
├── integration.py
├── capstone_validation.py
├── capstone_portfolio.py
├── capstone_market_inputs.py
├── evaluate_capstone_portfolio.py
├── create_capstone_price_data.py
├── run_locked_changed_input.py
├── ai_analysis.py
├── run_ai_disclosure.py
├── test_ai_connection.py
├── project1_ulta.py
├── project2_portfolio.py
├── project2_app.py
├── project2_signals.py
├── project2_validation.py
├── peer_inputs.csv
├── monthly_prices.csv
├── data/
├── outputs/
├── docs/
└── tests/
```

The repository also retains supporting files from Projects 1 and 2.

### Main Application Components

| File | Responsibility |
|---|---|
| `capstone_app.py` | Interactive Streamlit dashboard |
| `integration.py` | Corporate and investment decision integration |
| `project1_ulta.py` | Reused corporate valuation methodology |
| `project2_portfolio.py` | Reused portfolio methodology and mandate |
| `capstone_portfolio.py` | Expanded portfolio calculations |
| `capstone_market_inputs.py` | Historical return and risk estimation |
| `evaluate_capstone_portfolio.py` | Proposed portfolio evaluation |
| `ai_analysis.py` | AI prompt and output validation |
| `run_ai_disclosure.py` | Purdue GenAI Studio assessment execution |
| `capstone_validation.py` | Formal validation and evidence checks |
| `run_locked_changed_input.py` | Controlled sensitivity reproducibility |

## 15. Investment Recommendation and Conditions

### Investment Action

Maintain the existing Meridian Foundation Reserve portfolio and do not authorize a direct Ulta allocation at this time.

### System Recommendation

DEFER full adoption of the integrated decision system pending additional validation.

### Conditions Before Approval

- Ulta satisfies the corporate valuation eligibility policy.
- Forward expected return and risk assumptions are independently reviewed.
- Aggregate issuer exposure is verified.
- Ulta-specific liquidity is validated.
- AI-identified financial risks receive human review.
- Transaction costs and the calendar-year loss requirement are resolved.

### Monitoring and Reversal Triggers

| Trigger | Required response |
|---|---|
| Ulta price reaches or falls below $334.66 | Refresh valuation and reconsider eligibility |
| Expected portfolio return falls below 6.5% | Reassess portfolio allocation |
| Reserve allocation falls below 3% | Restore reserve compliance |
| Five-day liquidity falls below 90% | Review portfolio liquidity |
| Non-exempt issuer exposure exceeds 8% | Reduce or reject exposure |
| New material margin or cash-flow disclosure | Refresh financial and AI risk analysis |
| AI evidence becomes unavailable, invalid, or outdated | Block clearance and require review |

### Committee Ask

Maintain the existing allocation and authorize further due diligence rather than approve an immediate Ulta investment.

Defer full system adoption until the remaining financial and governance requirements are resolved.

## 16. Limitations

- Intrinsic value depends on financial forecasts and valuation assumptions.
- Historical adjusted prices may contain retrospective adjustments.
- Corporate valuation and portfolio risk inputs use different reference dates.
- Ulta's forward expected return is illustrative.
- The hybrid covariance approach requires additional validation.
- Monthly prices do not establish five-day liquidity.
- Aggregate issuer exposure remains unverified.
- Transaction costs are not fully modeled.
- The calendar-year loss requirement requires further clarification.
- AI risk severity is a judgment rather than a reported financial fact.
- AI outputs may vary between executions.
- AI output validation does not replace human review of source evidence.
- A lower market price does not automatically change assumed portfolio expected return.
- Automated validation cannot establish complete financial accuracy or investment mandate compliance.
- The locked changed-input test demonstrates one controlled scenario rather than all possible market conditions.
- Future dependency changes may affect reproducibility.

## 17. Supporting Documentation

- [Decision Memo](docs/decision-memo.md)
- [Validation and AI Use Record](docs/validation-and-ai-use.md)
- [Launch Post](docs/launch-post.md)
- [Saved Integrated Financial Decision Output](outputs/decision-summary.md)

## 18. Videos and Transcripts

### Video 1 — How I Built the System with AI

- Maximum duration: 6 minutes
- Video link: https://youtu.be/xFegRwR_BAY
- Transcript link: https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/docs/Video%201%20Transcript%20-%20How%20I%20Built%20it%20with%20AI.docx

### Video 2 — Technical Overview

- Maximum duration: 10 minutes
- Video link: https://youtu.be/TCCXyecrmh4
- Transcript link: https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/docs/Video%202%20Transcript%20-%20Technical%20Overview.docx

### Video 3 — Investment Committee Presentation

- Maximum duration: 8 minutes
- Video link: https://youtu.be/bOkh76cCCGM
- Transcript link: https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/docs/Video%203%20Transcript%20-%20Investment%20Committee%20Presentation.docx

Video links, transcripts, durations, and timestamp references will be finalized before submission.

## 19. Repository Checkpoints

| Checkpoint | Commit |
|---|---|
| Initial integrated baseline | [dafbe865](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/dafbe8654ed9d2994dfa8d2d7959da93a3258d47) |
| Locked prediction checkpoint | [9e71ca63](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec) |
| Completed technical validation | [d5caa34](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/d5caa34) |
| Capstone documentation | [c712099](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/c712099) |
| Dependency correction | [1640d46](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/1640d46) |
| Clean repository documentation | [cb8ea39](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/cb8ea39) |

## 20. Final Conclusion

This capstone demonstrates how corporate valuation, portfolio management, and generative AI can be integrated into a financial decision system with explicit validation and governance requirements.

The system identifies financial contradictions, evaluates changes in material inputs, incorporates AI-generated financial risk evidence, and prevents unsupported investment approval.

The final recommendation is to maintain the existing portfolio, authorize no direct Ulta allocation, and defer full system adoption until the remaining financial and governance limitations are resolved.

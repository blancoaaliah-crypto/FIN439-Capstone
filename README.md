FIN 43900 — Integrated Financial Decision System

AI Use Disclosure

Codex/ChatGPT assisted with code development, debugging, financial methodology review, validation design, and documentation. Purdue GenAI Studio was used to generate the financial disclosure risk assessment that informs the integrated investment decision.

AI-generated outputs were reviewed, challenged, and subjected to validation checks. Responsibility for the final financial analysis, assumptions, and investment decision remains with the author.

This project is for educational purposes only and does not constitute investment advice.

Author: Aaliah Blanco
Course: FIN 43900 — AI-Augmented Finance
Institution: Purdue University
Semester: Fall 2026

1. Project Overview

This capstone integrates corporate valuation, portfolio management, and generative AI into a single interactive financial decision system.

The application combines my Project 1 analysis of Ulta Beauty, Inc. (NASDAQ: ULTA) with my Project 2 portfolio analysis for the Meridian Foundation Reserve.

The primary objective is to determine whether Ulta should receive a direct allocation within the foundation's portfolio while considering corporate valuation, portfolio risk, investment mandate requirements, and AI-assisted financial risk analysis.

The application provides two distinct outputs:

An investment action concerning the proposed Ulta allocation.

A system recommendation concerning adoption of the integrated decision system.

2. Executive Decision

Decision metric

Baseline result

Ulta reference market price

$592.94

Estimated intrinsic value

$393.71

Implied upside

-33.60%

Margin of safety

-50.60%

Maximum entry price

$334.66

Existing portfolio expected return

6.51%

Existing portfolio volatility

9.44%

Proposed portfolio expected return

6.51%

Proposed portfolio volatility

9.65%

Proposed direct Ulta allocation

5.00%

Approved direct Ulta allocation

0.00%

AI financial risk classification

Moderate

Investment action

Do not add Ulta

System recommendation

DEFER

The system recommends maintaining the existing portfolio without adding direct exposure to Ulta.

Although the proposed portfolio satisfies selected numerical screening thresholds, Ulta fails the corporate valuation eligibility requirement. Additional financial evidence and human review are also required.

Full adoption of the integrated system should be deferred until the remaining financial and governance limitations are resolved.

3. Project Integration

Project 1 — Corporate Finance

The corporate finance component estimates Ulta's intrinsic value using discounted cash flow analysis.

The application calculates:

Intrinsic value per share.

Downside, base, and upside valuation scenarios.

Implied upside or downside.

Margin of safety.

Maximum acceptable entry price.

Corporate valuation eligibility.

A 15% margin-of-safety requirement is used as an additional capstone screening policy.

Corporate valuation eligibility is transferred directly to the investment decision engine. A proposed positive Ulta allocation cannot receive approval when this requirement fails.

Original repository:

https://github.com/blancoaaliah-crypto/Project-1

Project 2 — Investment Management

The investment component uses the Meridian Foundation Reserve portfolio developed in Project 2.

The existing portfolio is compared against a proposed portfolio that reallocates five percentage points from the global equity index fund to Ulta.

Asset

Existing portfolio

Proposed portfolio

Treasury bills

0%

0%

Treasury 10-year note

20%

20%

Investment-grade bond fund

25%

25%

Global equity index fund

55%

50%

Ulta Beauty

0%

5%

Total

100%

100%

Original repository:

https://github.com/blancoaaliah-crypto/FIN43900-Project2/tree/main/burry/Project%202

Integrated Decision Process

Calculate corporate intrinsic value and valuation eligibility.

Transfer corporate eligibility to the investment component.

Calculate proposed portfolio return, volatility, and mandate screening results.

Load and validate the generative AI financial risk assessment.

Evaluate financial contradictions and unresolved evidence.

Produce an investment action and system recommendation.

The corporate and investment components are therefore connected through a material financial decision input rather than operating as independent applications.

4. Investment Mandate

The following requirements are carried forward from Project 2.

Requirement

Threshold

Expected annual portfolio return

At least 6.5%

Reserve-eligible allocation

At least 3%

Five-day liquidity

At least 90%

Non-exempt issuer exposure

No more than 8%

The proposed portfolio satisfies the selected numerical screening thresholds under the recorded assumptions.

However, aggregate issuer exposure, Ulta-specific liquidity, forward expected return, transaction costs, and the calendar-year loss requirement remain unresolved.

Passing the numerical screening thresholds does not establish complete mandate compliance.

5. Installation and Setup

Requirements

Python 3

Git

Internet access for initial dependency installation

Purdue GenAI Studio API access only if generating a fresh AI assessment

Clone the Repository

git clone https://github.com/blancoaaliah-crypto/FIN439-Capstone.git
cd FIN439-Capstone

Create a Virtual Environment

python3 -m venv .venv

Activate the environment on macOS or Linux:

source .venv/bin/activate

On Windows PowerShell:

.venv\Scripts\Activate.ps1

Install Dependencies

python -m pip install -r requirements.txt

Required packages are listed in requirements.txt.

6. Launch the Application

From the main repository directory, run:

python -m streamlit run capstone_app.py

Open the local URL displayed in the terminal.

The application contains five primary sections covering:

Executive decision summary.

Corporate valuation.

Portfolio analysis.

Validation and AI evidence.

Investment committee recommendation.

The sidebar allows the user to change Ulta's hypothetical market price and proposed portfolio allocation.

The application uses the saved AI assessment included in the repository. A private API key is not required to reproduce the recorded decision using this evidence.

7. Generative AI Configuration

The financial disclosure assessment was generated using Purdue GenAI Studio.

Platform: Purdue GenAI Studio

Model: gemma4:26b-a4b

API base URL: https://genai.rcac.purdue.edu/api

Input: Ulta Beauty fiscal 2025 financial disclosure extract

Output: Structured financial risk assessment

Platform:

https://genai.rcac.purdue.edu/

Optional Fresh AI Execution

Users with authorized Purdue GenAI Studio access may generate a fresh assessment.

Create a local .env file using .env.example as a template.

GENAI_API_KEY=your_own_api_key
GENAI_BASE_URL=https://genai.rcac.purdue.edu/api
GENAI_MODEL=gemma4:26b-a4b

Test the API connection:

python test_ai_connection.py

Generate a financial disclosure assessment:

python run_ai_disclosure.py

The API key must remain private. The .env file is excluded from version control through .gitignore.

Fresh AI execution may produce different outputs and may replace the saved assessment. Preserve the original evidence before generating a new response.

8. Load-Bearing Generative AI

Generative AI performs a financial disclosure risk assessment that affects the investment decision process.

The assessment evaluates:

Financial risk category.

Risk severity.

Supporting disclosure evidence.

Potential financial impact.

Human review requirements.

The AI identified moderate margin-related financial risk based on Ulta's reported operating performance.

Financial metric

FY2024

FY2025

Gross margin

38.8%

39.1%

SG&A as a percentage of sales

24.9%

26.6%

Operating margin

13.9%

12.4%

The increase in SG&A expenses relative to sales contributed to operating margin pressure despite an improvement in gross margin.

The AI assessment requires human review before the investment can progress.

AI Challenge and Correction

An initial controlled AI assessment classified the financial risk as moderate without requiring human review.

The prompt and validation policy were revised to require review for moderate, high, or insufficiently supported risk assessments.

The revised assessment required human review.

The actual Ulta disclosure assessment also classified the risk as moderate and required review.

Controlled AI Comparison

Metric

Actual AI assessment

Synthetic low-risk control

Financial screening inputs

Held constant

Held constant

AI risk severity

Moderate

Low

AI clearance

Blocked

Passed

System recommendation

DEFER

REVISE

Approved Ulta allocation

0%

0%

This controlled comparison demonstrates that the AI assessment changes decision progression under identical financial inputs.

The synthetic control is not an actual AI-generated assessment or an investment approval.

Missing, invalid, or inconsistent AI evidence cannot grant investment clearance.

9. Financial Methodology

Corporate Valuation

The corporate component reuses the discounted cash flow methodology developed in Project 1.

The valuation scenarios are:

Scenario

Estimated value per share

Downside

$286.39

Base

$393.71

Upside

$463.74

Implied upside is calculated as:

Implied upside = Intrinsic value / Market price - 1

Margin of safety is calculated as:

Margin of safety = 1 - Market price / Intrinsic value

Maximum entry price is calculated as:

Maximum entry price = Intrinsic value × (1 - 15%)

Portfolio Analysis

Expected portfolio return is calculated as the weighted average of asset expected returns.

Portfolio volatility is calculated using portfolio weights and a covariance matrix.

The model retains the original Project 2 expected return and risk assumptions for the four existing asset classes.

Ulta's risk inputs are estimated from historical monthly adjusted prices.

Ulta input

Value

Historical annualized arithmetic return

17.41%

Historical annualized geometric return

12.86%

Historical annualized volatility

31.98%

Illustrative forward expected return

8.00%

Minimum required Ulta return at proposed weight

7.80%

The 8% forward return assumption is illustrative and is not independently validated.

Historical returns are not treated as guaranteed future performance.

The proposed portfolio uses a hybrid covariance approach combining Project 2 assumptions with historically estimated Ulta risk inputs.

10. Data Sources and Provenance

Corporate Financial Data

Company: Ulta Beauty, Inc.

Ticker: ULTA

Source: SEC Form 10-K

Fiscal year: 2025

Fiscal year ended: January 31, 2026

Recorded filing date: March 26, 2026

Disclosure section: Item 7 — Management's Discussion and Analysis

Reference market price date: October 16, 2026

SEC filing:

https://www.sec.gov/Archives/edgar/data/1403568/000110465926035243/ulta-20260131x10k.htm

The disclosure extract used by the AI is preserved in:

data/ulta_disclosure.txt

Portfolio Market Data

Historical adjusted prices were obtained through Yahoo Finance using the yfinance Python package.

Asset

Ticker

Treasury bills

SGOV

Treasury 10-year note proxy

IEF

Investment-grade bond fund

LQD

Global equity index fund

VT

Ulta Beauty

ULTA

Historical estimation window:

First monthly price observation: January 31, 2021

Last monthly price observation: March 31, 2026

Monthly price observations: 63

Monthly return observations: 62

The dataset is preserved in:

data/capstone_monthly_prices.csv

The historical dataset is checked against its recorded SHA-256 hash.

The original Project 2 monthly returns were reconciled against the expanded dataset. The maximum observed monthly return difference was 0.00000076, below the permitted tolerance of 0.0001.

Corporate valuation and portfolio risk estimation use different reference dates. This limitation is explicitly recognized.

11. Validation and Reproducibility

Run the formal validation suite:

python capstone_validation.py

Recorded validation results:

Validation category

Passed

Baseline financial validation

7/7

Data integrity validation

3/3

Portfolio validation

6/6

Cross-component validation

4/4

AI decision gate validation

6/6

Load-bearing AI validation

5/5

Invalid input validation

5/5

Total formal validation

36/36

The locked changed-input evidence was reviewed separately using 18 additional consistency checks. All 18 passed in the recorded technical validation run.

These checks are not included in the original 36-test count.

Validation outputs:

Formal validation results

Locked changed-input evidence

Saved AI disclosure assessment

Historical market inputs

Proposed portfolio analysis

Passing these tests establishes selected calculation and decision behavior. It does not establish full investment mandate compliance.

12. Cross-Component Contradiction

The proposed portfolio satisfies the selected expected return, reserve, liquidity, and direct issuer screening thresholds.

However, the corporate valuation component identifies Ulta as ineligible because its reference market price exceeds the maximum acceptable entry price.

The integrated decision engine identifies this contradiction and prevents capital allocation.

This demonstrates that a favorable portfolio screen cannot override an unfavorable corporate valuation decision.

13. Locked Changed-Input Test

A controlled changed-input sensitivity test was executed by reducing Ulta's market price input from $592.94 to $300.00 while holding the proposed allocation and all other modeled inputs constant.

Before executing the test, I independently developed and recorded my human-authored, AI-off prediction. The prediction was committed and pushed to GitHub before the changed-input scenario was executed.

The test was then performed using the integrated Streamlit application. Actual results were observed, recorded, and compared against my original prediction. A subsequent reproducibility rerun generated a permanent JSON evidence file, which passed all 18 separate automated evidence consistency checks.

Prediction checkpoint:

9e71ca63f0c3aadbc250a0ca8051caddf07517ec

View prediction checkpoint

Recorded checkpoint timestamp:

November 30, 2026, 8:05:48 PM EST.

Actual Results: The $300.00 market price represents a simulated market condition, while all reported results are actual outputs generated by the executed application.

Metric

Baseline

Changed input

Market price

$592.94

$300.00

Intrinsic value

$393.71

$393.71

Implied upside

-33.60%

31.24%

Margin of safety

-50.60%

23.80%

Corporate eligibility

Fail

Pass

Proposed portfolio return

6.51%

6.51%

Proposed portfolio volatility

9.65%

9.65%

Approved Ulta allocation

0%

0%

System recommendation

DEFER

DEFER

The lower market price improves corporate valuation eligibility without changing intrinsic value.

Portfolio return and volatility remain unchanged because the proposed allocation and portfolio assumptions are held constant.

The investment action changes from not adding Ulta due to failed financial eligibility to not adding Ulta pending AI financial risk review.

The test demonstrates that resolving one financial constraint does not automatically resolve other financial or governance requirements.

Reproduce the Scenario

python run_locked_changed_input.py

This command performs a reproducibility rerun and writes the results to outputs/locked_changed_input.json.

Preserve the original evidence before executing a new rerun.

The complete prediction, comparison, and failure diagnosis are documented in docs/validation-and-ai-use.md.

14. Repository Structure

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

The repository also retains supporting files from Projects 1 and 2.

15. Investment Recommendation and Conditions

Investment Action

Maintain the existing Meridian Foundation Reserve portfolio and do not authorize a direct Ulta allocation at this time.

System Recommendation

DEFER full adoption of the integrated decision system pending additional validation.

Conditions Before Approval

Ulta satisfies the corporate valuation eligibility policy.

Forward expected return and risk assumptions are independently reviewed.

Aggregate issuer exposure is verified.

Ulta-specific liquidity is validated.

AI-identified financial risks receive human review.

Transaction costs and the calendar-year loss requirement are resolved.

Monitoring and Reversal Triggers

Trigger

Required response

Ulta price reaches or falls below $334.66

Refresh valuation and reconsider eligibility

Expected portfolio return falls below 6.5%

Reassess portfolio allocation

Reserve allocation falls below 3%

Restore reserve compliance

Five-day liquidity falls below 90%

Review portfolio liquidity

Non-exempt issuer exposure exceeds 8%

Reduce or reject exposure

New material margin or cash-flow disclosure

Refresh financial and AI risk analysis

AI evidence becomes unavailable, invalid, or outdated

Block AI clearance and require review

The investment committee is asked to maintain the existing allocation and authorize further due diligence rather than approve an immediate Ulta investment.

16. Limitations

Intrinsic value depends on financial forecasts and valuation assumptions.

Historical adjusted prices may contain retrospective adjustments.

Corporate valuation and portfolio risk inputs use different reference dates.

Ulta's forward expected return is illustrative.

The hybrid covariance approach requires additional validation.

Monthly prices do not establish five-day liquidity.

Aggregate issuer exposure remains unverified.

Transaction costs are not fully modeled.

The calendar-year loss requirement requires further clarification.

AI risk severity is a judgment rather than a reported financial fact.

AI outputs may vary between executions.

A lower market price does not automatically change the assumed portfolio expected return.

Automated validation cannot establish complete financial accuracy or investment mandate compliance.

The locked changed-input test demonstrates one controlled scenario rather than all possible market conditions.

17. Supporting Documentation

Validation and AI Use Record

Decision Memo

Launch Post

18. Demonstration Videos and Transcripts

Video 1 — Application Demonstration

Video link: Pending

Transcript link: Pending

Video 2 — Technical Code Walkthrough

Video link: Pending

Transcript link: Pending

Video 3 — Investment Committee Presentation

Video link: Pending

Transcript link: Pending

Video links, transcripts, durations, and timestamp references will be finalized before submission.

19. Repository Checkpoints

Checkpoint

Commit

Initial integrated baseline

dafbe8654ed9d2994dfa8d2d7959da93a3258d47

Locked prediction checkpoint

9e71ca63f0c3aadbc250a0ca8051caddf07517ec

Completed technical validation

d5caa34

View completed technical validation checkpoint

20. Final Conclusion

This capstone demonstrates how corporate valuation, portfolio management, and generative AI can be integrated into a financial decision system with explicit validation and governance requirements.

The system identifies financial contradictions, evaluates changes in material inputs, incorporates AI-generated financial risk evidence, and prevents unsupported investment approval.

The final recommendation is to maintain the existing portfolio, authorize no direct Ulta allocation, and defer full system adoption until the remaining financial and governance limitations are resolved.
# Integrated Financial Decision — Saved Output

## AI Use Disclosure

Codex/ChatGPT assisted with development, validation, and documentation. Purdue GenAI Studio, using gemma4:26b-a4b, generated the financial disclosure risk assessment.

The analysis and final decision are my own. This project is for educational purposes only and does not constitute investment advice.

## Output Reference Dates

- Integrated analysis execution: November 30, 2026
- Corporate market price reference: October 16, 2026
- Historical portfolio estimation window: January 2021–March 2026
- Ulta financial reporting period ended: January 31, 2026
- SEC filing date: March 26, 2026
- AI assessment execution: November 30, 2026

This document summarizes recorded application results. It does not represent live market data.

## Corporate Valuation Results

| Metric | Result |
|---|---:|
| Reference market price | $592.94 |
| Base intrinsic value | $393.71 |
| Downside valuation | $286.39 |
| Upside valuation | $463.74 |
| Implied upside/downside | -33.60% |
| Margin of safety | -50.60% |
| Required margin of safety | 15.00% |
| Maximum entry price | $334.66 |
| Corporate valuation eligibility | FAIL |

## Portfolio Allocation Results

| Asset | Existing portfolio | Proposed portfolio |
|---|---:|---:|
| Treasury bills | 0% | 0% |
| Treasury 10-year notes | 20% | 20% |
| Investment-grade bonds | 25% | 25% |
| Global equity index | 55% | 50% |
| Ulta Beauty | 0% | 5% |
| Total | 100% | 100% |

## Portfolio Financial Results

| Metric | Existing portfolio | Proposed portfolio |
|---|---:|---:|
| Expected annual return | 6.51% | 6.51% |
| Annualized volatility | 9.44% | 9.65% |
| Reserve allocation | 20.00% | 20.00% |
| Modeled confirmed five-day liquidity | 100.00% | 95.00% |
| Direct Ulta exposure | 0.00% | 5.00% |

Ulta's forward expected return assumption is an illustrative 8%.

The proposed portfolio's aggregate issuer exposure and complete mandate compliance remain unverified.

## Investment Mandate Screening

| Requirement | Proposed result | Status |
|---|---:|---|
| Expected return of at least 6.5% | 6.51% | PASS |
| Reserve allocation of at least 3% | 20.00% | PASS |
| Five-day liquidity of at least 90% | 95.00% | PASS under modeled assumptions |
| Direct issuer exposure no greater than 8% | 5.00% | PASS |
| Aggregate issuer exposure | Unverified | INCOMPLETE |
| Calendar-year loss compliance | Unresolved | INCOMPLETE |
| Transaction costs | Unvalidated | INCOMPLETE |
| Corporate valuation eligibility | Ineligible | FAIL |

Overall portfolio mandate verdict: NOT VALIDATED.

## Generative AI Assessment

| Metric | Result |
|---|---|
| Model | gemma4:26b-a4b |
| Risk category | Margin |
| Risk severity | Moderate |
| SG&A as a percentage of sales | Increased from 24.9% to 26.6% |
| Operating margin | Declined from 13.9% to 12.4% |
| Automated response validation | PASS |
| Human review required | Yes |
| AI decision clearance | BLOCKED |

The AI assessment identifies financial risk requiring human review. It does not independently authorize capital allocation.

## Locked Changed-Input Results

The original human-authored AI-off prediction was committed before executing the controlled sensitivity test.

| Metric | Baseline | Changed input |
|---|---:|---:|
| Market price | $592.94 | $300.00 |
| Intrinsic value | $393.71 | $393.71 |
| Implied upside/downside | -33.60% | 31.24% |
| Margin of safety | -50.60% | 23.80% |
| Corporate eligibility | FAIL | PASS |
| Proposed portfolio return | 6.51% | 6.51% |
| Proposed portfolio volatility | 9.65% | 9.65% |
| Proposed Ulta allocation | 5% | 5% |
| Approved Ulta allocation | 0% | 0% |
| System recommendation | DEFER | DEFER |

The $300.00 price is a simulated market input. The reported results are actual outputs from the executed application.

Improved valuation eligibility did not eliminate the AI review requirement or unresolved investment evidence.

## Validation Results

| Validation component | Result |
|---|---|
| Formal automated validation | 36/36 PASS |
| Separate locked evidence checks | 18/18 PASS |
| Cross-component contradiction | 4/4 PASS |
| Load-bearing AI validation | 5/5 PASS |
| SEC source reconciliation | PASS |
| Clean repository reproducibility | PASS |

Cross-component and load-bearing AI tests are subsets of the 36 formal tests.

Passing validation does not establish complete investment mandate compliance.

## Final Investment Committee Decision

**Proposed direct Ulta allocation:** 5%

**Approved direct Ulta allocation:** 0%

**Investment action:** Do not add Ulta at this time. Maintain the existing Meridian Foundation Reserve portfolio.

**System recommendation:** DEFER full adoption pending further financial and governance validation.

**Committee ask:** Authorize additional due diligence rather than immediate capital allocation.

## Conditions for Reconsideration

- Refresh corporate valuation and confirm the required margin of safety.
- Independently validate forward expected returns.
- Review portfolio risk methodology.
- Verify aggregate issuer exposure.
- Validate liquidity and transaction costs.
- Clarify calendar-year loss compliance.
- Complete human review of AI-identified financial risks.

## Monitoring Triggers

| Trigger | Required response |
|---|---|
| Ulta price at or below $334.66 | Refresh valuation and reconsider eligibility |
| Expected portfolio return below 6.5% | Reassess portfolio allocation |
| Reserve allocation below 3% | Restore reserve compliance |
| Five-day liquidity below 90% | Review liquidity exposure |
| Non-exempt issuer exposure above 8% | Reduce or reject exposure |
| New material financial disclosure | Refresh financial and AI analysis |
| Missing, invalid, or outdated AI evidence | Block clearance and require review |

The maximum entry price is conditional on the recorded valuation assumptions.

## Supporting Evidence

- [Corporate Financial Results](results.json)
- [Proposed Portfolio Results](proposed_portfolio.json)
- [Historical Market Inputs](capstone_market_inputs.json)
- [Actual AI Assessment](ai_ulta_disclosure.json)
- [Formal Validation Results](capstone_validation_results.json)
- [Locked Changed-Input Evidence](locked_changed_input.json)
- [Original AI-Off Prediction](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec)
- [Decision Memo](../docs/decision-memo.md)
- [Validation and AI Use](../docs/validation-and-ai-use.md)
- [Application README](../README.md)

# Investment Committee Decision Memo

**To:** Meridian Foundation Reserve Investment Committee  
**From:** Aaliah Blanco  
**Date:** November 30, 2026  
**Subject:** Ulta Beauty Investment Evaluation and Integrated Financial Decision System

## AI Use Disclosure

Codex/ChatGPT assisted with Python development, financial methodology review, validation, and documentation. Purdue GenAI Studio, using the `gemma4:26b-a4b` model, generated the financial disclosure risk assessment. The locked AI-off prediction was independently authored before execution. The analysis and final decision are my own. This project is for educational purposes only and does not constitute investment advice.

## Executive Recommendation

**Investment action:** Maintain the existing portfolio and authorize no direct allocation to Ulta Beauty.

**System recommendation:** DEFER full adoption of the integrated financial decision system pending additional financial and governance validation.

The decision uses an annual portfolio return and risk evaluation horizon with ongoing monitoring. The proposed 5% Ulta allocation satisfies selected numerical portfolio screening requirements but fails corporate valuation eligibility. AI-identified financial risks also require human review.

## Corporate Valuation and Portfolio Findings

The system integrates the Ulta discounted cash flow valuation from Project 1 with the Meridian Foundation Reserve portfolio from Project 2.

| Financial metric | Result |
|---|---:|
| Ulta reference price (October 16, 2026) | $592.94 |
| Estimated intrinsic value | $393.71 |
| Valuation scenario range | $286.39–$463.74 |
| Implied upside/downside | -33.60% |
| Maximum entry price | $334.66 |
| Existing / proposed expected return | 6.51% / 6.51% |
| Existing / proposed volatility | 9.44% / 9.65% |
| Proposed reserve allocation | 20.00% |
| Confirmed liquidity under modeled assumptions | 95.00% |
| Proposed / approved Ulta allocation | 5.00% / 0.00% |

The proposed allocation increases estimated volatility without improving expected return. Ulta's illustrative 8% forward expected return remains unvalidated.

Although the proposed portfolio satisfies selected return, reserve, liquidity, and direct issuer screening thresholds, corporate valuation eligibility fails. This cross-component contradiction prevents capital allocation.

## Generative AI Findings

Purdue GenAI Studio identified moderate margin-related financial risk. Ulta's SG&A expenses increased from 24.9% to 26.6% of sales, while operating margin declined from 13.9% to 12.4%.

An initial synthetic AI assessment classified risk as moderate without requiring human review. The prompt and validation policy were revised to require review for moderate, high, or insufficiently supported risks.

Under identical controlled financial screening inputs, the actual AI assessment produces DEFER, while a synthetic low-risk control produces REVISE. Neither authorizes capital. This demonstrates that AI materially influences decision progression rather than merely providing commentary.

## Locked Changed-Input Test and Validation

The human-authored AI-off prediction was committed to GitHub before executing a controlled sensitivity test. Ulta's market price input was reduced to $300 while other modeled inputs remained constant.

| Metric | Baseline | Changed input |
|---|---:|---:|
| Market price | $592.94 | $300.00 |
| Intrinsic value | $393.71 | $393.71 |
| Implied upside | -33.60% | 31.24% |
| Margin of safety | -50.60% | 23.80% |
| Corporate eligibility | FAIL | PASS |
| Proposed return | 6.51% | 6.51% |
| Proposed volatility | 9.65% | 9.65% |
| Approved allocation | 0% | 0% |
| System recommendation | DEFER | DEFER |

The main valuation predictions matched the actual results. Portfolio return and volatility remained unchanged because allocation and portfolio assumptions were held constant.

Corporate eligibility improved, but unresolved AI risk review prevented investment progression. The primary reason for deferral changed without authorizing capital.

The system passed 36 formal validation tests and 18 separate locked evidence consistency checks. A clean repository test also reproduced these results without private API credentials. These checks establish selected system behavior, not full mandate compliance.

## Conditions, Limitations, and Monitoring

Before reconsidering approval, independently validate forward expected return, aggregate issuer exposure, liquidity, transaction costs, and calendar-year loss compliance. AI-identified margin risks and supporting disclosure evidence require human review.

Additional limitations include differing financial reference dates, retrospective adjusted prices, and the hybrid covariance methodology.

| Monitoring trigger | Required response |
|---|---|
| Ulta price at or below $334.66 | Refresh valuation and reconsider eligibility |
| Expected return below 6.5% | Reassess allocation |
| Reserve allocation below 3% | Restore reserve compliance |
| Five-day liquidity below 90% | Review liquidity exposure |
| Non-exempt issuer exposure above 8% | Reduce or reject exposure |
| New material disclosure or invalid AI evidence | Refresh analysis and require review |

## Committee Decision Requested

Maintain the existing portfolio, authorize no direct Ulta investment, and authorize further due diligence rather than immediate capital allocation.

Defer full system adoption until the remaining financial evidence and governance requirements are resolved.

## Supporting Evidence

- [Integrated Repository](https://github.com/blancoaaliah-crypto/FIN439-Capstone)
- [Validation and AI Use Record](validation-and-ai-use.md)
- [Formal Validation Results](../outputs/capstone_validation_results.json)
- [Locked Changed-Input Evidence](../outputs/locked_changed_input.json)
- [Pre-Execution Prediction Checkpoint](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec)
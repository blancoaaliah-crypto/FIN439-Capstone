# FIN 43900 — Capstone Submission Manifest

## 1. Project Information

- Course: FIN 43900 — AI-Augmented Finance
- Semester: Fall 2026
- Project: Integrated Financial Decision System
- Company: Ulta Beauty
- Intended User: Meridian Foundation Reserve Investment Committee

## 2. GitHub Repository

[Final Capstone Repository](https://github.com/blancoaaliah-crypto/FIN439-Capstone)

[README and Application Instructions](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/README.md)

## 3. Required Written Deliverables

- [Decision Memo](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/docs/decision-memo.md)
- [Validation and AI Use Record](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/docs/validation-and-ai-use.md)
- [Launch Post](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/docs/launch-post.md)
- [Saved Financial Decision Output](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/outputs/decision-summary.md)

## 4. Video Presentations and Transcripts

| Video | Duration | Recording | Transcript |
|---|---|---|---|
| Video 1 — How I Built It with AI | 5:43 | [YouTube](https://youtu.be/xFegRwR_BAY) | [Transcript](Video%201%20Transcript%20-%20How%20I%20Built%20it%20with%20AI.docx) |
| Video 2 — Technical Overview | 9:55 | [YouTube](https://youtu.be/TCCXyecrmh4) | [Transcript](Video%202%20Transcript%20-%20Technical%20Overview.docx) |
| Video 3 — Investment Committee Presentation | 7:42 | [YouTube](https://youtu.be/bOkh76cCCGM) | [Transcript](Video%203%20Transcript%20-%20Investment%20Committee%20Presentation.docx) |

## 5. Validation Evidence

- [Formal Validation Results](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/outputs/capstone_validation_results.json)
- [Locked AI-Off Prediction Commit](https://github.com/blancoaaliah-crypto/FIN439-Capstone/commit/9e71ca63f0c3aadbc250a0ca8051caddf07517ec)
- [Executed Changed-Input Evidence](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/outputs/locked_changed_input.json)
- [Original AI Challenge](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/outputs/ai_original_test.json)
- [Revised AI Assessment](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/outputs/ai_revised_test.json)
- [Actual Ulta AI Assessment](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/outputs/ai_ulta_disclosure.json)

Recorded validation results:

- Formal automated validation: 36/36 PASS
- Locked evidence consistency checks: 18/18 PASS
- Clean repository reproducibility: PASS
- Locked changed-input record: COMPLETED

  ### Load-Bearing Generative AI Component

- Platform: Purdue GenAI Studio
- Model: `gemma4:26b-a4b`
- [ai_analysis.py](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/ai_analysis.py)
  - `build_prompt()`
  - `validate_response()`
- [integration.py](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/integration.py)
  - `load_ai_assessment()`
  - `ai_decision_gate()`
- [AI execution script](https://github.com/blancoaaliah-crypto/FIN439-Capstone/blob/main/run_ai_disclosure.py)

The AI component interprets financial disclosures,
classifies financial risk, and influences decision
progression through validated human-review requirements.

## 6. Final Financial Decision

- Investment action: Maintain the existing portfolio.
- Proposed direct Ulta allocation: 5%.
- Approved direct Ulta allocation: 0%.
- System recommendation: DEFER.
- Committee request: Authorize further due diligence rather than immediate capital allocation.

## 7. Video Timestamp Index

## 7. Video Timestamp Index

### Video 1 — How I Built It with AI

- [0:02 — Introduction and AI use disclosure](https://youtu.be/xFegRwR_BAY?t=2)
- [0:53 — Project integration and AI-assisted development](https://youtu.be/xFegRwR_BAY?t=53)
- [1:31 — AI challenge and correction](https://youtu.be/xFegRwR_BAY?t=91)
- [2:10 — Actual Ulta financial disclosure assessment](https://youtu.be/xFegRwR_BAY?t=130)
- [2:50 — Independent AI-off prediction and changed-input test](https://youtu.be/xFegRwR_BAY?t=170)
- [3:48 — Load-bearing generative AI validation](https://youtu.be/xFegRwR_BAY?t=228)
- [4:31 — Clean repository reproducibility test](https://youtu.be/xFegRwR_BAY?t=271)
- [5:13 — Final reflection and human judgment](https://youtu.be/xFegRwR_BAY?t=313)

  ### Video 2 — Technical Overview

- [0:02 — Introduction and AI use disclosure](https://youtu.be/TCCXyecrmh4?t=2)
- [0:34 — Application architecture and repository structure](https://youtu.be/TCCXyecrmh4?t=34)
- [1:04 — Corporate valuation methodology](https://youtu.be/TCCXyecrmh4?t=64)
- [1:44 — Portfolio methodology and investment mandate](https://youtu.be/TCCXyecrmh4?t=104)
- [2:43 — Financial data sources and assumptions](https://youtu.be/TCCXyecrmh4?t=163)
- [3:30 — Integrated decision engine and financial contradiction](https://youtu.be/TCCXyecrmh4?t=210)
- [4:07 — Generative AI prompt and validation controls](https://youtu.be/TCCXyecrmh4?t=247)
- [4:44 — AI challenge and correction](https://youtu.be/TCCXyecrmh4?t=284)
- [5:04 — Load-bearing AI comparison](https://youtu.be/TCCXyecrmh4?t=304)
- [5:38 — Streamlit application interface](https://youtu.be/TCCXyecrmh4?t=338)
- [6:53 — Formal automated validation results](https://youtu.be/TCCXyecrmh4?t=413)
- [7:25 — Cross-component contradiction validation](https://youtu.be/TCCXyecrmh4?t=445)
- [7:52 — Locked changed-input evidence verification](https://youtu.be/TCCXyecrmh4?t=472)
- [8:30 — Clean repository reproducibility test](https://youtu.be/TCCXyecrmh4?t=510)
- [9:04 — Remaining financial and governance limitations](https://youtu.be/TCCXyecrmh4?t=544)

  ### Video 3 — Investment Committee Presentation

- [0:08 — AI use disclosure and investment objective](https://youtu.be/bOkh76cCCGM?t=8)
- [0:58 — Corporate valuation and investment eligibility](https://youtu.be/bOkh76cCCGM?t=58)
- [2:00 — Portfolio analysis and proposed allocation](https://youtu.be/bOkh76cCCGM?t=120)
- [3:10 — AI financial risk assessment](https://youtu.be/bOkh76cCCGM?t=190)
- [3:32 — AI challenge and correction](https://youtu.be/bOkh76cCCGM?t=212)
- [3:56 — Formal validation and locked evidence results](https://youtu.be/bOkh76cCCGM?t=236)
- [4:20 — Independent AI-off prediction and GitHub checkpoint](https://youtu.be/bOkh76cCCGM?t=260)
- [4:29 — Live $300 changed-input demonstration](https://youtu.be/bOkh76cCCGM?t=269)
- [5:06 — Changed-input results and decision effect](https://youtu.be/bOkh76cCCGM?t=306)
- [6:22 — Final investment and system recommendations](https://youtu.be/bOkh76cCCGM?t=382)
- [6:36 — Conditions for reconsideration](https://youtu.be/bOkh76cCCGM?t=396)
- [7:05 — Monitoring and reversal triggers](https://youtu.be/bOkh76cCCGM?t=425)
- [7:28 — Final investment committee request](https://youtu.be/bOkh76cCCGM?t=448)

## 8. Accessibility and Final Submission Checklist

- [ ] GitHub repository accessible while logged out.
- [ ] All three YouTube videos accessible while logged out.
- [ ] All transcript links open correctly.
- [ ] Final uploaded video durations verified.
- [ ] Required written deliverables accessible.
- [ ] README installation and startup instructions complete.
- [ ] No private API credentials included.
- [ ] Final submission files match the GitHub versions.
- [ ] Required files and links submitted to Brightspace.

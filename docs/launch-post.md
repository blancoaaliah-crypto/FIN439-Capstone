Beyond Valuation: Building an AI-Augmented Financial Decision System

AI Use Disclosure

Codex/ChatGPT assisted with Python development, debugging, financial methodology review, validation, and documentation. Purdue GenAI Studio, using the gemma4:26b-a4b model, generated the financial disclosure risk assessment. My locked AI-off prediction was independently authored before execution. The analysis and final decision are my own. This project is for educational purposes only and does not constitute investment advice.

From Financial Analysis to Financial Decisions

Throughout FIN 43900 at Purdue University, I developed financial applications focused on corporate valuation and investment management. For my final capstone, I wanted to bring these two areas together into one interactive financial decision system.

My first project focused on valuing Ulta Beauty through discounted cash flow analysis. My second project focused on developing a portfolio for the Meridian Foundation Reserve while considering expected returns, risk, liquidity, and investment mandate requirements.

The capstone connects these projects to answer a practical financial question: Should the Meridian Foundation Reserve allocate a portion of its portfolio to Ulta Beauty?

Rather than treating corporate valuation and portfolio management as separate analyses, the application integrates both components and incorporates generative AI to evaluate additional financial risks.

What I Built

I developed an interactive Streamlit application that allows users to evaluate Ulta's intrinsic value, adjust its market price, modify its proposed portfolio allocation, and observe how these changes affect the final investment recommendation.

The application includes corporate valuation, portfolio analysis, AI-assisted financial disclosure analysis, validation results, and an investment committee recommendation.

Under the baseline scenario, Ulta's estimated intrinsic value is $393.71 per share, compared with a reference market price of $592.94. Using a 15% margin-of-safety requirement, the maximum acceptable entry price is approximately $334.66.

The proposed portfolio reallocates 5% from the global equity index fund to Ulta. Although expected portfolio return remains at 6.51%, estimated volatility increases from 9.44% to 9.65%.

These results demonstrate why an investment should not be evaluated solely on whether it satisfies a portfolio return objective. Corporate valuation and additional financial risks must also be considered.

Making Generative AI Meaningful

An important objective of this project was to make generative AI a meaningful part of the decision process rather than simply using it to summarize information.

Using Purdue GenAI Studio, I incorporated an AI-generated financial risk assessment based on Ulta's annual financial disclosure.

The assessment identified moderate margin-related risk. Ulta's SG&A expenses increased from 24.9% to 26.6% of sales, while operating margin declined from 13.9% to 12.4%.

During development, an initial synthetic AI assessment identified moderate financial risk but did not require human review. I challenged this outcome because the available evidence did not justify automatic clearance.

The prompt and validation policy were revised to require human review for moderate, high, or insufficiently supported risks.

A controlled comparison subsequently demonstrated that the actual AI assessment produced a DEFER recommendation, while a synthetic low-risk control produced REVISE under identical financial screening conditions.

This demonstrated that AI materially affects decision progression without replacing human financial judgment.

Testing the Integrated System

To evaluate the system's behavior, I independently developed an AI-off prediction and committed it to GitHub before executing a controlled changed-input test.

I reduced Ulta's market price input from $592.94 to $300.00 while holding the proposed portfolio allocation and other modeled assumptions constant.

The actual application results showed that intrinsic value remained unchanged at $393.71, while implied upside increased from negative 33.60% to positive 31.24%. The margin of safety improved to 23.80%, allowing Ulta to satisfy the corporate valuation eligibility requirement.

However, the system continued to recommend DEFER because the AI financial risk assessment required human review and additional investment evidence remained unresolved.

My main valuation predictions matched the actual results. Portfolio return and volatility remained unchanged because the allocation and underlying assumptions were held constant.

The system passed all 36 formal automated validation tests and 18 separate locked evidence consistency checks.

These results strengthened my confidence in the system's tested behavior while highlighting the distinction between successful technical validation and complete financial validation.

What I Learned

One of the most important lessons from this project was that a financially attractive opportunity does not automatically justify an investment.

A company may satisfy portfolio screening requirements while failing corporate valuation requirements. Similarly, improved valuation eligibility does not eliminate financial risks or unresolved governance requirements.

I also learned that generative AI requires clear instructions, validation controls, and human oversight. An AI response can satisfy technical requirements while still requiring additional financial judgment.

The current system has limitations, including an illustrative forward return assumption, unverified aggregate issuer exposure, unresolved liquidity evidence, differing financial reference dates, and incomplete transaction cost and calendar-year loss analysis.

These limitations are important considerations rather than details that should be overlooked.

Final Recommendation

My recommendation is to maintain the existing Meridian Foundation Reserve portfolio without authorizing a direct Ulta allocation.

I recommend deferring full adoption of the integrated system until the remaining financial and governance requirements are resolved.

This capstone demonstrates how corporate finance, investment management, Python, and generative AI can work together to support more transparent and disciplined financial decisions.

Ultimately, the purpose of the system is not to replace financial judgment but to improve the evidence, consistency, and accountability behind it.

Explore the Project

GitHub Repository

Application Setup and README

Investment Committee Decision Memo

Validation and AI Use Record

Application demonstration video: Pending

Technical walkthrough video: Pending

Investment committee presentation video: Pending
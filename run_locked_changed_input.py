import json
from pathlib import Path
from datetime import datetime, timezone

import numpy as np

from integration import integrated_decision

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs" / "locked_changed_input.json"

PREDICTION_COMMIT = (
    "9e71ca63f0c3aadbc250a0ca8051caddf07517ec"
)

ORIGINAL_PRICE = 592.94
CHANGED_PRICE = 300.00
PROPOSED_WEIGHT = 0.05


def json_converter(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError(f"Unsupported type: {type(value)}")


def main():
    baseline = integrated_decision(
        market_price=ORIGINAL_PRICE,
        proposed_weight=PROPOSED_WEIGHT,
    )

    changed = integrated_decision(
        market_price=CHANGED_PRICE,
        proposed_weight=PROPOSED_WEIGHT,
    )

    report = {
        "test_name": "Locked market price sensitivity",
        "execution_type": "Reproducibility rerun",
        "execution_time_utc": datetime.now(
            timezone.utc
        ).isoformat(),
        "prediction_commit": PREDICTION_COMMIT,
        "prediction_commit_timestamp":
            "2026-11-30T20:05:48-05:00",
        "changed_input": "Ulta market price",
        "original_price": ORIGINAL_PRICE,
        "changed_price": CHANGED_PRICE,
        "proposed_ulta_weight": PROPOSED_WEIGHT,
        "scenario_type": "Hypothetical sensitivity test",
        "other_inputs": "Held constant",
        "baseline": baseline,
        "changed": changed,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    OUTPUT.write_text(
        json.dumps(
            report,
            indent=2,
            default=json_converter,
            allow_nan=False,
        ),
        encoding="utf-8",
    )

    print("\nLOCKED CHANGED-INPUT TEST")
    print("-" * 50)

    for label, result in [
        ("BASELINE", baseline),
        ("CHANGED INPUT", changed),
    ]:
        corporate = result["corporate"]
        investment = result["investment"]

        print(f"\n{label}")
        print(
            f"Market price: "
            f"${corporate['market_price']:.2f}"
        )
        print(
            f"Intrinsic value: "
            f"${corporate['intrinsic_value']:.2f}"
        )
        print(
            f"Implied upside: "
            f"{corporate['implied_upside']:.2%}"
        )
        print(
            f"Margin of safety: "
            f"{corporate['margin_of_safety']:.2%}"
        )
        print(
            "Valuation eligibility:",
            corporate["valuation_eligible"],
        )
        print(
            f"Portfolio return: "
            f"{investment['proposed_expected_return']:.2%}"
        )
        print(
            f"Portfolio volatility: "
            f"{investment['proposed_volatility']:.2%}"
        )
        print(
            f"Approved Ulta weight: "
            f"{investment['approved_ulta_weight']:.2%}"
        )
        print("Action:", investment["action"])
        print(
            "Recommendation:",
            investment["system_recommendation"],
        )

    print(f"\nEvidence saved to: {OUTPUT}")
    print("Execution completed successfully.")


if __name__ == "__main__":
    main()
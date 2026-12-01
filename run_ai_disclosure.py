"""
FIN 43900 Capstone
AI analysis of authentic Ulta Beauty financial evidence.

AI-assisted development: ChatGPT.
Educational use only.
"""

import json

from pathlib import Path
from datetime import datetime, timezone
from ai_analysis import analyze_risk


ROOT = Path(__file__).resolve().parent

disclosure_file = ROOT / "data" / "ulta_disclosure.txt"

disclosure = disclosure_file.read_text(
    encoding="utf-8"
)

print("Analyzing authentic Ulta Beauty financial evidence...")
print("Source: SEC Form 10-K")
print("Filing date: March 26, 2026")

result = analyze_risk(disclosure)

result["source_file"] = "data/ulta_disclosure.txt"
result["source_type"] = "SEC Form 10-K"
result["filing_date"] = "2026-03-26"
result["execution_time_utc"] = datetime.now(
    timezone.utc
).isoformat()

output_dir = ROOT / "outputs"
output_dir.mkdir(exist_ok=True)

output_file = output_dir / "ai_ulta_disclosure.json"

output_file.write_text(
    json.dumps(result, indent=2),
    encoding="utf-8",
)

print(json.dumps(result, indent=2))

print("\nResults saved to:")
print(output_file)
import json
import pandas as pd
from pathlib import Path
from collections import defaultdict

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "outputs" / "feedback_labeled.json"
OUTPUT_PATH = BASE_DIR / "outputs" / "roadmap_prioritization.csv"

SEVERITY_WEIGHTS = {"Low": 1, "Medium": 2, "High": 3, "N/A": 0}
CONFIDENCE_WEIGHTS = {"Low": 0.5, "Medium": 0.75, "High": 1, "Strategic Signal": 0.8}
EFFORT_WEIGHTS = {"Low": 1, "Medium": 2, "High": 3}

EFFORT_ESTIMATES = {
    "Bank Sync": "High",
    "Cashflow Forecasting": "High",
    "Invoices": "Medium",
    "Tax Reports": "Medium",
    "Dashboard": "Medium",
    "Notifications": "Low",
    "Budgeting": "Medium",
    "Transaction Categorization": "Medium",
    "Multi-account Management": "High"
}


def normalized_reach(frequency):
    if frequency >= 7:
        return 4
    elif frequency >= 5:
        return 3
    elif frequency >= 3:
        return 2
    else:
        return 1


def priority_band(rice_score):
    if rice_score >= 3.5:
        return "Prioritize Now"
    elif rice_score >= 2:
        return "Consider Next"
    elif rice_score >= 1.3:
        return "Monitor"
    else:
        return "Low Priority"


def main():
    with open(INPUT_PATH, "r") as file:
        data = json.load(file)

    grouped = defaultdict(list)

    for item in data:
        analysis = item.get("analysis")
        if (not isinstance(analysis, dict) or "error" in analysis
                or analysis.get("severity") not in tuple(SEVERITY_WEIGHTS)
                or analysis.get("roadmap_relevance") not in tuple(CONFIDENCE_WEIGHTS)):
            continue
        grouped[item["product_area"]].append(item)

    included = sum(len(items) for items in grouped.values())
    if not included:
        raise ValueError("No valid classifications. Check Ollama and rerun before charting.")
    print(f"Excluded {len(data) - included} unscored records.")

    rows = []

    for product_area, items in grouped.items():
        frequency = len(items)
        reach = normalized_reach(frequency)

        severity_scores = [
            SEVERITY_WEIGHTS[item["analysis"]["severity"]]
            for item in items
        ]

        confidence_scores = [
            CONFIDENCE_WEIGHTS[item["analysis"]["roadmap_relevance"]]
            for item in items
        ]

        avg_impact = sum(severity_scores) / len(severity_scores)
        avg_confidence = sum(confidence_scores) / len(confidence_scores)

        effort_label = EFFORT_ESTIMATES.get(product_area, "Medium")
        effort = EFFORT_WEIGHTS[effort_label]

        rice_score = round((reach * avg_impact * avg_confidence) / effort, 2)

        rows.append({
            "product_area": product_area,
            "frequency": frequency,
            "reach_score": reach,
            "avg_impact": round(avg_impact, 2),
            "avg_confidence": round(avg_confidence, 2),
            "implementation_effort": effort_label,
            "effort_score": effort,
            "rice_score": rice_score,
            "priority_recommendation": priority_band(rice_score)
        })

    df = pd.DataFrame(rows)
    df = df.sort_values(by="rice_score", ascending=False)

    df.to_csv(OUTPUT_PATH, index=False)

    print(f"Done. RICE prioritization saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
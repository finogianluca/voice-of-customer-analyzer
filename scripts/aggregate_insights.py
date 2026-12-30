import json
from collections import Counter, defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "outputs" / "feedback_labeled.json"
REPORT_PATH = BASE_DIR / "outputs" / "pm_insight_report.md"


def load_data():
    with open(INPUT_PATH, "r") as file:
        return json.load(file)


def main():
    data = load_data()
    failed = sum("error" in item["analysis"] for item in data)
    data = [item for item in data if "error" not in item["analysis"]]

    categories = Counter()
    product_areas = Counter()
    severity = Counter()
    roadmap = Counter()
    examples_by_area = defaultdict(list)

    for item in data:
        analysis = item["analysis"]

        categories[analysis.get("category", "Unknown")] += 1
        product_areas[item.get("product_area", "Unknown")] += 1
        severity[analysis.get("severity", "Unknown")] += 1
        roadmap[analysis.get("roadmap_relevance", "Unknown")] += 1

        examples_by_area[item.get("product_area", "Unknown")].append({
            "feedback": item["feedback_text"],
            "core_issue": analysis.get("core_issue", ""),
            "pm_action": analysis.get("pm_action", "")
        })

    report = "# FlowPay Voice of Customer Insight Report\n\n"

    report += "## Executive Summary\n\n"
    report += f"Analyzed {len(data)} customer feedback items using a local LLM pipeline.\n\n"

    report += f"Excluded {failed} failed classifications.\n\n"
    report += "## Category Breakdown\n\n"
    for category, count in categories.most_common():
        report += f"- {category}: {count}\n"

    report += "\n## Product Area Breakdown\n\n"
    for area, count in product_areas.most_common():
        report += f"- {area}: {count}\n"

    report += "\n## Severity Breakdown\n\n"
    for level, count in severity.most_common():
        report += f"- {level}: {count}\n"

    report += "\n## Roadmap Relevance Breakdown\n\n"
    for level, count in roadmap.most_common():
        report += f"- {level}: {count}\n"

    report += "\n## Roadmap Candidates\n\n"

    for area, examples in product_areas.most_common():
        report += f"### {area}\n\n"
        report += f"Frequency: {examples}\n\n"
        report += "Evidence:\n"

        for example in examples_by_area[area][:3]:
            report += f"- Feedback: \"{example['feedback']}\"\n"
            report += f"  - Core issue: {example['core_issue']}\n"
            report += f"  - PM action: {example['pm_action']}\n"

        report += "\nSuggested next step: Review this area as a potential roadmap candidate.\n\n"

    with open(REPORT_PATH, "w") as file:
        file.write(report)

    print(f"Done. Report saved to {REPORT_PATH}")


if __name__ == "__main__":
    main()
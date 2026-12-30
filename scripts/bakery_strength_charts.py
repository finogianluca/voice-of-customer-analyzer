#!/usr/bin/env python3
"""
Create two charts from the VoC JSON structure:

1. feedback_distribution.png
2. positive_strengths_by_product_area.png

Usage:
    pip install pandas matplotlib
    python bakery_strength_charts.py analysis_results.json --output-dir outputs
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import pandas as pd


def clean_text(value: Any, fallback: str = "Unknown") -> str:
    if value is None:
        return fallback
    text = str(value).strip()
    return text or fallback


def classify_feedback(category: Any) -> str:
    """Map the existing analysis.category values into broad groups."""
    value = clean_text(category, "Other").lower()

    if "positive" in value or "praise" in value:
        return "Positive Feedback"
    if "pain" in value or "complaint" in value or "negative" in value:
        return "Pain Point"
    if "feature" in value or "request" in value or "suggestion" in value:
        return "Feature Request"
    return "Other"


def load_reviews(input_json: Path) -> pd.DataFrame:
    with input_json.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError("The JSON must contain a top-level list of reviews.")

    rows: list[dict[str, Any]] = []

    for index, review in enumerate(data, start=1):
        if not isinstance(review, dict):
            continue

        analysis = review.get("analysis") or {}
        if not isinstance(analysis, dict) or "error" in analysis:
            continue

        category = analysis.get("category")

        rows.append(
            {
                "id": review.get("id", index),
                "source": clean_text(review.get("source")),
                "date": clean_text(review.get("date")),
                "product_area": clean_text(
                    review.get("product_area"), "General"
                ),
                "feedback_text": clean_text(
                    review.get("feedback_text"), ""
                ),
                "analysis_category": clean_text(category, "Other"),
                "feedback_group": classify_feedback(category),
                "core_issue": clean_text(
                    analysis.get("core_issue"), ""
                ),
                "pm_action": clean_text(
                    analysis.get("pm_action"), ""
                ),
            }
        )

    if not rows:
        raise ValueError("No valid review objects were found.")

    return pd.DataFrame(rows)


def create_feedback_distribution_chart(
    df: pd.DataFrame,
    output_dir: Path,
) -> Path:
    order = [
        "Positive Feedback",
        "Pain Point",
        "Feature Request",
        "Other",
    ]
    counts = (
        df["feedback_group"]
        .value_counts()
        .reindex(order, fill_value=0)
    )
    counts = counts[counts > 0]

    fig, ax = plt.subplots(figsize=(8, 7))
    ax.pie(
        counts.values,
        labels=counts.index,
        autopct=lambda pct: f"{pct:.1f}%" if pct > 0 else "",
        startangle=90,
    )
    ax.set_title("Customer Feedback Distribution")
    ax.axis("equal")
    fig.tight_layout()

    output_path = output_dir / "feedback_distribution.png"
    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return output_path


def create_positive_strengths_chart(
    df: pd.DataFrame,
    output_dir: Path,
    top_n: int,
) -> Path:
    positive = df[
        df["feedback_group"] == "Positive Feedback"
    ].copy()

    if positive.empty:
        raise ValueError(
            "No reviews were classified as Positive Feedback."
        )

    strengths = (
        positive.groupby("product_area")
        .size()
        .sort_values(ascending=False)
        .head(top_n)
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(strengths.index, strengths.values)
    ax.set_title("Top Strengths in Positive Feedback")
    ax.set_xlabel("Number of positive reviews")
    ax.set_ylabel("Product area")

    for position, value in enumerate(strengths.values):
        ax.text(value, position, f" {value}", va="center")

    fig.tight_layout()

    output_path = (
        output_dir / "positive_strengths_by_product_area.png"
    )
    fig.savefig(output_path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return output_path


def save_summaries(df: pd.DataFrame, output_dir: Path) -> None:
    (
        df["feedback_group"]
        .value_counts()
        .rename_axis("feedback_group")
        .reset_index(name="count")
        .to_csv(
            output_dir / "feedback_distribution.csv",
            index=False,
        )
    )

    (
        df[df["feedback_group"] == "Positive Feedback"]
        .groupby("product_area")
        .size()
        .sort_values(ascending=False)
        .rename("positive_mentions")
        .reset_index()
        .to_csv(
            output_dir / "positive_strengths.csv",
            index=False,
        )
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create two charts from VoC analysis JSON."
    )
    parser.add_argument(
        "input_json",
        type=Path,
        help="Path to the JSON generated by the VoC analysis.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("outputs"),
        help="Folder in which charts will be saved.",
    )
    parser.add_argument(
        "--top-n",
        type=int,
        default=10,
        help="Maximum number of product areas in the strengths chart.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if not args.input_json.exists():
        raise FileNotFoundError(
            f"JSON file not found: {args.input_json}"
        )

    args.output_dir.mkdir(parents=True, exist_ok=True)

    df = load_reviews(args.input_json)

    chart_1 = create_feedback_distribution_chart(
        df, args.output_dir
    )
    chart_2 = create_positive_strengths_chart(
        df, args.output_dir, args.top_n
    )
    save_summaries(df, args.output_dir)

    positive_count = int(
        (df["feedback_group"] == "Positive Feedback").sum()
    )
    positive_ratio = positive_count / len(df)

    print(f"Reviews processed: {len(df)}")
    print(
        f"Positive feedback: "
        f"{positive_count} ({positive_ratio:.1%})"
    )
    print(f"Created: {chart_1}")
    print(f"Created: {chart_2}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
strength_recommendations.py

A lightweight strength-based recommendation engine for VoC datasets that are
mostly positive. It classifies themes into:

- Preserve: frequent themes with consistently positive sentiment
- Amplify: strong positive themes that could be used more in marketing/growth
- Explore: smaller or emerging positive themes worth investigating
- Fix: themes with meaningful negative feedback

Expected CSV columns:
- theme
- sentiment
Optional:
- review_text
- rating

Accepted sentiment values:
positive / neutral / negative
or numeric values from -1 to 1.

Example:
python strength_recommendations.py reviews.csv --output-dir outputs
"""

from __future__ import annotations

import argparse
import json
import logging
import re
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import pandas as pd


POSITIVE_LABELS = {"positive", "pos", "very positive"}
NEUTRAL_LABELS = {"neutral", "mixed"}
NEGATIVE_LABELS = {"negative", "neg", "very negative"}


@dataclass
class ThemeRecommendation:
    theme: str
    category: str
    mentions: int
    reach_pct: float
    positive_pct: float
    neutral_pct: float
    negative_pct: float
    average_rating: float | None
    confidence: str
    recommendation: str


def normalise_column_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.strip().lower()).strip("_")


def normalise_theme(value: Any) -> str:
    if pd.isna(value):
        return "General"
    text = str(value).strip()
    return text if text else "General"


def normalise_sentiment(value: Any) -> str:
    """Convert text or numeric sentiment into positive/neutral/negative."""
    if pd.isna(value):
        return "neutral"

    if isinstance(value, (int, float)):
        score = float(value)
        if score > 0.2:
            return "positive"
        if score < -0.2:
            return "negative"
        return "neutral"

    text = str(value).strip().lower()

    try:
        score = float(text)
        if score > 0.2:
            return "positive"
        if score < -0.2:
            return "negative"
        return "neutral"
    except ValueError:
        pass

    if text in POSITIVE_LABELS or "positive" in text:
        return "positive"
    if text in NEGATIVE_LABELS or "negative" in text:
        return "negative"
    if text in NEUTRAL_LABELS:
        return "neutral"

    raise ValueError(
        f"Unsupported sentiment value: {value!r}. "
        "Use positive/neutral/negative or a number from -1 to 1."
    )


def confidence_label(mentions: int) -> str:
    if mentions >= 10:
        return "High"
    if mentions >= 5:
        return "Medium"
    return "Low"


def classify_theme(
    *,
    mentions: int,
    total_reviews: int,
    positive_pct: float,
    negative_pct: float,
    preserve_min_reach: float,
    amplify_min_reach: float,
    negative_threshold: float,
) -> str:
    reach_pct = (mentions / total_reviews) * 100 if total_reviews else 0

    if negative_pct >= negative_threshold:
        return "Fix"

    if positive_pct >= 75 and reach_pct >= preserve_min_reach:
        return "Preserve"

    if positive_pct >= 80 and reach_pct >= amplify_min_reach:
        return "Amplify"

    return "Explore"


def build_recommendation(category: str, theme: str, positive_pct: float, negative_pct: float) -> str:
    if category == "Fix":
        return (
            f"Investigate recurring issues related to {theme.lower()} and review the "
            f"underlying comments before defining corrective actions "
            f"({negative_pct:.0f}% negative sentiment)."
        )
    if category == "Preserve":
        return (
            f"Protect the current performance of {theme.lower()} through clear standards, "
            f"staff training, and regular monitoring ({positive_pct:.0f}% positive sentiment)."
        )
    if category == "Amplify":
        return (
            f"Use {theme.lower()} more prominently in marketing, storytelling, promotions, "
            f"and customer communications ({positive_pct:.0f}% positive sentiment)."
        )
    return (
        f"Explore {theme.lower()} further through targeted questions, small experiments, "
        "or additional customer feedback before making a major investment."
    )


def analyse_strengths(
    df: pd.DataFrame,
    *,
    positive_trigger: float = 0.75,
    preserve_min_reach: float = 15.0,
    amplify_min_reach: float = 5.0,
    negative_threshold: float = 20.0,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    df = df.copy()
    df.columns = [normalise_column_name(c) for c in df.columns]

    required = {"theme", "sentiment"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}. "
            f"Available columns: {sorted(df.columns)}"
        )

    df["theme"] = df["theme"].map(normalise_theme)
    df["sentiment_normalised"] = df["sentiment"].map(normalise_sentiment)

    total_reviews = len(df)
    if total_reviews == 0:
        raise ValueError("The input CSV contains no rows.")

    overall_positive_ratio = (
        df["sentiment_normalised"].eq("positive").sum() / total_reviews
    )

    if overall_positive_ratio < positive_trigger:
        logging.warning(
            "Positive sentiment is %.1f%%, below the %.1f%% strength-mode threshold. "
            "RICE prioritisation may be more appropriate.",
            overall_positive_ratio * 100,
            positive_trigger * 100,
        )

    recommendations: list[ThemeRecommendation] = []

    for theme, group in df.groupby("theme", dropna=False):
        mentions = len(group)
        positive_pct = group["sentiment_normalised"].eq("positive").mean() * 100
        neutral_pct = group["sentiment_normalised"].eq("neutral").mean() * 100
        negative_pct = group["sentiment_normalised"].eq("negative").mean() * 100
        reach_pct = (mentions / total_reviews) * 100

        average_rating: float | None = None
        if "rating" in group.columns:
            numeric_ratings = pd.to_numeric(group["rating"], errors="coerce").dropna()
            if not numeric_ratings.empty:
                average_rating = round(float(numeric_ratings.mean()), 2)

        category = classify_theme(
            mentions=mentions,
            total_reviews=total_reviews,
            positive_pct=positive_pct,
            negative_pct=negative_pct,
            preserve_min_reach=preserve_min_reach,
            amplify_min_reach=amplify_min_reach,
            negative_threshold=negative_threshold,
        )

        recommendations.append(
            ThemeRecommendation(
                theme=str(theme),
                category=category,
                mentions=mentions,
                reach_pct=round(reach_pct, 2),
                positive_pct=round(positive_pct, 2),
                neutral_pct=round(neutral_pct, 2),
                negative_pct=round(negative_pct, 2),
                average_rating=average_rating,
                confidence=confidence_label(mentions),
                recommendation=build_recommendation(
                    category, str(theme), positive_pct, negative_pct
                ),
            )
        )

    result = pd.DataFrame([asdict(item) for item in recommendations])

    category_order = {"Fix": 0, "Preserve": 1, "Amplify": 2, "Explore": 3}
    result["_category_order"] = result["category"].map(category_order)
    result = (
        result.sort_values(
            by=["_category_order", "mentions", "positive_pct"],
            ascending=[True, False, False],
        )
        .drop(columns="_category_order")
        .reset_index(drop=True)
    )

    summary = {
        "total_reviews": total_reviews,
        "positive_reviews": int(df["sentiment_normalised"].eq("positive").sum()),
        "neutral_reviews": int(df["sentiment_normalised"].eq("neutral").sum()),
        "negative_reviews": int(df["sentiment_normalised"].eq("negative").sum()),
        "positive_ratio": round(overall_positive_ratio, 4),
        "strength_mode_triggered": overall_positive_ratio >= positive_trigger,
        "positive_trigger": positive_trigger,
        "category_counts": result["category"].value_counts().to_dict(),
    }

    return result, summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate Fix/Preserve/Amplify/Explore recommendations from VoC data."
    )
    parser.add_argument("input_csv", type=Path, help="CSV containing theme and sentiment columns.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("outputs"),
        help="Directory for CSV and JSON outputs.",
    )
    parser.add_argument(
        "--positive-trigger",
        type=float,
        default=0.75,
        help="Minimum positive ratio for strength mode, e.g. 0.75.",
    )
    parser.add_argument(
        "--preserve-min-reach",
        type=float,
        default=15.0,
        help="Minimum percentage of reviews mentioning a theme for Preserve.",
    )
    parser.add_argument(
        "--amplify-min-reach",
        type=float,
        default=5.0,
        help="Minimum percentage of reviews mentioning a theme for Amplify.",
    )
    parser.add_argument(
        "--negative-threshold",
        type=float,
        default=20.0,
        help="Negative sentiment percentage that triggers Fix.",
    )
    return parser.parse_args()


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    args = parse_args()

    if not args.input_csv.exists():
        raise FileNotFoundError(f"Input file not found: {args.input_csv}")

    df = pd.read_csv(args.input_csv)

    recommendations, summary = analyse_strengths(
        df,
        positive_trigger=args.positive_trigger,
        preserve_min_reach=args.preserve_min_reach,
        amplify_min_reach=args.amplify_min_reach,
        negative_threshold=args.negative_threshold,
    )

    args.output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = args.output_dir / "strength_recommendations.csv"
    json_path = args.output_dir / "strength_summary.json"

    recommendations.to_csv(csv_path, index=False)
    json_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print("\nStrength analysis complete")
    print(f"Positive reviews: {summary['positive_ratio']:.1%}")
    print(f"Strength mode triggered: {summary['strength_mode_triggered']}")
    print(f"Recommendations: {csv_path}")
    print(f"Summary: {json_path}")
    print("\nTop recommendations:")
    print(recommendations[["category", "theme", "mentions", "recommendation"]].to_string(index=False))


if __name__ == "__main__":
    main()

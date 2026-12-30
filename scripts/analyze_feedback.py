import argparse
import pandas as pd
import json
import requests
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "feedback_raw.csv"
PROMPT_PATH = BASE_DIR / "prompts" / "classify_feedback.txt"
OUTPUT_PATH = BASE_DIR / "outputs" / "feedback_labeled.json"

MODEL = "qwen2.5:3b"
OLLAMA_URL = "http://localhost:11434/api/generate"


def load_prompt():
    with open(PROMPT_PATH, "r") as file:
        return file.read()


def analyze_feedback(feedback_text, prompt_template):
    full_prompt = f"""
{prompt_template}

Customer feedback:
"{feedback_text}"
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": full_prompt,
            "format": "json",
            "stream": False
        },
        timeout=(5, 120),
    )

    response.raise_for_status()
    model_response = response.json()["response"]

    analysis = json.loads(model_response)
    if not isinstance(analysis, dict) or not all(
        isinstance(analysis.get(key), str) and analysis[key].strip()
        for key in ("category", "severity", "roadmap_relevance", "core_issue", "pm_action")
    ):
        raise ValueError("Incomplete classification")
    return analysis


def read_feedback(path):
    try:
        df = pd.read_csv(path, encoding="utf-8-sig", sep=None, engine="python", dtype=str)
    except UnicodeDecodeError:
        df = pd.read_csv(path, encoding="latin1", sep=";", dtype=str)
    df.columns = df.columns.str.strip().str.lower()
    required = {"id", "source", "date", "product_area", "customer_type", "feedback_text"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    if df.empty or df[["feedback_text", "product_area"]].fillna("").apply(
        lambda column: column.str.strip().eq("").any()
    ).any():
        raise ValueError("Provide at least one row and fill in feedback_text and product_area.")
    return df.fillna("")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", type=Path, nargs="?", default=DATA_PATH)
    df = read_feedback(parser.parse_args().csv)
    prompt_template = load_prompt()
    results = []

    for _, row in df.iterrows():
        print(f"Analyzing row {len(results) + 1} of {len(df)}...")

        try:
            analysis = analyze_feedback(row["feedback_text"], prompt_template)
        except (requests.RequestException, TimeoutError, ValueError, KeyError, TypeError) as exc:
            analysis = {"error": type(exc).__name__}

        results.append({
            "id": row["id"],
            "source": row["source"],
            "date": row["date"],
            "product_area": row["product_area"],
            "customer_type": row["customer_type"],
            "feedback_text": row["feedback_text"],
            "analysis": analysis
        })

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as outfile:
        json.dump(results, outfile, indent=2, ensure_ascii=False)

    print(f"Done. Results saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()

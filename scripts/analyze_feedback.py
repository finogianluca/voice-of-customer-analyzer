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
        }
    )

    response.raise_for_status()
    model_response = response.json()["response"]

    return json.loads(model_response)


def main():
    df = pd.read_csv(DATA_PATH, encoding="latin1", sep=";")
    df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace("\ufeff", "", regex=False)
    )
    prompt_template = load_prompt()
    results = []

    for _, row in df.iterrows():
        print(f"Analyzing feedback ID {row['id']}...")

        try:
            analysis = analyze_feedback(row["feedback_text"], prompt_template)
        except Exception as e:
            analysis = {
                "error": str(e)
            }

        results.append({
            "id": row["id"],
            "source": row["source"],
            "date": row["date"],
            "product_area": row["product_area"],
            "customer_type": row["customer_type"],
            "feedback_text": row["feedback_text"],
            "analysis": analysis
        })

    with open(OUTPUT_PATH, "w") as outfile:
        json.dump(results, outfile, indent=2, ensure_ascii=False)

    print(f"Done. Results saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "outputs" / "roadmap_prioritization.csv"
CHARTS_DIR = BASE_DIR / "outputs" / "charts"

CHARTS_DIR.mkdir(exist_ok=True)


def main():
    df = pd.read_csv(INPUT_PATH)

    # Chart 1: RICE score by product area with priority colors
    color_map = {
        "Prioritize Now": "green",
        "Consider Next": "gold",
        "Monitor": "orange",
        "Low Priority": "red"
    }

    colors = [color_map[p] for p in df["priority_recommendation"]]

    plt.figure(figsize=(12, 6))
    bars = plt.bar(df["product_area"], df["rice_score"], color=colors)

    plt.xticks(rotation=45)
    plt.ylabel("RICE Score")
    plt.title("FlowPay Roadmap Prioritization (RICE)")

    # Add value labels on top
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 0.05,
            round(height, 2),
            ha="center"
        )

    # Legend
    from matplotlib.patches import Patch

    legend_elements = [
        Patch(facecolor="green", label="Prioritize Now"),
        Patch(facecolor="gold", label="Consider Next"),
        Patch(facecolor="orange", label="Monitor"),
        Patch(facecolor="red", label="Low Priority")
    ]

    plt.legend(handles=legend_elements)

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "rice_prioritization.png")
    plt.close()

    # Chart 2: Feedback frequency by product area
    df_freq = df.sort_values(by="frequency", ascending=False)

    frequency_colors = []
    for freq in df_freq["frequency"]:
        if freq >= 5:
            frequency_colors.append("navy")
        elif freq >= 3:
            frequency_colors.append("royalblue")
        else:
            frequency_colors.append("lightblue")

    plt.figure(figsize=(12, 6))
    bars = plt.bar(df_freq["product_area"], df_freq["frequency"], color=frequency_colors)

    plt.xticks(rotation=45)
    plt.ylabel("Feedback Frequency")
    plt.title("Customer Feedback Frequency by Product Area")

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + 0.05,
            int(height),
            ha="center"
        )

    # Legend
    from matplotlib.patches import Patch

    legend_elements = [
        Patch(facecolor="navy", label="High frequency (5+)"),
        Patch(facecolor="royalblue", label="Medium frequency (3–4)"),
        Patch(facecolor="lightblue", label="Low frequency (1–2)")
    ]

    plt.legend(handles=legend_elements)

    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "feedback_frequency.png")
    plt.close()


if __name__ == "__main__":
    main()
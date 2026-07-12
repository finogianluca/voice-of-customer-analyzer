# Local Voice of Customer (VoC) Analyzer

Privacy-first Voice of Customer analyzer that uses local LLMs to transform unstructured customer feedback into evidence-based product recommendations and strengths-based insights.

## Overview

Product Managers constantly deal with messy customer feedback spread across surveys, app reviews, support tickets, and customer interviews.

The challenge is not collecting feedback.

The challenge is turning that feedback into **evidence-based product decisions**.

This project explores a simple question:

> **Can a Product Manager use a local LLM to turn messy feedback into evidence-based roadmap recommendations?**

The result is a privacy-first Voice of Customer framework that combines local LLMs with product thinking to transform raw feedback into actionable insights.

---

## Why This Project Matters

Many organizations collect large amounts of customer feedback but struggle to turn it into evidence-based product decisions.

This project explores how local LLMs can help Product Managers:

* structure unorganized feedback
* identify recurring patterns
* prioritize opportunities systematically
* preserve customer privacy by keeping data local

The goal is not to replace product judgment, but to help Product Managers move from messy feedback to meaningful decisions faster and more consistently.

---

## Problem

Customer feedback is often:

* unstructured
* repetitive
* emotionally biased
* spread across multiple channels

Without structure, Product Managers risk:

* overreacting to isolated complaints
* missing recurring patterns
* prioritizing based on intuition instead of evidence

This project aims to solve that problem.

---

## Solution

A local Voice of Customer (VoC) Analyzer that:

1. ingests raw customer feedback
2. classifies it using a local LLM
3. extracts product signals
4. aggregates recurring themes
5. prioritizes roadmap opportunities using RICE
6. detects highly positive datasets and switches to a Strength Analysis mode

The entire workflow runs locally using Ollama.

**No external APIs.
No customer data leaves the machine.**

---

## Architecture

```text
Google Sheets / CSV
        ↓
Raw Customer Feedback
        ↓
Qwen 2.5 (via Ollama)
        ↓
Structured JSON Classification
        ↓
Theme Aggregation
        ↓
┌────────────────────┐
│ RICE Prioritization│
│ OR                 │
│ Strength Analysis  │
└────────────────────┘
        ↓
PM Insight Report
        ↓
Visual Charts
```

---

## Features

### Feedback Classification

Each feedback item is converted into structured product signals:

* category
* severity
* roadmap relevance
* core issue
* recommended PM action

---

### Insight Aggregation

Feedback is grouped to identify:

* recurring pain points
* concentrated friction areas
* product health signals
* emerging opportunities

---

### RICE Prioritization

Each product area is prioritized using a lightweight RICE model.

**Reach** = normalized feedback frequency
**Impact** = average severity
**Confidence** = roadmap relevance
**Effort** = estimated implementation effort

```text
RICE = (Reach × Impact × Confidence) ÷ Effort
```

This creates a realistic prioritization framework inspired by real Product Management practices.

---

### Strength Analysis Mode

Not every Voice of Customer dataset produces meaningful prioritization opportunities.

When feedback is overwhelmingly positive (>75%), the analyzer automatically switches from issue prioritization to a strengths-based framework.

This helps identify:

* differentiators to protect
* strengths to promote
* opportunities to explore

This mode was introduced after testing the analyzer on a real-world bakery dataset containing predominantly positive reviews.

---

### Visual Reporting

Automatically generates:

* RICE prioritization charts
* feedback frequency charts
* sentiment distribution charts
* positive strengths charts

Designed for stakeholder communication and product discussions.

---

## Repository Contents

This repository includes two example datasets and outputs:

- `sample_outputs/` contains outputs generated from a synthetic dataset used to demonstrate the RICE prioritization workflow.
- `outputs/` contains anonymized outputs generated from a real-world bakery dataset that motivated the introduction of the Strength Analysis framework.
- `data/feedback_raw_testdata.csv` contains synthetic customer feedback used for testing and demonstration.
- `data/feedback_raw.csv` contains an anonymized sample of real customer reviews used for the bakery case study.

---

## Demo

### PM Insight Report

![PM Report](screenshots/pm_report.png)

### RICE Prioritization

![RICE Prioritization](screenshots/rice_chart.png)

### Strength Analysis

![Strength Analysis](screenshots/strengths_chart.png)

---

## Results

Testing on approximately 60 real customer reviews showed:

* approximately 80% positive sentiment
* traditional RICE prioritization produced limited actionable recommendations
* overwhelmingly positive datasets require a different framework than issue prioritization
* introducing Strength Analysis produced more meaningful recommendations than forcing backlog recommendations

The project demonstrates that AI-assisted VoC analysis still requires product judgment and contextual interpretation.

---

## Project Structure

```text
voice-of-customer-analyzer/
├── data/
├── prompts/
├── scripts/
├── sample_outputs/
├── outputs/
│   ├── feedback_labeled.json
│   ├── pm_insight_report.md
│   ├── roadmap_prioritization.csv
│   ├── feedback_distribution.csv
│   ├── positive_strengths.csv
│   └── charts/
├── screenshots/
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Tech Stack

* Python
* Ollama
* Qwen 2.5:3B
* Google Sheets
* JSON
* Markdown Reports
* RICE Prioritization Framework

---

## Why Local LLM?

This project intentionally uses a local model instead of a hosted API.

Benefits:

* privacy-first analysis
* lower long-term cost
* reusable workflows
* customizable PM logic
* experimentation with structured pipelines
* no dependency on external AI services

This approach is closer to how many internal business workflows operate.

---

## Dataset

This repository includes an anonymized sample dataset derived from publicly available customer reviews of my family bakery and used with permission of the business owner.

Reviewer names, profile information, and timestamps have been removed.

---

## Installation

```bash
git clone https://github.com/finogianluca/voice-of-customer-analyzer.git
cd voice-of-customer-analyzer

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

```

## Prerequisites

- Python 3.11+
- Ollama installed locally
- Qwen 2.5 model

Install the model if necessary:

```bash
ollama pull qwen2.5:3b
```

---

## How To Run

### Step 1 – Prepare the input data

Export your data as:

```text
data/feedback_raw.csv
```

Required columns:

```text
id
source
date
product_area
customer_type
feedback_text
```

---

### Step 2 – Verify Ollama

```bash
ollama list
```

Confirm that:

```text
qwen2.5:7b
```

exists.

If not:

```bash
ollama pull qwen2.5:3b
```

---

### Step 3 – Analyze the feedback

```bash
python scripts/analyze_feedback.py
```

Creates:

```text
outputs/feedback_labeled.json
```

---

### Step 4 – Generate the PM insight report

```bash
python scripts/aggregate_insights.py
```

Creates:

```text
outputs/pm_insight_report.md
```

---

### Step 5 – Generate roadmap prioritization

```bash
python scripts/prioritize_roadmap.py
```

Creates:

```text
outputs/roadmap_prioritization.csv
```

---

### Step 6 – Generate charts

```bash
python scripts/generate_charts.py
```

Creates:

```text
outputs/charts/
```

---

### Step 7 – Run the entire workflow

#### Standard VoC Analyzer

```bash
python scripts/analyze_feedback.py
python scripts/aggregate_insights.py
python scripts/prioritize_roadmap.py
python scripts/generate_charts.py
```

#### Positive Strength Analysis

```bash
python scripts/analyze_feedback.py
python scripts/bakery_strength_charts.py outputs/feedback_labeled.json
```

---

## Limitations

Current limitations:

* clustering still relies on predefined product areas
* effort estimates are manually assigned
* evaluation is based on a relatively small dataset (~60 reviews)
* prioritization thresholds are simplified
* recommendation quality depends on the quality of LLM classification

---

## Future Improvements

* AI-based issue clustering
* automated ingestion from review platforms
* automated effort estimation
* semantic similarity grouping
* dashboard UI
* trend analysis over time
* multi-label theme classification

---

## Key Learning

Product Managers do not prioritize individual feedback.

They prioritize patterns.

Building this project revealed an important edge case: not every Voice of Customer dataset should produce a backlog of fixes.

Testing the analyzer on real customer reviews showed that overwhelmingly positive datasets require a different approach. Sometimes the most valuable insight is not what needs to be fixed, but what customers already love and what makes a business unique.

This led to the introduction of a Strength Analysis mode focused on recognizing value rather than simply identifying problems.

The project reinforced an important lesson:

> AI can help structure customer feedback, but product thinking is still required to interpret the signals and adapt the framework to real-world contexts.

Ultimately, the value of AI in Product Management is not replacing judgment—it is helping Product Managers move from messy feedback to evidence-based decisions faster and more consistently.

---

## Author

**Gianluca Fino**

Product Manager passionate about AI, Product Management, and building practical tools that transform data into decisions.

* LinkedIn: https://www.linkedin.com/in/gianluca-fino/
* GitHub: https://github.com/finogianluca

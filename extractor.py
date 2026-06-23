import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def get_relevant_text(text):
    keywords = [
        "company name",
        "fiscal year",
        "annual report",
        "consolidated statements of operations",
        "consolidated balance sheets",
        "total net sales",
        "net sales",
        "revenue",
        "net income",
        "total assets",
        "total liabilities"
    ]

    lines = text.split("\n")
    selected = []

    for i, line in enumerate(lines):
        lower_line = line.lower()

        if any(keyword in lower_line for keyword in keywords):
            start = max(i - 10, 0)
            end = min(i + 60, len(lines))
            selected.extend(lines[start:end])

    relevant_text = "\n".join(selected)

    if not relevant_text.strip():
        relevant_text = text[:12000]

    print("===== TEXT SENT TO GROQ =====")
    print(relevant_text[:12000])
    print("===== END TEXT =====")

    return relevant_text[:12000]


def extract_financial_data(text):
    relevant_text = get_relevant_text(text)

    prompt = f"""
You are a financial data extraction tool.

Extract these exact fields from the text:

- company_name
- fiscal_year
- revenue
- net_income
- total_assets
- total_liabilities

Return ONLY this JSON format:

{{
  "company_name": null,
  "fiscal_year": null,
  "revenue": null,
  "net_income": null,
  "total_assets": null,
  "total_liabilities": null
}}

Rules:
- Do not return empty JSON.
- Do not return {{}}.
- Revenue can be called Revenue, Net Sales, or Total Net Sales.
- Use values from the text only.
- Return valid JSON only.
- Do not use markdown.
- Do not explain anything.

Text:
{relevant_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    result = response.choices[0].message.content.strip()

    print("===== GROQ RAW RESPONSE =====")
    print(result)
    print("===== END GROQ RESPONSE =====")

    result = result.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(result)
    except Exception as e:
        return {
            "error": str(e),
            "raw_response": result
        }
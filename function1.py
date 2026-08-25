import subprocess
import sys
import time
import json
import json
import re
from tester import (
    generate_icon_bar_chart_html,
    generate_icon_pie_chart_html,
    generate_icon_line_chart_html,
    generate_icon_scatter_chart_html,
    generate_icon_box_chart_html,
)

MODEL_NAME = "llama3.1:latest"


# Run LLM via Ollama
import json
import re

def extract_json_only(llm_output: str) -> dict:
    """
    Extracts and returns valid JSON from raw LLM output.
    Removes comments and markdown fences.
    Raises ValueError if no valid JSON is found.
    """
    if not llm_output or not llm_output.strip():
        raise ValueError("Empty LLM output")

    # 1️⃣ Remove Markdown code fences
    cleaned = re.sub(r"```(?:json)?", "", llm_output, flags=re.IGNORECASE).strip()

    # 2️⃣ Remove leading 'analysis =' if present
    cleaned = re.sub(r"^\s*analysis\s*=\s*", "", cleaned)

    # 3️⃣ Remove all C++/JS-style comments (// ... and /* ... */)
    cleaned = re.sub(r"//.*", "", cleaned)
    cleaned = re.sub(r"/\*[\s\S]*?\*/", "", cleaned)

    # 4️⃣ Extract the first valid JSON object
    match = re.search(r"\{[\s\S]*\}", cleaned)
    if not match:
        raise ValueError("No JSON object found in LLM output")

    json_str = match.group(0)

    # 5️⃣ Parse JSON safely
    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON format: {e}")


def run_llm(prompt, temperature):
    print("\nSending prompt to LLM")
    print("Prompt length:", len(prompt))

    try:
        process = subprocess.Popen(
            ["ollama", "run", MODEL_NAME],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        stdout, stderr = process.communicate(prompt)

        if stderr:
            print(stderr)

        if not stdout.strip():
            print("[ERROR] LLM returned empty response!")
            return None

        print("[INFO] LLM response received successfully.")
        return stdout.strip()

    except FileNotFoundError:
        print("[FATAL ERROR] Ollama not found. Is it installed and in PATH?")
        sys.exit(1)
    except Exception as e:
        print("[FATAL ERROR] Unexpected error:", str(e))
        sys.exit(1)

# Generate HTML with Icon-Based Charts
def json111(text_0):
    return f"""

You are a precise data-to-JSON and visualization assistant.

Task:
1. Read the text {{text_0}} carefully (about 4–5 lines).
2. Identify the main topic it refers to (e.g., education, demographics, economy, healthcare, employment, etc.).
3. Extract the information into a **JSON object** in the following format only:

{{
    "title": "Chart Title Here",       # String: concise description of the data
    "Chart Type": "Bar Chart",         # String: the most suitable chart type based on the data
    "data": [
        {{
            "item": "Category Name",      # String: first categorical column from the text
            "usageCount": 123,            # Number: numeric value corresponding to this category
            "color": "blue",              # Optional: assign a distinct color
            "iconTag": "fas fa-icon"      # FontAwesome icon class semantically matching this category
        }},
        ...
    ]
}}


4. Rules for the JSON:
   - The `title` should summarize the main topic of the paragraph.
   - The LLM should **decide the best chart type automatically** from the text, choosing exactly one of the following five options: "Bar Chart", "Pie Chart", "Line Chart", "Scatter Plot", "Box Plot".
   - Use these guidelines to choose the `Chart Type`:
       - "Bar Chart": for comparing discrete categories against each other (default choice when nothing else fits better).
       - "Pie Chart": when the text emphasizes proportions, shares, or percentages of a whole.
       - "Line Chart": when the text describes a trend, sequence, or change across an ordered progression (e.g., time, stages).
       - "Scatter Plot": when the text describes independent, loosely related data points without inherent order.
       - "Box Plot": when the text describes variability, spread, or distribution of values around a typical value.
   - `usageCount` should be numeric and rounded to 2 decimal places if needed.
   - Assign **one semantic FontAwesome icon** for each category in `item`.
   - Output it as the full HTML `<i>` tag, e.g., `<i class="fa-solid fa-users"></i>`.
   - Assign distinct, semantically related CSS colors to each item.
     E.g., blue for water usage, green for agriculture, brown for coffee, etc.
   - Include **only the relevant metrics mentioned** in the paragraph.
   - Output fully parseable JSON **only** (no explanations, no extra text).

5. Output format:
    
    analysis = {{
    "title": "Chart Title Here",          # String: the title of the chart
    "Chart Type": "Bar Chart",            # One of: "Bar Chart", "Pie Chart", "Line Chart", "Scatter Plot", "Box Plot"
    "data": [
        {{
            "item": "Item Name 1",        # String: label for the bar
            "usageCount": ,             # Number: determines the bar height / number of icons
            "color": "",               # Optional String: color for the bar/icons
            "iconTag": "fas fa-icon1"     # Optional String: FontAwesome icon class for this bar
        }},
        {{
            "item": "Item Name 2",
            "usageCount": ,
            "color": "",
            "iconTag": "fas fa-icon2"
        }},
        {{
            "item": "Item Name 3",
            "usageCount": ,
            "color": "",
            "iconTag": "fas fa-icon3"
        }}
        # Add as many items as needed
    ]
}}

Input Text:
{text_0}

6. Example:

Text:
"Coffee consumption in the city reached 120 units last year, while bread consumption was 95 units. Milk usage was 150 units, soap 80 units, and shopping bags were used 170 times."

Generated JSON:
{{
    "title": "Daily Usage of Essential Items",
    "Chart Type": "Bar Chart",
    "data": [
        {{"item": "Coffee", "usageCount": 120, "color": "brown", "iconTag": "<i class=\"fas fa-coffee\"></i>"}},
        {{"item": "Bread", "usageCount": 95, "color": "orange", "iconTag": "<i class=\"fas fa-bread-slice\"></i>"}},
        {{"item": "Milk", "usageCount": 150, "color": "blue", "iconTag": "<i class=\"fas fa-glass-whiskey\"></i>"}},
        {{"item": "Soap", "usageCount": 80, "color": "green", "iconTag": "<i class=\"fas fa-soap\"></i>"}},
        {{"item": "Shopping Bags", "usageCount": 170, "color": "purple", "iconTag": "<i class=\"fas fa-shopping-bag\"></i>"}}
    ]
}}



Instructions:
- Parse numeric values accurately from the paragraph.
- Decide the chart type that best represents the data, choosing only from: "Bar Chart", "Pie Chart", "Line Chart", "Scatter Plot", "Box Plot".
- Assign **semantic icons** using FontAwesome.
- Assign distinct colors to each bar/item.
- Output **only the JSON**, **no any other explanations**.
"""


# Maps a "Chart Type" value from the model's JSON output to the matching
# HTML-generating function in tester.py. Falls back to the bar chart
# generator if the model returns something unexpected/unsupported.
CHART_TYPE_DISPATCH = {
    "bar chart": generate_icon_bar_chart_html,
    "pie chart": generate_icon_pie_chart_html,
    "line chart": generate_icon_line_chart_html,
    "scatter plot": generate_icon_scatter_chart_html,
    "scatter chart": generate_icon_scatter_chart_html,
    "box plot": generate_icon_box_chart_html,
    "box chart": generate_icon_box_chart_html,
}


def get_chart_generator(chart_type):
    """
    Returns the tester.py function that should be used to render the given
    Chart Type string. Matching is case-insensitive and whitespace-tolerant.
    Defaults to the bar chart generator if the chart type is missing or
    not recognized.
    """
    if not chart_type:
        print("[WARN] No Chart Type provided, defaulting to Bar Chart.")
        return generate_icon_bar_chart_html

    normalized = chart_type.strip().lower()
    generator_fn = CHART_TYPE_DISPATCH.get(normalized)

    if generator_fn is None:
        print(f"[WARN] Unrecognized Chart Type '{chart_type}', defaulting to Bar Chart.")
        return generate_icon_bar_chart_html

    return generator_fn


def main():
    text_0 = (
       "In a typical day at home, television usage averages 50 hours for news and entertainment. Music streaming applications are used for approximately 35 hours, often while relaxing or working. People spend around 26 hours on online shopping, including browsing and purchasing items. Cooking activities take about 45 hours per day for meal preparation. Exercise or fitness activities are performed for roughly 10 hour daily to maintain health."
    )

    print("\nGenerating JSON analysis...")
    raw_output = run_llm(json111(text_0), 0.0)
    print(raw_output)
    if raw_output is None:
        print("LLM returned no output. Exiting.")
        sys.exit(1)

    try:
        analysis = extract_json_only(raw_output)
    except ValueError as e:
        print("[ERROR] Failed to extract JSON")
        print(e)
        analysis = raw_output
        sys.exit(1)

    print("\nJSON cleaned and parsed successfully.")
    print(analysis)

    chart_type = analysis.get("Chart Type", "Bar Chart")
    generator_fn = get_chart_generator(chart_type)
    print(f"\n[INFO] Selected chart type: {chart_type} -> {generator_fn.__name__}")

    html_code = generator_fn(analysis)

    print("\nGenerated HTML:\n")
    print(html_code)

if __name__ == "__main__":
    main()

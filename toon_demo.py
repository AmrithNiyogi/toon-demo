# toon_demo.py
# -------------------------------------------
# TOON vs JSON Token Efficiency Demonstration (using official TOON package)
# -------------------------------------------
# Author: Amrith Harinath Niyogi
# Credit: TOON (Token-Oriented Object Notation) created by Johann Schopplich
# -------------------------------------------

from openai import OpenAI
import tiktoken
import matplotlib.pyplot as plt
import time
import os
import json
import subprocess
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# -------------------------------------------
# Step 1: Define data
# -------------------------------------------
data = {
    "users": [
        {"id": 1, "name": "Alice", "role": "admin"},
        {"id": 2, "name": "Bob", "role": "user"}
    ]
}

# -------------------------------------------
# Step 2: Convert Python dict to JSON string
# -------------------------------------------
json_data = json.dumps(data, indent=2)

# -------------------------------------------
# Step 3: Generate TOON string via Node.js
# -------------------------------------------
def generate_toon(data_dict):
    """Calls the Node.js encoder using the official toon-format package."""
    try:
        process = subprocess.run(
            ["node", "generate_toon.js"],
            input=json.dumps(data_dict),
            capture_output=True,
            text=True,
            check=True
        )
        return process.stdout.strip()
    except subprocess.CalledProcessError as e:
        print("❌ Node.js TOON encoding failed:", e.stderr)
        return None

toon_data = generate_toon(data)
if not toon_data:
    raise RuntimeError("TOON generation failed — ensure Node.js and toon-format are installed.")

print("✅ JSON format:\n", json_data)
print("\n✅ Official TOON format (via Node.js):\n", toon_data)

# -------------------------------------------
# Step 4: Estimate token usage
# -------------------------------------------
enc = tiktoken.encoding_for_model("gpt-4o-mini")
json_tokens_est = len(enc.encode(json_data))
toon_tokens_est = len(enc.encode(toon_data))

print("\n🧾 Estimated Token Usage")
print("------------------------")
print(f"JSON (estimated): {json_tokens_est}")
print(f"TOON (estimated): {toon_tokens_est}")
print(f"💡 Estimated savings: ~{100 - (toon_tokens_est / json_tokens_est * 100):.1f}% tokens\n")

# -------------------------------------------
# Step 5: Model call helper
# -------------------------------------------
def call_model(data_str, label):
    start = time.time()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a data analyst who summarizes structured datasets."},
            {"role": "user", "content": f"Summarize this dataset and list user roles:\n\n{data_str}"}
        ]
    )
    end = time.time()

    usage = response.usage
    return {
        "label": label,
        "summary": response.choices[0].message.content.strip(),
        "duration": end - start,
        "input_tokens": usage.prompt_tokens,
        "output_tokens": usage.completion_tokens,
        "total_tokens": usage.total_tokens,
    }

# -------------------------------------------
# Step 6: Compare formats
# -------------------------------------------
print("📡 Sending JSON data to model...")
json_result = call_model(json_data, "JSON")

print("📡 Sending TOON data to model...")
toon_result = call_model(toon_data, "TOON")

# -------------------------------------------
# Step 7: Print results
# -------------------------------------------
print("\n==============================")
print("🤖 MODEL COMPARISON RESULTS")
print("==============================\n")

for result in [json_result, toon_result]:
    print(f"📂 {result['label']} Format")
    print("-" * 25)
    print(result["summary"])
    print(f"⏱️ Time: {result['duration']:.2f}s")
    print(f"🔢 Input Tokens: {result['input_tokens']}")
    print(f"🔢 Output Tokens: {result['output_tokens']}")
    print(f"💰 Total Tokens: {result['total_tokens']}\n")

# -------------------------------------------
# Step 8: Visualization
# -------------------------------------------
formats = ["JSON", "TOON"]
total_tokens = [json_result["total_tokens"], toon_result["total_tokens"]]

plt.figure(figsize=(8, 5))
bars = plt.bar(formats, total_tokens, color=["#1f77b4", "#2ca02c"])
plt.title("📊 Actual Total Tokens Used: JSON vs TOON (official JS encoder)")
plt.ylabel("Tokens")
for bar, val in zip(bars, total_tokens):
    plt.text(bar.get_x() + bar.get_width()/2, val + 1, str(val), ha='center', va='bottom')
plt.tight_layout()
plt.savefig("token_comparison_chart.png")
plt.show()

# -------------------------------------------
# Step 9: Save results
# -------------------------------------------
token_savings = 100 - (toon_result["total_tokens"] / json_result["total_tokens"] * 100)
with open("model_results.txt", "w") as f:
    f.write("=== TOON vs JSON Token Efficiency (official JS encoder) ===\n\n")
    f.write(f"JSON tokens: {json_result['total_tokens']}\n")
    f.write(f"TOON tokens: {toon_result['total_tokens']}\n")
    f.write(f"TOON saved ~{token_savings:.2f}% tokens\n\n")
    f.write("=== JSON Output ===\n" + json_result["summary"] + "\n\n")
    f.write("=== TOON Output ===\n" + toon_result["summary"] + "\n\n")

print("✅ Results saved to 'model_results_official.txt' and chart saved as 'actual_token_usage_comparison_official.png'")

# compare_toon_tokens.py
# -------------------------------------------
# TOON vs JSON Token Efficiency Demonstration
# -------------------------------------------
# Author: Amrith Harinath Niyogi
# Credit: TOON (Token-Oriented Object Notation) created by Johann Schopplich
# -------------------------------------------

from openai import OpenAI
import tiktoken
import matplotlib.pyplot as plt
import time
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize client (requires OPENAI_API_KEY environment variable)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Example data in JSON
# Example data in JSON
json_data = """{
  "users": [
    {"id": 1, "name": "Alice", "role": "admin"},
    {"id": 2, "name": "Bob", "role": "user"}
  ]
}"""

# Equivalent data in TOON
toon_data = """users[2]{id,name,role}:
  1,Alice,admin
  2,Bob,user
"""

# Count tokens using tiktoken before sending
enc = tiktoken.encoding_for_model("gpt-4o-mini")
json_tokens_est = len(enc.encode(json_data))
toon_tokens_est = len(enc.encode(toon_data))

print("🧾 Estimated Token Usage")
print("------------------------")
print(f"JSON (estimated): {json_tokens_est}")
print(f"TOON (estimated): {toon_tokens_est}")
print(f"💡 Estimated savings: ~{100 - (toon_tokens_est / json_tokens_est * 100):.1f}% tokens\n")


def call_model(data, label):
    """Send data to the model and record tokens, time, and response."""
    start = time.time()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a data analyst who summarizes structured datasets."},
            {"role": "user", "content": f"Summarize this dataset and list all user roles:\n\n{data}"}
        ]
    )
    end = time.time()

    duration = end - start
    usage = response.usage  # includes actual token counts
    total_tokens = usage.total_tokens
    input_tokens = usage.prompt_tokens
    output_tokens = usage.completion_tokens

    summary = response.choices[0].message.content.strip()

    return {
        "label": label,
        "summary": summary,
        "duration": duration,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
    }



print("📡 Sending JSON data to the model...")
json_result = call_model(json_data, "JSON")

print("📡 Sending TOON data to the model...")
toon_result = call_model(toon_data, "TOON")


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


formats = ["JSON", "TOON"]
input_tokens = [json_result["input_tokens"], toon_result["input_tokens"]]
output_tokens = [json_result["output_tokens"], toon_result["output_tokens"]]
total_tokens = [json_result["total_tokens"], toon_result["total_tokens"]]
durations = [json_result["duration"], toon_result["duration"]]

plt.figure(figsize=(8, 5))
bars = plt.bar(formats, total_tokens, color=["#1f77b4", "#2ca02c"])
plt.title("📊 Actual Total Tokens Used: JSON vs TOON")
plt.ylabel("Tokens")
for bar, val in zip(bars, total_tokens):
    plt.text(bar.get_x() + bar.get_width()/2, val + 1, str(val), ha='center', va='bottom')
plt.tight_layout()
plt.savefig("token_comparison_chart.png")
plt.show()


token_savings = 100 - (toon_result["total_tokens"] / json_result["total_tokens"] * 100)
print(f"💡 TOON saved {token_savings:.2f}% of total tokens compared to JSON.")
print(f"📉 Average latency improvement: {100 - (toon_result['duration'] / json_result['duration'] * 100):.2f}% faster.\n")


with open("model_results.txt", "w") as f:
    f.write("=== TOON vs JSON Token Efficiency ===\n\n")
    f.write(f"JSON total tokens: {json_result['total_tokens']}\n")
    f.write(f"TOON total tokens: {toon_result['total_tokens']}\n")
    f.write(f"TOON saved ~{token_savings:.2f}% tokens\n\n")
    f.write("=== JSON Output ===\n")
    f.write(json_result["summary"] + "\n\n")
    f.write("=== TOON Output ===\n")
    f.write(toon_result["summary"] + "\n\n")

print("✅ Results saved to model_results.txt and visualization saved as 'token_comparison_chart.png'")
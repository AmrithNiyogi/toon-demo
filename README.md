# 🧩 TOON vs JSON — Token Efficiency Demonstration

This project demonstrates how **TOON (Token-Oriented Object Notation)**, created by  
[Johann Schopplich](https://github.com/johannschopplich/toon), can significantly reduce token usage when working with **Large Language Models (LLMs)** compared to traditional JSON.

By running this script, you'll see how TOON improves **token efficiency**, reduces **API costs**, and allows **more data per context window** — all while maintaining structure and readability.

---

## 🚀 Overview

Every token matters when interacting with AI models.

Traditional formats like JSON are **verbose** — they repeat field names, braces, brackets, and quotes that LLMs don’t truly *need* to interpret the data.

**TOON** solves this by representing structured data more compactly.

---

## 🔄 Example Comparison

### JSON
```json
{
  "users": [
    { "id": 1, "name": "Alice", "role": "admin" },
    { "id": 2, "name": "Bob", "role": "user" }
  ]
}
````

### TOON

```
users[2]{id,name,role}:
  1,Alice,admin
  2,Bob,user
```

Both express the *same data* —
But **TOON can use 40–60% fewer tokens**.

---

## ⚙️ Features

* ✅ Token count comparison (JSON vs TOON)
* ✅ Percentage token savings calculation
* ✅ Bar chart visualization of results
* ✅ Optional LLM commentary (requires OpenAI API key)
* ✅ Simple, clean, and extendable

---

## 🧠 How It Works

* The script uses **tiktoken** to count tokens for both formats.
* **matplotlib** generates a bar chart showing token savings.
* If an **OpenAI API key** is provided, the model additionally explains *why* TOON is more efficient.

---

## 🛠️ Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/AmrithNiyogi/toon-demo.git
cd toon-demo
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ (Optional) Set your OpenAI API key

```bash
export OPENAI_API_KEY="your_api_key_here"
```

---

## ▶️ Run the Demo

```bash
python toon_demo.py
```

You’ll get:

* Token counts for JSON and TOON
* Percent savings
* A generated visualization: `token_comparison_chart.png`
* Optional LLM explanation

---

## 📦 Project Structure

```
toon-token-efficiency-demo/
│
├── toon_demo.py   # Main script
├── generate_toon.js # To call the toon library
├── requirements.txt         # Dependencies
└── README.md                # Documentation
```

---

## 🧩 Why This Matters

| Benefit             | Explanation                              |
| ------------------- | ---------------------------------------- |
| **Lower Cost**      | Fewer tokens → cheaper prompts           |
| **Larger Contexts** | Fit more data into the model window      |
| **Cleaner Inputs**  | Less syntactic noise for LLMs            |
| **Future-Proof**    | Built for token-aware tooling ecosystems |

TOON isn't just a different data format —
It reflects **how LLMs actually interpret information**.

---

## 🧠 Credits

* **TOON** by Johann Schopplich
* Demo project / analysis by *Amrith Niyogi*
* Visualization using **matplotlib**, token counting via **tiktoken**


---

## 🧰 License

This project is open-source under the **MIT License**.
Feel free to use, modify, and share with attribution.

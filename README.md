# 📝 Markov Chain Text Generator

A simple yet powerful **text generation algorithm** using Markov Chains.
Implements a statistical model that predicts the probability of a word
based on the previous word(s).

---

## 📁 Project Structure

```
markov_text_gen/
│
├── markov_chain.py      ← Core Markov Chain model (train + generate)
├── main.py              ← Command-line runner with arguments
├── interactive.py       ← Interactive menu-driven demo
│
└── data/
    └── sample_text.txt  ← Sample training data (AI/ML topic)
```

---

## ▶️ How to Run

> **Requirements:** Python 3.7+ (no external libraries needed!)

### Option 1 — Quick Run (built-in text)
```bash
python main.py
```

### Option 2 — Use your own text file
```bash
python main.py --file data/sample_text.txt
```

### Option 3 — Customize generation
```bash
python main.py --file data/sample_text.txt --words 80 --order 2 --count 5
```

### Option 4 — Seed phrase (control where generation starts)
```bash
python main.py --seed "artificial intelligence" --words 60
```

### Option 5 — Interactive mode (beginner friendly)
```bash
python interactive.py
```

---

## 🎛️ Command-line Arguments

| Argument  | Default | Description                              |
|-----------|---------|------------------------------------------|
| `--file`  | None    | Path to training text file               |
| `--words` | 50      | Number of words to generate              |
| `--order` | 2       | Markov chain order (1=random, 3=coherent)|
| `--seed`  | None    | Starting phrase for generation           |
| `--count` | 3       | How many text samples to generate        |

---

## 🧠 How It Works

### What is a Markov Chain?
A Markov Chain is a mathematical model where the next **state** depends only
on the **current state** (not the full history).

### In text generation:
1. **Train** — Scan the text and record: *"After word A+B, word C appeared N times"*
2. **Generate** — Start from a state, then randomly pick the next word based on learned probabilities

### Example (Order 2):
```
Text: "The cat sat on the mat"

Learned transitions:
  ("The", "cat")  → ["sat"]
  ("cat", "sat")  → ["on"]
  ("sat", "on")   → ["the"]
  ("on",  "the")  → ["mat"]

Generated: "The cat sat on the mat" (or variations with more training data)
```

### Order explained:
| Order | Behavior                        |
|-------|---------------------------------|
| 1     | Very random, surprising outputs |
| 2     | Balanced, natural-ish sentences |
| 3     | More coherent, less creative    |

---

## 📌 What This Code Does

- ✅ Trains a Markov Chain on any text corpus
- ✅ Generates new text that statistically resembles the training data
- ✅ Supports variable chain **order** (n-gram based)
- ✅ Supports **seed phrases** to control generation start
- ✅ Works with any plain text file as training data
- ✅ No external libraries required (pure Python)

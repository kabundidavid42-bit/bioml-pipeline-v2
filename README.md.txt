# 🧬 Protein Sequence Classification Project

## Overview

This project is a simple machine learning system that looks at protein-like sequences (strings of letters) and predicts what type of food source they likely belong to:

- beef
- chicken
- egg
- goat
- beans (plant-based)

The system takes in a sequence, processes it, and returns a prediction automatically.

---

## 🧠 What this project does (in simple terms)

Think of it like this:

You give the system a “protein sequence” (a long string of letters like DNA/protein code), and it tries to guess what food source it belongs to.

It then:

1. Learns patterns from sample data
2. Makes predictions on new sequences
3. Saves results into a readable file (CSV)

---

## 📁 What is inside this project

- `pipeline.py` → runs everything (this is the main file)
- `model.py` → the machine learning model
- `data_loader.py` → creates sample protein sequences
- `feature_engineer.py` → converts sequences into numbers the model understands
- `inference_engine.py` → makes predictions on new data
- `results.csv` → output file with predictions

---

## ▶️ How to run this project

You do NOT need to modify anything.

### Step 1: Install requirements

Open terminal in the project folder and run:

```bash
pip install -r requirements.txt
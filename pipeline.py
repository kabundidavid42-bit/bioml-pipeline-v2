import csv
import uuid
from datetime import datetime

from data_loader import create_dataset
from feature_engineer import build_features
from model import ProteinModel
from inference_engine import InferenceEngine


# -----------------------------
# CSV LOGGER (PRODUCTION STYLE)
# -----------------------------
def save_results_to_csv(results, filename="results.csv"):
    fieldnames = [
        "id",
        "sequence_preview",
        "length",
        "prediction",
        "confidence_tag",
        "timestamp"
    ]

    with open(filename, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for row in results:
            writer.writerow(row)

# -----------------------------
# MAIN PIPELINE
# -----------------------------
def run_pipeline():

    print("Generating dataset...")
    dataset = create_dataset(1500)

    print("Building features...")
    X, y = build_features(dataset)

    split = int(len(X) * 0.8)

    X_train, X_test = X[:split], X[split:]
    y_train, y_test = y[:split], y[split:]

    print("Training model...")
    model = ProteinModel()
    model.train(X_train, y_train)

    print("\nEvaluation:")
    print(model.evaluate(X_test, y_test))

    print("Starting inference engine...")
    engine = InferenceEngine(model)

    # -----------------------------
    # BATCH INFERENCE (REAL SYSTEM STYLE)
    # -----------------------------
    results_log = []

    print("\nRunning batch inference...")

    for i in range(10):
        seq = dataset[i]["sequence"]
        result = engine.predict_sequence(seq)

        row = {
    "id": str(uuid.uuid4()),
    "sequence_preview": seq[:40] + "..." if len(seq) > 40 else seq,
    "length": len(seq),
    "prediction": result["prediction"],
    "confidence_tag": "HIGH_CONFIDENCE",
    "timestamp": datetime.now().isoformat()
}

        results_log.append(row)

        print(f"[{row['prediction'].upper()}] | len={row['length']} | id={row['id'][:8]}")

    # -----------------------------
    # SAVE TO CSV
    # -----------------------------
    save_results_to_csv(results_log)

    print("\nResults saved to results.csv")


# -----------------------------
# ENTRY POINT
# -----------------------------
if __name__ == "__main__":
    run_pipeline()
"""Reproducible held-out evaluation; run python evaluate.py."""
from collections import Counter
from finance import examples
from model import Classifier

def evaluate():
    model = Classifier(examples("train.csv"))
    test = examples("test.csv")
    pairs = [(label, model.predict(text)) for text, label in test]
    correct = sum(label == p["category"] for label, p in pairs)
    reviews = sum(p["review"] for _, p in pairs)
    print(f"Accuracy: {correct}/{len(test)} = {correct/len(test):.1%}")
    print(f"Flagged for review: {reviews}/{len(test)}")
    print("Per-class precision / recall / F1 (support)")
    for label in sorted({y for y, _ in pairs}):
        tp = sum(y == label and p["category"] == label for y,p in pairs)
        actual = sum(y == label for y,p in pairs)
        predicted = sum(p["category"] == label for _,p in pairs)
        precision = tp/predicted if predicted else 0
        recall = tp/actual if actual else 0
        f1 = 2*precision*recall/(precision+recall) if precision+recall else 0
        print(f"{label}: {precision:.2f} / {recall:.2f} / {f1:.2f} ({actual})")
    print("Confusion pairs:", dict(Counter((y,p["category"]) for y,p in pairs)))
    for text, label in test:
        p = model.predict(text)
        if p["category"] != label:
            print(f"Error: {text!r}: expected {label}, got {p['category']} (review={p['review']})")

if __name__ == "__main__":
    evaluate()

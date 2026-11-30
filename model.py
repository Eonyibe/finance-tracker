"""Small, explainable multinomial Naive Bayes text classifier."""
import math
import re
from collections import Counter, defaultdict

def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())

class Classifier:
    def __init__(self, examples):
        self.counts = defaultdict(Counter)
        self.docs = Counter()
        self.vocab = set()
        for text, category in examples:
            words = tokenize(text)
            self.docs[category] += 1
            self.counts[category].update(words)
            self.vocab.update(words)
        if not self.docs:
            raise ValueError("Training data cannot be empty")

    def predict(self, text):
        words = [w for w in tokenize(text) if w in self.vocab]
        if not words:
            return {"category": "Other", "confidence": 0.0, "review": True, "evidence": []}
        scores = {}
        for category, counts in self.counts.items():
            total = sum(counts.values()) + len(self.vocab)
            scores[category] = math.log(self.docs[category] / sum(self.docs.values())) + sum(
                math.log((counts[w]+1)/total) for w in words)
        best = max(scores, key=scores.get)
        confidence = 1 / sum(math.exp(s-scores[best]) for s in scores.values())
        return {"category": best, "confidence": round(confidence, 3),
                "review": confidence < .65,
                "evidence": sorted(set(w for w in words if self.counts[best][w]))}

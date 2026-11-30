import unittest
from model import Classifier
from finance import examples, cents, summarize, explain

class Tests(unittest.TestCase):
    def setUp(self):
        self.model = Classifier(examples("train.csv"))
    def test_prediction(self):
        self.assertEqual(self.model.predict("shell fuel station")["category"], "Transport")
    def test_unknown(self):
        self.assertTrue(self.model.predict("xyz")["review"])
        self.assertEqual(self.model.predict("xyz")["category"], "Other")
    def test_case(self):
        self.assertEqual(self.model.predict("SHELL FUEL"), self.model.predict("shell fuel"))
    def test_money(self):
        self.assertEqual(cents("10.01"), 1001)
        for amount in ["NaN", "-1", "0", "1.001", "Infinity"]:
            with self.assertRaises(ValueError):
                cents(amount)
    def test_totals(self):
        s=summarize([{"type":"Income","cents":10000},{"type":"Expense","cents":2500,"category":"Dining","description":"Lunch"}])
        self.assertEqual(s["net"],7500)
        self.assertEqual(s["rate"],75)
        self.assertIn("Dining",explain(s,"spending"))
    def test_anomaly(self):
        rows=[{"type":"Expense","cents":n,"category":"Dining","description":str(n)} for n in [100,120,110,10000]]
        self.assertEqual(summarize(rows)["unusual"],["10000"])
    def test_empty(self):
        self.assertIsNone(summarize([])["rate"])
    def test_holdout_disjoint(self):
        self.assertFalse(set(examples("train.csv")) & set(examples("test.csv")))

if __name__ == "__main__":
    unittest.main()

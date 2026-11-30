"""Pure finance functions, using integer cents for totals."""
from decimal import Decimal, InvalidOperation
from collections import Counter
from statistics import median
import csv
from pathlib import Path

ROOT = Path(__file__).parent

def examples(name):
    with (ROOT / "data" / name).open(newline="", encoding="utf-8") as f:
        return [(r["description"], r["category"]) for r in csv.DictReader(f)]

def cents(amount):
    try:
        value = Decimal(str(amount))
        if not value.is_finite() or value <= 0 or value > 100000000 or value != value.quantize(Decimal(".01")):
            raise ValueError("Enter a valid positive amount with no more than two decimals")
        return int(value * 100)
    except (InvalidOperation, TypeError):
        raise ValueError("Invalid amount") from None

def summarize(rows):
    income = sum(r["cents"] for r in rows if r["type"] == "Income")
    expense = sum(r["cents"] for r in rows if r["type"] == "Expense")
    groups = Counter()
    amounts = {}
    for r in rows:
        if r["type"] == "Expense":
            groups[r["category"]] += r["cents"]
            amounts.setdefault(r["category"], []).append(r["cents"])
    unusual = []
    for r in rows:
        if r["type"] != "Expense":
            continue
        peers = amounts.get(r["category"], [])
        if len(peers) >= 4 and r["cents"] > 3 * median(peers):
            unusual.append(r["description"])
    return {"income": income, "expenses": expense, "net": income-expense,
            "rate": round((income-expense)/income*100, 1) if income else None,
            "categories": dict(groups.most_common()), "unusual": unusual}

def explain(summary, question):
    q = question.lower()
    if "unusual" in q or "anomal" in q:
        return "Potential unusual spending: " + (", ".join(summary["unusual"]) or "None flagged; a minimum of four expenses per category is required.")
    if "sav" in q or "balance" in q:
        return f"Net cash flow is CAD {summary['net']/100:,.2f}. Savings rate: {summary['rate']}%." if summary["rate"] is not None else "No income recorded; savings rate is undefined."
    if summary["categories"]:
        name, amount = next(iter(summary["categories"].items()))
        return f"Your largest recorded expense category is {name} at CAD {amount/100:,.2f}. Total expenses: CAD {summary['expenses']/100:,.2f}."
    return "No expense data recorded for this period."

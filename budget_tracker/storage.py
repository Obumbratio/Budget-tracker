import csv, os
from typing import List, Dict

CSV = "expenses.csv"
HEADER = ["date", "category", "amount", "note"]


def ensure_csv():
    if not os.path.exists(CSV):
        with open(CSV, "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerow(HEADER)


def load_rows() -> List[Dict]:
    ensure_csv()
    with open(CSV, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        try:
            r["amount"] = float(r["amount"])
        except Exception:
            r["amount"] = 0.0
    return rows


def save_rows(rows: List[Dict]):
    with open(CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADER)
        w.writeheader()
        for r in rows:
            w.writerow({
                "date": r["date"],
                "category": r["category"],
                "amount": f'{float(r["amount"]):.2f}',
                "note": r.get("note", "")
            })

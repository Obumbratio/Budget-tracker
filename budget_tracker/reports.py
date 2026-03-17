import csv, collections
from typing import Optional

from .storage import HEADER, load_rows
from .validators import is_valid_date, is_valid_month, filter_by_month, filter_by_range


def report_month(ym: str, export: Optional[str] = None):
    if not is_valid_month(ym):
        print("❌ Mes inválido. Usa YYYY-MM (ej. 2025-08)."); return
    rows = filter_by_month(load_rows(), ym)
    total = 0.0
    print(f"📆 Reporte del mes {ym}\n")
    for r in rows:
        total += r["amount"]
        print(f'{r["date"]}  {r["category"]:<15} ${r["amount"]:>8.2f}  {r["note"]}')
    print(f"\nTOTAL {ym}: ${total:.2f}")

    if export:
        with open(export, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=HEADER)
            w.writeheader()
            for r in rows:
                w.writerow({
                    "date": r["date"],
                    "category": r["category"],
                    "amount": f'{r["amount"]:.2f}',
                    "note": r["note"]
                })
        print(f"💾 Exportado a {export}")


def report_category():
    rows = load_rows()
    agg = collections.defaultdict(float)
    for r in rows:
        agg[r["category"]] += r["amount"]
    print("📊 Total por categoría\n")
    for cat, amt in sorted(agg.items(), key=lambda x: -x[1]):
        print(f"{cat:<20} ${amt:>10.2f}")


def report_overview():
    rows = load_rows()
    by_month = collections.defaultdict(float)
    for r in rows:
        ym = str(r["date"])[:7]
        by_month[ym] += r["amount"]
    print("🧾 Resumen por mes\n")
    for ym, amt in sorted(by_month.items()):
        print(f"{ym}: ${amt:.2f}")


def report_range(d1: str, d2: str):
    if not (is_valid_date(d1) and is_valid_date(d2)) or d1 > d2:
        print("❌ Rango inválido. Usa YYYY-MM-DD YYYY-MM-DD y d1<=d2."); return
    rows = filter_by_range(load_rows(), d1, d2)
    total = 0.0
    print(f"📅 Reporte por rango {d1} → {d2}\n")
    for r in rows:
        total += r["amount"]
        print(f'{r["date"]}  {r["category"]:<15} ${r["amount"]:>8.2f}  {r["note"]}')
    print(f"\nTOTAL {d1}..{d2}: ${total:.2f}")

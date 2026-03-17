import csv
from typing import Optional

from .storage import CSV, load_rows, save_rows, ensure_csv
from .validators import (
    is_valid_date, is_valid_month, parse_amount,
    filter_by_month
)


def add(date: str, category: str, amount: str, note: str = ""):
    if not is_valid_date(date):
        print("❌ Fecha inválida. Usa YYYY-MM-DD (ej. 2025-08-24)."); return
    value = parse_amount(amount)
    if value is None:
        print("❌ Monto inválido. Debe ser numérico > 0 (ej. 12.50)."); return

    ensure_csv()
    with open(CSV, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([date, category.strip(), f"{value:.2f}", note.strip()])
    print(f"✅ Gasto agregado: {date} | {category} | ${value:.2f} | {note}")


def list_cmd(limit: Optional[int] = None, month: Optional[str] = None, category: Optional[str] = None):
    rows = load_rows()
    if month:
        if not is_valid_month(month):
            print("❌ Mes inválido. Usa YYYY-MM (ej. 2025-08)."); return
        rows = filter_by_month(rows, month)
    if category:
        rows = [r for r in rows if r["category"].lower() == category.lower()]

    if not rows:
        print("🗒️  No hay registros para los filtros dados."); return

    grand_total = sum(r["amount"] for r in rows)
    total = 0.0
    print("Idx  Fecha        Categoría          Monto       Nota")
    print("---- ------------ ------------------ ----------- -----------------------------")
    for idx, r in enumerate(rows, start=1):
        total += r["amount"]
        print(f"{idx:>3}  {r['date']}  {r['category']:<18} ${r['amount']:>9.2f}  {r['note']}")
        if limit and idx >= limit:
            break
    if limit and len(rows) > limit:
        print(f"\n📊 Total mostrado ({limit}/{len(rows)}): ${total:.2f}  |  Total filtrado: ${grand_total:.2f}")
    else:
        print(f"\n📊 Total: ${grand_total:.2f}")


def delete(index: int, month: Optional[str] = None, category: Optional[str] = None):
    """Elimina UNA fila por índice sobre el subconjunto filtrado (si hay filtros)."""
    if index <= 0:
        print("❌ Índice inválido (debe ser >= 1)."); return

    all_rows = load_rows()
    view = all_rows
    if month:
        if not is_valid_month(month):
            print("❌ Mes inválido. Usa YYYY-MM."); return
        view = filter_by_month(view, month)
    if category:
        view = [r for r in view if r["category"].lower() == category.lower()]

    if not view or index > len(view):
        print("⚠️  Índice fuera de rango para los filtros dados."); return

    target = view[index - 1]  # misma referencia que en all_rows
    removed = False
    for i, r in enumerate(all_rows):
        if r is target:
            all_rows.pop(i); removed = True; break

    if not removed:
        print("⚠️  No se pudo eliminar (no encontrado)."); return

    save_rows(all_rows)
    print(f"🗑️  Eliminado índice {index}.")


def edit(index: int, date: Optional[str], category: Optional[str], amount: Optional[str], note: Optional[str],
         month: Optional[str] = None, category_filter: Optional[str] = None):
    """Edita una fila por índice en la vista filtrada."""
    if index <= 0:
        print("❌ Índice inválido (>=1)."); return

    all_rows = load_rows()
    view = all_rows
    if month:
        if not is_valid_month(month):
            print("❌ Mes inválido. Usa YYYY-MM."); return
        view = filter_by_month(view, month)
    if category_filter:
        view = [r for r in view if r["category"].lower() == category_filter.lower()]

    if not view or index > len(view):
        print("⚠️  Índice fuera de rango para los filtros dados."); return

    target = view[index - 1]

    if date is not None and not is_valid_date(date):
        print("❌ Fecha inválida. Usa YYYY-MM-DD."); return
    val = None
    if amount is not None:
        val = parse_amount(amount)
        if val is None:
            print("❌ Monto inválido (>0)."); return

    if date is not None: target["date"] = date
    if category is not None: target["category"] = category.strip()
    if val is not None: target["amount"] = val
    if note is not None: target["note"] = note.strip()

    save_rows(all_rows)
    print(f"✏️  Editado índice {index}.")

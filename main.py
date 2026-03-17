#!/usr/bin/env python3
import argparse

from budget_tracker.commands import add, list_cmd, delete, edit
from budget_tracker.reports import report_month, report_category, report_overview, report_range

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Budget Tracker CSV (mejorado)")
    sub = p.add_subparsers(dest="cmd")

    # add
    a = sub.add_parser("add", help="Agregar gasto")
    a.add_argument("date", help="YYYY-MM-DD")
    a.add_argument("category")
    a.add_argument("amount")
    a.add_argument("note", nargs="?", default="")

    # list
    l = sub.add_parser("list", help="Listar (con índice) y totales")
    l.add_argument("--limit", type=int)
    l.add_argument("--month", help="YYYY-MM")
    l.add_argument("--category")

    # delete
    d = sub.add_parser("delete", help="Eliminar por índice (con mismos filtros que list)")
    d.add_argument("index", type=int)
    d.add_argument("--month", help="YYYY-MM")
    d.add_argument("--category")

    # edit
    e = sub.add_parser("edit", help="Editar por índice")
    e.add_argument("index", type=int)
    e.add_argument("--date")
    e.add_argument("--category")
    e.add_argument("--amount")
    e.add_argument("--note")
    e.add_argument("--month", help="YYYY-MM (filtro)")
    e.add_argument("--category-filter", help="filtro de categoría")

    # report
    r = sub.add_parser("report", help="Reportes")
    r.add_argument("type", choices=["month", "category", "overview", "range"])
    r.add_argument("value1", nargs="?")
    r.add_argument("value2", nargs="?")
    r.add_argument("--export", help="Ruta CSV para exportar (solo month)")

    args = p.parse_args()

    if args.cmd == "add":
        add(args.date, args.category, args.amount, args.note)

    elif args.cmd == "list":
        list_cmd(limit=args.limit, month=args.month, category=args.category)

    elif args.cmd == "delete":
        delete(args.index, month=args.month, category=args.category)

    elif args.cmd == "edit":
        edit(args.index, args.date, args.category, args.amount, args.note,
             month=args.month, category_filter=args.category_filter)

    elif args.cmd == "report":
        if args.type == "month":
            if not args.value1:
                print("❌ Falta el mes (YYYY-MM).")
            else:
                report_month(args.value1, export=args.export)
        elif args.type == "category":
            report_category()
        elif args.type == "overview":
            report_overview()
        elif args.type == "range":
            if not (args.value1 and args.value2):
                print("❌ Falta rango: YYYY-MM-DD YYYY-MM-DD.")
            else:
                report_range(args.value1, args.value2)
    else:
        p.print_help()

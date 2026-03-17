import datetime
from typing import List, Dict, Optional


def is_valid_date(s: str) -> bool:
    try:
        datetime.date.fromisoformat(s)  # YYYY-MM-DD
        return True
    except ValueError:
        return False


def is_valid_month(s: str) -> bool:
    try:
        datetime.datetime.strptime(s, "%Y-%m")
        return True
    except ValueError:
        return False


def parse_amount(s: str) -> Optional[float]:
    try:
        v = float(s)
        return v if v > 0 else None
    except ValueError:
        return None


def filter_by_month(rows: List[Dict], ym: str) -> List[Dict]:
    return [r for r in rows if str(r["date"]).startswith(ym)]


def filter_by_range(rows: List[Dict], d1: str, d2: str) -> List[Dict]:
    return [r for r in rows if d1 <= r["date"] <= d2]

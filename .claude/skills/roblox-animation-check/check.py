"""Check an ordered single-hit marker contract using only the standard library."""
import csv
import math
import sys
from pathlib import Path

ORDER = ("TrailOn", "Impact", "TrailOff")

def audit(rows):
    groups = {}
    errors = []
    for line, row in enumerate(rows, 2):
        name, marker, raw = ((row.get(k) or "").strip() for k in ("attack", "marker", "seconds"))
        if not name or not marker:
            errors.append(f"line {line}: missing attack or marker")
            continue
        events = groups.setdefault(name, {})
        try:
            t = float(raw)
            if not math.isfinite(t) or t < 0:
                raise ValueError
        except ValueError:
            errors.append(f"line {line}: {name} {marker}: invalid seconds")
            continue
        if marker in ORDER:
            if marker in events:
                errors.append(f"{name}: duplicate {marker}")
            events[marker] = t
    if not groups:
        errors.append("No attacks found")
    for name, events in groups.items():
        for key in ORDER:
            if key not in events:
                errors.append(f"{name}: missing {key}")
        for a, b in zip(ORDER, ORDER[1:]):
            if a in events and b in events and events[a] >= events[b]:
                errors.append(f"{name}: {a} must precede {b}")
    return errors

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python check.py markers.csv")
    try:
        with Path(sys.argv[1]).open(encoding="utf-8-sig", newline="") as src:
            problems = audit(csv.DictReader(src, strict=True))
    except (OSError, UnicodeError, csv.Error) as exc:
        sys.exit(str(exc))
    print("\n".join(problems) if problems else "OK: single-hit marker contract")
    sys.exit(int(bool(problems)))

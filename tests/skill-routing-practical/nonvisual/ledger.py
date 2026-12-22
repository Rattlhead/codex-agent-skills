from decimal import Decimal

def sum_known(items):
    """Return total of known, nonduplicate line IDs and number missing."""
    seen = set()
    total = Decimal("0")
    missing = 0
    for line in items:
        if line["id"] in seen:
            continue
        seen.add(line["id"])
        if line["amount"] is None or line["amount"] == "":
            missing += 1
            continue
        total += Decimal(str(line["amount"]))
    return total, missing

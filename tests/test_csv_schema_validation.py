import csv
from datetime import datetime
import pytest
from pathlib import Path

FIXTURES_DIR = Path(__file__).parent / "fixtures"
REQUIRED_HEADERS = ["transaction_id", "account", "date", "amount", "description"]


def validate_csv(path: Path):
    """Simple CSV validator used by tests:
    - checks required headers present
    - date is YYYY-MM-DD
    - amount parses to float
    - transaction_id is unique
    Returns: (True, []) on success, (False, [errors...]) on failure
    """
    errors = []
    seen_tx = set()
    with path.open(newline='') as fh:
        reader = csv.DictReader(fh)
        headers = reader.fieldnames or []
        for h in REQUIRED_HEADERS:
            if h not in headers:
                errors.append(f"missing header: {h}")
        if errors:
            return False, errors
        for i, row in enumerate(reader, start=1):
            tx = row.get("transaction_id", "")
            if not tx:
                errors.append(f"row {i}: empty transaction_id")
            elif tx in seen_tx:
                errors.append(f"row {i}: duplicate transaction_id {tx}")
            seen_tx.add(tx)
            date = row.get("date", "")
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except Exception:
                errors.append(f"row {i}: invalid date '{date}' (expected YYYY-MM-DD)")
            amt = row.get("amount", "")
            try:
                float(amt)
            except Exception:
                errors.append(f"row {i}: invalid amount '{amt}' (expected number)")
    return (len(errors) == 0), errors


@pytest.mark.parametrize("fname,expected_valid",[
    ("complete.csv", True),
    ("missing_column.csv", False),
    ("bad_date.csv", False),
    ("bad_number.csv", False),
    ("duplicate_transactions.csv", False),
])
def test_csv_fixtures(fname, expected_valid):
    p = FIXTURES_DIR / fname
    assert p.exists(), f"fixture missing: {p}"
    valid, errors = validate_csv(p)
    if expected_valid:
        assert valid, f"{fname} expected valid but had errors: {errors}"
    else:
        assert not valid, f"{fname} expected invalid but passed"


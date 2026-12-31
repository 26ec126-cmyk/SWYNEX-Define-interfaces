import csv
import re
from datetime import datetime

ALLOWED_SENSORS = {"voltage", "current", "temperature"}
ALLOWED_STATUS = {"open", "pending", "closed"}
RANGES = {
    "voltage": (0, 100),       # V
    "current": (0, 100),       # mA
    "temperature": (-20, 120), # °C
}
ID_PATTERN = re.compile(r"^SAMPLE-\d{4}$")

def validate_row(row):
    errors = []
    sid = row.get("sample_id", "").strip()
    ts = row.get("timestamp", "").strip()
    sensor = row.get("sensor", "").strip()
    val_str = row.get("value", "").strip()
    thr_str = row.get("threshold", "").strip()
    status = row.get("status", "").strip()

    if not ID_PATTERN.match(sid):
        errors.append(f"Invalid sample_id '{sid}'")

    try:
        datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        errors.append(f"Invalid timestamp '{ts}'")

    if sensor not in ALLOWED_SENSORS:
        errors.append(f"Missing or invalid sensor '{sensor}'")

    if val_str == "":
        errors.append("Missing value (no silent replacement allowed)")
    else:
        try:
            val = float(val_str)
            if sensor in RANGES:
                low, high = RANGES[sensor]
                if not (low <= val <= high):
                    errors.append(f"{sensor} value {val} out of range [{low}, {high}]")
        except ValueError:
            errors.append(f"Non-numeric value '{val_str}'")

    if thr_str == "":
        errors.append("Missing threshold")
    else:
        try:
            thr = float(thr_str)
            if thr <= 0:
                errors.append(f"threshold {thr} must be > 0")
        except ValueError:
            errors.append(f"Non-numeric threshold '{thr_str}'")

    if status not in ALLOWED_STATUS:
        errors.append(f"Invalid status '{status}'")

    return errors

def run_file(path, label):
    print(f"\n=== {label} ({path}) ===")
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            errs = validate_row(row)
            status = "PASS" if not errs else f"FAIL ({len(errs)} errors)"
            print(f"{row.get('sample_id', 'UNKNOWN')}: {status}")
            for e in errs:
                print(f"  - {e}")

if __name__ == "__main__":
    run_file("input/practice-data.csv", "Practice Data (T01 Normal)")
    run_file("tests/synthetic-edge-cases.csv", "Synthetic Edge Cases (T02 & T03)")
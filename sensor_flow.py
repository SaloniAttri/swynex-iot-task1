import csv, math, os

FIELDS = ["timestamp", "sensor_id", "watts", "voltage", "status"]

def validate(row):
    errors = []
    for f in FIELDS:
        if not (row.get(f) or "").strip():
            errors.append("missing " + f)
    for f in ["watts", "voltage"]:
        v = (row.get(f) or "").strip()
        if v:
            try:
                n = float(v)
                if not math.isfinite(n) or n < 0:
                    errors.append("invalid " + f)
            except ValueError:
                errors.append("non-numeric " + f)
    return "; ".join(errors) or "OK"

def run_tests():
    base = dict(zip(FIELDS, ["2026-01-01 10:00:00", "TEST-01", "100", "230", "ok"]))
    cases = [("Normal (synthetic)", {}, "OK"),
             ("Missing watts (synthetic)", {"watts": ""}, "missing watts"),
             ("Negative watts (synthetic)", {"watts": "-50"}, "invalid watts")]
    with open("test_results.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "expected", "observed", "result"])
        for name, change, expected in cases:
            seen = validate({**base, **change})
            row = [name, expected, seen, "PASS" if seen == expected else "FAIL"]
            w.writerow(row)
            print(" | ".join(row))

def process():
    if not os.path.exists("practice-data.csv"):
        print("\npractice-data.csv nahi mili. Ise isi folder mein rakho.")
        return
    with open("practice-data.csv", newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["check_result"] = validate(r)
    if not rows:
        print("File khali hai.")
        return
    with open("working_output.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    ok = sum(r["check_result"] == "OK" for r in rows)
    print(f"\nTotal: {len(rows)}  OK: {ok}  Flagged: {len(rows) - ok}")

run_tests()
process()

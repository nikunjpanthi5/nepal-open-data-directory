#!/usr/bin/env python3
"""Validate the JSON catalogue against its schema and synchronized CSV export."""
import csv
import json
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    print("Missing dependency: install jsonschema with: python -m pip install jsonschema")
    sys.exit(2)

ROOT = Path(__file__).resolve().parents[1]
JSON_PATH = ROOT / "metadata" / "datasets.json"
CSV_PATH = ROOT / "metadata" / "datasets.csv"
SCHEMA_PATH = ROOT / "metadata" / "schema.json"


def main():
    errors = []
    try:
        records = json.loads(JSON_PATH.read_text(encoding="utf-8"))
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        with CSV_PATH.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            csv_rows = list(reader)
            headers = reader.fieldnames or []
    except (OSError, json.JSONDecodeError, csv.Error) as exc:
        print(f"Could not read catalogue files: {exc}")
        return 1

    if not isinstance(records, list):
        print("datasets.json must contain an array.")
        return 1

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    seen = set()
    for index, record in enumerate(records, 1):
        label = record.get("id", f"JSON record {index}") if isinstance(record, dict) else f"JSON record {index}"
        if not isinstance(record, dict):
            errors.append(f"{label}: record must be an object")
            continue
        for error in validator.iter_errors(record):
            location = ".".join(str(part) for part in error.absolute_path)
            errors.append(f"{label}: {location or 'record'}: {error.message}")
        record_id = record.get("id")
        if record_id in seen:
            errors.append(f"Duplicate JSON id: {record_id}")
        seen.add(record_id)
        for field in ("source_url", "download_url", "license_url"):
            value = record.get(field)
            if value:
                parsed = urlparse(value)
                if parsed.scheme not in ("http", "https") or not parsed.netloc:
                    errors.append(f"{label}: invalid {field}: {value}")
        checked = record.get("last_verified")
        if checked:
            try:
                date.fromisoformat(checked)
            except (TypeError, ValueError):
                errors.append(f"{label}: last_verified must be YYYY-MM-DD")

    required_headers = set(schema.get("properties", {}))
    if not required_headers.issubset(set(headers)):
        errors.append("CSV is missing columns: " + ", ".join(sorted(required_headers - set(headers))))

    json_by_id = {r.get("id"): r for r in records if isinstance(r, dict)}
    csv_by_id = {}
    for row_number, row in enumerate(csv_rows, 2):
        record_id = (row.get("id") or "").strip()
        if not record_id:
            errors.append(f"CSV row {row_number}: missing id")
        if record_id in csv_by_id:
            errors.append(f"Duplicate CSV id: {record_id}")
        csv_by_id[record_id] = row

    if set(json_by_id) != set(csv_by_id):
        errors.append("CSV and JSON dataset IDs do not match")

    for record_id in set(json_by_id) & set(csv_by_id):
        record = json_by_id[record_id]
        row = csv_by_id[record_id]
        for field in headers:
            expected = record.get(field, "")
            if isinstance(expected, list):
                expected = "; ".join(str(item) for item in expected)
            expected = "" if expected is None else str(expected)
            actual = (row.get(field) or "").strip()
            if actual != expected:
                errors.append(f"{record_id}: CSV field {field!r} differs from JSON")

    if errors:
        print("Validation failed:")
        for error in errors:
            print(" - " + error)
        return 1

    print(f"Validation passed: {len(records)} records; schema and CSV/JSON contents match.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Machine-readable metadata

The catalogue is maintained in two synchronized formats:

- `datasets.json` — structured records for applications and scripts.
- `datasets.csv` — spreadsheet-friendly catalogue.
- `schema.json` — JSON Schema for one dataset record.

## Record conventions

- One record represents one independently discoverable dataset or resource.
- `id` is stable and unique.
- `source_url` is the publisher's landing page; `download_url` is an optional direct access link.
- `license` contains the exact reuse licence only. Use `Unknown` when no licence is confirmed.
- `access_status` describes how the resource can be accessed: Open, Public-use, Public report, Restricted, Registration required, or Unknown.
- `access_notes` records relevant restrictions and instructions. Access does not imply permission to redistribute.
- `last_verified` is the date the source was actually checked, in `YYYY-MM-DD` format.
- `research_uses` is an array in JSON and a semicolon-separated field in CSV.

## Validation

Run from the repository root:

```bash
python scripts/validate_metadata.py
```

The validator checks JSON Schema compliance, URLs, dates, unique IDs, and complete CSV/JSON record consistency.

# Machine-readable metadata

The catalogue is maintained in two synchronized formats:

- `datasets.json` — structured records for applications and scripts.
- `datasets.csv` — spreadsheet-friendly catalogue.
- `schema.json` — JSON Schema for one dataset record.

## Record conventions

- One record represents one independently discoverable dataset or resource.
- `id` is stable and unique.
- `source_url` is the publisher's landing page; `download_url` is an optional direct access link.
- `license` contains the exact reuse licence only. Use `Unknown` when no licence is confirmed, and `No License Provided` when the publisher explicitly reports that no licence is supplied.
- `access_status` describes availability, not reuse rights:
  - `Open`: explicitly open access under stated terms.
  - `Public-use`: publisher says the anonymized dataset is available for public use, subject to its stated conditions.
  - `Public tables`: aggregate tables or reports are publicly browsable/downloadable; this does not mean underlying microdata is public.
  - `Public report`: a report is publicly accessible; this does not imply an open reuse licence.
  - `Restricted`: access is internal, on-premises, licensed, or otherwise restricted.
  - `Registration required`: users must register before access.
  - `Unknown`: current access conditions could not be confirmed.
- `access_notes` records important access restrictions, citation requirements, and reuse caveats. Public access does not imply permission to redistribute.
- `last_verified` is the date the source metadata was checked, in `YYYY-MM-DD` format. It does not certify that a reuse licence exists.
- `research_uses` is an array in JSON and a semicolon-separated field in CSV.

## Validation

Run from the repository root:

```bash
python scripts/validate_metadata.py
```

The validator checks JSON Schema compliance, URLs, dates, unique IDs, and complete CSV/JSON record consistency.

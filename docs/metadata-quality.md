# Metadata quality principles

Consistent metadata makes the directory searchable and helps researchers compare resources without downloading every file.

## Recommended fields

| Field | Quality expectation |
|---|---|
| Title | Specific and faithful to the publisher's wording |
| Description | Explains subject, population or unit, and purpose |
| Publisher | Names the organization responsible for the data |
| Source URL | Points to a canonical landing page |
| Geography | Uses the narrowest level supported by the source |
| Time coverage | Gives actual start and end dates or years when known |
| Format | Lists formats confirmed to be available |
| License | Exact stated license, or `Unknown` |
| Verified date | Date a maintainer last checked the source |

## Consistency checks

- Use one spelling for the same publisher across records.
- Avoid mixing publication date with the period covered by the data.
- Do not infer geographic precision from a dataset title.
- Keep descriptions factual and avoid promotional language.
- Use the same record identifier across JSON and CSV exports, if identifiers are part of the schema.
- Make missing information explicit rather than inventing values.

## Before publishing

Review the record against the repository's machine-readable schema and existing catalogue conventions. Validate both structured files after editing, and check that the category page and catalogue describe the same resource.

Metadata quality is separate from data quality: a well-documented record can still point to incomplete, biased, or erroneous data. Describe known dataset limitations where the publisher documents them.
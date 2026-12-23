# Sheets Helpers

Hand-crafted helper commands for reading and writing Google Sheets data.

## +append

Append a row to a spreadsheet.

### Usage

```bash
gws sheets +append --spreadsheet SPREADSHEET_ID --values "Alice,95"
gws sheets +append --spreadsheet ID --json-values '[["a","b"],["c","d"]]'
```

### Options

| Name | Required | Description |
|------|----------|-------------|
| `--spreadsheet` | Yes | Spreadsheet ID |
| `--values` | No | Comma-separated values (simple strings; single row) |
| `--json-values` | No | JSON array of rows, e.g. `[["a","b"],["c","d"]]` (supports multi-row bulk inserts) |

## Notes

- Use `--values` for a single-row append; use `--json-values` for bulk multi-row inserts.
- `--json-values` accepts only string cells in v0.22.5. If any cell is a number, `+append` prints a warning and continues with no rows, so quote numbers (`"95"`) or use the raw method below.
- In v0.22.5 `+append` always appends with the range `A1` and has no flag to select a sheet tab. To target a specific tab, use the raw `gws sheets spreadsheets values append` method and set `range` in `--params`:

```bash
gws sheets spreadsheets values append \
  --params '{"spreadsheetId": "ID", "range": "Sheet1!A1", "valueInputOption": "USER_ENTERED"}' \
  --json '{"values": [["Name", "Score"], ["Alice", 95]]}'
```

- A `--range` flag for `+append` exists only on `main` and is not in a release yet.
- Source: https://github.com/googleworkspace/cli/blob/a03c82b81/.changeset/sheets-append-range.md
- Source: https://github.com/googleworkspace/cli/blob/v0.22.5/crates/google-workspace-cli/src/helpers/sheets.rs
- Source (`values append` example): https://github.com/googleworkspace/cli/blob/v0.22.5/README.md#google-sheets--shell-escaping

---

## +read

Read values from a spreadsheet.

### Usage

```bash
gws sheets +read --spreadsheet SPREADSHEET_ID --range "Sheet1!A1:B10"
```

### Options

| Name | Required | Description |
|------|----------|-------------|
| `--spreadsheet` | Yes | Spreadsheet ID |
| `--range` | Yes | Range to read in A1 notation (e.g. `Sheet1!A1:B2`) |

## Notes

- Read-only; never modifies spreadsheet data.
- For advanced options (e.g. `valueRenderOption`, `dateTimeRenderOption`), use the raw `gws sheets spreadsheets values get --params '{...}'` API.

## Related

- [helpers-overview.md](./helpers-overview.md)

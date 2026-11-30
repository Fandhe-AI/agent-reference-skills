---
source: https://docs.cloud.google.com/migration-center/docs/run-offline-assessment
---

# Run an Offline Assessment with the Discovery Client and `mcdc`

The offline assessment uses the data you collect in the discovery phase with the discovery client or the `mcdc` CLI. It produces reports with a high-level migration fit result, potential blockers for different migration journeys, and issues that must be resolved before the migration. Reports can be generated in HTML, Microsoft Excel, CSV, and JSON format.

## Signature / Usage

Before you begin, discover and collect data from your assets with the discovery client or the `mcdc` CLI.

### Discovery client

In the discovery client application, go to the **Reports** tab, click **New report**, enter a name and select the format, click **Create**, then click **Download** when the report is ready.

### HTML report, summary

Includes a cost analysis section that groups VMs by modernization strategy and sums the cost per strategy and overall; it excludes VMs that don't fit modernization targets.

```bash
./mcdc report --format html --file REPORT_NAME.html
```

### HTML report, detailed

Lists all discovered VMs in a table (columns can be added, text filter available); each VM shows attributes, target journeys, and app components.

```bash
./mcdc report --format html --full --file REPORT_NAME.html
```

### JSON report

```bash
./mcdc report --format json --file REPORT_NAME.json
```

### CSV report, summary and detailed

The summary CSV has the fit score for each journey for each VM, without results for individual rules. The detailed CSV (`--full`) has the results for all rules for each VM and application component.

```bash
./mcdc report --format csv --file REPORT_NAME.csv
```

```bash
./mcdc report --format csv --full --file REPORT_NAME.csv
```

### XLSX report

```bash
./mcdc report --format xlsx --file REPORT_NAME.xlsx
```

### Specify the target platform

```bash
./mcdc report --format FORMAT --target-platform gcp --file REPORT_NAME
```

```bash
./mcdc report --format FORMAT --target-platform gdc --file REPORT_NAME
```

## Options / Props

### Overall fit scores

| Score |
|---|
| Excellent fit |
| Good fit, with some findings that might require attention |
| Needs minimal work before migrating |
| Needs moderate work before migrating |
| Needs major work before migrating |
| No fit |
| Insufficient data |

### `--target-platform` values

| Value | Journeys evaluated |
|---|---|
| `gcp` | Lift and shift to Compute Engine, Google Cloud VMware Engine, and containerization to Google Kubernetes Engine, GKE Autopilot, and Cloud Run. |
| `gdc` | Lift and shift to Google Distributed Cloud and containerization to GKE and Cloud Run. |
| `containers` | Modernization to Google Distributed Cloud, Google Kubernetes Engine, GKE Autopilot, and Cloud Run. |
| `all` | All possible journeys. |

### XLSX worksheets

| Worksheet content |
|---|
| Information about all discovered VMs |
| Information about all discovered application components |
| Fit score for all journeys for each VM and app component |
| A worksheet per journey with the results for all rules for that journey |

## Notes

- On Windows, run the same commands with `mcdc.exe` instead of `./mcdc` (for example `mcdc.exe report --format html --file REPORT_NAME.html`); the Windows blocks are omitted here.
- The detailed HTML report can fail to open with a very large number of VMs (typically more than 10,000 VMs; the exact number depends on your machine, your browser, and the report content). The XLSX report is a good alternative.
- HTML and CSV reports are available as summary and detailed versions.
- The `mcdc` CLI stores assessment data and log information in the `~/.mcdc` directory on the host machine.
- Use `--target-platform gdc` when you use the `mcdc` CLI in a Google Distributed Cloud environment (the source links to the air-gapped Google Distributed Cloud documentation; out of scope for this skill).
- `FORMAT` and `REPORT_NAME` are placeholders for the format and file name.
- Per-asset insights shown in the console are on [view-and-understand-insights.md](./view-and-understand-insights.md); the next step in the source is the TCO report.
- Deprecated: "Migration Center discovery client v5 reached end of sale on July 30, 2024, and was shut down on June 30, 2025." (https://docs.cloud.google.com/migration-center/docs/deprecations.md.txt, retrieved 2026-11-30). This page describes the current discovery client and `mcdc` CLI.
- Source: https://docs.cloud.google.com/migration-center/docs/run-offline-assessment (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [discovery-client-offline-export.md](./discovery-client-offline-export.md)
- [generate-tco-report.md](./generate-tco-report.md)
- [view-and-understand-insights.md](./view-and-understand-insights.md)

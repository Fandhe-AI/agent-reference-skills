---
source: https://docs.cloud.google.com/migration-center/docs/view-and-understand-insights
---

# View and Understand Insights

Migration Center analyzes data collected with the discovery client, or uploaded from the database scripts, using predefined rules, and generates insights for servers and databases based on the preferences you define. Software workloads detected by predefined rules and AI-powered suggestions are listed in [software-workloads-insights.md](./software-workloads-insights.md).

## Signature / Usage

### View insights

Go to the **Assets** page, open the **Servers** or **Database deployments** tab, click an asset and review the **Insights** tab.

### Detailed fit rules in a report

Per-rule results for each VM and application component are available offline in the detailed CSV report from the `mcdc` CLI:

```bash
./mcdc report --format csv --full --file REPORT_NAME.csv
```

## Options / Props

### Fit types

| Fit type | Meaning |
|---|---|
| Fit unspecified | Not enough information to perform an assessment |
| Good fit | No issues found; fit for transformation to the suggested Google Cloud product (database insights: suggested database product) |
| No fit | Technical blockers prevent migration to a Google Cloud product |
| Fit with effort | Technical issues found that can be resolved with some effort |

## Notes

- Server insights give a technical assessment of server workload fit for specific transformation objectives, and show technical blockers for moving VMs to a feasible product such as Compute Engine or Google Kubernetes Engine. They use technical fit conditions (fit rules) evaluated against data collected from the source workloads; the fit conditions catalog is based on Google Cloud technical specifications and known limitations of the transformation tools used for migration. The aggregated result is the server-level fit score.
- Insights also give the suggested Compute Engine machine type, cores, memory and a simultaneous multithreading (SMT) recommendation.
- Detected software helps define the scope of the assessment; the list might include AI-powered suggestions. Rate them with the thumbs up or thumbs down buttons, which Migration Center uses to improve accuracy.
- Database insights include a list of compatibility issues between source and target databases and the recommended resource allocation for the Google Cloud database product.
- The `mcdc` report is a different, offline feature with its own fit scale (Excellent fit ... No fit, Insufficient data); see [run-offline-assessment.md](./run-offline-assessment.md).
- Snippet taken from https://docs.cloud.google.com/migration-center/docs/run-offline-assessment (detailed CSV report); it "contains the results for all rules for each VM and application component".
- Source: https://docs.cloud.google.com/migration-center/docs/view-and-understand-insights (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [software-workloads-insights.md](./software-workloads-insights.md)
- [run-offline-assessment.md](./run-offline-assessment.md)
- [network-dependencies-report.md](./network-dependencies-report.md)

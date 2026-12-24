---
source: https://docs.cloud.google.com/bigquery/docs/reservations-assignments
---

# Conditional reservation assignments and precedence

Reservation assignments (Preview) can carry a `condition` (a Common Expression Language boolean over job labels and job IDs) and a numeric `precedence` (`0` by default), so that workloads in one project route to different reservations, or to on-demand billing, without splitting projects or changing client code.

## Signature / Usage

```sql
CREATE ASSIGNMENT `ADMIN_PROJECT_ID.region-LOCATION.RESERVATION_NAME.ASSIGNMENT_ID`
OPTIONS (
  assignee = 'projects/PROJECT_ID',
  job_type = 'QUERY',
  precedence = 20,
  condition = JSON_OBJECT(
    'expression', "job.labels['env'] == 'prod' && job.id.startsWith('airflow_')",
    'title', 'Prod Airflow Queries',
    'description', 'Routes production Airflow queries to the ETL reservation'
  )
);
```

```sh
bq mk \
  --project_id=ADMIN_PROJECT_ID \
  --location=LOCATION \
  --reservation_assignment \
  --reservation_id=RESERVATION_NAME \
  --job_type=QUERY \
  --assignee_type=PROJECT \
  --assignee_id=PROJECT_ID \
  --precedence=20 \
  --condition_expression="job.labels['env'] == 'prod' && job.id.startsWith('airflow_')" \
  --condition_title="Prod Airflow Queries" \
  --condition_description="Routes production Airflow queries to the ETL reservation"
```

Replace `ADMIN_PROJECT_ID`, `LOCATION`, `RESERVATION_NAME`, `ASSIGNMENT_ID`, and `PROJECT_ID`.

## Options / Props

### Evaluation order

| Order | Criterion |
| --- | --- |
| 1 | Job-level reservation override |
| 2 | Highest `precedence` among all matching assignments across project, folders, and organization |
| 3 | Resource hierarchy at equal precedence (project, then folder, then organization) |
| 4 | Specificity at the same level: conditional before unconditional, a matching `principal` before generic |

A conditional rule wins over an unconditional user-specific rule of equal precedence.

### Condition expressions

| Item | Supported |
| --- | --- |
| Fields | `job.labels` (lowercase keys and values), `job.id` (short job ID without project or location prefix) |
| Comparison | `==`, `!=` |
| Label key exists | `'key' in job.labels`, `has(job.labels.key)` |
| String functions | `startsWith`, `endsWith`, `contains`, `matches` (RE2) |
| Boolean logic | `&&`, `\|\|`, `!`, `()` |
| Not supported | Loops and comprehension macros (`all`, `exists`), Resource Manager tags |

`job.labels['env'] != 'prod'` is `false` for a job without an `env` label. To match jobs where `env` is missing or not `prod`:

```text
!('env' in job.labels) || job.labels['env'] != 'prod'
```

### Surface support during Preview

| Surface | Status |
| --- | --- |
| SQL DDL (`CREATE` / `ALTER` / `DROP ASSIGNMENT`) | Supported |
| bq command-line tool | Supported: Google Cloud CLI `583.0.0` or later for `--condition` and `--precedence`, `593.0.0` or later for `--condition_expression`, `--condition_title`, `--condition_description` (don't combine these with `--condition`) |
| BigQuery Reservation API (`v1`) | Supported |
| Google Cloud console | Partial: create, view, delete; no in-place update or visual condition builder; controls are unavailable with Workforce Identity Federation, the jurisdictional console, or Dedicated universes |
| `INFORMATION_SCHEMA.JOBS` | Shows the resolved reservation and labels |
| `INFORMATION_SCHEMA.ASSIGNMENTS` views | Condition and precedence aren't exposed |
| Terraform | Not supported |

## Notes

- Preview: subject to the Pre-GA Offerings Terms.
- Up to 100 conditional assignments per assignee (project, folder, or organization) per location by default. Two assignments with the same assignee, job type, and principal scope can't have the same condition expression.
- Changes can take up to about 2 minutes to apply to new jobs.
- Enterprise and Enterprise Plus editions and flat-rate commitments only; not on Standard edition, latency-optimized reservations, or assignments that set a per-assignment scheduling policy.
- `none` assignments route matching `QUERY` jobs to on-demand billing. Precedence is evaluated before the hierarchy, so a project-level `none` at precedence `0` doesn't override a folder or organization rule with positive precedence. `none` assignments can't be updated in place; delete and create again.
- System-managed background jobs (materialized view refresh, change data capture, search and metadata index refresh) carry no user labels or job IDs; route them with unconditional assignments by job type.
- Managing conditional assignments needs `roles/bigquery.resourceEditor` on the administration project and on the assignee (for create, update, and delete).
- Source: https://docs.cloud.google.com/bigquery/docs/reservations-assignments (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [reservations-workload-management.md](./reservations-workload-management.md)
- [editions-intro.md](./editions-intro.md)

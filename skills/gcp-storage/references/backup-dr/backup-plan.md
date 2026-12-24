---
source: https://docs.cloud.google.com/backup-disaster-recovery/docs/cloud-console/backup-plan
---

# Backup plans overview

Backup plans (also called backup policies) define when and how resources are protected; one or more backup rules in a plan set recurrence, backup window and retention, and a plan is associated with a workload.

## Signature / Usage

Create a backup plan with one hourly rule:

```bash
gcloud backup-dr backup-plans create BACKUP_PLAN_NAME \
    --location=REGION \
    --resource-type=compute.googleapis.com/Instance \
    --project=PROJECT_ID \
    --backup-vault=BACKUPVAULT_NAME \
    --backup-rule=rule-id=RULE_NAME,recurrence=RECURRENCE,hourly-frequency=HOURS,time-zone=TIME_ZONE,backup-window-start=START_TIME,backup-window-end=END_TIME,retention-days=BACKUP_RETENTION
```

Snippet taken from https://docs.cloud.google.com/backup-disaster-recovery/docs/quickstarts/gce-instances-backup-vault (this page's source has no code).

## Options / Props

| Attribute | Rule |
|---|---|
| Supported resources | Compute Engine instances and disks, Cloud SQL, AlloyDB for PostgreSQL clusters, Filestore instances |
| Recurrence | Hourly (frequency in hours, see below), daily, weekly (specific days), monthly (day of month), yearly (date) |
| Backup window | 24-hour format; at least six hours long; start time is the earliest the backup can begin |
| Retention | Days each backup is kept; the supported range depends on the resource type and recurrence (see below) |
| Backup labels | Up to 32 optional key-value labels per rule, applied to the backups that the rule generates |
| Maximum custom on-demand retention | Caps retention of manual backups; must be at least the vault's minimum enforced retention |
| Database log backups | Enable for Cloud SQL and AlloyDB to allow point-in-time recovery |

| Resource type | Hourly frequency | Hourly retention | Daily retention | Weekly retention | Monthly retention |
|---|---|---|---|---|---|
| Compute Engine instance | 1-23 | 1-366 days | 1-1,827 days | 7-1,827 days | 30-3,653 days |
| Compute Engine disk | 1-23 | 1-90 days | 1-186 days | 7-366 days | 30-732 days |
| Cloud SQL instance | 6-23 | 1-90 days | 1-186 days | 7-366 days | 30-732 days |
| AlloyDB for PostgreSQL cluster | 1-23 | 1-90 days | 1-186 days | 7-365 days | 30-365 days |
| Filestore instance | 1-23 | 1-90 days | 1-186 days | 7-366 days | 30-732 days |

### Backup labels

- Rule-level labels apply to the backups, unlike backup plan labels, which apply to the plan resource.
- Scheduled backups inherit all labels of the rule. An on-demand backup that uses a rule gets the rule's labels merged with its own; its own labels win on a conflict.
- Updating the labels creates a backup plan revision and updates the associations asynchronously, without resetting the schedule. Existing backups keep their original labels.
- Keys: 1 to 63 characters, start with a lowercase letter; lowercase letters, numbers, `_` and `-` (international characters allowed); not starting with `goog-` or `gcbdr-`. Values: empty or up to 63 characters from the same set.

### Retries

Retry schedule for a failed scheduled job: retry after 4 minutes, then 16 minutes, then 64 minutes; after 4 total attempts the status is "Failed" and no more jobs run for that schedule period. All four jobs share the job number with a suffix (`Job_12345`, `Job_12345a`, `Job_12345b`).

## Notes

- A plan's retention cannot be shorter than the destination vault's minimum retention. Backups are immutable for the vault's enforced retention period; after both periods lapse the service deletes the backup automatically.
- CMEK alignment: a CMEK-protected source workload needs a CMEK-enabled vault; Google-managed-key resources must go to a standard vault.
- Regions without zone separation (zones might not be in physically separate data center campuses): Osaka (asia-northeast2), Montreal (northamerica-northeast1), Querétaro (northamerica-south1).
- A backup plan always includes the boot disk of a Compute Engine instance, even if **Exclude boot disk** is selected in the machine configuration.
- The plan and its vault must be in the same project and in compatible locations.
- Source inconsistency: hourly frequency starts at 1 here (6 for Cloud SQL), the creation page says "The minimum hourly is always set to six hours", and the `gcloud backup-dr backup-plans create` help requires 4 to 23. See [backup-plan-create.md](./backup-plan-create.md).
- Deprecation: backup and restore of workloads managed through the legacy appliance management console is deprecated (Management Console deprecated September 30, 2026; see deprecations page).
- The former URL `backup-disaster-recovery/docs/concepts/backup-plan` redirects to this page's source.
- Source: https://docs.cloud.google.com/backup-disaster-recovery/docs/cloud-console/backup-plan (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backup-plans/create (lower limit of the on-demand retention cap; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/backup-disaster-recovery/docs/deprecations (retrieved 2026-11-15)
- Source: https://docs.cloud.google.com/backup-disaster-recovery/docs/quickstarts/gce-instances-backup-vault (borrowed snippet)

## Related

- [backup-plan-create.md](./backup-plan-create.md)
- [backup-vault.md](./backup-vault.md)
- [deprecations.md](./deprecations.md)

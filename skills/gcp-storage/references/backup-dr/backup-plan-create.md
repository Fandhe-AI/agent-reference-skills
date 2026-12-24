---
source: https://docs.cloud.google.com/backup-disaster-recovery/docs/cloud-console/backup-plan-create
---

# Create and manage a backup plan for vaulted backups

Create, list, describe and delete backup plans for vaulted resources with gcloud, including rules for every recurrence type and plans with no rule.

## Signature / Usage

### Create

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create BACKUP_PLAN_NAME \
  --location=REGION \
  --resource-type=RESOURCE_TYPE \
  --project=PROJECT_ID \
  --backup-vault=BACKUPVAULT_NAME \
  --backup-rule=rule-id=RULE_NAME,recurrence=RECURRENCE,hourly-frequency=HOURS,time-zone=TIME_ZONE,backup-window-start=START_TIME,backup-window-end=END_TIME,retention-days=BACKUP_RETENTION,backup-labels="BACKUP_LABELS"
```

### Examples

Instance every six hours, kept 11 days:

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create bp-hourly \
  --project=test-project --location=us-central1 \
  --resource-type=compute.googleapis.com/Instance \
  --backup-vault=test-bv \
  --backup-rule=rule-id=rule-hourly,recurrence=HOURLY,hourly-frequency=6,backup-window-start=5,backup-window-end=12,retention-days=11
```

Disks daily, kept 12 days:

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create bp-daily \
  --project=test-project --location=us-central1 \
  --resource-type=compute.googleapis.com/Disk \
  --backup-vault=test-bv \
  --backup-rule=rule-id=rule-daily,recurrence=DAILY,backup-window-start=5,backup-window-end=12,retention-days=12
```

Instance Monday and Wednesday, kept 13 days:

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create bp-weekly \
  --project=test-project --location=us-central1 \
  --resource-type=compute.googleapis.com/Instance \
  --backup-vault=test-bv \
  --backup-rule=rule-id=rule-weekly,recurrence=WEEKLY,days-of-week='MON WED',backup-window-start=5,backup-window-end=12,retention-days=13
```

Disks on the 1st and 15th, kept 14 days:

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create bp-monthly \
  --project=test-project --location=us-central1 \
  --resource-type=compute.googleapis.com/Disk \
  --backup-vault=test-bv \
  --backup-rule=rule-id=rule-monthly,recurrence=MONTHLY,days-of-month='1 15',backup-window-start=5,backup-window-end=12,retention-days=14
```

Instance yearly (10th, 20th, 30th of Mar, Jun, Sep, Dec), kept 16 days:

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create bp-yearly \
  --project=test-project --location=us-central1 \
  --resource-type=compute.googleapis.com/Instance \
  --backup-vault=test-bv \
  --backup-rule=rule-id=rule-yearly,recurrence=YEARLY,months='MAR JUN SEP DEC',days-of-month='10 20 30',backup-window-start=5,backup-window-end=12,retention-days=16
```

AlloyDB cluster daily with 30-day backups and 13 days of logs (PITR):

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create bp-alloydb-daily \
  --project=test-project --location=us-central1 \
  --resource-type=alloydb.googleapis.com/Cluster \
  --backup-vault=test-bv \
  --log-retention-days=13 \
  --backup-rule=rule-id=rule-alloydb,recurrence=DAILY,backup-window-start=2,backup-window-end=8,retention-days=30
```

Instance with daily and weekly rules, each with its own backup labels:

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans create bp-labeled \
  --project=test-project --location=us-central1 \
  --resource-type=compute.googleapis.com/Instance \
  --backup-vault=test-bv \
  --backup-rule=rule-id=rule-daily,recurrence=DAILY,backup-window-start=5,backup-window-end=12,retention-days=12,backup-labels="env=prod;schedule=daily" \
  --backup-rule=rule-id=rule-weekly,recurrence=WEEKLY,days-of-week='MON WED',backup-window-start=5,backup-window-end=12,retention-days=30,backup-labels="env=prod;schedule=weekly;compliance=audit"
```

Plan with no backup rule (needs on-demand retention):

```bash
gcloud backup-dr backup-plans create BACKUP_PLAN_NAME \
  --location=REGION \
  --resource-type=RESOURCE_TYPE \
  --project=PROJECT_ID \
  --backup-vault=BACKUPVAULT_NAME \
  --max-custom-on-demand-retention-days=MAX_ONDEMAND_RETENTION
```

### List, describe, delete

Adapted (not in the official docs): restored the `\` line continuations that the source's rendered block loses.

```bash
gcloud backup-dr backup-plans list \
  --location=LOCATION \
  --project=PROJECT_ID
```

```bash
gcloud backup-dr backup-plans describe BACKUP_PLAN_NAME \
  --location=LOCATION \
  --project=PROJECT_ID
```

```bash
gcloud backup-dr backup-plans delete BACKUP_PLAN_NAME \
  --location=LOCATION \
  --project=PROJECT_ID
```

## Options / Props

| Name | Description |
|------|-------------|
| `RESOURCE_TYPE` | `compute.googleapis.com/Instance`, `compute.googleapis.com/Disk`, `sqladmin.googleapis.com/Instance`, `alloydb.googleapis.com/Cluster`, `file.googleapis.com/Instance` |
| `RECURRENCE` | hourly, daily, weekly, monthly, yearly |
| `hourly-frequency` | Only for hourly; the source says the minimum is always six hours (see Notes) |
| `TIME_ZONE` | IANA time zone, such as UTC |
| `backup-window-start` / `-end` | Hour of day, 24-hour; start before end, start inclusive, end exclusive |
| `retention-days` | Must be equal to or greater than the vault's enforced minimum retention |
| `backup-labels` | Optional labels for the backups of the rule, separated by semicolons (`env=prod;team=storage`); quote the value; up to 32 per rule; keys cannot start with `goog-` or `gcbdr-`. When you update a rule, omitting it keeps the existing labels and `backup-labels=""` clears them (gcloud help) |
| `--max-custom-on-demand-retention-days` | Optional cap on on-demand backups; default is vault minimum enforced retention plus 30 days; the console maximum depends on the resource type |
| `--log-retention-days` | AlloyDB and Cloud SQL only; must be at least the vault's minimum enforced retention |

Required role: Backup and DR User V2 (`roles/backupdr.userv2`) on the backup vault project (permissions `backupdr.backupPlans.create/list/get/delete`, `backupdr.backupVaults.associate`).

## Notes

- A plan and its linked vault must be in the same project. Plans with no rule are supported for Compute Engine instances, disks and Cloud SQL only.
- Retention ranges per resource type and recurrence are in [backup-plan.md](./backup-plan.md). The Compute Engine quickstart says that all retention periods are capped at 36,135 days (99 years).
- Source inconsistency: this page says the hourly minimum is always six hours; the backup plans overview lists 1 to 23 (6 to 23 for Cloud SQL); the `gcloud backup-dr backup-plans create` help says `hourly-frequency` must be between 4 and 23.
- Source inconsistency: the monthly disk example above keeps backups for 14 days, while the backup plans overview lists 30 to 732 days for monthly disk backups. Whether the API rejects 14 was not tested.
- A plan in use cannot be deleted; remove it from the resource first. Deleting does not affect existing backups (they expire per retention). Destructive: try on a disposable plan first.
- The source also shows Console steps, REST `curl` examples and a Terraform `google_backup_dr_backup_plan` example. Trial participants are charged for backups retained past the trial.
- Corrected from the official docs: the rendered gcloud blocks (the create template, the seven recurrence, AlloyDB and label examples, and list) have blank lines and no trailing `\` between flags; the line continuations were restored in each of those blocks (the no-rule create, describe and delete blocks are intact in the source).
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/backup-plans/create (`backup-labels`, `hourly-frequency`; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/backup-disaster-recovery/docs/cloud-console/backup-plan (hourly frequency; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/backup-disaster-recovery/docs/quickstarts/gce-instances-backup-vault (retention cap; retrieved 2026-12-24)
- Source: https://docs.cloud.google.com/backup-disaster-recovery/docs/cloud-console/backup-plan-create (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [backup-plan.md](./backup-plan.md)
- [backup-vault-create.md](./backup-vault-create.md)
- [quickstart-compute-engine-backup-vault.md](./quickstart-compute-engine-backup-vault.md)

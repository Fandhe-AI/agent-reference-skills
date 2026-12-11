---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alloydb/clusters
---

# gcloud alloydb clusters (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alloydb clusters restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the example in the `--network` description names the project and the existing resources with placeholders (`PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters restore - restore an AlloyDB cluster from a given
        backup or a source cluster and a timestamp

SYNOPSIS
    gcloud alloydb clusters restore CLUSTER --region=REGION
        (--backup=BACKUP | --backupdr-backup=BACKUPDR_BACKUP
          | --point-in-time=POINT_IN_TIME
          (--backupdr-data-source=BACKUPDR_DATA_SOURCE
          | --source-cluster=SOURCE_CLUSTER))
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--async]
        [--[no-]enable-dataplex-integration] [--enable-private-service-connect]
        [--network=NETWORK] [--tags=[KEY=VALUE,...]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restore an AlloyDB cluster from a given backup or a source cluster and a
    timestamp.

EXAMPLES
    To restore a cluster from a backup, run:

        $ gcloud alloydb clusters restore CLUSTER_ID --region=us-central1 \
          --backup=my-backup \
          --project=PROJECT_ID

    To restore a cluster from a source cluster and a timestamp, run:

        $ gcloud alloydb clusters restore CLUSTER_ID --region=us-central1 \
          --source-cluster=old-cluster \
          --point-in-time=2012-11-15T16:19:00.094Z \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

     RestoreCluster source types.

     Exactly one of these must be specified:

       --backup=BACKUP
          AlloyDB backup to restore from. This must either be the full backup
          name (projects/myProject/locations/us-central1/backups/myBackup) or
          the backup ID (myBackup). In the second case, the project and
          location are assumed to be the same as the restored cluster that is
          being created.

       --backupdr-backup=BACKUPDR_BACKUP
          Backup DR backup to restore from. This is a resource path of the form
          projects/myProject/locations/us-central1/backupVaults/myBackupVault/dataSources/myDataSource/backups/myBackup.

       Or at least one of these can be specified:

         Restore a cluster from a source cluster at a given point in time.

         --point-in-time=POINT_IN_TIME
            Point in time to restore to, in RFC 3339 format. For example,
            2012-11-15T16:19:00.094Z.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         Source for a point in time restore operation.

         Exactly one of these must be specified:

           --backupdr-data-source=BACKUPDR_DATA_SOURCE
              Backup DR data source to restore from. This is a resource path of
              the form
              projects/myProject/locations/us-central1/backupVaults/myBackupVault/dataSources/myDataSource.

           --source-cluster=SOURCE_CLUSTER
              AlloyDB source cluster to restore from. This must either be the
              full cluster name
              (projects/myProject/locations/us-central1/backups/myCluster) or
              the cluster ID (myCluster). In the second case, the project and
              location are assumed to be the same as the restored cluster that
              is being created.

OPTIONAL FLAGS
     --allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME
        Name of the allocated IP range for the private IP AlloyDB cluster, for
        example: "google-managed-services-default". If set, the instance IPs
        for this cluster will be created in the allocated range. The range name
        must comply with RFC 1035. Specifically, the name must be 1-63
        characters long and match the regular expression
        [a-z]([-a-z0-9]*[a-z0-9])?.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --[no-]enable-dataplex-integration
        Enable or disable Dataplex integration for this cluster (Enabled by
        default). Use --enable-dataplex-integration to enable and
        --no-enable-dataplex-integration to disable.

     --enable-private-service-connect
        Enable Private Service Connect (PSC) connectivity for the cluster.

     --network=NETWORK
        Network in the current project that the instance will be part of. To
        specify using a network with a shared VPC, use the full URL of the
        network. For an example host project, testproject, and shared network,
        testsharednetwork, this would be of the
        form:--network=projects/PROJECT_ID/global/networks/testsharednetwork

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the cluster. The 'AlloyDB Service Agent' service
     account must hold permission 'Cloud KMS CryptoKey Encrypter/Decrypter'.
     The arguments in this group can be used to specify the attributes of this
     resource.

     --kms-key=KMS_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --kms-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --kms-keyring=KMS_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-keyring on the command line.

     --kms-location=KMS_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-location on the command line.

     --kms-project=KMS_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --kms-key on the command line with a fully
          specified name;
        * provide the argument --kms-project on the command line;
        * set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters restore

        $ gcloud beta alloydb clusters restore
```

### gcloud alloydb clusters switchover

Adapted (not in the official docs): in this help text, the `switchover` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters switchover - switchover an AlloyDB SECONDARY
        cluster in a given project and region

SYNOPSIS
    gcloud alloydb clusters switchover CLUSTER --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Switchover an AlloyDB SECONDARY cluster in a given project and region.

EXAMPLES
    To switchover a cluster, run:

        $ gcloud alloydb clusters switchover CLUSTER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters switchover

        $ gcloud beta alloydb clusters switchover
```

### gcloud alloydb clusters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters update - update an AlloyDB cluster within a given
        project and region

SYNOPSIS
    gcloud alloydb clusters update CLUSTER --region=REGION [--async]
        [--[no-]enable-dataplex-integration]
        [--maintenance-version=MAINTENANCE_VERSION]
        [--subscription-type=SUBSCRIPTION_TYPE]
        [--clear-automated-backup | --disable-automated-backup
          | --automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          --automated-backup-window=TIMEOUT_PERIOD
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup --clear-continuous-backup-encryption-key
          | [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [--remove-deny-maintenance-period
          | --deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
          --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an AlloyDB cluster within a given project and region.

EXAMPLES
    To update a cluster, run:

        $ gcloud alloydb clusters update CLUSTER_ID --region=us-central1 \
            --automated-backup-start-times=12:00 \
            --automated-backup-days-of-week=MONDAY \
            --automated-backup-retention-count=10 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --[no-]enable-dataplex-integration
        Enable or disable Dataplex integration for this cluster (Enabled by
        default). Use --enable-dataplex-integration to enable and
        --no-enable-dataplex-integration to disable.

     --maintenance-version=MAINTENANCE_VERSION
        Maintenance version to update the cluster to. Use latest to apply the
        latest available maintenance version.

     --subscription-type=SUBSCRIPTION_TYPE
        Subscription type of the cluster. SUBSCRIPTION_TYPE must be one of:
        STANDARD, TRIAL.

     Automated backup policy.

     At most one of these can be specified:

       --clear-automated-backup
          Clears the automated backup policy on the cluster. The default
          automated backup policy will be used.

       --disable-automated-backup
          Disables automated backups on the cluster.

       Or at least one of these can be specified:

         Enable automated backup policy.

         --automated-backup-days-of-week=[DAYS_OF_WEEK,...]
            Comma-separated list of days of the week to perform a backup. At
            least one day of the week must be provided. (e.g.,
            --automated-backup-days-of-week=MONDAY,WEDNESDAY,SUNDAY).
            DAYS_OF_WEEK must be one of: MONDAY, TUESDAY, WEDNESDAY, THURSDAY,
            FRIDAY, SATURDAY, SUNDAY.

         --automated-backup-start-times=[START_TIMES,...]
            Comma-separated list of times during the day to start a backup. At
            least one start time must be provided. The start times are assumed
            to be in UTC and required to be an exact hour in the format HH:00.
            (e.g., --automated-backup-start-times=01:00,13:00)

         --automated-backup-window=TIMEOUT_PERIOD
            Length of the time window beginning at start time during which a
            backup can be taken. If a backup does not succeed within this time
            window, it will be canceled and considered failed. The backup
            window must be at least 5 minutes long. There is no upper bound on
            the window. If not set, it will default to 1 hour.

         Key resource - The Cloud KMS (Key Management Service) cryptokey that
         will be used to protect the automated backups. The 'AlloyDB Service
         Agent' service account must hold permission 'Cloud KMS CryptoKey
         Encrypter/Decrypter'. The arguments in this group can be used to
         specify the attributes of this resource.

         --automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
            ID of the key or fully qualified identifier for the key.

            To set the kms-key attribute:
            - provide the argument --automated-backup-encryption-key on the
              command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING
            The KMS keyring of the key.

            To set the kms-keyring attribute:
            - provide the argument --automated-backup-encryption-key on the
              command line with a fully specified name;
            - provide the argument --automated-backup-encryption-key-keyring
              on the command line.

         --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION
            The Google Cloud location for the key.

            To set the kms-location attribute:
            - provide the argument --automated-backup-encryption-key on the
              command line with a fully specified name;
            - provide the argument --automated-backup-encryption-key-location
              on the command line.

         --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT
            The Google Cloud project for the key.

            To set the kms-project attribute:
            - provide the argument --automated-backup-encryption-key on the
              command line with a fully specified name;
            - provide the argument --automated-backup-encryption-key-project
              on the command line;
            - set the property core/project.

         Retention policy. If no retention policy is provided, all automated
         backups will be retained.

         At most one of these can be specified:

           --automated-backup-retention-count=RETENTION_COUNT
              Number of most recent successful backups retained.

           --automated-backup-retention-period=RETENTION_PERIOD
              Retention period of the backup relative to creation time. See $
              gcloud topic datetimes for information on duration formats.

     Continuous Backup configuration.

     --continuous-backup-recovery-window-days=RECOVERY_PERIOD
        Recovery window of the log files and backups saved to support
        Continuous Backups.

     --enable-continuous-backup
        Enables Continuous Backups on the cluster.

     Encryption configuration for Continuous Backups.

     At most one of these can be specified:

       --clear-continuous-backup-encryption-key
          Clears the encryption configuration for Continuous Backups. Google
          default encryption will be used for future Continuous Backups.

       Or at least one of these can be specified:

         Key resource - The Cloud KMS (Key Management Service) cryptokey that
         will be used to protect the continuous backup. The 'AlloyDB Service
         Agent's service account must hold permission 'Cloud KMS CryptoKey
         Encrypter/Decrypter'. The arguments in this group can be used to
         specify the attributes of this resource.

         --continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
            ID of the key or fully qualified identifier for the key.

            To set the kms-key attribute:
            - provide the argument --continuous-backup-encryption-key on the
              command line.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING
            The KMS keyring of the key.

            To set the kms-keyring attribute:
            - provide the argument --continuous-backup-encryption-key on the
              command line with a fully specified name;
            - provide the argument --continuous-backup-encryption-key-keyring
              on the command line.

         --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION
            The Google Cloud location for the key.

            To set the kms-location attribute:
            - provide the argument --continuous-backup-encryption-key on the
              command line with a fully specified name;
            - provide the argument
              --continuous-backup-encryption-key-location on the command line.

         --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT
            The Google Cloud project for the key.

            To set the kms-project attribute:
            - provide the argument --continuous-backup-encryption-key on the
              command line with a fully specified name;
            - provide the argument --continuous-backup-encryption-key-project
              on the command line;
            - set the property core/project.

     Configure a preferred maintenance window.

     At most one of these can be specified:

       --maintenance-window-any
          Remove the user-specified maintenance window.

       Or at least one of these can be specified:

         Specify preferred day and time for maintenance.

         --maintenance-window-day=MAINTENANCE_WINDOW_DAY
            Day of week for maintenance window, in UTC time zone.
            MAINTENANCE_WINDOW_DAY must be one of: MONDAY, TUESDAY, WEDNESDAY,
            THURSDAY, FRIDAY, SATURDAY, SUNDAY.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR
            Hour of day for maintenance window, in UTC time zone.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

     Specify maintenance deny period.

     At most one of these can be specified:

       --remove-deny-maintenance-period
          Remove the deny maintenance period.

       Or at least one of these can be specified:

         Specify preferred day and time for maintenance deny period.

         --deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
            Date when the deny maintenance period ends, that is 2020-11-01 or
            11-01 for recurring.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE
            Date when the deny maintenance period begins, that is 2020-11-01 or
            11-01 for recurring.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME
            Time when the deny maintenance period starts and ends, for example
            05:00, in UTC time zone.

            This flag argument must be specified if any of the other arguments
            in this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters update

        $ gcloud beta alloydb clusters update
```

### gcloud alloydb clusters upgrade

Adapted (not in the official docs): in this help text, the `upgrade` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters upgrade - upgrade an AlloyDB cluster within a given
        project and region

SYNOPSIS
    gcloud alloydb clusters upgrade CLUSTER --region=REGION --version=VERSION
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upgrade an AlloyDB cluster within a given project and region.

EXAMPLES
    To upgrade a cluster, run:

        $ gcloud alloydb clusters upgrade CLUSTER_ID --region=us-central1 \
            --version=POSTGRES_15 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

     --version=VERSION
        Target database version for the upgrade. VERSION must be one of:
        POSTGRES_14, POSTGRES_15, POSTGRES_16, POSTGRES_17, POSTGRES_18.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters upgrade

        $ gcloud beta alloydb clusters upgrade
```

### gcloud beta alloydb clusters create

```text
NAME
    gcloud beta alloydb clusters create - create a new AlloyDB cluster within a
        given project

SYNOPSIS
    gcloud beta alloydb clusters create CLUSTER --password=PASSWORD
        --region=REGION [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME]
        [--async] [--backupdr-backup-plan=BACKUPDR_BACKUP_PLAN]
        [--database-version=DATABASE_VERSION] [--edition=EDITION]
        [--[no-]enable-dataplex-integration] [--[no-]enable-express]
        [--enable-private-service-connect] [--network=NETWORK]
        [--subscription-type=SUBSCRIPTION_TYPE] [--tags=[KEY=VALUE,...]]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup
          [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
          : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
          --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [--disable-automated-backup
          | [--automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          : --automated-backup-window=TIMEOUT_PERIOD
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta alloydb clusters create-secondary

```text
NAME
    gcloud beta alloydb clusters create-secondary - create a new AlloyDB
        SECONDARY cluster within a given project

SYNOPSIS
    gcloud beta alloydb clusters create-secondary CLUSTER
        --primary-cluster=PRIMARY_CLUSTER --region=REGION
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--async]
        [--[no-]enable-dataplex-integration] [--tags=[KEY=VALUE,...]]
        [--automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          --automated-backup-window=TIMEOUT_PERIOD --enable-automated-backup
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup
          [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
          : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta alloydb clusters create-secondary CLUSTER_ID \
    --primary-cluster=PRIMARY_CLUSTER \
    --region=REGION \
    --project=PROJECT_ID
```

### gcloud beta alloydb clusters delete

```text
NAME
    gcloud beta alloydb clusters delete - delete an AlloyDB cluster in a given
        region

SYNOPSIS
    gcloud beta alloydb clusters delete CLUSTER --region=REGION [--async]
        [--force] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta alloydb clusters delete CLUSTER_ID \
    --region=REGION \
    --project=PROJECT_ID
```

### gcloud beta alloydb clusters describe

```text
NAME
    gcloud beta alloydb clusters describe - describe an AlloyDB cluster in a
        given project and region

SYNOPSIS
    gcloud beta alloydb clusters describe CLUSTER --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta alloydb clusters describe CLUSTER_ID \
    --region=REGION \
    --project=PROJECT_ID
```

### gcloud beta alloydb clusters export

```text
NAME
    gcloud beta alloydb clusters export - export data from an AlloyDB cluster
        to Google Cloud Storage

SYNOPSIS
    gcloud beta alloydb clusters export CLUSTER --database=DATABASE
        --gcs-uri=GCS_URI --region=REGION
        ([--csv --select-query=SELECT_QUERY
          : --escape-character=ESCAPE_CHARACTER
          --field-delimiter=FIELD_DELIMITER --quote-character=QUOTE_CHARACTER]
          | [--sql : --schema-only --tables=TABLES [--clean-target-objects
          : --if-exist-target-objects]]) [--async] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the `--sql` alternative; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta alloydb clusters export CLUSTER_ID \
    --database=DATABASE \
    --gcs-uri=GCS_URI \
    --region=REGION \
    --sql \
    --project=PROJECT_ID
```

### gcloud beta alloydb clusters import

```text
NAME
    gcloud beta alloydb clusters import - import data to an AlloyDB cluster
        from Google Cloud Storage

SYNOPSIS
    gcloud beta alloydb clusters import CLUSTER --gcs-uri=GCS_URI
        --region=REGION
        (--sql | [--csv --table=TABLE : --columns=COLUMNS
          --escape-character=ESCAPE_CHARACTER
          --field-delimiter=FIELD_DELIMITER --quote-character=QUOTE_CHARACTER])
        [--async] [--database=DATABASE] [--user=USER] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--sql`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta alloydb clusters import CLUSTER_ID \
    --gcs-uri=GCS_URI \
    --region=REGION \
    --sql \
    --project=PROJECT_ID
```

### gcloud beta alloydb clusters list

```text
NAME
    gcloud beta alloydb clusters list - list AlloyDB clusters in a given
        project and region

SYNOPSIS
    gcloud beta alloydb clusters list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud beta alloydb clusters list \
    --project=PROJECT_ID
```

### gcloud beta alloydb clusters migrate-cloud-sql

```text
NAME
    gcloud beta alloydb clusters migrate-cloud-sql - migrate Cloud SQL instance
        to an AlloyDB cluster

SYNOPSIS
    gcloud beta alloydb clusters migrate-cloud-sql CLUSTER
        --cloud-sql-backup-id=CLOUD_SQL_BACKUP_ID
        --cloud-sql-instance-id=CLOUD_SQL_INSTANCE_ID
        --cloud-sql-project-id=CLOUD_SQL_PROJECT_ID --password=PASSWORD
        --region=REGION [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME]
        [--async] [--database-version=DATABASE_VERSION]
        [--[no-]enable-dataplex-integration] [--enable-private-service-connect]
        [--network=NETWORK] [--subscription-type=SUBSCRIPTION_TYPE]
        [--tags=[KEY=VALUE,...]]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup
          [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
          : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
          --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [--disable-automated-backup
          | [--automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          : --automated-backup-window=TIMEOUT_PERIOD
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta alloydb clusters promote

```text
NAME
    gcloud beta alloydb clusters promote - promote an AlloyDB SECONDARY cluster
        in a given project and region

SYNOPSIS
    gcloud beta alloydb clusters promote CLUSTER --region=REGION [--async]
        [--failover] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud beta alloydb clusters promote CLUSTER_ID \
    --region=REGION \
    --project=PROJECT_ID
```

### gcloud beta alloydb clusters restore

```text
NAME
    gcloud beta alloydb clusters restore - restore an AlloyDB cluster from a
        given backup or a source cluster and a timestamp

SYNOPSIS
    gcloud beta alloydb clusters restore CLUSTER --region=REGION
        (--backup=BACKUP | --backupdr-backup=BACKUPDR_BACKUP
          | --point-in-time=POINT_IN_TIME
          (--backupdr-data-source=BACKUPDR_DATA_SOURCE
          | --source-cluster=SOURCE_CLUSTER))
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--async]
        [--[no-]enable-dataplex-integration] [--enable-private-service-connect]
        [--network=NETWORK] [--tags=[KEY=VALUE,...]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta alloydb clusters switchover

```text
NAME
    gcloud beta alloydb clusters switchover - switchover an AlloyDB SECONDARY
        cluster in a given project and region

SYNOPSIS
    gcloud beta alloydb clusters switchover CLUSTER --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta alloydb clusters update

```text
NAME
    gcloud beta alloydb clusters update - update an AlloyDB cluster within a
        given project and region

SYNOPSIS
    gcloud beta alloydb clusters update CLUSTER --region=REGION [--async]
        [--edition=EDITION] [--[no-]enable-dataplex-integration]
        [--[no-]enable-express] [--maintenance-version=MAINTENANCE_VERSION]
        [--subscription-type=SUBSCRIPTION_TYPE]
        [--clear-automated-backup | --disable-automated-backup
          | --automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          --automated-backup-window=TIMEOUT_PERIOD
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup --clear-continuous-backup-encryption-key
          | [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [--remove-deny-maintenance-period
          | --deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
          --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta alloydb clusters upgrade

```text
NAME
    gcloud beta alloydb clusters upgrade - upgrade an AlloyDB cluster within a
        given project and region

SYNOPSIS
    gcloud beta alloydb clusters upgrade CLUSTER --region=REGION
        --version=VERSION [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters create

```text
NAME
    gcloud alpha alloydb clusters create - create a new AlloyDB cluster within
        a given project

SYNOPSIS
    gcloud alpha alloydb clusters create CLUSTER --password=PASSWORD
        --region=REGION [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME]
        [--async] [--backupdr-backup-plan=BACKUPDR_BACKUP_PLAN]
        [--database-version=DATABASE_VERSION] [--edition=EDITION]
        [--[no-]enable-dataplex-integration] [--[no-]enable-express]
        [--enable-private-service-connect] [--network=NETWORK]
        [--subscription-type=SUBSCRIPTION_TYPE] [--tags=[KEY=VALUE,...]]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup
          [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
          : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
          --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [--disable-automated-backup
          | [--automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          : --automated-backup-window=TIMEOUT_PERIOD
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters create-secondary

```text
NAME
    gcloud alpha alloydb clusters create-secondary - create a new AlloyDB
        SECONDARY cluster within a given project

SYNOPSIS
    gcloud alpha alloydb clusters create-secondary CLUSTER
        --primary-cluster=PRIMARY_CLUSTER --region=REGION
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--async]
        [--[no-]enable-dataplex-integration] [--tags=[KEY=VALUE,...]]
        [--automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          --automated-backup-window=TIMEOUT_PERIOD --enable-automated-backup
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup
          [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
          : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters delete

```text
NAME
    gcloud alpha alloydb clusters delete - delete an AlloyDB cluster in a given
        region

SYNOPSIS
    gcloud alpha alloydb clusters delete CLUSTER --region=REGION [--async]
        [--force] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters describe

```text
NAME
    gcloud alpha alloydb clusters describe - describe an AlloyDB cluster in a
        given project and region

SYNOPSIS
    gcloud alpha alloydb clusters describe CLUSTER --region=REGION
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters export

```text
NAME
    gcloud alpha alloydb clusters export - export data from an AlloyDB cluster
        to Google Cloud Storage

SYNOPSIS
    gcloud alpha alloydb clusters export CLUSTER --database=DATABASE
        --gcs-uri=GCS_URI --region=REGION
        ([--csv --select-query=SELECT_QUERY
          : --escape-character=ESCAPE_CHARACTER
          --field-delimiter=FIELD_DELIMITER --quote-character=QUOTE_CHARACTER]
          | [--sql : --schema-only --tables=TABLES [--clean-target-objects
          : --if-exist-target-objects]]) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters import

```text
NAME
    gcloud alpha alloydb clusters import - import data to an AlloyDB cluster
        from Google Cloud Storage

SYNOPSIS
    gcloud alpha alloydb clusters import CLUSTER --gcs-uri=GCS_URI
        --region=REGION
        (--sql | [--csv --table=TABLE : --columns=COLUMNS
          --escape-character=ESCAPE_CHARACTER
          --field-delimiter=FIELD_DELIMITER --quote-character=QUOTE_CHARACTER])
        [--async] [--database=DATABASE] [--user=USER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters list

```text
NAME
    gcloud alpha alloydb clusters list - list AlloyDB clusters in a given
        project and region

SYNOPSIS
    gcloud alpha alloydb clusters list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters migrate-cloud-sql

```text
NAME
    gcloud alpha alloydb clusters migrate-cloud-sql - migrate Cloud SQL
        instance to an AlloyDB cluster

SYNOPSIS
    gcloud alpha alloydb clusters migrate-cloud-sql CLUSTER
        --cloud-sql-backup-id=CLOUD_SQL_BACKUP_ID
        --cloud-sql-instance-id=CLOUD_SQL_INSTANCE_ID
        --cloud-sql-project-id=CLOUD_SQL_PROJECT_ID --password=PASSWORD
        --region=REGION [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME]
        [--async] [--database-version=DATABASE_VERSION]
        [--[no-]enable-dataplex-integration] [--enable-private-service-connect]
        [--network=NETWORK] [--subscription-type=SUBSCRIPTION_TYPE]
        [--tags=[KEY=VALUE,...]]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup
          [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
          : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
          --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [--disable-automated-backup
          | [--automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          : --automated-backup-window=TIMEOUT_PERIOD
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters promote

```text
NAME
    gcloud alpha alloydb clusters promote - promote an AlloyDB SECONDARY
        cluster in a given project and region

SYNOPSIS
    gcloud alpha alloydb clusters promote CLUSTER --region=REGION [--async]
        [--failover] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters restore

```text
NAME
    gcloud alpha alloydb clusters restore - restore an AlloyDB cluster from a
        given backup or a source cluster and a timestamp

SYNOPSIS
    gcloud alpha alloydb clusters restore CLUSTER --region=REGION
        (--backup=BACKUP | --backupdr-backup=BACKUPDR_BACKUP
          | --point-in-time=POINT_IN_TIME
          (--backupdr-data-source=BACKUPDR_DATA_SOURCE
          | --source-cluster=SOURCE_CLUSTER))
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--async]
        [--[no-]enable-dataplex-integration] [--enable-private-service-connect]
        [--network=NETWORK] [--tags=[KEY=VALUE,...]]
        [--kms-key=KMS_KEY : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters switchover

```text
NAME
    gcloud alpha alloydb clusters switchover - switchover an AlloyDB SECONDARY
        cluster in a given project and region

SYNOPSIS
    gcloud alpha alloydb clusters switchover CLUSTER --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters update

```text
NAME
    gcloud alpha alloydb clusters update - update an AlloyDB cluster within a
        given project and region

SYNOPSIS
    gcloud alpha alloydb clusters update CLUSTER --region=REGION [--async]
        [--edition=EDITION] [--[no-]enable-dataplex-integration]
        [--[no-]enable-express] [--maintenance-version=MAINTENANCE_VERSION]
        [--subscription-type=SUBSCRIPTION_TYPE]
        [--clear-automated-backup | --disable-automated-backup
          | --automated-backup-days-of-week=[DAYS_OF_WEEK,...]
          --automated-backup-start-times=[START_TIMES,...]
          --automated-backup-window=TIMEOUT_PERIOD
          [--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
          : --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT] --automated-backup-retention-count=RETENTION_COUNT | --automated-backup-retention-period=RETENTION_PERIOD]
        [--continuous-backup-recovery-window-days=RECOVERY_PERIOD
          --enable-continuous-backup --clear-continuous-backup-encryption-key
          | [--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY : --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT]]
        [--maintenance-window-any
          | --maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [--remove-deny-maintenance-period
          | --deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
          --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha alloydb clusters upgrade

```text
NAME
    gcloud alpha alloydb clusters upgrade - upgrade an AlloyDB cluster within a
        given project and region

SYNOPSIS
    gcloud alpha alloydb clusters upgrade CLUSTER --region=REGION
        --version=VERSION [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alloydb clusters restore` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters restore` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters restore` | `--backup=BACKUP` | REQUIRED FLAGS | AlloyDB backup to restore from. |
| `gcloud alloydb clusters restore` | `--backupdr-backup=BACKUPDR_BACKUP` | REQUIRED FLAGS | Backup DR backup to restore from. |
| `gcloud alloydb clusters restore` | `--point-in-time=POINT_IN_TIME` | REQUIRED FLAGS | Point in time to restore to, in RFC 3339 format. |
| `gcloud alloydb clusters restore` | `--backupdr-data-source=BACKUPDR_DATA_SOURCE` | REQUIRED FLAGS | Backup DR data source to restore from. |
| `gcloud alloydb clusters restore` | `--source-cluster=SOURCE_CLUSTER` | REQUIRED FLAGS | AlloyDB source cluster to restore from. |
| `gcloud alloydb clusters restore` | `--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME` | OPTIONAL FLAGS | Name of the allocated IP range for the private IP AlloyDB cluster, for example: "google-managed-services-default". |
| `gcloud alloydb clusters restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters restore` | `--[no-]enable-dataplex-integration` | OPTIONAL FLAGS | Enable or disable Dataplex integration for this cluster (Enabled by default). |
| `gcloud alloydb clusters restore` | `--enable-private-service-connect` | OPTIONAL FLAGS | Enable Private Service Connect (PSC) connectivity for the cluster. |
| `gcloud alloydb clusters restore` | `--network=NETWORK` | OPTIONAL FLAGS | Network in the current project that the instance will be part of. |
| `gcloud alloydb clusters restore` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud alloydb clusters restore` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters restore` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters restore` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters restore` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters switchover` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters switchover` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters switchover` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters update` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters update` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters update` | `--[no-]enable-dataplex-integration` | OPTIONAL FLAGS | Enable or disable Dataplex integration for this cluster (Enabled by default). |
| `gcloud alloydb clusters update` | `--maintenance-version=MAINTENANCE_VERSION` | OPTIONAL FLAGS | Maintenance version to update the cluster to. |
| `gcloud alloydb clusters update` | `--subscription-type=SUBSCRIPTION_TYPE` | OPTIONAL FLAGS | Subscription type of the cluster. |
| `gcloud alloydb clusters update` | `--clear-automated-backup` | OPTIONAL FLAGS | Clears the automated backup policy on the cluster. |
| `gcloud alloydb clusters update` | `--disable-automated-backup` | OPTIONAL FLAGS | Disables automated backups on the cluster. |
| `gcloud alloydb clusters update` | `--automated-backup-days-of-week=[DAYS_OF_WEEK,...]` | OPTIONAL FLAGS | Comma-separated list of days of the week to perform a backup. |
| `gcloud alloydb clusters update` | `--automated-backup-start-times=[START_TIMES,...]` | OPTIONAL FLAGS | Comma-separated list of times during the day to start a backup. |
| `gcloud alloydb clusters update` | `--automated-backup-window=TIMEOUT_PERIOD` | OPTIONAL FLAGS | Length of the time window beginning at start time during which a backup can be taken. |
| `gcloud alloydb clusters update` | `--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters update` | `--automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters update` | `--automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters update` | `--automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters update` | `--automated-backup-retention-count=RETENTION_COUNT` | OPTIONAL FLAGS | Number of most recent successful backups retained. |
| `gcloud alloydb clusters update` | `--automated-backup-retention-period=RETENTION_PERIOD` | OPTIONAL FLAGS | Retention period of the backup relative to creation time. |
| `gcloud alloydb clusters update` | `--continuous-backup-recovery-window-days=RECOVERY_PERIOD` | OPTIONAL FLAGS | Recovery window of the log files and backups saved to support Continuous Backups. |
| `gcloud alloydb clusters update` | `--enable-continuous-backup` | OPTIONAL FLAGS | Enables Continuous Backups on the cluster. |
| `gcloud alloydb clusters update` | `--clear-continuous-backup-encryption-key` | OPTIONAL FLAGS | Clears the encryption configuration for Continuous Backups. |
| `gcloud alloydb clusters update` | `--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters update` | `--continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters update` | `--continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters update` | `--continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters update` | `--maintenance-window-any` | OPTIONAL FLAGS | Remove the user-specified maintenance window. |
| `gcloud alloydb clusters update` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | OPTIONAL FLAGS | Day of week for maintenance window, in UTC time zone. |
| `gcloud alloydb clusters update` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | OPTIONAL FLAGS | Hour of day for maintenance window, in UTC time zone. |
| `gcloud alloydb clusters update` | `--remove-deny-maintenance-period` | OPTIONAL FLAGS | Remove the deny maintenance period. |
| `gcloud alloydb clusters update` | `--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period ends, that is 2020-11-01 or 11-01 for recurring. |
| `gcloud alloydb clusters update` | `--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period begins, that is 2020-11-01 or 11-01 for recurring. |
| `gcloud alloydb clusters update` | `--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME` | OPTIONAL FLAGS | Time when the deny maintenance period starts and ends, for example 05:00, in UTC time zone. |
| `gcloud alloydb clusters upgrade` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters upgrade` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters upgrade` | `--version=VERSION` | REQUIRED FLAGS | Target database version for the upgrade. |
| `gcloud alloydb clusters upgrade` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud beta alloydb clusters create-secondary` / `gcloud beta alloydb clusters delete` / `gcloud beta alloydb clusters describe` / `gcloud beta alloydb clusters export` / `gcloud beta alloydb clusters import` / `gcloud beta alloydb clusters list` / `gcloud beta alloydb clusters promote` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud beta alloydb clusters create-secondary` / `gcloud beta alloydb clusters delete` / `gcloud beta alloydb clusters export` / `gcloud beta alloydb clusters import` / `gcloud beta alloydb clusters promote`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `restore` / `switchover` / `update` / `upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions.
- Corrected from the official docs: the value examples in the `--network` flag descriptions name a fixed project (such as `fake-project`) and fixed numeric IDs in full resource names; this page writes the placeholders `PROJECT_ID` there (Adapted). Replace them with your values.
- Corrected from the official docs (the help text above differs only where marked Adapted): the `restore` help (GA and beta) describes the full `--source-cluster` name as `projects/myProject/locations/us-central1/backups/myCluster`, which is a backup path; a cluster name has the form `projects/myProject/locations/us-central1/clusters/myCluster` (the cluster ID `myCluster` alone also works when the project and location match the restored cluster).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alloydb/clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

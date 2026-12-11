---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alloydb/clusters
---

# gcloud alloydb clusters (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alloydb clusters create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the example in the `--network` description names the project and the existing resources with placeholders (`PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters create - create a new AlloyDB cluster within a
        given project

SYNOPSIS
    gcloud alloydb clusters create CLUSTER --password=PASSWORD --region=REGION
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--async]
        [--backupdr-backup-plan=BACKUPDR_BACKUP_PLAN]
        [--database-version=DATABASE_VERSION]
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

DESCRIPTION
    Create a new AlloyDB cluster within a given project.

EXAMPLES
    To create a new cluster, run:

        $ gcloud alloydb clusters create my-cluster --region=us-central1 \
            --password=postgres \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --password=PASSWORD
        Initial postgres user password to set up during cluster creation.

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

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

     --backupdr-backup-plan=BACKUPDR_BACKUP_PLAN
        The resource name of the BackupDR backup plan to associate with the
        cluster. The format should be
        projects/{project}/locations/{location}/backupPlans/{backupPlanId}.
        This flag cannot be used with the --async flag.

     --database-version=DATABASE_VERSION
        Database version of the cluster. DATABASE_VERSION must be one of:
        POSTGRES_14, POSTGRES_15, POSTGRES_16, POSTGRES_17, POSTGRES_18.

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

     --subscription-type=SUBSCRIPTION_TYPE
        Subscription type of the cluster. SUBSCRIPTION_TYPE must be one of:
        STANDARD, TRIAL.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

     Continuous Backup configuration. If unspecified, continuous backups are
     enabled.

     --continuous-backup-recovery-window-days=RECOVERY_PERIOD
        Recovery window of the log files and backups saved to support
        Continuous Backups.

     --enable-continuous-backup
        Enables Continuous Backups on the cluster.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the continuous backup. The 'AlloyDB Service Agent's
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-keyring on
          the command line.

     --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-location on
          the command line.

     --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-project on
          the command line;
        * set the property core/project.

     Specify preferred day and time for maintenance deny period.

     --deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
        Date when the deny maintenance period ends, that is 2020-11-01 or 11-01
        for recurring.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE
        Date when the deny maintenance period begins, that is 2020-11-01 or
        11-01 for recurring.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME
        Time when the deny maintenance period starts and ends, for example
        05:00, in UTC time zone.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     Automated backup policy. If unspecified, automated backups are disabled.

     At most one of these can be specified:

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

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --automated-backup-start-times=[START_TIMES,...]
            Comma-separated list of times during the day to start a backup. At
            least one start time must be provided. The start times are assumed
            to be in UTC and required to be an exact hour in the format HH:00.
            (e.g., --automated-backup-start-times=01:00,13:00)

            This flag argument must be specified if any of the other arguments
            in this group are specified.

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

     Specify preferred day and time for maintenance.

     --maintenance-window-day=MAINTENANCE_WINDOW_DAY
        Day of week for maintenance window, in UTC time zone.
        MAINTENANCE_WINDOW_DAY must be one of: MONDAY, TUESDAY, WEDNESDAY,
        THURSDAY, FRIDAY, SATURDAY, SUNDAY.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR
        Hour of day for maintenance window, in UTC time zone.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters create

        $ gcloud beta alloydb clusters create
```

### gcloud alloydb clusters create-secondary

Adapted (not in the official docs): in this help text, the `create-secondary` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`, `PRIMARY_CLUSTER_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters create-secondary - create a new AlloyDB SECONDARY
        cluster within a given project

SYNOPSIS
    gcloud alloydb clusters create-secondary CLUSTER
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

DESCRIPTION
    Create a new AlloyDB SECONDARY cluster within a given project.

EXAMPLES
    To create a new cluster, run:

        $ gcloud alloydb clusters create-secondary CLUSTER_ID \
            --region=us-central1 \
            --primary-cluster=projects/PROJECT_ID/locations/us-central1/clusters/PRIMARY_CLUSTER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --primary-cluster=PRIMARY_CLUSTER
        AlloyDB primary cluster ID

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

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

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

     Automated backup policy. If unspecified, automated backups are copied from
     the associated primary cluster.

     --automated-backup-days-of-week=[DAYS_OF_WEEK,...]
        Comma-separated list of days of the week to perform a backup. At least
        one day of the week must be provided. (e.g.,
        --automated-backup-days-of-week=MONDAY,WEDNESDAY,SUNDAY). DAYS_OF_WEEK
        must be one of: MONDAY, TUESDAY, WEDNESDAY, THURSDAY, FRIDAY, SATURDAY,
        SUNDAY.

     --automated-backup-start-times=[START_TIMES,...]
        Comma-separated list of times during the day to start a backup. At
        least one start time must be provided. The start times are assumed to
        be in UTC and required to be an exact hour in the format HH:00. (e.g.,
        --automated-backup-start-times=01:00,13:00)

     --automated-backup-window=TIMEOUT_PERIOD
        The length of the time window beginning at start time during which a
        backup can be taken. If a backup does not succeed within this time
        window, it will be canceled and considered failed. The backup window
        must be at least 5 minutes long. There is no upper bound on the window.
        If not set, it will default to 1 hour.

     --enable-automated-backup
        Enables Automated Backups on the cluster.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the automated backups. The 'AlloyDB Service Agent'
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --automated-backup-encryption-key on the
          command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --automated-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --automated-backup-encryption-key-keyring on
          the command line.

     --automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --automated-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --automated-backup-encryption-key-location on
          the command line.

     --automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --automated-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --automated-backup-encryption-key-project on
          the command line;
        * set the property core/project.

     Retention policy. If no retention policy is provided, all automated
     backups will be retained.

     At most one of these can be specified:

       --automated-backup-retention-count=RETENTION_COUNT
          Number of most recent successful backups retained.

       --automated-backup-retention-period=RETENTION_PERIOD
          Retention period of the backup relative to creation time. See $
          gcloud topic datetimes for information on duration formats.

     Continuous Backup configuration. If unspecified, continuous backups are
     copied from the associated primary cluster.

     --continuous-backup-recovery-window-days=RECOVERY_PERIOD
        Recovery window of the log files and backups saved to support
        Continuous Backups.

     --enable-continuous-backup
        Enables Continuous Backups on the cluster.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the continuous backup. The 'AlloyDB Service Agent's
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-keyring on
          the command line.

     --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-location on
          the command line.

     --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-project on
          the command line;
        * set the property core/project.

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

        $ gcloud alpha alloydb clusters create-secondary

        $ gcloud beta alloydb clusters create-secondary
```

### gcloud alloydb clusters delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters delete - delete an AlloyDB cluster in a given
        region

SYNOPSIS
    gcloud alloydb clusters delete CLUSTER --region=REGION [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an AlloyDB cluster in a given region.

EXAMPLES
    To delete a cluster, run:

        $ gcloud alloydb clusters delete CLUSTER_ID --region=us-central1 \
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

     --force
        Default value is false.

        If flag is specified, deletes instances (if any) within this cluster,
        before deleting the cluster.

        If flag is not specified, cluster delete will fail if there are
        instances present in the cluster.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters delete

        $ gcloud beta alloydb clusters delete
```

### gcloud alloydb clusters describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters describe - describe an AlloyDB cluster in a given
        project and region

SYNOPSIS
    gcloud alloydb clusters describe CLUSTER --region=REGION
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe an AlloyDB cluster in a given project and region.

EXAMPLES
    To describe a cluster, run:

        $ gcloud alloydb clusters describe CLUSTER_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters describe

        $ gcloud beta alloydb clusters describe
```

### gcloud alloydb clusters export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters export - export data from an AlloyDB cluster to
        Google Cloud Storage

SYNOPSIS
    gcloud alloydb clusters export CLUSTER --database=DATABASE
        --gcs-uri=GCS_URI --region=REGION
        ([--csv --select-query=SELECT_QUERY
          : --escape-character=ESCAPE_CHARACTER
          --field-delimiter=FIELD_DELIMITER --quote-character=QUOTE_CHARACTER]
          | [--sql : --schema-only --tables=TABLES [--clean-target-objects
          : --if-exist-target-objects]]) [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export data from an AlloyDB cluster to Google Cloud Storage.

EXAMPLES
    To export a cluster, run:

        $ gcloud alloydb clusters export CLUSTER_ID --region=us-central1 \
            --database=my-database \
            --gcs-uri=gs://my-bucket/my-export-file-path --csv \
            --select-query="SELECT * FROM my-table" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     --database=DATABASE
        Database name.

     Destination URI where the file needs to be exported.

     This must be specified.

       --gcs-uri=GCS_URI
          Path to the Google Cloud Storage file to which export has to be done.

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

     Export options for the cluster.

     Exactly one of these must be specified:

       CSV export options for the cluster.

       --csv
          Specifies destination file type.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --select-query=SELECT_QUERY
          Select query to be used for export.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --escape-character=ESCAPE_CHARACTER
          Escape character to be used for export.

       --field-delimiter=FIELD_DELIMITER
          Field delimiter to be used for export.

       --quote-character=QUOTE_CHARACTER
          Quote character to be used for export.

       SQL export options for the cluster.

       --sql
          Specifies destination file type.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --schema-only
          Export only schema of the database.

       --tables=TABLES
          Comma-separated list of table names which need to be exported.

       SQL export options to clean target objects.

       --clean-target-objects
          If true, output commands to DROP all the dumped database objects
          prior to outputting the commands for creating them.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --if-exist-target-objects
          If true, use DROP ... IF EXISTS commands to check for the object's
          existence before dropping it in clean_target_objects mode.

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

        $ gcloud alpha alloydb clusters export

        $ gcloud beta alloydb clusters export
```

### gcloud alloydb clusters import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters import - import data into an AlloyDB cluster from
        Google Cloud Storage

SYNOPSIS
    gcloud alloydb clusters import CLUSTER --gcs-uri=GCS_URI --region=REGION
        (--sql | [--csv --table=TABLE : --columns=COLUMNS
          --escape-character=ESCAPE_CHARACTER
          --field-delimiter=FIELD_DELIMITER --quote-character=QUOTE_CHARACTER])
        [--async] [--database=DATABASE] [--user=USER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import data into an AlloyDB cluster from Google Cloud Storage.

EXAMPLES
    To import data into a cluster, run:

        $ gcloud alloydb clusters import my-cluster --region=us-central1 \
            --database=my-database \
            --project=PROJECT_ID \
            --gcs-uri=gs://my-bucket/source-file-path --sql --user=my-user"

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     URI of the source file for import.

     This must be specified.

       --gcs-uri=GCS_URI
          Path to the Google Cloud Storage file from which import has to be
          done.

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

     Import options for the cluster.

     Exactly one of these must be specified:

       SQL import options for the cluster.

       --sql
          Specify source file type.

       CSV import options for the cluster.

       --csv
          Specify source file type.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --table=TABLE
          Table name to which the data has to be imported.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --columns=COLUMNS
          Comma-separated list of column names to be used for import.

       --escape-character=ESCAPE_CHARACTER
          Escape character in the source file.

       --field-delimiter=FIELD_DELIMITER
          Field delimiter in the source file.

       --quote-character=QUOTE_CHARACTER
          Quote character in the source file.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --database=DATABASE
        Database name.

     --user=USER
        Database user for the import.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters import

        $ gcloud beta alloydb clusters import
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud alloydb clusters import my-cluster \
    --region=us-central1 \
    --database=my-database \
    --gcs-uri=gs://my-bucket/source-file-path \
    --sql \
    --user=my-user \
    --project=PROJECT_ID
```

### gcloud alloydb clusters list

```text
NAME
    gcloud alloydb clusters list - list AlloyDB clusters in a given project and
        region

SYNOPSIS
    gcloud alloydb clusters list [--region=REGION; default="-"]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List AlloyDB clusters in a given project in alphabetical order based on the
    cluster name.

EXAMPLES
    To list clusters, run:

        $ gcloud alloydb clusters list --region=us-central1

FLAGS
     --region=REGION; default="-"
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.
        Default: list clusters in all regions.

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT
        Maximum number of resources to list. The default is unlimited. This
        flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --page-size=PAGE_SIZE
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is
        determined by the service if it supports paging, otherwise it is
        unlimited (no paging). Paging may be applied before or after --filter
        and --limit depending on the service.

     --sort-by=[FIELD,...]
        Comma-separated list of resource field key names to sort by. The
        default order is ascending. Prefix a field with ``~'' for descending
        order on that field. This flag interacts with other flags that are
        applied in this order: --flatten, --sort-by, --filter, --limit.

     --uri
        Print a list of resource URIs instead of the default output, and change
        the command output to a list of URIs. If this flag is used with
        --format, the formatting is applied on this URI list. To display URIs
        alongside other keys instead, use the uri() transform.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters list

        $ gcloud beta alloydb clusters list
```

### gcloud alloydb clusters migrate-cloud-sql

Adapted (not in the official docs): in this help text, the `migrate-cloud-sql` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLOUD_SQL_BACKUP_ID`, `CLOUD_SQL_INSTANCE_ID`, `CLOUD_SQL_PROJECT_ID`, `CLUSTER_ID`, `PRIMARY_CLUSTER_ID`); the example in the `--network` description names the project and the existing resources with placeholders (`PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters migrate-cloud-sql - migrate Cloud SQL instance to
        an AlloyDB cluster using an existing Cloud SQL backup

SYNOPSIS
    gcloud alloydb clusters migrate-cloud-sql CLUSTER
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

DESCRIPTION
    Migrate Cloud SQL instance to an AlloyDB cluster using an existing Cloud
    SQL backup.

EXAMPLES
    To migrate a Cloud SQL instance to an AlloyDB cluster from a backup, run:

        $ gcloud alloydb clusters migrate-cloud-sql CLUSTER_ID \
          --region=us-central1 \
          --cloud-sql-project-id=CLOUD_SQL_PROJECT_ID \
          --cloud-sql-instance-id=CLOUD_SQL_INSTANCE_ID \
          --cloud-sql-backup-id=CLOUD_SQL_BACKUP_ID \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     CLUSTER
        AlloyDB cluster ID

REQUIRED FLAGS
     Migrate Cloud SQL strategy.

     This must be specified.

       Migrate CloudSQL instance to an AlloyDB cluster by restoring from an
       existing backup.

       --cloud-sql-backup-id=CLOUD_SQL_BACKUP_ID
          CloudSQL backup ID to migrate from. This must be the backup ID
          (myBackup).

     --cloud-sql-instance-id=CLOUD_SQL_INSTANCE_ID
        CloudSQL instance ID to migrate from. This must be the instance ID
        (myInstance).

     --cloud-sql-project-id=CLOUD_SQL_PROJECT_ID
        CloudSQL project to migrate from. This must be the project ID
        (myProject).

     --password=PASSWORD
        Initial postgres user password to set up during cluster creation.

     --region=REGION
        Regional location (e.g. asia-east1, us-east1). See the full list of
        regions at https://cloud.google.com/sql/docs/instance-locations.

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

     --database-version=DATABASE_VERSION
        Database version of the cluster. DATABASE_VERSION must be one of:
        POSTGRES_14, POSTGRES_15, POSTGRES_16, POSTGRES_17, POSTGRES_18.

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

     --subscription-type=SUBSCRIPTION_TYPE
        Subscription type of the cluster. SUBSCRIPTION_TYPE must be one of:
        STANDARD, TRIAL.

     --tags=[KEY=VALUE,...]
        List of tags KEY=VALUE pairs to bind. Each item must be expressed as
        <tag-key-namespaced-name>=<tag-value-short-name>.

        Example: 123/environment=production,123/costCenter=marketing

     Continuous Backup configuration. If unspecified, continuous backups are
     enabled.

     --continuous-backup-recovery-window-days=RECOVERY_PERIOD
        Recovery window of the log files and backups saved to support
        Continuous Backups.

     --enable-continuous-backup
        Enables Continuous Backups on the cluster.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the continuous backup. The 'AlloyDB Service Agent's
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-keyring on
          the command line.

     --continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-location on
          the command line.

     --continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --continuous-backup-encryption-key on the
          command line with a fully specified name;
        * provide the argument --continuous-backup-encryption-key-project on
          the command line;
        * set the property core/project.

     Specify preferred day and time for maintenance deny period.

     --deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
        Date when the deny maintenance period ends, that is 2020-11-01 or 11-01
        for recurring.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE
        Date when the deny maintenance period begins, that is 2020-11-01 or
        11-01 for recurring.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME
        Time when the deny maintenance period starts and ends, for example
        05:00, in UTC time zone.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     Automated backup policy. If unspecified, automated backups are disabled.

     At most one of these can be specified:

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

            This flag argument must be specified if any of the other arguments
            in this group are specified.

         --automated-backup-start-times=[START_TIMES,...]
            Comma-separated list of times during the day to start a backup. At
            least one start time must be provided. The start times are assumed
            to be in UTC and required to be an exact hour in the format HH:00.
            (e.g., --automated-backup-start-times=01:00,13:00)

            This flag argument must be specified if any of the other arguments
            in this group are specified.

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

     Specify preferred day and time for maintenance.

     --maintenance-window-day=MAINTENANCE_WINDOW_DAY
        Day of week for maintenance window, in UTC time zone.
        MAINTENANCE_WINDOW_DAY must be one of: MONDAY, TUESDAY, WEDNESDAY,
        THURSDAY, FRIDAY, SATURDAY, SUNDAY.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR
        Hour of day for maintenance window, in UTC time zone.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha alloydb clusters migrate-cloud-sql

        $ gcloud beta alloydb clusters migrate-cloud-sql
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud alloydb clusters migrate-cloud-sql CLUSTER_ID \
    --region=us-central1 \
    --cloud-sql-project-id=CLOUD_SQL_PROJECT_ID \
    --cloud-sql-instance-id=CLOUD_SQL_INSTANCE_ID \
    --cloud-sql-backup-id=CLOUD_SQL_BACKUP_ID \
    --password=PASSWORD \
    --project=PROJECT_ID
```

### gcloud alloydb clusters promote

Adapted (not in the official docs): in this help text, the `promote` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alloydb clusters promote - promote an AlloyDB SECONDARY cluster in a
        given project and region

SYNOPSIS
    gcloud alloydb clusters promote CLUSTER --region=REGION [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Promote an AlloyDB SECONDARY cluster in a given project and region.

EXAMPLES
    To promote a cluster, run:

        $ gcloud alloydb clusters promote CLUSTER_ID --region=us-central1 \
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

        $ gcloud alpha alloydb clusters promote

        $ gcloud beta alloydb clusters promote
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alloydb clusters create` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters create` | `--password=PASSWORD` | REQUIRED FLAGS | Initial postgres user password to set up during cluster creation. |
| `gcloud alloydb clusters create` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters create` | `--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME` | OPTIONAL FLAGS | Name of the allocated IP range for the private IP AlloyDB cluster, for example: "google-managed-services-default". |
| `gcloud alloydb clusters create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters create` | `--backupdr-backup-plan=BACKUPDR_BACKUP_PLAN` | OPTIONAL FLAGS | The resource name of the BackupDR backup plan to associate with the cluster. |
| `gcloud alloydb clusters create` | `--database-version=DATABASE_VERSION` | OPTIONAL FLAGS | Database version of the cluster. |
| `gcloud alloydb clusters create` | `--[no-]enable-dataplex-integration` | OPTIONAL FLAGS | Enable or disable Dataplex integration for this cluster (Enabled by default). |
| `gcloud alloydb clusters create` | `--enable-private-service-connect` | OPTIONAL FLAGS | Enable Private Service Connect (PSC) connectivity for the cluster. |
| `gcloud alloydb clusters create` | `--network=NETWORK` | OPTIONAL FLAGS | Network in the current project that the instance will be part of. |
| `gcloud alloydb clusters create` | `--subscription-type=SUBSCRIPTION_TYPE` | OPTIONAL FLAGS | Subscription type of the cluster. |
| `gcloud alloydb clusters create` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud alloydb clusters create` | `--continuous-backup-recovery-window-days=RECOVERY_PERIOD` | OPTIONAL FLAGS | Recovery window of the log files and backups saved to support Continuous Backups. |
| `gcloud alloydb clusters create` | `--enable-continuous-backup` | OPTIONAL FLAGS | Enables Continuous Backups on the cluster. |
| `gcloud alloydb clusters create` | `--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters create` | `--continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters create` | `--continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters create` | `--continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters create` | `--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period ends, that is 2020-11-01 or 11-01 for recurring. |
| `gcloud alloydb clusters create` | `--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period begins, that is 2020-11-01 or 11-01 for recurring. |
| `gcloud alloydb clusters create` | `--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME` | OPTIONAL FLAGS | Time when the deny maintenance period starts and ends, for example 05:00, in UTC time zone. |
| `gcloud alloydb clusters create` | `--disable-automated-backup` | OPTIONAL FLAGS | Disables automated backups on the cluster. |
| `gcloud alloydb clusters create` | `--automated-backup-days-of-week=[DAYS_OF_WEEK,...]` | OPTIONAL FLAGS | Comma-separated list of days of the week to perform a backup. |
| `gcloud alloydb clusters create` | `--automated-backup-start-times=[START_TIMES,...]` | OPTIONAL FLAGS | Comma-separated list of times during the day to start a backup. |
| `gcloud alloydb clusters create` | `--automated-backup-window=TIMEOUT_PERIOD` | OPTIONAL FLAGS | Length of the time window beginning at start time during which a backup can be taken. |
| `gcloud alloydb clusters create` | `--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters create` | `--automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters create` | `--automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters create` | `--automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters create` | `--automated-backup-retention-count=RETENTION_COUNT` | OPTIONAL FLAGS | Number of most recent successful backups retained. |
| `gcloud alloydb clusters create` | `--automated-backup-retention-period=RETENTION_PERIOD` | OPTIONAL FLAGS | Retention period of the backup relative to creation time. |
| `gcloud alloydb clusters create` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters create` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters create` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters create` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters create` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | OPTIONAL FLAGS | Day of week for maintenance window, in UTC time zone. |
| `gcloud alloydb clusters create` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | OPTIONAL FLAGS | Hour of day for maintenance window, in UTC time zone. |
| `gcloud alloydb clusters create-secondary` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters create-secondary` | `--primary-cluster=PRIMARY_CLUSTER` | REQUIRED FLAGS | AlloyDB primary cluster ID |
| `gcloud alloydb clusters create-secondary` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters create-secondary` | `--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME` | OPTIONAL FLAGS | Name of the allocated IP range for the private IP AlloyDB cluster, for example: "google-managed-services-default". |
| `gcloud alloydb clusters create-secondary` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters create-secondary` | `--[no-]enable-dataplex-integration` | OPTIONAL FLAGS | Enable or disable Dataplex integration for this cluster (Enabled by default). |
| `gcloud alloydb clusters create-secondary` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-days-of-week=[DAYS_OF_WEEK,...]` | OPTIONAL FLAGS | Comma-separated list of days of the week to perform a backup. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-start-times=[START_TIMES,...]` | OPTIONAL FLAGS | Comma-separated list of times during the day to start a backup. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-window=TIMEOUT_PERIOD` | OPTIONAL FLAGS | The length of the time window beginning at start time during which a backup can be taken. |
| `gcloud alloydb clusters create-secondary` | `--enable-automated-backup` | OPTIONAL FLAGS | Enables Automated Backups on the cluster. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-retention-count=RETENTION_COUNT` | OPTIONAL FLAGS | Number of most recent successful backups retained. |
| `gcloud alloydb clusters create-secondary` | `--automated-backup-retention-period=RETENTION_PERIOD` | OPTIONAL FLAGS | Retention period of the backup relative to creation time. |
| `gcloud alloydb clusters create-secondary` | `--continuous-backup-recovery-window-days=RECOVERY_PERIOD` | OPTIONAL FLAGS | Recovery window of the log files and backups saved to support Continuous Backups. |
| `gcloud alloydb clusters create-secondary` | `--enable-continuous-backup` | OPTIONAL FLAGS | Enables Continuous Backups on the cluster. |
| `gcloud alloydb clusters create-secondary` | `--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters create-secondary` | `--continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters create-secondary` | `--continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters create-secondary` | `--continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters create-secondary` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters create-secondary` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters create-secondary` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters create-secondary` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters delete` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters delete` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters delete` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters delete` | `--force` | OPTIONAL FLAGS | Default value is false. |
| `gcloud alloydb clusters describe` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters describe` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters export` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters export` | `--database=DATABASE` | REQUIRED FLAGS | Database name. |
| `gcloud alloydb clusters export` | `--gcs-uri=GCS_URI` | REQUIRED FLAGS | Path to the Google Cloud Storage file to which export has to be done. |
| `gcloud alloydb clusters export` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters export` | `--csv` | REQUIRED FLAGS | Specifies destination file type. |
| `gcloud alloydb clusters export` | `--select-query=SELECT_QUERY` | REQUIRED FLAGS | Select query to be used for export. |
| `gcloud alloydb clusters export` | `--escape-character=ESCAPE_CHARACTER` | REQUIRED FLAGS | Escape character to be used for export. |
| `gcloud alloydb clusters export` | `--field-delimiter=FIELD_DELIMITER` | REQUIRED FLAGS | Field delimiter to be used for export. |
| `gcloud alloydb clusters export` | `--quote-character=QUOTE_CHARACTER` | REQUIRED FLAGS | Quote character to be used for export. |
| `gcloud alloydb clusters export` | `--sql` | REQUIRED FLAGS | Specifies destination file type. |
| `gcloud alloydb clusters export` | `--schema-only` | REQUIRED FLAGS | Export only schema of the database. |
| `gcloud alloydb clusters export` | `--tables=TABLES` | REQUIRED FLAGS | Comma-separated list of table names which need to be exported. |
| `gcloud alloydb clusters export` | `--clean-target-objects` | REQUIRED FLAGS | If true, output commands to DROP all the dumped database objects prior to outputting the commands for creating them. |
| `gcloud alloydb clusters export` | `--if-exist-target-objects` | REQUIRED FLAGS | If true, use DROP ... IF EXISTS commands to check for the object's existence before dropping it in clean_target_objects mode. |
| `gcloud alloydb clusters export` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters import` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters import` | `--gcs-uri=GCS_URI` | REQUIRED FLAGS | Path to the Google Cloud Storage file from which import has to be done. |
| `gcloud alloydb clusters import` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters import` | `--sql` | REQUIRED FLAGS | Specify source file type. |
| `gcloud alloydb clusters import` | `--csv` | REQUIRED FLAGS | Specify source file type. |
| `gcloud alloydb clusters import` | `--table=TABLE` | REQUIRED FLAGS | Table name to which the data has to be imported. |
| `gcloud alloydb clusters import` | `--columns=COLUMNS` | REQUIRED FLAGS | Comma-separated list of column names to be used for import. |
| `gcloud alloydb clusters import` | `--escape-character=ESCAPE_CHARACTER` | REQUIRED FLAGS | Escape character in the source file. |
| `gcloud alloydb clusters import` | `--field-delimiter=FIELD_DELIMITER` | REQUIRED FLAGS | Field delimiter in the source file. |
| `gcloud alloydb clusters import` | `--quote-character=QUOTE_CHARACTER` | REQUIRED FLAGS | Quote character in the source file. |
| `gcloud alloydb clusters import` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters import` | `--database=DATABASE` | OPTIONAL FLAGS | Database name. |
| `gcloud alloydb clusters import` | `--user=USER` | OPTIONAL FLAGS | Database user for the import. |
| `gcloud alloydb clusters list` | `--region=REGION` | FLAGS | Regional location (e.g. asia-east1, us-east1). Default: "-". |
| `gcloud alloydb clusters list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alloydb clusters list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alloydb clusters list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alloydb clusters list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alloydb clusters list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alloydb clusters migrate-cloud-sql` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters migrate-cloud-sql` | `--cloud-sql-backup-id=CLOUD_SQL_BACKUP_ID` | REQUIRED FLAGS | CloudSQL backup ID to migrate from. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--cloud-sql-instance-id=CLOUD_SQL_INSTANCE_ID` | REQUIRED FLAGS | CloudSQL instance ID to migrate from. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--cloud-sql-project-id=CLOUD_SQL_PROJECT_ID` | REQUIRED FLAGS | CloudSQL project to migrate from. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--password=PASSWORD` | REQUIRED FLAGS | Initial postgres user password to set up during cluster creation. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters migrate-cloud-sql` | `--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME` | OPTIONAL FLAGS | Name of the allocated IP range for the private IP AlloyDB cluster, for example: "google-managed-services-default". |
| `gcloud alloydb clusters migrate-cloud-sql` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--database-version=DATABASE_VERSION` | OPTIONAL FLAGS | Database version of the cluster. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--[no-]enable-dataplex-integration` | OPTIONAL FLAGS | Enable or disable Dataplex integration for this cluster (Enabled by default). |
| `gcloud alloydb clusters migrate-cloud-sql` | `--enable-private-service-connect` | OPTIONAL FLAGS | Enable Private Service Connect (PSC) connectivity for the cluster. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--network=NETWORK` | OPTIONAL FLAGS | Network in the current project that the instance will be part of. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--subscription-type=SUBSCRIPTION_TYPE` | OPTIONAL FLAGS | Subscription type of the cluster. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--tags=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of tags KEY=VALUE pairs to bind. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--continuous-backup-recovery-window-days=RECOVERY_PERIOD` | OPTIONAL FLAGS | Recovery window of the log files and backups saved to support Continuous Backups. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--enable-continuous-backup` | OPTIONAL FLAGS | Enables Continuous Backups on the cluster. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--continuous-backup-encryption-key=CONTINUOUS_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--continuous-backup-encryption-key-keyring=CONTINUOUS_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--continuous-backup-encryption-key-location=CONTINUOUS_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--continuous-backup-encryption-key-project=CONTINUOUS_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period ends, that is 2020-11-01 or 11-01 for recurring. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period begins, that is 2020-11-01 or 11-01 for recurring. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME` | OPTIONAL FLAGS | Time when the deny maintenance period starts and ends, for example 05:00, in UTC time zone. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--disable-automated-backup` | OPTIONAL FLAGS | Disables automated backups on the cluster. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-days-of-week=[DAYS_OF_WEEK,...]` | OPTIONAL FLAGS | Comma-separated list of days of the week to perform a backup. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-start-times=[START_TIMES,...]` | OPTIONAL FLAGS | Comma-separated list of times during the day to start a backup. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-window=TIMEOUT_PERIOD` | OPTIONAL FLAGS | Length of the time window beginning at start time during which a backup can be taken. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-encryption-key=AUTOMATED_BACKUP_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-encryption-key-keyring=AUTOMATED_BACKUP_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-encryption-key-location=AUTOMATED_BACKUP_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-encryption-key-project=AUTOMATED_BACKUP_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-retention-count=RETENTION_COUNT` | OPTIONAL FLAGS | Number of most recent successful backups retained. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--automated-backup-retention-period=RETENTION_PERIOD` | OPTIONAL FLAGS | Retention period of the backup relative to creation time. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--kms-key=KMS_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--kms-keyring=KMS_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--kms-location=KMS_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--kms-project=KMS_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | OPTIONAL FLAGS | Day of week for maintenance window, in UTC time zone. |
| `gcloud alloydb clusters migrate-cloud-sql` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | OPTIONAL FLAGS | Hour of day for maintenance window, in UTC time zone. |
| `gcloud alloydb clusters promote` | `CLUSTER` | POSITIONAL ARGUMENTS | AlloyDB cluster ID |
| `gcloud alloydb clusters promote` | `--region=REGION` | REQUIRED FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud alloydb clusters promote` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `create-secondary` / `delete` / `export` / `import` / `migrate-cloud-sql` / `promote` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLOUD_SQL_BACKUP_ID`, `CLOUD_SQL_INSTANCE_ID`, `CLOUD_SQL_PROJECT_ID`, `CLUSTER_ID`, `PRIMARY_CLUSTER_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Corrected from the official docs: the value examples in the `--network` flag descriptions name a fixed project (such as `fake-project`) and fixed numeric IDs in full resource names; this page writes the placeholders `PROJECT_ID` there (Adapted). Replace them with your values.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (applied to both the help text above, where marked Adapted, and the runnable form): the `import` example ends with a stray double quote after `--user=my-user`, which opens a quoted string that is never closed (the shell waits for more input); the runnable form removes it.
- Corrected from the official docs (applied to both the help text above, where marked Adapted, and the runnable form): the `migrate-cloud-sql` example passes `--cloud-sql-backup-id=my-cloud-sql-backup-id`, but gcloud 593.0.0 parses the flag as an integer ("invalid int value"), and it omits `--password`, which the SYNOPSIS and REQUIRED FLAGS list as required ("argument --password: Must be specified"); the runnable form keeps the placeholder `CLOUD_SQL_BACKUP_ID` (replace it with the numeric ID of the Cloud SQL backup, such as `1234567890`) and `--password=PASSWORD` (the initial `postgres` user password).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alloydb/clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

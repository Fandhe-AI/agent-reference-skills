---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/backups
---

# gcloud sql backups

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql backups create

```text
NAME
    gcloud sql backups create - creates a backup of a Cloud SQL instance

SYNOPSIS
    gcloud sql backups create --instance=INSTANCE, -i INSTANCE [--async]
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Creates a backup of a Cloud SQL instance.

REQUIRED FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A friendly description of the backup.

     --location=LOCATION
        Choose where to store your backup. Backups are stored in the closest
        multi-region location to you by default. Only customize if needed.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql backups create

        $ gcloud beta sql backups create
```

### gcloud sql backups delete

```text
NAME
    gcloud sql backups delete - delete a backup of a Cloud SQL instance

SYNOPSIS
    gcloud sql backups delete ID [--async] [--instance=INSTANCE, -i INSTANCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a backup of a Cloud SQL instance.

POSITIONAL ARGUMENTS
     ID
        The ID of the backup run. To find the ID, run the following command: $
        gcloud sql backups list -i {instance}.Or, the NAME of the backup. To
        find the NAME, run the following command: $ gcloud sql backups list
        --filter=instance:{instance}

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql backups delete

        $ gcloud beta sql backups delete
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud sql backups delete ID_ID \
    --project=PROJECT_ID
```

### gcloud sql backups describe

```text
NAME
    gcloud sql backups describe - retrieves information about a backup

SYNOPSIS
    gcloud sql backups describe ID [--instance=INSTANCE, -i INSTANCE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Retrieves information about a backup.

POSITIONAL ARGUMENTS
     ID
        The ID of the backup run. To find the ID, run the following command: $
        gcloud sql backups list -i {instance}.Or, the NAME of the backup. To
        find the NAME, run the following command: $ gcloud sql backups list
        --filter=instance:{instance}

FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql backups describe

        $ gcloud beta sql backups describe
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud sql backups describe ID_ID \
    --project=PROJECT_ID
```

### gcloud sql backups list

```text
NAME
    gcloud sql backups list - lists all backups associated with the project or
        a given instance

SYNOPSIS
    gcloud sql backups list [--instance=INSTANCE, -i INSTANCE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists all backups associated with the project or a given Cloud SQL instance
    and configuration in the reverse chronological order of the enqueued time.

FLAGS
     --instance=INSTANCE, -i INSTANCE
        Cloud SQL instance ID or "-" for all instances.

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

        $ gcloud alpha sql backups list

        $ gcloud beta sql backups list
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`.

```bash
gcloud sql backups list \
    --project=PROJECT_ID
```

### gcloud sql backups patch

```text
NAME
    gcloud sql backups patch - update the Final backup of a Cloud SQL project

SYNOPSIS
    gcloud sql backups patch NAME
        (--backup-description=BACKUP_DESCRIPTION --expiry-time=EXPIRY_TIME
          | --ttl-days=TTL_DAYS) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update the Final backup of a Cloud SQL project.

POSITIONAL ARGUMENTS
     NAME
        The NAME of the backup. To find the NAME, run the following command: $
        gcloud sql backups list --filter=type:FINAL instance:{instance}.

REQUIRED FLAGS
     At least one of these must be specified:

       --backup-description=BACKUP_DESCRIPTION
          Provides description for the backup going to be taken.

       At most one of these can be specified:

         --expiry-time=EXPIRY_TIME
            Specifies when the final backup expires. The Maximum time allowed
            is 365 days from now. Format: YYYY-MM-DDTHH:MM:SS. Provide either
            ttl-days or expiry-time.

         --ttl-days=TTL_DAYS
            Specifies the number of days to retain the final backup. The valid
            range is between 1 and 365. The Default value is 30 days. Provide
            either ttl-days or expiry-time.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql backups patch

        $ gcloud beta sql backups patch
```

### gcloud sql backups restore

Adapted (not in the official docs): in this help text, the example in the `--network` description names the project and the existing resources with placeholders (`PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql backups restore - restores a backup of a Cloud SQL instance

SYNOPSIS
    gcloud sql backups restore ID --restore-instance=RESTORE_INSTANCE
        [--activation-policy=ACTIVATION_POLICY]
        [--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]]
        [--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN]
        [--active-directory-mode=ACTIVE_DIRECTORY_MODE]
        [--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT]
        [--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY]
        [--[no-]assign-ip] [--async] [--audit-bucket-path=AUDIT_BUCKET_PATH]
        [--audit-retention-interval=AUDIT_RETENTION_INTERVAL]
        [--audit-upload-interval=AUDIT_UPLOAD_INTERVAL]
        [--authorized-networks=NETWORK,[NETWORK,...]]
        [--availability-type=AVAILABILITY_TYPE] [--no-backup]
        [--backup-instance=BACKUP_INSTANCE] [--backup-location=BACKUP_LOCATION]
        [--backup-project=BACKUP_PROJECT]
        [--backup-start-time=BACKUP_START_TIME] [--clear-active-directory]
        [--clear-active-directory-dns-servers]
        [--clear-disk-encryption=CLEAR_DISK_ENCRYPTION] [--clear-network]
        [--collation=COLLATION] [--connector-enforcement=CONNECTOR_ENFORCEMENT]
        [--cpu=CPU] [--database-version=DATABASE_VERSION]
        [--[no-]deletion-protection]
        [--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE]
        [--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE]
        [--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [--edition=EDITION] [--enable-bin-log] [--enable-google-private-path]
        [--enable-point-in-time-recovery] [--[no-]final-backup]
        [--final-backup-retention-days=FINAL_BACKUP_RETENTION_DAYS]
        [--insights-config-enhanced-query-insights-enabled]
        [--insights-config-query-insights-enabled]
        [--insights-config-query-plans-per-minute=INSIGHTS_CONFIG_QUERY_PLANS_PER_MINUTE]
        [--insights-config-query-string-length=INSIGHTS_CONFIG_QUERY_STRING_LENGTH]
        [--insights-config-record-application-tags]
        [--insights-config-record-client-address]
        [--maintenance-release-channel=MAINTENANCE_RELEASE_CHANNEL]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR] [--memory=MEMORY]
        [--network=NETWORK] [--require-ssl]
        [--retained-backups-count=RETAINED_BACKUPS_COUNT]
        [--retained-transaction-log-days=RETAINED_TRANSACTION_LOG_DAYS]
        [--ssl-mode=SSL_MODE] [--[no-]storage-auto-increase]
        [--storage-provisioned-iops=STORAGE_PROVISIONED_IOPS]
        [--storage-provisioned-throughput=STORAGE_PROVISIONED_THROUGHPUT]
        [--storage-size=STORAGE_SIZE] [--storage-type=STORAGE_TYPE]
        [--tier=TIER, -t TIER] [--time-zone=TIME_ZONE]
        [--timeout=TIMEOUT; default=3600]
        [--allowed-psc-projects=PROJECT,[PROJECT,...]
          --enable-private-service-connect]
        [--disk-encryption-key=DISK_ENCRYPTION_KEY
          : --disk-encryption-key-keyring=DISK_ENCRYPTION_KEY_KEYRING
          --disk-encryption-key-location=DISK_ENCRYPTION_KEY_LOCATION
          --disk-encryption-key-project=DISK_ENCRYPTION_KEY_PROJECT]
        [--region=REGION | --gce-zone=GCE_ZONE
          | --secondary-zone=SECONDARY_ZONE --zone=ZONE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    The command lets you restore to an existing instance using ID. To restore
    using a backupDR backup, use the backupDR ID. When backup Name is used to
    restore it lets you restore to an existing instance or a new instance. When
    restoring to new instance, optional flags can be used to customize the new
    instance.

POSITIONAL ARGUMENTS
     ID
        The ID of the backup run to restore from or the backup NAME for restore
        to existing/new instance. To find the NAME, run the following command:
        $ gcloud sql backups list --filter=instance:{instance}

REQUIRED FLAGS
     --restore-instance=RESTORE_INSTANCE
        The ID of the target Cloud SQL instance that the backup is restored to.

OPTIONAL FLAGS
     --activation-policy=ACTIVATION_POLICY
        Activation policy for this instance. This specifies when the instance
        should be activated and is applicable only when the instance state is
        RUNNABLE. The default is always. More information on activation
        policies can be found here:
        https://cloud.google.com/sql/docs/mysql/start-stop-restart-instance#activation_policy.
        ACTIVATION_POLICY must be one of: always, never.

     --active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]
        A comma-separated list of the DNS servers to be used for Active
        Directory. Only available for SQL Server instances. E.g:
        10.0.0.1,10.0.0.2

     --active-directory-domain=ACTIVE_DIRECTORY_DOMAIN
        Managed Service for Microsoft Active Directory domain this instance is
        joined to. Only available for SQL Server instances.

     --active-directory-mode=ACTIVE_DIRECTORY_MODE
        Defines the Active Directory mode. Only available for SQL Server
        instances. ACTIVE_DIRECTORY_MODE must be one of:
        MANAGED_ACTIVE_DIRECTORY, CUSTOMER_MANAGED_ACTIVE_DIRECTORY.

     --active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT
        Defines the organizational unit to be used for Active Directory. Only
        available for SQL Server instances. E.g:
        OU=Cloud,DC=ad,DC=example,DC=com

     --active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY
        The secret manager key storing administrator credentials. Only
        available for SQL Server instances.

     --[no-]assign-ip
        Assign a public IP address to the instance. This is a public,
        externally available IPv4 address that you can use to connect to your
        instance when properly authorized. Use --assign-ip to enable and
        --no-assign-ip to disable.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --audit-bucket-path=AUDIT_BUCKET_PATH
        The location, as a Cloud Storage bucket, to which audit files are
        uploaded. The URI is in the form gs://bucketName/folderName. Only
        available for SQL Server instances.

     --audit-retention-interval=AUDIT_RETENTION_INTERVAL
        The number of days for audit log retention on disk, for example, 3dfor
        3 days. Only available for SQL Server instances.

     --audit-upload-interval=AUDIT_UPLOAD_INTERVAL
        How often to upload audit logs (audit files), for example, 30mfor 30
        minutes. Only available for SQL Server instances.

     --authorized-networks=NETWORK,[NETWORK,...]
        The list of external networks that are allowed to connect to the
        instance. Specified in CIDR notation, also known as 'slash' notation
        (e.g. 192.168.100.0/24).

     --availability-type=AVAILABILITY_TYPE
        Specifies level of availability. AVAILABILITY_TYPE must be one of:

         regional
            Provides high availability and is recommended for production
            instances; instance automatically fails over to another zone within
            your selected region.
         zonal
            Provides no failover capability. This is the default.

     --backup
        Enables daily backup. Enabled by default, use --no-backup to disable.

     --backup-instance=BACKUP_INSTANCE
        The ID of the instance that the backup was taken from. This argument
        must be specified when the backup instance is different from the
        restore instance. If it is not specified, the backup instance is
        considered the same as the restore instance. This flag is not supported
        when restore happens from backup name, only supported when restore
        happens from backup ID in timestamp format.

     --backup-location=BACKUP_LOCATION
        Choose where to store your backups. Backups are stored in the closest
        multi-region location to you by default. Only customize if needed.

     --backup-project=BACKUP_PROJECT
        The project of the instance to which the backup belongs. If it isn't
        specified, backup and restore instances are in the same project. This
        flag is not supported when restore happens from backup name, only
        supported when restore happens from backup ID in timestamp format.

     --backup-start-time=BACKUP_START_TIME
        Start time of daily backups, specified in the HH:MM format, in the UTC
        timezone.

     --clear-active-directory
        Clears the Active Directory configuration.

     --clear-active-directory-dns-servers
        Removes the list of DNS Servers from the Active Directory Config.

     --clear-disk-encryption=CLEAR_DISK_ENCRYPTION
        Disables CMEK in the restored instance.

     --clear-network
        Clears the network setting. This is useful to restore a backup to a
        different project or region where the original network configuration
        isn't available.

     --collation=COLLATION
        Cloud SQL server-level collation setting, which specifies the set of
        rules for comparing characters in a character set.

     --connector-enforcement=CONNECTOR_ENFORCEMENT
        Cloud SQL Connector enforcement mode. It determines how Cloud SQL
        Connectors are used in the connection. See the list of modes here
        (https://cloud.google.com/sql/docs/mysql/admin-api/rest/v1beta4/instances#connectorenforcement).
        CONNECTOR_ENFORCEMENT must be one of:

         CONNECTOR_ENFORCEMENT_UNSPECIFIED
            The requirement for Cloud SQL connectors is unknown.
         NOT_REQUIRED
            Does not require Cloud SQL connectors.
         REQUIRED
            Requires all connections to use Cloud SQL connectors, including the
            Cloud SQL Auth Proxy and Cloud SQL Java, Python, and Go connectors.
            Note: This disables all existing authorized networks.

     --cpu=CPU
        Whole number value indicating how many cores are desired in the
        machine. Both --cpu and --memory must be specified if a custom machine
        type is desired, and the --tier flag must be omitted.--cpu and --memory
        flags are not compatible with the Enterprise Plus edition. These flags
        should not be used when creating an Enterprise Plus edition, as the
        machine configuration is determined by the --tier flag instead.

     --database-version=DATABASE_VERSION
        The database engine type and versions. If left unspecified, no changes
        occur. See the list of database versions at
        https://cloud.google.com/sql/docs/mysql/admin-api/rest/v1beta4/SqlDatabaseVersion.
        Note for restore to new instance major version upgrades are not
        supported. Only minor version upgrades are allowed.

     --[no-]deletion-protection
        Enable deletion protection on a Cloud SQL instance. Use
        --deletion-protection to enable and --no-deletion-protection to
        disable.

     --deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE
        Date when the deny maintenance period ends, that is 2021-01-10.

     --deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE
        Date when the deny maintenance period begins, that is 2020-11-01.

     --deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME
        Time when the deny maintenance period starts or ends, that is 05:00:00.

     --edition=EDITION
        Specifies the edition of Cloud SQL instance. EDITION must be one of:
        enterprise, enterprise-plus.

     --enable-bin-log
        Allows for data recovery from a specific point in time, down to a
        fraction of a second. Must have automatic backups enabled to use. Make
        sure storage can support at least 7 days of logs.

     --enable-google-private-path
        Enable a private path for Google Cloud services. This flag specifies
        whether the instance is accessible to internal Google Cloud services
        such as BigQuery. This is only applicable to MySQL and PostgreSQL
        instances that don't use public IP. Currently, SQL Server isn't
        supported.

     --enable-point-in-time-recovery
        Allows for data recovery from a specific point in time, down to a
        fraction of a second, using write-ahead logs. Must have automatic
        backups enabled to use. Make sure storage can support at least 7 days
        of logs.

     --[no-]final-backup
        Enables the final backup to be taken at the time of instance deletion.
        Use --final-backup to enable and --no-final-backup to disable.

     --final-backup-retention-days=FINAL_BACKUP_RETENTION_DAYS
        Specifies number of days to retain final backup. The valid range is
        between 1 and 365. For instances managed by BackupDR, the valid range
        is between 1 day and 10 years (3653 days). Default value is 30 days.

     --insights-config-enhanced-query-insights-enabled
        Enable enhanced query insights for Enterprise Plus edition to provide
        more detailed query analytics.

     --insights-config-query-insights-enabled
        Enable query insights feature to provide query and query plan
        analytics.

     --insights-config-query-plans-per-minute=INSIGHTS_CONFIG_QUERY_PLANS_PER_MINUTE
        Number of query plans to sample every minute. Default value is 5.
        Allowed range: 0 to 20.

     --insights-config-query-string-length=INSIGHTS_CONFIG_QUERY_STRING_LENGTH
        Sets the default query length limit. For Cloud SQL Enterprise edition,
        the range is from 256 to 4500 (in bytes) and the default query length
        is 1024 bytes. For Cloud SQL Enterprise Plus edition, the range is from
        1024 to 100,000 (in bytes) and the default query length is 10,000
        bytes.

     --insights-config-record-application-tags
        Allow application tags to be recorded by the query insights feature.

     --insights-config-record-client-address
        Allow the client address to be recorded by the query insights feature.

     --maintenance-release-channel=MAINTENANCE_RELEASE_CHANNEL
        Which channel's updates to apply during the maintenance window. If not
        specified, Cloud SQL chooses the timing of updates to your instance.
        MAINTENANCE_RELEASE_CHANNEL must be one of:

         preview
            Preview updates release prior to production updates. You may wish
            to use the preview channel for dev/test applications so that you
            can preview their compatibility with your application prior to the
            production release.
         production
            Production updates are stable and recommended for applications in
            production.
         week5
            week5 updates release after the production updates. Use the week5
            channel to receive a 5 week advance notification about the upcoming
            maintenance, so you can prepare your application for the release.

     --maintenance-window-day=MAINTENANCE_WINDOW_DAY
        Day of week for maintenance window, in UTC time zone.
        MAINTENANCE_WINDOW_DAY must be one of: SUN, MON, TUE, WED, THU, FRI,
        SAT.

     --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR
        Hour of day for maintenance window, in UTC time zone.

     --memory=MEMORY
        Whole number value indicating how much memory is desired in the
        machine. A size unit should be provided (eg. 3072MiB or 9GiB) - if no
        units are specified, GiB is assumed. Both --cpu and --memory must be
        specified if a custom machine type is desired, and the --tier flag must
        be omitted. --cpu and --memory flags are not compatible with the
        Enterprise Plus edition. These flags should not be used when creating
        an Enterprise Plus edition, as the machine configuration is determined
        by the --tier flag instead.

     --network=NETWORK
        Network in the current project that the instance will be part of. To
        specify using a network with a shared VPC, use the full URL of the
        network. For an example host project, 'testproject', and shared
        network, 'testsharednetwork', this would use the form:
        --network=projects/PROJECT_ID/global/networks/testsharednetwork

     --require-ssl
        Specified if users connecting over IP must use SSL.

     --retained-backups-count=RETAINED_BACKUPS_COUNT
        How many backups to keep. The valid range is between 1 and 365. Default
        value is 7 for Enterprise edition instances. For Enterprise_Plus,
        default value is 15. Applicable only if --no-backups is not specified.

     --retained-transaction-log-days=RETAINED_TRANSACTION_LOG_DAYS
        How many days of transaction logs to keep. The valid range is between 1
        and 35. Only use this option when point-in-time recovery is enabled. If
        logs are stored on disk, storage size for transaction logs could
        increase when the number of days for log retention increases. For
        Enterprise, default and max retention values are 7 and 7 respectively.
        For Enterprise_Plus, default and max retention values are 14 and 35.

     --ssl-mode=SSL_MODE
        Set the SSL mode of the instance. SSL_MODE must be one of:

         ALLOW_UNENCRYPTED_AND_ENCRYPTED
            Allow non-SSL and SSL connections. For SSL connections, client
            certificate will not be verified.
         ENCRYPTED_ONLY
            Only allow connections encrypted with SSL/TLS.
         TRUSTED_CLIENT_CERTIFICATE_REQUIRED
            Only allow connections encrypted with SSL/TLS and with valid client
            certificates.

     --[no-]storage-auto-increase
        Storage size can be increased, but it cannot be decreased; storage
        increases are permanent for the life of the instance. With this setting
        enabled, a spike in storage requirements can result in permanently
        increased storage costs for your instance. However, if an instance runs
        out of available space, it can result in the instance going offline,
        dropping existing connections. This setting is enabled by default. Use
        --storage-auto-increase to enable and --no-storage-auto-increase to
        disable.

     --storage-provisioned-iops=STORAGE_PROVISIONED_IOPS
        Indicates how many IOPS to provision for the data disk. This sets the
        number of I/O operations per second that the disk can handle.

     --storage-provisioned-throughput=STORAGE_PROVISIONED_THROUGHPUT
        Indicates how much throughput to provision for the data disk. This sets
        the throughput in MB per second that the disk can handle.

     --storage-size=STORAGE_SIZE
        Amount of storage allocated to the instance. Must be an integer number
        of GB. The default is 10GB. Information on storage limits can be found
        here: https://cloud.google.com/sql/docs/quotas#storage_limits

     --storage-type=STORAGE_TYPE
        The storage type for the instance, determined by the selected machine
        type. STORAGE_TYPE must be one of: SSD, HDD, HYPERDISK_BALANCED.

     --tier=TIER, -t TIER
        Specifies the machine type for the instance. The usage of this flag
        depends on the selected --edition.

        Enterprise Edition: Use --tier for shared-core instances (e.g.,
        db-f1-micro, db-g1-small). For dedicated-core instances, do not use
        --tier; instead, customize your instance by specifying its CPU and
        memory with the --cpu and --memory flags.

        Enterprise Plus Edition: --tier is required to specify the predefined
        machine type. The --cpu and --memory flags are not supported for
        Enterprise Plus. Examples include db-perf-optimized-N-2 (N2 series) or
        db-c4a-highmem-2 (C4A series).

        For a detailed list of available machine types and series, refer to the
        documentation for your database engine:

        * MySQL:
          https://cloud.google.com/sql/docs/mysql/machine-series-overview
        * PostgreSQL:
          https://cloud.google.com/sql/docs/postgres/machine-series-overview
        * SQL Server:
          https://cloud.google.com/sql/docs/sqlserver/machine-series-overview

        Learn more about how machine types, CPU, and memory affect pricing:
        https://cloud.google.com/sql/pricing

     --time-zone=TIME_ZONE
        Set a non-default time zone. Only available for SQL Server instances.

     --timeout=TIMEOUT; default=3600
        Time to synchronously wait for the operation to complete, after which
        the operation continues asynchronously. Ignored if --async flag is
        specified. By default, set to 3600s. To wait indefinitely, set to
        unlimited.

     --allowed-psc-projects=PROJECT,[PROJECT,...]
        A comma-separated list of projects. Each project in this list might be
        represented by a project number (numeric) or by a project ID
        (alphanumeric). This allows Private Service Connect connections to be
        established from specified consumer projects.

     --enable-private-service-connect
        Enable connecting to the Cloud SQL instance with Private Service
        Connect.

     Key resource - The Cloud KMS (Key Management Service) cryptokey that will
     be used to protect the instance. The 'Compute Engine Service Agent'
     service account must hold permission 'Cloud KMS CryptoKey
     Encrypter/Decrypter'. The arguments in this group can be used to specify
     the attributes of this resource.

     --disk-encryption-key=DISK_ENCRYPTION_KEY
        ID of the key or fully qualified identifier for the key.

        To set the kms-key attribute:
        * provide the argument --disk-encryption-key on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --disk-encryption-key-keyring=DISK_ENCRYPTION_KEY_KEYRING
        The KMS keyring of the key.

        To set the kms-keyring attribute:
        * provide the argument --disk-encryption-key on the command line with
          a fully specified name;
        * provide the argument --disk-encryption-key-keyring on the command
          line.

     --disk-encryption-key-location=DISK_ENCRYPTION_KEY_LOCATION
        The Google Cloud location for the key.

        To set the kms-location attribute:
        * provide the argument --disk-encryption-key on the command line with
          a fully specified name;
        * provide the argument --disk-encryption-key-location on the command
          line.

     --disk-encryption-key-project=DISK_ENCRYPTION_KEY_PROJECT
        The Google Cloud project for the key.

        To set the kms-project attribute:
        * provide the argument --disk-encryption-key on the command line with
          a fully specified name;
        * provide the argument --disk-encryption-key-project on the command
          line;
        * set the property core/project.

     At most one of these can be specified:

       --region=REGION
          Regional location (e.g. asia-east1, us-east1). See the full list of
          regions at https://cloud.google.com/sql/docs/instance-locations.

       Or at most one of these can be specified:

         --gce-zone=GCE_ZONE
            (DEPRECATED) Preferred Compute Engine zone (e.g. us-central1-a,
            us-central1-b, etc.).

            Flag --gce-zone is deprecated and will be removed by release
            255.0.0. Use --zone instead.

         Or at least one of these can be specified:

           --secondary-zone=SECONDARY_ZONE
              Preferred secondary Compute Engine zone (e.g. us-central1-a,
              us-central1-b, etc.).

           --zone=ZONE
              Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b,
              etc.).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql backups restore

        $ gcloud beta sql backups restore
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud sql backups restore ID_ID \
    --restore-instance=RESTORE_INSTANCE \
    --project=PROJECT_ID
```

### gcloud beta sql backups create

```text
NAME
    gcloud beta sql backups create - creates a backup of a Cloud SQL instance

SYNOPSIS
    gcloud beta sql backups create --instance=INSTANCE, -i INSTANCE [--async]
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql backups delete

```text
NAME
    gcloud beta sql backups delete - delete a backup of a Cloud SQL instance

SYNOPSIS
    gcloud beta sql backups delete ID [--async]
        [--instance=INSTANCE, -i INSTANCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql backups describe

```text
NAME
    gcloud beta sql backups describe - retrieves information about a backup

SYNOPSIS
    gcloud beta sql backups describe ID [--instance=INSTANCE, -i INSTANCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql backups list

```text
NAME
    gcloud beta sql backups list - lists all backups associated with the
        project or a given instance

SYNOPSIS
    gcloud beta sql backups list [--instance=INSTANCE, -i INSTANCE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql backups patch

```text
NAME
    gcloud beta sql backups patch - update the Final backup of a Cloud SQL
        project

SYNOPSIS
    gcloud beta sql backups patch NAME
        (--backup-description=BACKUP_DESCRIPTION --expiry-time=EXPIRY_TIME
          | --ttl-days=TTL_DAYS) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta sql backups restore

```text
NAME
    gcloud beta sql backups restore - restores a backup of a Cloud SQL instance

SYNOPSIS
    gcloud beta sql backups restore ID --restore-instance=RESTORE_INSTANCE
        [--activation-policy=ACTIVATION_POLICY]
        [--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]]
        [--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN]
        [--active-directory-mode=ACTIVE_DIRECTORY_MODE]
        [--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT]
        [--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY]
        [--[no-]assign-ip] [--async] [--audit-bucket-path=AUDIT_BUCKET_PATH]
        [--audit-retention-interval=AUDIT_RETENTION_INTERVAL]
        [--audit-upload-interval=AUDIT_UPLOAD_INTERVAL]
        [--authorized-networks=NETWORK,[NETWORK,...]]
        [--availability-type=AVAILABILITY_TYPE] [--no-backup]
        [--backup-instance=BACKUP_INSTANCE] [--backup-location=BACKUP_LOCATION]
        [--backup-project=BACKUP_PROJECT]
        [--backup-start-time=BACKUP_START_TIME] [--clear-active-directory]
        [--clear-active-directory-dns-servers]
        [--clear-disk-encryption=CLEAR_DISK_ENCRYPTION] [--clear-network]
        [--collation=COLLATION] [--connector-enforcement=CONNECTOR_ENFORCEMENT]
        [--cpu=CPU] [--database-version=DATABASE_VERSION]
        [--[no-]deletion-protection]
        [--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE]
        [--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE]
        [--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [--edition=EDITION] [--enable-bin-log] [--enable-google-private-path]
        [--enable-point-in-time-recovery] [--[no-]final-backup]
        [--final-backup-retention-days=FINAL_BACKUP_RETENTION_DAYS]
        [--insights-config-enhanced-query-insights-enabled]
        [--insights-config-query-insights-enabled]
        [--insights-config-query-plans-per-minute=INSIGHTS_CONFIG_QUERY_PLANS_PER_MINUTE]
        [--insights-config-query-string-length=INSIGHTS_CONFIG_QUERY_STRING_LENGTH]
        [--insights-config-record-application-tags]
        [--insights-config-record-client-address]
        [--maintenance-release-channel=MAINTENANCE_RELEASE_CHANNEL]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR] [--memory=MEMORY]
        [--network=NETWORK] [--require-ssl]
        [--retained-backups-count=RETAINED_BACKUPS_COUNT]
        [--retained-transaction-log-days=RETAINED_TRANSACTION_LOG_DAYS]
        [--ssl-mode=SSL_MODE] [--[no-]storage-auto-increase]
        [--storage-provisioned-iops=STORAGE_PROVISIONED_IOPS]
        [--storage-provisioned-throughput=STORAGE_PROVISIONED_THROUGHPUT]
        [--storage-size=STORAGE_SIZE] [--storage-type=STORAGE_TYPE]
        [--tier=TIER, -t TIER] [--time-zone=TIME_ZONE]
        [--timeout=TIMEOUT; default=3600]
        [--allowed-psc-projects=PROJECT,[PROJECT,...]
          --enable-private-service-connect]
        [--disk-encryption-key=DISK_ENCRYPTION_KEY
          : --disk-encryption-key-keyring=DISK_ENCRYPTION_KEY_KEYRING
          --disk-encryption-key-location=DISK_ENCRYPTION_KEY_LOCATION
          --disk-encryption-key-project=DISK_ENCRYPTION_KEY_PROJECT]
        [--region=REGION | --gce-zone=GCE_ZONE
          | --secondary-zone=SECONDARY_ZONE --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql backups create

```text
NAME
    gcloud alpha sql backups create - creates a backup of a Cloud SQL instance

SYNOPSIS
    gcloud alpha sql backups create --instance=INSTANCE, -i INSTANCE [--async]
        [--description=DESCRIPTION] [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql backups delete

```text
NAME
    gcloud alpha sql backups delete - delete a backup of a Cloud SQL instance

SYNOPSIS
    gcloud alpha sql backups delete ID [--async]
        [--instance=INSTANCE, -i INSTANCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql backups describe

```text
NAME
    gcloud alpha sql backups describe - retrieves information about a backup

SYNOPSIS
    gcloud alpha sql backups describe ID [--instance=INSTANCE, -i INSTANCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql backups list

```text
NAME
    gcloud alpha sql backups list - lists all backups associated with the
        project or a given instance

SYNOPSIS
    gcloud alpha sql backups list [--instance=INSTANCE, -i INSTANCE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql backups patch

```text
NAME
    gcloud alpha sql backups patch - update the Final backup of a Cloud SQL
        project

SYNOPSIS
    gcloud alpha sql backups patch NAME
        (--backup-description=BACKUP_DESCRIPTION --expiry-time=EXPIRY_TIME
          | --ttl-days=TTL_DAYS) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql backups restore

```text
NAME
    gcloud alpha sql backups restore - restores a backup of a Cloud SQL
        instance

SYNOPSIS
    gcloud alpha sql backups restore ID --restore-instance=RESTORE_INSTANCE
        [--activation-policy=ACTIVATION_POLICY]
        [--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]]
        [--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN]
        [--active-directory-mode=ACTIVE_DIRECTORY_MODE]
        [--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT]
        [--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY]
        [--[no-]assign-ip] [--async] [--audit-bucket-path=AUDIT_BUCKET_PATH]
        [--audit-retention-interval=AUDIT_RETENTION_INTERVAL]
        [--audit-upload-interval=AUDIT_UPLOAD_INTERVAL]
        [--authorized-networks=NETWORK,[NETWORK,...]]
        [--availability-type=AVAILABILITY_TYPE] [--no-backup]
        [--backup-instance=BACKUP_INSTANCE] [--backup-location=BACKUP_LOCATION]
        [--backup-project=BACKUP_PROJECT]
        [--backup-start-time=BACKUP_START_TIME] [--clear-active-directory]
        [--clear-active-directory-dns-servers]
        [--clear-disk-encryption=CLEAR_DISK_ENCRYPTION] [--clear-network]
        [--collation=COLLATION] [--connector-enforcement=CONNECTOR_ENFORCEMENT]
        [--cpu=CPU] [--database-version=DATABASE_VERSION]
        [--[no-]deletion-protection]
        [--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE]
        [--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE]
        [--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME]
        [--edition=EDITION] [--enable-bin-log] [--enable-google-private-path]
        [--enable-point-in-time-recovery] [--[no-]final-backup]
        [--final-backup-retention-days=FINAL_BACKUP_RETENTION_DAYS]
        [--insights-config-enhanced-query-insights-enabled]
        [--insights-config-query-insights-enabled]
        [--insights-config-query-plans-per-minute=INSIGHTS_CONFIG_QUERY_PLANS_PER_MINUTE]
        [--insights-config-query-string-length=INSIGHTS_CONFIG_QUERY_STRING_LENGTH]
        [--insights-config-record-application-tags]
        [--insights-config-record-client-address]
        [--maintenance-release-channel=MAINTENANCE_RELEASE_CHANNEL]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY]
        [--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR] [--memory=MEMORY]
        [--network=NETWORK] [--require-ssl]
        [--retained-backups-count=RETAINED_BACKUPS_COUNT]
        [--retained-transaction-log-days=RETAINED_TRANSACTION_LOG_DAYS]
        [--ssl-mode=SSL_MODE] [--[no-]storage-auto-increase]
        [--storage-provisioned-iops=STORAGE_PROVISIONED_IOPS]
        [--storage-provisioned-throughput=STORAGE_PROVISIONED_THROUGHPUT]
        [--storage-size=STORAGE_SIZE] [--storage-type=STORAGE_TYPE]
        [--tier=TIER, -t TIER] [--time-zone=TIME_ZONE]
        [--timeout=TIMEOUT; default=3600]
        [--allowed-psc-projects=PROJECT,[PROJECT,...]
          --enable-private-service-connect]
        [--disk-encryption-key=DISK_ENCRYPTION_KEY
          : --disk-encryption-key-keyring=DISK_ENCRYPTION_KEY_KEYRING
          --disk-encryption-key-location=DISK_ENCRYPTION_KEY_LOCATION
          --disk-encryption-key-project=DISK_ENCRYPTION_KEY_PROJECT]
        [--region=REGION | --gce-zone=GCE_ZONE
          | --secondary-zone=SECONDARY_ZONE --zone=ZONE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql backups create` | `--instance=INSTANCE, -i INSTANCE` | REQUIRED FLAGS | Cloud SQL instance ID. |
| `gcloud sql backups create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql backups create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A friendly description of the backup. |
| `gcloud sql backups create` | `--location=LOCATION` | OPTIONAL FLAGS | Choose where to store your backup. |
| `gcloud sql backups delete` | `ID` | POSITIONAL ARGUMENTS | The ID of the backup run. |
| `gcloud sql backups delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql backups delete` | `--instance=INSTANCE, -i INSTANCE` | FLAGS | Cloud SQL instance ID. |
| `gcloud sql backups describe` | `ID` | POSITIONAL ARGUMENTS | The ID of the backup run. |
| `gcloud sql backups describe` | `--instance=INSTANCE, -i INSTANCE` | FLAGS | Cloud SQL instance ID. |
| `gcloud sql backups list` | `--instance=INSTANCE, -i INSTANCE` | FLAGS | Cloud SQL instance ID or "-" for all instances. |
| `gcloud sql backups list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud sql backups list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud sql backups list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud sql backups list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud sql backups list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud sql backups patch` | `NAME` | POSITIONAL ARGUMENTS | The NAME of the backup. |
| `gcloud sql backups patch` | `--backup-description=BACKUP_DESCRIPTION` | REQUIRED FLAGS | Provides description for the backup going to be taken. |
| `gcloud sql backups patch` | `--expiry-time=EXPIRY_TIME` | REQUIRED FLAGS | Specifies when the final backup expires. |
| `gcloud sql backups patch` | `--ttl-days=TTL_DAYS` | REQUIRED FLAGS | Specifies the number of days to retain the final backup. |
| `gcloud sql backups restore` | `ID` | POSITIONAL ARGUMENTS | The ID of the backup run to restore from or the backup NAME for restore to existing/new instance. |
| `gcloud sql backups restore` | `--restore-instance=RESTORE_INSTANCE` | REQUIRED FLAGS | The ID of the target Cloud SQL instance that the backup is restored to. |
| `gcloud sql backups restore` | `--activation-policy=ACTIVATION_POLICY` | OPTIONAL FLAGS | Activation policy for this instance. |
| `gcloud sql backups restore` | `--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]` | OPTIONAL FLAGS | A comma-separated list of the DNS servers to be used for Active Directory. |
| `gcloud sql backups restore` | `--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN` | OPTIONAL FLAGS | Managed Service for Microsoft Active Directory domain this instance is joined to. |
| `gcloud sql backups restore` | `--active-directory-mode=ACTIVE_DIRECTORY_MODE` | OPTIONAL FLAGS | Defines the Active Directory mode. |
| `gcloud sql backups restore` | `--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT` | OPTIONAL FLAGS | Defines the organizational unit to be used for Active Directory. |
| `gcloud sql backups restore` | `--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY` | OPTIONAL FLAGS | The secret manager key storing administrator credentials. |
| `gcloud sql backups restore` | `--[no-]assign-ip` | OPTIONAL FLAGS | Assign a public IP address to the instance. |
| `gcloud sql backups restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql backups restore` | `--audit-bucket-path=AUDIT_BUCKET_PATH` | OPTIONAL FLAGS | The location, as a Cloud Storage bucket, to which audit files are uploaded. |
| `gcloud sql backups restore` | `--audit-retention-interval=AUDIT_RETENTION_INTERVAL` | OPTIONAL FLAGS | The number of days for audit log retention on disk, for example, 3dfor 3 days. |
| `gcloud sql backups restore` | `--audit-upload-interval=AUDIT_UPLOAD_INTERVAL` | OPTIONAL FLAGS | How often to upload audit logs (audit files), for example, 30mfor 30 minutes. |
| `gcloud sql backups restore` | `--authorized-networks=NETWORK,[NETWORK,...]` | OPTIONAL FLAGS | The list of external networks that are allowed to connect to the instance. |
| `gcloud sql backups restore` | `--availability-type=AVAILABILITY_TYPE` | OPTIONAL FLAGS | Specifies level of availability. |
| `gcloud sql backups restore` | `--backup` | OPTIONAL FLAGS | Enables daily backup. |
| `gcloud sql backups restore` | `--backup-instance=BACKUP_INSTANCE` | OPTIONAL FLAGS | The ID of the instance that the backup was taken from. |
| `gcloud sql backups restore` | `--backup-location=BACKUP_LOCATION` | OPTIONAL FLAGS | Choose where to store your backups. |
| `gcloud sql backups restore` | `--backup-project=BACKUP_PROJECT` | OPTIONAL FLAGS | The project of the instance to which the backup belongs. |
| `gcloud sql backups restore` | `--backup-start-time=BACKUP_START_TIME` | OPTIONAL FLAGS | Start time of daily backups, specified in the HH:MM format, in the UTC timezone. |
| `gcloud sql backups restore` | `--clear-active-directory` | OPTIONAL FLAGS | Clears the Active Directory configuration. |
| `gcloud sql backups restore` | `--clear-active-directory-dns-servers` | OPTIONAL FLAGS | Removes the list of DNS Servers from the Active Directory Config. |
| `gcloud sql backups restore` | `--clear-disk-encryption=CLEAR_DISK_ENCRYPTION` | OPTIONAL FLAGS | Disables CMEK in the restored instance. |
| `gcloud sql backups restore` | `--clear-network` | OPTIONAL FLAGS | Clears the network setting. |
| `gcloud sql backups restore` | `--collation=COLLATION` | OPTIONAL FLAGS | Cloud SQL server-level collation setting, which specifies the set of rules for comparing characters in a character set. |
| `gcloud sql backups restore` | `--connector-enforcement=CONNECTOR_ENFORCEMENT` | OPTIONAL FLAGS | Cloud SQL Connector enforcement mode. |
| `gcloud sql backups restore` | `--cpu=CPU` | OPTIONAL FLAGS | Whole number value indicating how many cores are desired in the machine. |
| `gcloud sql backups restore` | `--database-version=DATABASE_VERSION` | OPTIONAL FLAGS | The database engine type and versions. |
| `gcloud sql backups restore` | `--[no-]deletion-protection` | OPTIONAL FLAGS | Enable deletion protection on a Cloud SQL instance. |
| `gcloud sql backups restore` | `--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period ends, that is 2021-01-10. |
| `gcloud sql backups restore` | `--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE` | OPTIONAL FLAGS | Date when the deny maintenance period begins, that is 2020-11-01. |
| `gcloud sql backups restore` | `--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME` | OPTIONAL FLAGS | Time when the deny maintenance period starts or ends, that is 05:00:00. |
| `gcloud sql backups restore` | `--edition=EDITION` | OPTIONAL FLAGS | Specifies the edition of Cloud SQL instance. |
| `gcloud sql backups restore` | `--enable-bin-log` | OPTIONAL FLAGS | Allows for data recovery from a specific point in time, down to a fraction of a second. |
| `gcloud sql backups restore` | `--enable-google-private-path` | OPTIONAL FLAGS | Enable a private path for Google Cloud services. |
| `gcloud sql backups restore` | `--enable-point-in-time-recovery` | OPTIONAL FLAGS | Allows for data recovery from a specific point in time, down to a fraction of a second, using write-ahead logs. |
| `gcloud sql backups restore` | `--[no-]final-backup` | OPTIONAL FLAGS | Enables the final backup to be taken at the time of instance deletion. |
| `gcloud sql backups restore` | `--final-backup-retention-days=FINAL_BACKUP_RETENTION_DAYS` | OPTIONAL FLAGS | Specifies number of days to retain final backup. |
| `gcloud sql backups restore` | `--insights-config-enhanced-query-insights-enabled` | OPTIONAL FLAGS | Enable enhanced query insights for Enterprise Plus edition to provide more detailed query analytics. |
| `gcloud sql backups restore` | `--insights-config-query-insights-enabled` | OPTIONAL FLAGS | Enable query insights feature to provide query and query plan analytics. |
| `gcloud sql backups restore` | `--insights-config-query-plans-per-minute=INSIGHTS_CONFIG_QUERY_PLANS_PER_MINUTE` | OPTIONAL FLAGS | Number of query plans to sample every minute. |
| `gcloud sql backups restore` | `--insights-config-query-string-length=INSIGHTS_CONFIG_QUERY_STRING_LENGTH` | OPTIONAL FLAGS | Sets the default query length limit. |
| `gcloud sql backups restore` | `--insights-config-record-application-tags` | OPTIONAL FLAGS | Allow application tags to be recorded by the query insights feature. |
| `gcloud sql backups restore` | `--insights-config-record-client-address` | OPTIONAL FLAGS | Allow the client address to be recorded by the query insights feature. |
| `gcloud sql backups restore` | `--maintenance-release-channel=MAINTENANCE_RELEASE_CHANNEL` | OPTIONAL FLAGS | Which channel's updates to apply during the maintenance window. |
| `gcloud sql backups restore` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | OPTIONAL FLAGS | Day of week for maintenance window, in UTC time zone. |
| `gcloud sql backups restore` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | OPTIONAL FLAGS | Hour of day for maintenance window, in UTC time zone. |
| `gcloud sql backups restore` | `--memory=MEMORY` | OPTIONAL FLAGS | Whole number value indicating how much memory is desired in the machine. |
| `gcloud sql backups restore` | `--network=NETWORK` | OPTIONAL FLAGS | Network in the current project that the instance will be part of. |
| `gcloud sql backups restore` | `--require-ssl` | OPTIONAL FLAGS | Specified if users connecting over IP must use SSL. |
| `gcloud sql backups restore` | `--retained-backups-count=RETAINED_BACKUPS_COUNT` | OPTIONAL FLAGS | How many backups to keep. |
| `gcloud sql backups restore` | `--retained-transaction-log-days=RETAINED_TRANSACTION_LOG_DAYS` | OPTIONAL FLAGS | How many days of transaction logs to keep. |
| `gcloud sql backups restore` | `--ssl-mode=SSL_MODE` | OPTIONAL FLAGS | Set the SSL mode of the instance. |
| `gcloud sql backups restore` | `--[no-]storage-auto-increase` | OPTIONAL FLAGS | Storage size can be increased, but it cannot be decreased; storage increases are permanent for the life of the instance. |
| `gcloud sql backups restore` | `--storage-provisioned-iops=STORAGE_PROVISIONED_IOPS` | OPTIONAL FLAGS | Indicates how many IOPS to provision for the data disk. |
| `gcloud sql backups restore` | `--storage-provisioned-throughput=STORAGE_PROVISIONED_THROUGHPUT` | OPTIONAL FLAGS | Indicates how much throughput to provision for the data disk. |
| `gcloud sql backups restore` | `--storage-size=STORAGE_SIZE` | OPTIONAL FLAGS | Amount of storage allocated to the instance. |
| `gcloud sql backups restore` | `--storage-type=STORAGE_TYPE` | OPTIONAL FLAGS | The storage type for the instance, determined by the selected machine type. |
| `gcloud sql backups restore` | `--tier=TIER, -t TIER` | OPTIONAL FLAGS | Specifies the machine type for the instance. |
| `gcloud sql backups restore` | `--time-zone=TIME_ZONE` | OPTIONAL FLAGS | Set a non-default time zone. |
| `gcloud sql backups restore` | `--timeout=TIMEOUT` | OPTIONAL FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: 3600. |
| `gcloud sql backups restore` | `--allowed-psc-projects=PROJECT,[PROJECT,...]` | OPTIONAL FLAGS | A comma-separated list of projects. |
| `gcloud sql backups restore` | `--enable-private-service-connect` | OPTIONAL FLAGS | Enable connecting to the Cloud SQL instance with Private Service Connect. |
| `gcloud sql backups restore` | `--disk-encryption-key=DISK_ENCRYPTION_KEY` | OPTIONAL FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud sql backups restore` | `--disk-encryption-key-keyring=DISK_ENCRYPTION_KEY_KEYRING` | OPTIONAL FLAGS | The KMS keyring of the key. |
| `gcloud sql backups restore` | `--disk-encryption-key-location=DISK_ENCRYPTION_KEY_LOCATION` | OPTIONAL FLAGS | The Google Cloud location for the key. |
| `gcloud sql backups restore` | `--disk-encryption-key-project=DISK_ENCRYPTION_KEY_PROJECT` | OPTIONAL FLAGS | The Google Cloud project for the key. |
| `gcloud sql backups restore` | `--region=REGION` | OPTIONAL FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud sql backups restore` | `--gce-zone=GCE_ZONE` | OPTIONAL FLAGS | (DEPRECATED) Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.). |
| `gcloud sql backups restore` | `--secondary-zone=SECONDARY_ZONE` | OPTIONAL FLAGS | Preferred secondary Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.). |
| `gcloud sql backups restore` | `--zone=ZONE` | OPTIONAL FLAGS | Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud sql backups delete` / `gcloud sql backups describe` / `gcloud sql backups list` / `gcloud sql backups restore` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud sql backups delete` / `gcloud sql backups restore`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- No example (not in the official docs): the help of `gcloud sql backups patch` has no EXAMPLES in any release track on this page, and its SYNOPSIS has no update flag that takes a single value to use as a placeholder, so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above.
- Corrected from the official docs: the value examples in the `--network` flag descriptions name a fixed project (such as `fake-project`) and fixed numeric IDs in full resource names; this page writes the placeholders `PROJECT_ID` there (Adapted). Replace them with your values.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud sql backups restore --gce-zone`: "Flag --gce-zone is deprecated and will be removed by release 255.0.0. Use --zone instead."; the removal release named in the help is older than 593.0.0, but it is still in the 593.0.0 help.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/backups (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

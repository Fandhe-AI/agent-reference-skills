---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/point-in-time-restore
---

# gcloud sql instances point-in-time-restore

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances point-in-time-restore

Adapted (not in the official docs): in this help text, the `point-in-time-restore` example names the target project with the `PROJECT_ID` placeholder; the example in the `--network` description names the project and the existing resources with placeholders (`PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql instances point-in-time-restore - performs a point in time
        restore for a Cloud SQL instance managed by Google Cloud Backup and
        Disaster Recovery Service

SYNOPSIS
    gcloud sql instances point-in-time-restore DATASOURCE TARGET POINT_IN_TIME
        [--activation-policy=ACTIVATION_POLICY]
        [--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]]
        [--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN]
        [--active-directory-mode=ACTIVE_DIRECTORY_MODE]
        [--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT]
        [--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY]
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--[no-]assign-ip]
        [--async] [--audit-bucket-path=AUDIT_BUCKET_PATH]
        [--audit-retention-interval=AUDIT_RETENTION_INTERVAL]
        [--audit-upload-interval=AUDIT_UPLOAD_INTERVAL]
        [--authorized-networks=NETWORK,[NETWORK,...]]
        [--availability-type=AVAILABILITY_TYPE] [--no-backup]
        [--backup-location=BACKUP_LOCATION]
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
        [--network=NETWORK]
        [--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE]
        [--preferred-zone=PREFERRED_ZONE] [--private-network=PRIVATE_NETWORK]
        [--require-ssl] [--restore-database-names=RESTORE_DATABASE_NAMES]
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
    gcloud sql instances point-in-time-restore performs a point in time restore
    for a Cloud SQL instance managed by Google Cloud Backup and Disaster
    Recovery (DR) Service.

    If point-in-time restore is performed using a multiregion datasource, the
    '--region' flag is required to specify the target region for the restore.
    NOTE: The target region must be the same as the region of the source
    instance.

EXAMPLES
    To perform a point in time restore from an earlier point in time:

        $ gcloud sql instances point-in-time-restore datasource \
            target-instance '2012-11-15T16:19:00.094Z' \
            --project=PROJECT_ID

    To perform a point in time restore from an earlier point in time to a
    target region, specify the --region flag:

        $ gcloud sql instances point-in-time-restore datasource \
            target-instance '2012-11-15T16:19:00.094Z' --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DATASOURCE
        The Google Cloud Backup and Disaster Recovery (DR) Service Datasource
        URI, of the form projects/{project}/locations/{region}/backupVaults/
        {backupvault}/dataSources/{datasource}.

     TARGET
        Cloud SQL instance ID of the target instance.

     POINT_IN_TIME
        The point in time in which to restore the instance to. Uses RFC 3339
        format in UTC timezone. For example, '2012-11-15T16:19:00.094Z'.

FLAGS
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

     --allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME
        The name of the IP range allocated for the target instance with private
        network connectivity. For example: 'google-managed-services-default'.
        If set, the target instance IP is created in the allocated range
        represented by this name. Reserved for future use.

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

     --backup-location=BACKUP_LOCATION
        Choose where to store your backups. Backups are stored in the closest
        multi-region location to you by default. Only customize if needed.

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

     --preferred-secondary-zone=PREFERRED_SECONDARY_ZONE
        The preferred secondary zone for the cloned regional instance. If you
        specify a value for this flag, then the target instance uses the value
        as the secondary zone. The secondary zone can't be the same as the
        primary zone.

     --preferred-zone=PREFERRED_ZONE
        The preferred zone for the target instance. If you specify a value for
        this flag, then the target instance uses the value as the primary zone.

     --private-network=PRIVATE_NETWORK
        The resource link for the VPC network from which the Cloud SQL instance
        is accessible for private IP. For example,
        '/projects/myProject/global/networks/default'.

     --require-ssl
        Specified if users connecting over IP must use SSL.

     --restore-database-names=RESTORE_DATABASE_NAMES
        The name of the databases to be restored for a point-in-time restore.
        If set, the destination instance will only restore the specified
        databases.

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

        $ gcloud alpha sql instances point-in-time-restore

        $ gcloud beta sql instances point-in-time-restore
```

### gcloud beta sql instances point-in-time-restore

```text
NAME
    gcloud beta sql instances point-in-time-restore - performs a point in time
        restore for a Cloud SQL instance managed by Google Cloud Backup and
        Disaster Recovery Service

SYNOPSIS
    gcloud beta sql instances point-in-time-restore DATASOURCE TARGET
        POINT_IN_TIME [--activation-policy=ACTIVATION_POLICY]
        [--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]]
        [--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN]
        [--active-directory-mode=ACTIVE_DIRECTORY_MODE]
        [--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT]
        [--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY]
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--[no-]assign-ip]
        [--async] [--audit-bucket-path=AUDIT_BUCKET_PATH]
        [--audit-retention-interval=AUDIT_RETENTION_INTERVAL]
        [--audit-upload-interval=AUDIT_UPLOAD_INTERVAL]
        [--authorized-networks=NETWORK,[NETWORK,...]]
        [--availability-type=AVAILABILITY_TYPE] [--no-backup]
        [--backup-location=BACKUP_LOCATION]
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
        [--network=NETWORK]
        [--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE]
        [--preferred-zone=PREFERRED_ZONE] [--private-network=PRIVATE_NETWORK]
        [--require-ssl] [--restore-database-names=RESTORE_DATABASE_NAMES]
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

### gcloud alpha sql instances point-in-time-restore

```text
NAME
    gcloud alpha sql instances point-in-time-restore - performs a point in time
        restore for a Cloud SQL instance managed by Google Cloud Backup and
        Disaster Recovery Service

SYNOPSIS
    gcloud alpha sql instances point-in-time-restore DATASOURCE TARGET
        POINT_IN_TIME [--activation-policy=ACTIVATION_POLICY]
        [--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]]
        [--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN]
        [--active-directory-mode=ACTIVE_DIRECTORY_MODE]
        [--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT]
        [--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY]
        [--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME] [--[no-]assign-ip]
        [--async] [--audit-bucket-path=AUDIT_BUCKET_PATH]
        [--audit-retention-interval=AUDIT_RETENTION_INTERVAL]
        [--audit-upload-interval=AUDIT_UPLOAD_INTERVAL]
        [--authorized-networks=NETWORK,[NETWORK,...]]
        [--availability-type=AVAILABILITY_TYPE] [--no-backup]
        [--backup-location=BACKUP_LOCATION]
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
        [--network=NETWORK]
        [--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE]
        [--preferred-zone=PREFERRED_ZONE] [--private-network=PRIVATE_NETWORK]
        [--require-ssl] [--restore-database-names=RESTORE_DATABASE_NAMES]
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
| `gcloud sql instances point-in-time-restore` | `DATASOURCE` | POSITIONAL ARGUMENTS | The Google Cloud Backup and Disaster Recovery (DR) Service Datasource URI, of the form projects/{project}/locations/{region}/backupVaults/ {backupvault}/dataSources/{datasource}. |
| `gcloud sql instances point-in-time-restore` | `TARGET` | POSITIONAL ARGUMENTS | Cloud SQL instance ID of the target instance. |
| `gcloud sql instances point-in-time-restore` | `POINT_IN_TIME` | POSITIONAL ARGUMENTS | The point in time in which to restore the instance to. |
| `gcloud sql instances point-in-time-restore` | `--activation-policy=ACTIVATION_POLICY` | FLAGS | Activation policy for this instance. |
| `gcloud sql instances point-in-time-restore` | `--active-directory-dns-servers=[DNS_SERVER_IP_ADDRESS,...]` | FLAGS | A comma-separated list of the DNS servers to be used for Active Directory. |
| `gcloud sql instances point-in-time-restore` | `--active-directory-domain=ACTIVE_DIRECTORY_DOMAIN` | FLAGS | Managed Service for Microsoft Active Directory domain this instance is joined to. |
| `gcloud sql instances point-in-time-restore` | `--active-directory-mode=ACTIVE_DIRECTORY_MODE` | FLAGS | Defines the Active Directory mode. |
| `gcloud sql instances point-in-time-restore` | `--active-directory-organizational-unit=ACTIVE_DIRECTORY_ORGANIZATIONAL_UNIT` | FLAGS | Defines the organizational unit to be used for Active Directory. |
| `gcloud sql instances point-in-time-restore` | `--active-directory-secret-manager-key=ACTIVE_DIRECTORY_SECRET_MANAGER_KEY` | FLAGS | The secret manager key storing administrator credentials. |
| `gcloud sql instances point-in-time-restore` | `--allocated-ip-range-name=ALLOCATED_IP_RANGE_NAME` | FLAGS | The name of the IP range allocated for the target instance with private network connectivity. |
| `gcloud sql instances point-in-time-restore` | `--[no-]assign-ip` | FLAGS | Assign a public IP address to the instance. |
| `gcloud sql instances point-in-time-restore` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql instances point-in-time-restore` | `--audit-bucket-path=AUDIT_BUCKET_PATH` | FLAGS | The location, as a Cloud Storage bucket, to which audit files are uploaded. |
| `gcloud sql instances point-in-time-restore` | `--audit-retention-interval=AUDIT_RETENTION_INTERVAL` | FLAGS | The number of days for audit log retention on disk, for example, 3dfor 3 days. |
| `gcloud sql instances point-in-time-restore` | `--audit-upload-interval=AUDIT_UPLOAD_INTERVAL` | FLAGS | How often to upload audit logs (audit files), for example, 30mfor 30 minutes. |
| `gcloud sql instances point-in-time-restore` | `--authorized-networks=NETWORK,[NETWORK,...]` | FLAGS | The list of external networks that are allowed to connect to the instance. |
| `gcloud sql instances point-in-time-restore` | `--availability-type=AVAILABILITY_TYPE` | FLAGS | Specifies level of availability. |
| `gcloud sql instances point-in-time-restore` | `--backup` | FLAGS | Enables daily backup. |
| `gcloud sql instances point-in-time-restore` | `--backup-location=BACKUP_LOCATION` | FLAGS | Choose where to store your backups. |
| `gcloud sql instances point-in-time-restore` | `--backup-start-time=BACKUP_START_TIME` | FLAGS | Start time of daily backups, specified in the HH:MM format, in the UTC timezone. |
| `gcloud sql instances point-in-time-restore` | `--clear-active-directory` | FLAGS | Clears the Active Directory configuration. |
| `gcloud sql instances point-in-time-restore` | `--clear-active-directory-dns-servers` | FLAGS | Removes the list of DNS Servers from the Active Directory Config. |
| `gcloud sql instances point-in-time-restore` | `--clear-disk-encryption=CLEAR_DISK_ENCRYPTION` | FLAGS | Disables CMEK in the restored instance. |
| `gcloud sql instances point-in-time-restore` | `--clear-network` | FLAGS | Clears the network setting. |
| `gcloud sql instances point-in-time-restore` | `--collation=COLLATION` | FLAGS | Cloud SQL server-level collation setting, which specifies the set of rules for comparing characters in a character set. |
| `gcloud sql instances point-in-time-restore` | `--connector-enforcement=CONNECTOR_ENFORCEMENT` | FLAGS | Cloud SQL Connector enforcement mode. |
| `gcloud sql instances point-in-time-restore` | `--cpu=CPU` | FLAGS | Whole number value indicating how many cores are desired in the machine. |
| `gcloud sql instances point-in-time-restore` | `--database-version=DATABASE_VERSION` | FLAGS | The database engine type and versions. |
| `gcloud sql instances point-in-time-restore` | `--[no-]deletion-protection` | FLAGS | Enable deletion protection on a Cloud SQL instance. |
| `gcloud sql instances point-in-time-restore` | `--deny-maintenance-period-end-date=DENY_MAINTENANCE_PERIOD_END_DATE` | FLAGS | Date when the deny maintenance period ends, that is 2021-01-10. |
| `gcloud sql instances point-in-time-restore` | `--deny-maintenance-period-start-date=DENY_MAINTENANCE_PERIOD_START_DATE` | FLAGS | Date when the deny maintenance period begins, that is 2020-11-01. |
| `gcloud sql instances point-in-time-restore` | `--deny-maintenance-period-time=DENY_MAINTENANCE_PERIOD_TIME` | FLAGS | Time when the deny maintenance period starts or ends, that is 05:00:00. |
| `gcloud sql instances point-in-time-restore` | `--edition=EDITION` | FLAGS | Specifies the edition of Cloud SQL instance. |
| `gcloud sql instances point-in-time-restore` | `--enable-bin-log` | FLAGS | Allows for data recovery from a specific point in time, down to a fraction of a second. |
| `gcloud sql instances point-in-time-restore` | `--enable-google-private-path` | FLAGS | Enable a private path for Google Cloud services. |
| `gcloud sql instances point-in-time-restore` | `--enable-point-in-time-recovery` | FLAGS | Allows for data recovery from a specific point in time, down to a fraction of a second, using write-ahead logs. |
| `gcloud sql instances point-in-time-restore` | `--[no-]final-backup` | FLAGS | Enables the final backup to be taken at the time of instance deletion. |
| `gcloud sql instances point-in-time-restore` | `--final-backup-retention-days=FINAL_BACKUP_RETENTION_DAYS` | FLAGS | Specifies number of days to retain final backup. |
| `gcloud sql instances point-in-time-restore` | `--insights-config-enhanced-query-insights-enabled` | FLAGS | Enable enhanced query insights for Enterprise Plus edition to provide more detailed query analytics. |
| `gcloud sql instances point-in-time-restore` | `--insights-config-query-insights-enabled` | FLAGS | Enable query insights feature to provide query and query plan analytics. |
| `gcloud sql instances point-in-time-restore` | `--insights-config-query-plans-per-minute=INSIGHTS_CONFIG_QUERY_PLANS_PER_MINUTE` | FLAGS | Number of query plans to sample every minute. |
| `gcloud sql instances point-in-time-restore` | `--insights-config-query-string-length=INSIGHTS_CONFIG_QUERY_STRING_LENGTH` | FLAGS | Sets the default query length limit. |
| `gcloud sql instances point-in-time-restore` | `--insights-config-record-application-tags` | FLAGS | Allow application tags to be recorded by the query insights feature. |
| `gcloud sql instances point-in-time-restore` | `--insights-config-record-client-address` | FLAGS | Allow the client address to be recorded by the query insights feature. |
| `gcloud sql instances point-in-time-restore` | `--maintenance-release-channel=MAINTENANCE_RELEASE_CHANNEL` | FLAGS | Which channel's updates to apply during the maintenance window. |
| `gcloud sql instances point-in-time-restore` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | FLAGS | Day of week for maintenance window, in UTC time zone. |
| `gcloud sql instances point-in-time-restore` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | FLAGS | Hour of day for maintenance window, in UTC time zone. |
| `gcloud sql instances point-in-time-restore` | `--memory=MEMORY` | FLAGS | Whole number value indicating how much memory is desired in the machine. |
| `gcloud sql instances point-in-time-restore` | `--network=NETWORK` | FLAGS | Network in the current project that the instance will be part of. |
| `gcloud sql instances point-in-time-restore` | `--preferred-secondary-zone=PREFERRED_SECONDARY_ZONE` | FLAGS | The preferred secondary zone for the cloned regional instance. |
| `gcloud sql instances point-in-time-restore` | `--preferred-zone=PREFERRED_ZONE` | FLAGS | The preferred zone for the target instance. |
| `gcloud sql instances point-in-time-restore` | `--private-network=PRIVATE_NETWORK` | FLAGS | The resource link for the VPC network from which the Cloud SQL instance is accessible for private IP. |
| `gcloud sql instances point-in-time-restore` | `--require-ssl` | FLAGS | Specified if users connecting over IP must use SSL. |
| `gcloud sql instances point-in-time-restore` | `--restore-database-names=RESTORE_DATABASE_NAMES` | FLAGS | The name of the databases to be restored for a point-in-time restore. |
| `gcloud sql instances point-in-time-restore` | `--retained-backups-count=RETAINED_BACKUPS_COUNT` | FLAGS | How many backups to keep. |
| `gcloud sql instances point-in-time-restore` | `--retained-transaction-log-days=RETAINED_TRANSACTION_LOG_DAYS` | FLAGS | How many days of transaction logs to keep. |
| `gcloud sql instances point-in-time-restore` | `--ssl-mode=SSL_MODE` | FLAGS | Set the SSL mode of the instance. |
| `gcloud sql instances point-in-time-restore` | `--[no-]storage-auto-increase` | FLAGS | Storage size can be increased, but it cannot be decreased; storage increases are permanent for the life of the instance. |
| `gcloud sql instances point-in-time-restore` | `--storage-provisioned-iops=STORAGE_PROVISIONED_IOPS` | FLAGS | Indicates how many IOPS to provision for the data disk. |
| `gcloud sql instances point-in-time-restore` | `--storage-provisioned-throughput=STORAGE_PROVISIONED_THROUGHPUT` | FLAGS | Indicates how much throughput to provision for the data disk. |
| `gcloud sql instances point-in-time-restore` | `--storage-size=STORAGE_SIZE` | FLAGS | Amount of storage allocated to the instance. |
| `gcloud sql instances point-in-time-restore` | `--storage-type=STORAGE_TYPE` | FLAGS | The storage type for the instance, determined by the selected machine type. |
| `gcloud sql instances point-in-time-restore` | `--tier=TIER, -t TIER` | FLAGS | Specifies the machine type for the instance. |
| `gcloud sql instances point-in-time-restore` | `--time-zone=TIME_ZONE` | FLAGS | Set a non-default time zone. |
| `gcloud sql instances point-in-time-restore` | `--timeout=TIMEOUT` | FLAGS | Time to synchronously wait for the operation to complete, after which the operation continues asynchronously. Default: 3600. |
| `gcloud sql instances point-in-time-restore` | `--allowed-psc-projects=PROJECT,[PROJECT,...]` | FLAGS | A comma-separated list of projects. |
| `gcloud sql instances point-in-time-restore` | `--enable-private-service-connect` | FLAGS | Enable connecting to the Cloud SQL instance with Private Service Connect. |
| `gcloud sql instances point-in-time-restore` | `--disk-encryption-key=DISK_ENCRYPTION_KEY` | FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud sql instances point-in-time-restore` | `--disk-encryption-key-keyring=DISK_ENCRYPTION_KEY_KEYRING` | FLAGS | The KMS keyring of the key. |
| `gcloud sql instances point-in-time-restore` | `--disk-encryption-key-location=DISK_ENCRYPTION_KEY_LOCATION` | FLAGS | The Google Cloud location for the key. |
| `gcloud sql instances point-in-time-restore` | `--disk-encryption-key-project=DISK_ENCRYPTION_KEY_PROJECT` | FLAGS | The Google Cloud project for the key. |
| `gcloud sql instances point-in-time-restore` | `--region=REGION` | FLAGS | Regional location (e.g. asia-east1, us-east1). |
| `gcloud sql instances point-in-time-restore` | `--gce-zone=GCE_ZONE` | FLAGS | (DEPRECATED) Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.). |
| `gcloud sql instances point-in-time-restore` | `--secondary-zone=SECONDARY_ZONE` | FLAGS | Preferred secondary Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.). |
| `gcloud sql instances point-in-time-restore` | `--zone=ZONE` | FLAGS | Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `point-in-time-restore` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the value examples in the `--network` flag descriptions name a fixed project (such as `fake-project`) and fixed numeric IDs in full resource names; this page writes the placeholders `PROJECT_ID` there (Adapted). Replace them with your values.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud sql instances point-in-time-restore --gce-zone`: "Flag --gce-zone is deprecated and will be removed by release 255.0.0. Use --zone instead."; the removal release named in the help is older than 593.0.0, but it is still in the 593.0.0 help.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/point-in-time-restore (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

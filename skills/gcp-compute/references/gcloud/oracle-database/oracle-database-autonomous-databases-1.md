---
source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/autonomous-databases
---

# gcloud oracle-database autonomous-databases (part 1/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud oracle-database autonomous-databases create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_PROJECT_ID` for the project of the ODB Network, `ODB_NETWORK_ID`, `ODB_SUBNET_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases create - create a new
        AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases create AUTONOMOUS_DATABASE
        [--admin-password=ADMIN_PASSWORD] [--async] [--cidr=CIDR]
        [--database=DATABASE] [--display-name=DISPLAY_NAME]
        [--labels=[LABELS,...]] [--location=LOCATION] [--network=NETWORK]
        [--odb-network=ODB_NETWORK] [--odb-subnet=ODB_SUBNET]
        [--request-id=REQUEST_ID]
        [--admin-password-secret-version=ADMIN_PASSWORD_SECRET_VERSION
          : --secret=SECRET]
        [[--properties-db-workload=PROPERTIES_DB_WORKLOAD
          --properties-license-type=PROPERTIES_LICENSE_TYPE
          : --properties-allowlisted-ips=[PROPERTIES_ALLOWLISTED_IPS,...]
          --properties-backup-retention-period-days=PROPERTIES_BACKUP_RETENTION_PERIOD_DAYS --properties-character-set=PROPERTIES_CHARACTER_SET --properties-compute-count=PROPERTIES_COMPUTE_COUNT --properties-cpu-core-count=PROPERTIES_CPU_CORE_COUNT --properties-customer-contacts=[email=EMAIL] --properties-data-storage-size-gb=PROPERTIES_DATA_STORAGE_SIZE_GB --properties-data-storage-size-tb=PROPERTIES_DATA_STORAGE_SIZE_TB --properties-db-edition=PROPERTIES_DB_EDITION --properties-db-version=PROPERTIES_DB_VERSION --properties-is-auto-scaling-enabled --properties-is-storage-auto-scaling-enabled --properties-local-adg-auto-failover-max-data-loss-limit-duration=PROPERTIES_LOCAL_ADG_AUTO_FAILOVER_MAX_DATA_LOSS_LIMIT_DURATION --properties-local-data-guard-enabled --properties-maintenance-schedule-type=PROPERTIES_MAINTENANCE_SCHEDULE_TYPE --properties-mtls-connection-required --properties-n-character-set=PROPERTIES_N_CHARACTER_SET --properties-private-endpoint-ip=PROPERTIES_PRIVATE_ENDPOINT_IP --properties-private-endpoint-label=PROPERTIES_PRIVATE_ENDPOINT_LABEL --properties-refreshable-clone --properties-secret-id=PROPERTIES_SECRET_ID --properties-vault-id=PROPERTIES_VAULT_ID --encryption-key-provider=ENCRYPTION_KEY_PROVIDER [--encryption-key-kms=ENCRYPTION_KEY_KMS : --key-ring=KEY_RING]]]
        [--source-config-auto-refresh-frequency-seconds=SOURCE_CONFIG_AUTO_REFRESH_FREQUENCY_SECONDS --source-config-auto-refresh-point-lag-seconds=SOURCE_CONFIG_AUTO_REFRESH_POINT_LAG_SECONDS --source-config-auto-refresh-start-time=SOURCE_CONFIG_AUTO_REFRESH_START_TIME --source-config-automatic-backups-replication-enabled --source-config-autonomous-database=SOURCE_CONFIG_AUTONOMOUS_DATABASE --source-config-autonomous-database-backup=SOURCE_CONFIG_AUTONOMOUS_DATABASE_BACKUP --source-config-backup-time=SOURCE_CONFIG_BACKUP_TIME --source-config-clone-type=SOURCE_CONFIG_CLONE_TYPE --source-config-refreshable-mode=SOURCE_CONFIG_REFRESHABLE_MODE --source-config-type=SOURCE_CONFIG_TYPE --source-config-use-latest-available-backup]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new AutonomousDatabase.

EXAMPLES
    To create AutonomousDatabase with id my-instance in the location us-east4
    with display-name my instance, odb-network
    projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID,
    odb-subnet
    projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID/odbSubnets/ODB_SUBNET_ID,
    network projects/PROJECT_ID/locations/global/networks/default, location
    us-east4, database testadb, admin-password 123Abpassdord, cidr 12.2.0.0/24,
    properties-compute-count 2, properties-db-version 19c,
    properties-license-type LICENSE_INCLUDED, properties-db-workload DW. run:
    To set the network configuration use one of the following options:

    ODBNetwork based configuration(This is the recommended way):

        $ gcloud oracle-database autonomous-databases create my-instance \
            --location=us-east4 --display-name="my instance" \
            --location=us-east4 --database=testadb \
            --admin-password=123Abpassdord --properties-compute-count=2 \
            --properties-db-version=19c \
            --properties-license-type=LICENSE_INCLUDED \
            --properties-db-workload=DW \
            --odb-network=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID \
            --odb-subnet=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID/odbSubnets/ODB_SUBNET_ID \
            --project=PROJECT_ID

    Network and CIDR based configuration:

        $ gcloud oracle-database autonomous-databases create my-instance \
            --location=us-east4 --display-name="my instance" \
            --network=projects/PROJECT_ID/locations/global/networks/default --cidr=12.2.0.0/24 --location=us-east4 --database=testadb \
            --admin-password=123Abpassdord --properties-compute-count=2 \
            --properties-db-version=19c \
            --properties-license-type=LICENSE_INCLUDED \
            --properties-db-workload=DW \
            --project=PROJECT_ID

    To create an AutonomousDatabase with the Lakehouse workload type (LH) using
    an OdbNetwork configuration in the location us-east4, run:

        $ gcloud oracle-database autonomous-databases create \
            my-lh-instance --location=us-east4 \
            --display-name="my lakehouse instance" --database=lhdb \
            --admin-password=123Abpassdord --properties-compute-count=2 \
            --properties-db-version=19c \
            --properties-license-type=LICENSE_INCLUDED \
            --properties-db-workload=LH \
            --odb-network=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID \
            --odb-subnet=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID/odbSubnets/ODB_SUBNET_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - Identifier. The name of the Autonomous
     Database resource in the following format:
     projects/{project}/locations/{region}/autonomousDatabases/{autonomous_database}
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --location on the command line.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

FLAGS
     --admin-password=ADMIN_PASSWORD
        The password for the default ADMIN user. Note: Only one of
        admin_password_secret_version or admin_password can be populated.

     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --cidr=CIDR
        The subnet CIDR range for the Autonomous Database.

     --database=DATABASE
        The name of the Autonomous Database. The database name must be unique
        in the project. The name must begin with a letter and can contain a
        maximum of 30 alphanumeric characters.

     --display-name=DISPLAY_NAME
        The display name for the Autonomous Database. The name does not have to
        be unique within your project.

     --labels=[LABELS,...]
        The labels or tags associated with the Autonomous Database.

         KEY
            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers.

         VALUE
            Values must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

        Shorthand Example:

            --labels=string=string

        JSON Example:

            --labels='{"string": "string"}'

        File Example:

            --labels=path_to_file.(yaml|json)

     --location=LOCATION
        For resources [autonomous_database, encryption-key-kms, odb-network,
        odb-subnet, source-config-autonomous-database,
        source-config-autonomous-database-backup], provides fallback value for
        resource location attribute. When the resource's full URI path is not
        provided, location will fallback to this flag value.

     Network resource - The name of the VPC network used by the Autonomous
     Database in the following format:
     projects/{project}/global/networks/{network} This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --network on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --network=NETWORK
        ID of the network or fully qualified identifier for the network.

        To set the network attribute:
        * provide the argument --network on the command line.

     --odb-network=ODB_NETWORK
        For resources [odb-network, odb-subnet], provides fallback value for
        resource odb-network attribute. When the resource's full URI path is
        not provided, odb-network will fallback to this flag value.

     OdbSubnet resource - The name of the OdbSubnet associated with the
     Autonomous Database. Format:
     projects/{project}/locations/{location}/odbNetworks/{odb_network}/odbSubnets/{odb_subnet}
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --odb-subnet on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --odb-subnet on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     To set the odb-network attribute:
      * provide the argument --odb-subnet on the command line with a fully
        specified name;
      * provide the argument --odb-network on the command line.

     --odb-subnet=ODB_SUBNET
        ID of the odbSubnet or fully qualified identifier for the odbSubnet.

        To set the odb-subnet attribute:
        * provide the argument --odb-subnet on the command line.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     SecretVersion resource - The resource name of a secret version in Secret
     Manager which contains the database admin user's password. Format:
     projects/{project}/secrets/{secret}/versions/{version}. Note: Only one of
     admin_password_secret_version or admin_password can be populated. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --admin-password-secret-version on the command
        line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --admin-password-secret-version=ADMIN_PASSWORD_SECRET_VERSION
        ID of the secretVersion or fully qualified identifier for the
        secretVersion.

        To set the secret-version attribute:
        * provide the argument --admin-password-secret-version on the command
          line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --secret=SECRET
        The secret id of the secretVersion resource.

        To set the secret attribute:
        * provide the argument --admin-password-secret-version on the command
          line with a fully specified name;
        * provide the argument --secret on the command line.

     The properties of an Autonomous Database.

     --properties-db-workload=PROPERTIES_DB_WORKLOAD
        The workload type of the Autonomous Database. PROPERTIES_DB_WORKLOAD
        must be one of:

         ajd
            Autonomous JSON Database.
         apex
            Autonomous Database with the Oracle APEX Application Development
            workload type.
         dw
            Autonomous Data Warehouse database.
         lh
            Autonomous Database with the Lakehouse workload type.
         oltp
            Autonomous Transaction Processing database.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --properties-license-type=PROPERTIES_LICENSE_TYPE
        The license type used for the Autonomous Database.
        PROPERTIES_LICENSE_TYPE must be one of:

         bring-your-own-license
            Bring your own license
         license-included
            License included part of offer

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --properties-allowlisted-ips=[PROPERTIES_ALLOWLISTED_IPS,...]
        The list of allowlisted IP addresses for the Autonomous Database.

     --properties-backup-retention-period-days=PROPERTIES_BACKUP_RETENTION_PERIOD_DAYS
        The retention period for the Autonomous Database. This field is
        specified in days, can range from 1 day to 60 days, and has a default
        value of 60 days.

     --properties-character-set=PROPERTIES_CHARACTER_SET
        The character set for the Autonomous Database. The default is AL32UTF8.

     --properties-compute-count=PROPERTIES_COMPUTE_COUNT
        The number of compute servers for the Autonomous Database.

     --properties-cpu-core-count=PROPERTIES_CPU_CORE_COUNT
        The number of CPU cores to be made available to the database.

     --properties-customer-contacts=[email=EMAIL]
        The list of customer contacts.

         email
            The email address used by Oracle to send notifications regarding
            databases and infrastructure.

        Shorthand Example:

            --properties-customer-contacts=email=string --properties-customer-contacts=email=string

        JSON Example:

            --properties-customer-contacts='[{"email": "string"}]'

        File Example:

            --properties-customer-contacts=path_to_file.(yaml|json)

     --properties-data-storage-size-gb=PROPERTIES_DATA_STORAGE_SIZE_GB
        The size of the data stored in the database, in gigabytes.

     --properties-data-storage-size-tb=PROPERTIES_DATA_STORAGE_SIZE_TB
        The size of the data stored in the database, in terabytes.

     --properties-db-edition=PROPERTIES_DB_EDITION
        The edition of the Autonomous Databases. PROPERTIES_DB_EDITION must be
        one of:

         enterprise-edition
            Enterprise Database Edition
         standard-edition
            Standard Database Edition

     --properties-db-version=PROPERTIES_DB_VERSION
        The Oracle Database version for the Autonomous Database.

     --properties-is-auto-scaling-enabled
        This field indicates if auto scaling is enabled for the Autonomous
        Database CPU core count.

     --properties-is-storage-auto-scaling-enabled
        This field indicates if auto scaling is enabled for the Autonomous
        Database storage.

     Arguments for the local adg auto failover max data loss limit duration.

     --properties-local-adg-auto-failover-max-data-loss-limit-duration=PROPERTIES_LOCAL_ADG_AUTO_FAILOVER_MAX_DATA_LOSS_LIMIT_DURATION
        This field indicates the maximum data loss limit for an Autonomous
        Database, in seconds.

     Arguments for the local data guard enabled.

     --properties-local-data-guard-enabled
        Indicates whether the Autonomous Database has a local (in-region)
        standby database. Not applicable to cross-region Data Guard or
        dedicated Exadata infrastructure.

     --properties-maintenance-schedule-type=PROPERTIES_MAINTENANCE_SCHEDULE_TYPE
        The maintenance schedule of the Autonomous Database.
        PROPERTIES_MAINTENANCE_SCHEDULE_TYPE must be one of:

         early
            An EARLY maintenance schedule patches the database before the
            regular scheduled maintenance.
         regular
            A REGULAR maintenance schedule follows the normal maintenance
            cycle.

     --properties-mtls-connection-required
        This field specifies if the Autonomous Database requires mTLS
        connections.

     --properties-n-character-set=PROPERTIES_N_CHARACTER_SET
        The national character set for the Autonomous Database. The default is
        AL16UTF16.

     --properties-private-endpoint-ip=PROPERTIES_PRIVATE_ENDPOINT_IP
        The private endpoint IP address for the Autonomous Database.

     --properties-private-endpoint-label=PROPERTIES_PRIVATE_ENDPOINT_LABEL
        The private endpoint label for the Autonomous Database.

     Arguments for the refreshable clone.

     --properties-refreshable-clone
        Indicates if the Autonomous Database is a refreshable clone. This field
        is used in update flow to connect / disconnect a refreshable clone from
        its source database.

     --properties-secret-id=PROPERTIES_SECRET_ID
        The ID of the Oracle Cloud Infrastructure vault secret.

     --properties-vault-id=PROPERTIES_VAULT_ID
        The ID of the Oracle Cloud Infrastructure vault.

     The encryption key used to encrypt the Autonomous Database.

     --encryption-key-provider=ENCRYPTION_KEY_PROVIDER
        The provider of the encryption key. ENCRYPTION_KEY_PROVIDER must be one
        of:

         google-managed
            Google Managed KMS key, if selected, please provide the KMS key
            name.
         oracle-managed
            Oracle Managed.

     CryptoKey resource - The KMS key used to encrypt the Autonomous Database.
     This field is required if the provider is GOOGLE_MANAGED. The name of the
     KMS key resource in the following format:
     projects/{project}/locations/{location}/keyRings/{key_ring}/cryptoKeys/{crypto_key}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --encryption-key-kms on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --encryption-key-kms on the command line with a
        fully specified name;
      * provide the argument --location on the command line.

     --encryption-key-kms=ENCRYPTION_KEY_KMS
        ID of the cryptoKey or fully qualified identifier for the cryptoKey.

        To set the crypto-key attribute:
        * provide the argument --encryption-key-kms on the command line.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --key-ring=KEY_RING
        The keyRing id of the cryptoKey resource.

        To set the key-ring attribute:
        * provide the argument --encryption-key-kms on the command line with
          a fully specified name;
        * provide the argument --key-ring on the command line.

     The source configuration for the standby Autonomous Database.

     --source-config-auto-refresh-frequency-seconds=SOURCE_CONFIG_AUTO_REFRESH_FREQUENCY_SECONDS
        The frequency in seconds a refreshable clone is refreshed after
        auto-refresh is enabled.

     Arguments for the auto refresh point lag seconds.

     --source-config-auto-refresh-point-lag-seconds=SOURCE_CONFIG_AUTO_REFRESH_POINT_LAG_SECONDS
        The time, in seconds, the data of the automatic refreshable clone lags
        the primary database at the point of refresh.

     --source-config-auto-refresh-start-time=SOURCE_CONFIG_AUTO_REFRESH_START_TIME
        The date and time that auto-refreshing will begin for an Autonomous
        Database refreshable clone. This value controls only the start time for
        the first refresh operation.

     --source-config-automatic-backups-replication-enabled
        This field specifies if the replication of automatic backups is enabled
        when creating a Data Guard.

     AutonomousDatabase resource - The name of the primary Autonomous Database
     that is used to create a Peer Autonomous Database from a source. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --source-config-autonomous-database on the
        command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --source-config-autonomous-database on the
        command line with a fully specified name;
      * provide the argument --location on the command line.

     --source-config-autonomous-database=SOURCE_CONFIG_AUTONOMOUS_DATABASE
        ID of the autonomousDatabase or fully qualified identifier for the
        autonomousDatabase.

        To set the autonomous-database attribute:
        * provide the argument --source-config-autonomous-database on the
          command line.

     AutonomousDatabaseBackup resource - The name of the Autonomous Database
     Backup resource with the format:
     projects/{project}/locations/{region}/autonomousDatabaseBackups/{autonomous_database_backup}
     Required when source_type is BACKUP_FROM_ID. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --source-config-autonomous-database-backup on
        the command line with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --source-config-autonomous-database-backup on
        the command line with a fully specified name;
      * provide the argument --location on the command line.

     --source-config-autonomous-database-backup=SOURCE_CONFIG_AUTONOMOUS_DATABASE_BACKUP
        ID of the autonomousDatabaseBackup or fully qualified identifier for
        the autonomousDatabaseBackup.

        To set the autonomous-database-backup attribute:
        * provide the argument --source-config-autonomous-database-backup on
          the command line.

     --source-config-backup-time=SOURCE_CONFIG_BACKUP_TIME
        The timestamp specified for the point-in-time clone of the source
        Autonomous Database. This field is only applicable in case of
        BACKUP_FROM_TIMESTAMP source type and when use_latest_available_backup
        is false.

     --source-config-clone-type=SOURCE_CONFIG_CLONE_TYPE
        The clone type of the Autonomous Database. This field is only
        applicable in case of cloning. SOURCE_CONFIG_CLONE_TYPE must be one of:

         full
            Creates a new database with the source database's data and
            metadata.
         metadata
            Creates a new database that includes all the source database schema
            metadata, but none of the source database data.

     --source-config-refreshable-mode=SOURCE_CONFIG_REFRESHABLE_MODE
        The refresh mode of the clone. SOURCE_CONFIG_REFRESHABLE_MODE must be
        one of:

         automatic
            Automatic refresh.
         manual
            Manual refresh.

     --source-config-type=SOURCE_CONFIG_TYPE
        The source type of the Autonomous Database. SOURCE_CONFIG_TYPE must be
        one of:

         backup-from-id
            Create clone from the backup resource.
         backup-from-timestamp
            Create clone from backup specified by backup_time field, or use
            latest available backup if use_latest_available_backup is true. The
            autonomous_database field must specify the source database to clone
            from.
         clone-database
            Clone database from an existing database specified in
            autonomous_database field.
         clone-to-refreshable
            Create a refreshable clone from an existing database specified in
            autonomous_database field.
         cross-region-disaster-recovery
            Create a cross-region disaster recovery peer adb from an existing
            adb.

     --source-config-use-latest-available-backup
        Clone from latest available backup timestamp. This field is only
        applicable in case of BACKUP_FROM_TIMESTAMP source type.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud oracle-database autonomous-databases create my-instance \
    --location=us-east4 \
    --display-name="my instance" \
    --location=us-east4 \
    --database=testadb \
    --admin-password=123Abpassdord \
    --properties-compute-count=2 \
    --properties-db-version=19c \
    --properties-license-type=license-included \
    --properties-db-workload=dw \
    --odb-network=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID \
    --odb-subnet=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID/odbSubnets/ODB_SUBNET_ID \
    --project=PROJECT_ID

gcloud oracle-database autonomous-databases create my-instance \
    --location=us-east4 \
    --display-name="my instance" \
    --network=projects/PROJECT_ID/global/networks/default \
    --cidr=12.2.0.0/24 \
    --location=us-east4 \
    --database=testadb \
    --admin-password=123Abpassdord \
    --properties-compute-count=2 \
    --properties-db-version=19c \
    --properties-license-type=license-included \
    --properties-db-workload=dw \
    --project=PROJECT_ID

gcloud oracle-database autonomous-databases create my-lh-instance \
    --location=us-east4 \
    --display-name="my lakehouse instance" \
    --database=lhdb \
    --admin-password=123Abpassdord \
    --properties-compute-count=2 \
    --properties-db-version=19c \
    --properties-license-type=license-included \
    --properties-db-workload=lh \
    --odb-network=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID \
    --odb-subnet=projects/NETWORK_PROJECT_ID/locations/us-east4/odbNetworks/ODB_NETWORK_ID/odbSubnets/ODB_SUBNET_ID \
    --project=PROJECT_ID
```

### gcloud oracle-database autonomous-databases delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases delete - delete an
        AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases delete
        (AUTONOMOUS_DATABASE : --location=LOCATION) [--async]
        [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an AutonomousDatabase.

EXAMPLES
    To delete an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID in the location
    us-east4, run:

        $ gcloud oracle-database autonomous-databases delete AUTONOMOUS_DATABASE_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the resource in the following
     format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --request-id=REQUEST_ID
        An optional ID to identify the request. This value is used to identify
        duplicate requests. If you make a request with the same request ID and
        the original request is still in progress or completed, the server
        ignores the second request. This prevents clients from accidentally
        creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases describe - get details of an
        AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases describe
        (AUTONOMOUS_DATABASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of an AutonomousDatabase.

EXAMPLES
    To get an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID in the location us-east4,
    run:

        $ gcloud oracle-database autonomous-databases describe AUTONOMOUS_DATABASE_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the Autonomous Database in the
     following format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases failover

Adapted (not in the official docs): in this help text, the `failover` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`, `PEER_AUTONOMOUS_DATABASE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases failover - failovers a standby
        AutonomousDatabase to a new primary

SYNOPSIS
    gcloud oracle-database autonomous-databases failover AUTONOMOUS_DATABASE
        [--async] [--location=LOCATION]
        [--peer-autonomous-database=PEER_AUTONOMOUS_DATABASE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Failovers an AutonomousDatabase from a standby database to a new primary.

EXAMPLES
    To failover an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID in the location
    us-east4 with primary database name as
    'projects/PROJECT_ID/locations/us-west3/autonomousDatabases/PEER_AUTONOMOUS_DATABASE_ID'
    run:

        $ gcloud oracle-database autonomous-databases failover AUTONOMOUS_DATABASE_ID \
            --location=us-east4 \
            --peer-autonomous-database=projects/PROJECT_ID/locations/us-west3/autonomousDatabases/PEER_AUTONOMOUS_DATABASE_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the Autonomous Database in the
     following format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --location on the command line.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --location=LOCATION
        For resources [autonomous_database, peer-autonomous-database], provides
        fallback value for resource location attribute. When the resource's
        full URI path is not provided, location will fallback to this flag
        value.

     AutonomousDatabase resource - The peer database name to fail over to.
     Required for cross-region standby, and must be omitted for in-region Data
     Guard. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --peer-autonomous-database on the command line
        with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument --peer-autonomous-database on the command line
        with a fully specified name;
      * provide the argument --location on the command line.

     --peer-autonomous-database=PEER_AUTONOMOUS_DATABASE
        ID of the autonomousDatabase or fully qualified identifier for the
        autonomousDatabase.

        To set the autonomous-database attribute:
        * provide the argument --peer-autonomous-database on the command
          line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases generate-wallet

Adapted (not in the official docs): in this help text, the `generate-wallet` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases generate-wallet - generate
        wallet for an AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases generate-wallet
        (AUTONOMOUS_DATABASE : --location=LOCATION) --password=PASSWORD
        [--is-regional] [--type=TYPE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Generate wallet for an AutonomousDatabase, Content is base64 encoded zip
    archive.

EXAMPLES
    To generate wallet for an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID with
    password 123Abpassword, to encrypt the keys inside the wallet in the
    location us-east4, run:

        $ gcloud oracle-database autonomous-databases generate-wallet \
            AUTONOMOUS_DATABASE_ID --location=us-east4 --password=123Abpassword \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the Autonomous Database in the
     following format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --password=PASSWORD
        The password used to encrypt the keys inside the wallet. The password
        must be a minimum of 8 characters.

OPTIONAL FLAGS
     --is-regional
        True when requesting regional connection strings in PDB connect info,
        applicable to cross-region Data Guard only.

     --type=TYPE
        The type of wallet generation for the Autonomous Database. The default
        value is SINGLE. TYPE must be one of:

         all
            Used to generate wallet for all databases in the region.
         single
            Used to generate wallet for a single database.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases get-refreshable-clones

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases get-refreshable-clones - get
        refreshable clones for an AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases get-refreshable-clones
        (AUTONOMOUS_DATABASE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get refreshable clones for an AutonomousDatabase.

EXAMPLES
    To get all refreshable clones for an AutonomousDatabase with id
    my-instance, run:

        $ gcloud oracle-database autonomous-databases \
            get-refreshable-clones my-instance --location=us-east4

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The Autonomous Database resource whose
     refreshable clones are to be listed. Format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases list

```text
NAME
    gcloud oracle-database autonomous-databases list - list all
        AutonomousDatabases

SYNOPSIS
    gcloud oracle-database autonomous-databases list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all AutonomousDatabases.

EXAMPLES
    To list all AutonomousDatabases in the location us-east4, run:

        $ gcloud oracle-database autonomous-databases list \
            --location=us-east4

REQUIRED FLAGS
     Location resource - The parent value for the Autonomous Database in the
     following format: projects/{project}/locations/{location}. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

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

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases refresh

Adapted (not in the official docs): in this help text, the `refresh` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases refresh - refresh an
        AutonomousDatabase clone

SYNOPSIS
    gcloud oracle-database autonomous-databases refresh
        (AUTONOMOUS_DATABASE : --location=LOCATION)
        --refresh-cutoff-time=REFRESH_CUTOFF_TIME [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Refresh an AutonomousDatabase clone to data from a specified point-in-time.
    The --refresh-cutoff-time timestamp must be at least 1 minute in the past,
    at most 7 days in the past, and later than the previous refresh point. If
    more than 7 days pass without a refresh, the clone automatically
    disconnects from its source database and you must re-clone the database.

EXAMPLES
    To refresh an AutonomousDatabase clone with id AUTONOMOUS_DATABASE_ID in location
    us-east4 to data from point-in-time 2026-01-24T12:00:00Z, run:

        $ gcloud oracle-database autonomous-databases refresh AUTONOMOUS_DATABASE_ID \
            --location=us-east4 --refresh-cutoff-time=2026-01-24T12:00:00Z \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the AutonomousDatabase resource.
     Format:
     projects/{project}/location/{location}/autonomousDatabases/{autonomous_database}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --refresh-cutoff-time=REFRESH_CUTOFF_TIME
        The timestamp to which the Autonomous Database refreshable clone will
        be refreshed. Changes made in the primary database after this timestamp
        are not part of the data refresh.

        The timestamp must be at least 1 minute in the past, at most 7 days in
        the past, and later than the previous refresh point. If more than 7
        days pass without a refresh, the clone automatically disconnects from
        its source database and you must re-clone the database.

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

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases restart

Adapted (not in the official docs): in this help text, the `restart` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases restart - restarts an
        AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases restart
        (AUTONOMOUS_DATABASE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restarts an AutonomousDatabase which is in Running state.

EXAMPLES
    To restart an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID in the location
    us-east4, run:

        $ gcloud oracle-database autonomous-databases restart AUTONOMOUS_DATABASE_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the Autonomous Database in the
     following format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases restore

Adapted (not in the official docs): in this help text, the `restore` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases restore - restore an
        AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases restore
        (AUTONOMOUS_DATABASE : --location=LOCATION) --restore-time=RESTORE_TIME
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Restore an AutonomousDatabase to the state at specified restore-time.

EXAMPLES
    To restore an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID at restore-time
    2024-05-01T00:00:00.000Z in the location us-east4 , The restore-time is the
    'endTime' property of a backup. run:

        $ gcloud oracle-database autonomous-databases restore AUTONOMOUS_DATABASE_ID \
            --location=us-east4 --restore-time=2024-05-01T00:00:00.000Z \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the Autonomous Database in the
     following format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --restore-time=RESTORE_TIME
        The time and date to restore the database to.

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

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases start - starts an
        AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases start
        (AUTONOMOUS_DATABASE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Starts an AutonomousDatabase which is in Stopped state.

EXAMPLES
    To start an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID in the location
    us-east4, run:

        $ gcloud oracle-database autonomous-databases start AUTONOMOUS_DATABASE_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the Autonomous Database in the
     following format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

### gcloud oracle-database autonomous-databases stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTONOMOUS_DATABASE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database autonomous-databases stop - stops an
        AutonomousDatabase

SYNOPSIS
    gcloud oracle-database autonomous-databases stop
        (AUTONOMOUS_DATABASE : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Stops an AutonomousDatabase which is in Running state.

EXAMPLES
    To stop an AutonomousDatabase with id AUTONOMOUS_DATABASE_ID in the location us-east4,
    run:

        $ gcloud oracle-database autonomous-databases stop AUTONOMOUS_DATABASE_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutonomousDatabase resource - The name of the Autonomous Database in the
     following format:
     projects/{project}/locations/{location}/autonomousDatabases/{autonomous_database}.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument autonomous_database on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTONOMOUS_DATABASE
          ID of the autonomousDatabase or fully qualified identifier for the
          autonomousDatabase.

          To set the autonomous_database attribute:
          + provide the argument autonomous_database on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the autonomousDatabase resource.

          To set the location attribute:
          + provide the argument autonomous_database on the command line with
            a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the oracledatabase/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/oracle/database/docs
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud oracle-database autonomous-databases create` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases create` | `--admin-password=ADMIN_PASSWORD` | FLAGS | The password for the default ADMIN user. |
| `gcloud oracle-database autonomous-databases create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database autonomous-databases create` | `--cidr=CIDR` | FLAGS | The subnet CIDR range for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--database=DATABASE` | FLAGS | The name of the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--display-name=DISPLAY_NAME` | FLAGS | The display name for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--labels=[LABELS,...]` | FLAGS | The labels or tags associated with the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--location=LOCATION` | FLAGS | For resources \[autonomous\_database, encryption-key-kms, odb-network, odb-subnet, source-config-autonomous-database, source-config-autonomous-database-backup\], provides fallback value for resource location attribute. |
| `gcloud oracle-database autonomous-databases create` | `--network=NETWORK` | FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud oracle-database autonomous-databases create` | `--odb-network=ODB_NETWORK` | FLAGS | For resources \[odb-network, odb-subnet\], provides fallback value for resource odb-network attribute. |
| `gcloud oracle-database autonomous-databases create` | `--odb-subnet=ODB_SUBNET` | FLAGS | ID of the odbSubnet or fully qualified identifier for the odbSubnet. |
| `gcloud oracle-database autonomous-databases create` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database autonomous-databases create` | `--admin-password-secret-version=ADMIN_PASSWORD_SECRET_VERSION` | FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud oracle-database autonomous-databases create` | `--secret=SECRET` | FLAGS | The secret id of the secretVersion resource. |
| `gcloud oracle-database autonomous-databases create` | `--properties-db-workload=PROPERTIES_DB_WORKLOAD` | FLAGS | The workload type of the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-license-type=PROPERTIES_LICENSE_TYPE` | FLAGS | The license type used for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-allowlisted-ips=[PROPERTIES_ALLOWLISTED_IPS,...]` | FLAGS | The list of allowlisted IP addresses for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-backup-retention-period-days=PROPERTIES_BACKUP_RETENTION_PERIOD_DAYS` | FLAGS | The retention period for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-character-set=PROPERTIES_CHARACTER_SET` | FLAGS | The character set for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-compute-count=PROPERTIES_COMPUTE_COUNT` | FLAGS | The number of compute servers for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-cpu-core-count=PROPERTIES_CPU_CORE_COUNT` | FLAGS | The number of CPU cores to be made available to the database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-customer-contacts=[email=EMAIL]` | FLAGS | The list of customer contacts. |
| `gcloud oracle-database autonomous-databases create` | `--properties-data-storage-size-gb=PROPERTIES_DATA_STORAGE_SIZE_GB` | FLAGS | The size of the data stored in the database, in gigabytes. |
| `gcloud oracle-database autonomous-databases create` | `--properties-data-storage-size-tb=PROPERTIES_DATA_STORAGE_SIZE_TB` | FLAGS | The size of the data stored in the database, in terabytes. |
| `gcloud oracle-database autonomous-databases create` | `--properties-db-edition=PROPERTIES_DB_EDITION` | FLAGS | The edition of the Autonomous Databases. |
| `gcloud oracle-database autonomous-databases create` | `--properties-db-version=PROPERTIES_DB_VERSION` | FLAGS | The Oracle Database version for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-is-auto-scaling-enabled` | FLAGS | This field indicates if auto scaling is enabled for the Autonomous Database CPU core count. |
| `gcloud oracle-database autonomous-databases create` | `--properties-is-storage-auto-scaling-enabled` | FLAGS | This field indicates if auto scaling is enabled for the Autonomous Database storage. |
| `gcloud oracle-database autonomous-databases create` | `--properties-local-adg-auto-failover-max-data-loss-limit-duration=PROPERTIES_LOCAL_ADG_AUTO_FAILOVER_MAX_DATA_LOSS_LIMIT_DURATION` | FLAGS | This field indicates the maximum data loss limit for an Autonomous Database, in seconds. |
| `gcloud oracle-database autonomous-databases create` | `--properties-local-data-guard-enabled` | FLAGS | Indicates whether the Autonomous Database has a local (in-region) standby database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-maintenance-schedule-type=PROPERTIES_MAINTENANCE_SCHEDULE_TYPE` | FLAGS | The maintenance schedule of the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-mtls-connection-required` | FLAGS | This field specifies if the Autonomous Database requires mTLS connections. |
| `gcloud oracle-database autonomous-databases create` | `--properties-n-character-set=PROPERTIES_N_CHARACTER_SET` | FLAGS | The national character set for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-private-endpoint-ip=PROPERTIES_PRIVATE_ENDPOINT_IP` | FLAGS | The private endpoint IP address for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-private-endpoint-label=PROPERTIES_PRIVATE_ENDPOINT_LABEL` | FLAGS | The private endpoint label for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--properties-refreshable-clone` | FLAGS | Indicates if the Autonomous Database is a refreshable clone. |
| `gcloud oracle-database autonomous-databases create` | `--properties-secret-id=PROPERTIES_SECRET_ID` | FLAGS | The ID of the Oracle Cloud Infrastructure vault secret. |
| `gcloud oracle-database autonomous-databases create` | `--properties-vault-id=PROPERTIES_VAULT_ID` | FLAGS | The ID of the Oracle Cloud Infrastructure vault. |
| `gcloud oracle-database autonomous-databases create` | `--encryption-key-provider=ENCRYPTION_KEY_PROVIDER` | FLAGS | The provider of the encryption key. |
| `gcloud oracle-database autonomous-databases create` | `--encryption-key-kms=ENCRYPTION_KEY_KMS` | FLAGS | ID of the cryptoKey or fully qualified identifier for the cryptoKey. |
| `gcloud oracle-database autonomous-databases create` | `--key-ring=KEY_RING` | FLAGS | The keyRing id of the cryptoKey resource. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-auto-refresh-frequency-seconds=SOURCE_CONFIG_AUTO_REFRESH_FREQUENCY_SECONDS` | FLAGS | The frequency in seconds a refreshable clone is refreshed after auto-refresh is enabled. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-auto-refresh-point-lag-seconds=SOURCE_CONFIG_AUTO_REFRESH_POINT_LAG_SECONDS` | FLAGS | The time, in seconds, the data of the automatic refreshable clone lags the primary database at the point of refresh. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-auto-refresh-start-time=SOURCE_CONFIG_AUTO_REFRESH_START_TIME` | FLAGS | The date and time that auto-refreshing will begin for an Autonomous Database refreshable clone. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-automatic-backups-replication-enabled` | FLAGS | This field specifies if the replication of automatic backups is enabled when creating a Data Guard. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-autonomous-database=SOURCE_CONFIG_AUTONOMOUS_DATABASE` | FLAGS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-autonomous-database-backup=SOURCE_CONFIG_AUTONOMOUS_DATABASE_BACKUP` | FLAGS | ID of the autonomousDatabaseBackup or fully qualified identifier for the autonomousDatabaseBackup. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-backup-time=SOURCE_CONFIG_BACKUP_TIME` | FLAGS | The timestamp specified for the point-in-time clone of the source Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-clone-type=SOURCE_CONFIG_CLONE_TYPE` | FLAGS | The clone type of the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-refreshable-mode=SOURCE_CONFIG_REFRESHABLE_MODE` | FLAGS | The refresh mode of the clone. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-type=SOURCE_CONFIG_TYPE` | FLAGS | The source type of the Autonomous Database. |
| `gcloud oracle-database autonomous-databases create` | `--source-config-use-latest-available-backup` | FLAGS | Clone from latest available backup timestamp. |
| `gcloud oracle-database autonomous-databases delete` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database autonomous-databases delete` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database autonomous-databases describe` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases failover` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases failover` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database autonomous-databases failover` | `--location=LOCATION` | FLAGS | For resources \[autonomous\_database, peer-autonomous-database\], provides fallback value for resource location attribute. |
| `gcloud oracle-database autonomous-databases failover` | `--peer-autonomous-database=PEER_AUTONOMOUS_DATABASE` | FLAGS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases generate-wallet` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases generate-wallet` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases generate-wallet` | `--password=PASSWORD` | REQUIRED FLAGS | The password used to encrypt the keys inside the wallet. |
| `gcloud oracle-database autonomous-databases generate-wallet` | `--is-regional` | OPTIONAL FLAGS | True when requesting regional connection strings in PDB connect info, applicable to cross-region Data Guard only. |
| `gcloud oracle-database autonomous-databases generate-wallet` | `--type=TYPE` | OPTIONAL FLAGS | The type of wallet generation for the Autonomous Database. |
| `gcloud oracle-database autonomous-databases get-refreshable-clones` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases get-refreshable-clones` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud oracle-database autonomous-databases list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database autonomous-databases list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database autonomous-databases list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database autonomous-databases list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database autonomous-databases list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud oracle-database autonomous-databases refresh` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases refresh` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases refresh` | `--refresh-cutoff-time=REFRESH_CUTOFF_TIME` | REQUIRED FLAGS | The timestamp to which the Autonomous Database refreshable clone will be refreshed. |
| `gcloud oracle-database autonomous-databases refresh` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database autonomous-databases restart` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases restart` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases restart` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database autonomous-databases restore` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases restore` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases restore` | `--restore-time=RESTORE_TIME` | REQUIRED FLAGS | The time and date to restore the database to. |
| `gcloud oracle-database autonomous-databases restore` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database autonomous-databases start` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases start` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases start` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database autonomous-databases stop` | `AUTONOMOUS_DATABASE` | POSITIONAL ARGUMENTS | ID of the autonomousDatabase or fully qualified identifier for the autonomousDatabase. |
| `gcloud oracle-database autonomous-databases stop` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the autonomousDatabase resource. |
| `gcloud oracle-database autonomous-databases stop` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `failover` / `generate-wallet` / `refresh` / `restart` / `restore` / `start` / `stop` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AUTONOMOUS_DATABASE_ID`, `PEER_AUTONOMOUS_DATABASE_ID`, `NETWORK_PROJECT_ID`, `ODB_NETWORK_ID`, `ODB_SUBNET_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud oracle-database autonomous-databases get-refreshable-clones` example on the same line as the sentence before it ("... run:        $ gcloud oracle-database autonomous-databases get-refreshable-clones ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example gives the VPC network as `projects/my-project/locations/global/networks/default`, but the `--network` resource format in the same help is `projects/{project}/global/networks/{network}`; the runnable form uses `projects/PROJECT_ID/global/networks/default`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the example passes the API enum name in uppercase (for example `LICENSE_INCLUDED`, `DW`, `GOOGLE_MANAGED`, `SMART_STORAGE`), while the flag description lists the choices in lowercase (`license-included`, `dw`, `google-managed`, `smart-storage`); the runnable form uses the documented lowercase choices (gcloud 593.0.0 also accepts the uppercase names).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/autonomous-databases (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

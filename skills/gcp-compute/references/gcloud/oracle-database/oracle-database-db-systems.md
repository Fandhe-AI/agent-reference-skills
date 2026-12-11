---
source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/db-systems
---

# gcloud oracle-database db-systems

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud oracle-database db-systems create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DATABASE_PLUGGABLE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database db-systems create - create a new DbSystem

SYNOPSIS
    gcloud oracle-database db-systems create DB_SYSTEM
        --display-name=DISPLAY_NAME --odb-subnet=ODB_SUBNET [--async]
        [--gcp-oracle-zone=GCP_ORACLE_ZONE] [--labels=[LABELS,...]]
        [--location=LOCATION] [--odb-network=ODB_NETWORK]
        [--request-id=REQUEST_ID] [--secret=SECRET]
        [[--properties-compute-count=PROPERTIES_COMPUTE_COUNT
          --properties-database-edition=PROPERTIES_DATABASE_EDITION
          --properties-initial-data-storage-size-gb=PROPERTIES_INITIAL_DATA_STORAGE_SIZE_GB --properties-license-model=PROPERTIES_LICENSE_MODEL --properties-shape=PROPERTIES_SHAPE --properties-ssh-public-keys=[PROPERTIES_SSH_PUBLIC_KEYS,
          ...]
          : --db-system-options-storage-management=DB_SYSTEM_OPTIONS_STORAGE_MANAGEMENT --properties-compute-model=PROPERTIES_COMPUTE_MODEL --properties-data-storage-size-gb=PROPERTIES_DATA_STORAGE_SIZE_GB --properties-domain=PROPERTIES_DOMAIN --properties-hostname-prefix=PROPERTIES_HOSTNAME_PREFIX --properties-memory-size-gb=PROPERTIES_MEMORY_SIZE_GB --properties-node-count=PROPERTIES_NODE_COUNT --properties-private-ip=PROPERTIES_PRIVATE_IP --properties-reco-storage-size-gb=PROPERTIES_RECO_STORAGE_SIZE_GB --data-collection-options-is-diagnostics-events-enabled --data-collection-options-is-incident-logs-enabled [--db-home-version=DB_HOME_VERSION (--database-admin-password=DATABASE_ADMIN_PASSWORD --database-admin-password-secret-version=DATABASE_ADMIN_PASSWORD_SECRET_VERSION --database-character-set=DATABASE_CHARACTER_SET --database-db-home-name=DATABASE_DB_HOME_NAME --database-db-name=DATABASE_DB_NAME --database-db-unique-name=DATABASE_DB_UNIQUE_NAME --database-id=DATABASE_ID --database-name=DATABASE_NAME --database-ncharacter-set=DATABASE_NCHARACTER_SET --database-pluggable-id=DATABASE_PLUGGABLE_ID --database-pluggable-name=DATABASE_PLUGGABLE_NAME --database-tde-wallet-password=DATABASE_TDE_WALLET_PASSWORD --database-tde-wallet-password-secret-version=DATABASE_TDE_WALLET_PASSWORD_SECRET_VERSION [--properties-db-version=PROPERTIES_DB_VERSION : --db-backup-config-auto-enabled --db-backup-config-auto-full-day=DB_BACKUP_CONFIG_AUTO_FULL_DAY --db-backup-config-auto-full-window=DB_BACKUP_CONFIG_AUTO_FULL_WINDOW --db-backup-config-auto-incremental-window=DB_BACKUP_CONFIG_AUTO_INCREMENTAL_WINDOW --db-backup-config-deletion-policy=DB_BACKUP_CONFIG_DELETION_POLICY --db-backup-config-destination-details=[type=TYPE] --db-backup-config-retention-period-days=DB_BACKUP_CONFIG_RETENTION_PERIOD_DAYS]) : --db-home-display-name=DB_HOME_DISPLAY_NAME --db-home-is-unified-auditing-enabled] --time-zone-id=TIME_ZONE_ID --time-zone-version=TIME_ZONE_VERSION]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new DbSystem.

EXAMPLES
    Choose an available db-version in your location by running gcloud
    oracle-database db-versions list --location=us-east4. Choose an available
    db-system-initial-storage-size in your location by running gcloud
    oracle-database db-system-initial-storage-sizes list --location=us-east4.
    Choose an available shape in your location by running gcloud
    oracle-database db-system-shapes list --location=us-east4. To create
    DbSystem with id my-db-system in the location us-east4 with display-name my
    db system, run:

        $ gcloud oracle-database db-systems create my-db-system \
            --location=us-east4 --display-name="my db system" \
            --properties-db-home-db-version=xx.0.0.0 \
            --properties-db-system-initial-storage-size=1000 \
            --properties-shape=VM.FOO \
            --project=PROJECT_ID

    To create a DbSystem with pluggable database parameters specified, run:

        $ gcloud oracle-database db-systems create my-db-system \
            --location=us-east4 --display-name="my db system" \
            --properties-db-home-db-version=xx.0.0.0 \
            --properties-db-system-initial-storage-size=1000 \
            --properties-shape=VM.FOO --database-pluggable-id=DATABASE_PLUGGABLE_ID \
            --database-pluggable-name=my_pdb_name \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DbSystem resource - Identifier. The name of the DbSystem resource in the
     following format:
     projects/{project}/locations/{region}/dbSystems/{db_system} This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument db_system on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument db_system on the command line with a fully
        specified name;
      * provide the argument --location on the command line.

     This must be specified.

       DB_SYSTEM
          ID of the dbSystem or fully qualified identifier for the dbSystem.

          To set the db_system attribute:
          + provide the argument db_system on the command line.

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        The display name for the System db. The name does not have to be unique
        within your project.

     OdbSubnet resource - The name of the OdbSubnet associated with the
     DbSystem for IP allocation. Format:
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

     This must be specified.

       --odb-subnet=ODB_SUBNET
          ID of the odbSubnet or fully qualified identifier for the odbSubnet.

          To set the odb-subnet attribute:
          + provide the argument --odb-subnet on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --gcp-oracle-zone=GCP_ORACLE_ZONE
        The GCP Oracle zone where Oracle DbSystem is hosted. Example:
        us-east4-b-r2. If not specified, the system will pick a zone based on
        availability.

     --labels=[LABELS,...]
        The labels or tags associated with the DbSystem.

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
        For resources [db_system, odb-network, odb-subnet], provides fallback
        value for resource location attribute. When the resource's full URI
        path is not provided, location will fallback to this flag value.

     --odb-network=ODB_NETWORK
        For resources [odb-network, odb-subnet], provides fallback value for
        resource odb-network attribute. When the resource's full URI path is
        not provided, odb-network will fallback to this flag value.

     --request-id=REQUEST_ID
        An optional request ID to identify requests. Specify a unique request
        ID so that if you must retry your request, the server will know to
        ignore the request if it has already been completed. The server will
        guarantee that for at least 60 minutes since the first request.

        For example, consider a situation where you make an initial request and
        the request times out. If you make the request again with the same
        request ID, the server can check if original operation with the same
        request ID was received, and if so, will ignore the second request.
        This prevents clients from accidentally creating duplicate commitments.

        The request ID must be a valid UUID with the exception that zero UUID
        is not supported (00000000-0000-0000-0000-000000000000).

     --secret=SECRET
        For resources [database-admin-password-secret-version,
        database-tde-wallet-password-secret-version], provides fallback value
        for resource secret attribute. When the resource's full URI path is not
        provided, secret will fallback to this flag value.

     The properties of a DbSystem.

     --properties-compute-count=PROPERTIES_COMPUTE_COUNT
        The number of CPU cores to enable for the DbSystem.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --properties-database-edition=PROPERTIES_DATABASE_EDITION
        The database edition of the DbSystem. PROPERTIES_DATABASE_EDITION must
        be one of:

         enterprise-edition
            The database edition is Enterprise.
         enterprise-edition-high-performance
            The database edition is Enterprise Edition.
         standard-edition
            The database edition is Standard.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --properties-initial-data-storage-size-gb=PROPERTIES_INITIAL_DATA_STORAGE_SIZE_GB
        The initial data storage size in GB.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --properties-license-model=PROPERTIES_LICENSE_MODEL
        The license model of the DbSystem. PROPERTIES_LICENSE_MODEL must be one
        of:

         bring-your-own-license
            The license model is bring your own license.
         license-included
            The license model is included.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --properties-shape=PROPERTIES_SHAPE
        Shape of DB System.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --properties-ssh-public-keys=[PROPERTIES_SSH_PUBLIC_KEYS,...]
        SSH public keys to be stored with the DbSystem.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     Details of the DbSystem Options.

     --db-system-options-storage-management=DB_SYSTEM_OPTIONS_STORAGE_MANAGEMENT
        The storage option used in DB system.
        DB_SYSTEM_OPTIONS_STORAGE_MANAGEMENT must be one of:

         asm
            Automatic storage management. This option is not supported. Only
            LVM is supported.
         lvm
            Logical Volume management.

     --properties-compute-model=PROPERTIES_COMPUTE_MODEL
        The compute model of the DbSystem. PROPERTIES_COMPUTE_MODEL must be one
        of:

         ecpu
            The compute model is virtual.
         ocpu
            Deprecated: This option is not supported. Please use ECPU instead.
            The compute model is physical.

     --properties-data-storage-size-gb=PROPERTIES_DATA_STORAGE_SIZE_GB
        The data storage size in GB that is currently available to DbSystems.
        The value is same as initial_data_storage_size_gb. This can be modified
        from OCI console.

     --properties-domain=PROPERTIES_DOMAIN
        The host domain name of the DbSystem.

     --properties-hostname-prefix=PROPERTIES_HOSTNAME_PREFIX
        Prefix for DB System host names.

     --properties-memory-size-gb=PROPERTIES_MEMORY_SIZE_GB
        The memory size in GB. This value can not be set and is automatically
        calculated based on the number of ECPUs allocated to the DbSystem.

     --properties-node-count=PROPERTIES_NODE_COUNT
        The number of nodes to launch for a virtual machine DbSystem. By
        default this will be set to 1.

     --properties-private-ip=PROPERTIES_PRIVATE_IP
        The private IP address of the DbSystem.

     --properties-reco-storage-size-gb=PROPERTIES_RECO_STORAGE_SIZE_GB
        The reco/redo storage size in GB. The value for recovery storage size
        is based on the available data storage size.

     Data collection options for DbSystem.

     --data-collection-options-is-diagnostics-events-enabled
        Indicates whether to enable data collection for diagnostics.

     --data-collection-options-is-incident-logs-enabled
        Indicates whether to enable incident logs and trace collection.

     Details of the Database Home resource.

     --db-home-version=DB_HOME_VERSION
        A valid Oracle Database version. For a list of supported versions, use
        the ListDbVersions operation.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --db-home-display-name=DB_HOME_DISPLAY_NAME
        The display name for the Database Home. The name does not have to be
        unique within your project.

     --db-home-is-unified-auditing-enabled
        Whether unified auditing is enabled for the Database Home.

     Details of the Database resource.
     https://docs.oracle.com/en-us/iaas/api/#/en/database/20160918/Database/

     At least one of these must be specified:

       --database-admin-password=DATABASE_ADMIN_PASSWORD
          The password for the default ADMIN user. Note: Only one of
          admin_password_secret_version or admin_password can be populated.

       SecretVersion resource - The resource name of a secret version in Secret
       Manager which contains the database admin user's password. Format:
       projects/{project}/secrets/{secret}/versions/{version}. Note: Only one
       of admin_password_secret_version or admin_password can be populated.
       This represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --database-admin-password-secret-version on
          the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the secret attribute:
        + provide the argument --database-admin-password-secret-version on
          the command line with a fully specified name;
        + provide the argument --secret on the command line.

       --database-admin-password-secret-version=DATABASE_ADMIN_PASSWORD_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret-version attribute:
          + provide the argument --database-admin-password-secret-version on
            the command line.

       --database-character-set=DATABASE_CHARACTER_SET
          The character set for the database. The default is AL32UTF8.

       --database-db-home-name=DATABASE_DB_HOME_NAME
          The name of the DbHome resource associated with the Database.

       --database-db-name=DATABASE_DB_NAME
          The database name. The name must begin with an alphabetic character
          and can contain a maximum of eight alphanumeric characters. Special
          characters are not permitted.

       --database-db-unique-name=DATABASE_DB_UNIQUE_NAME
          The DB_UNIQUE_NAME of the Oracle Database being backed up.

       --database-id=DATABASE_ID
          The database ID of the Database.

       --database-name=DATABASE_NAME
          Identifier. The name of the Database resource in the following
          format: projects/{project}/locations/{region}/databases/{database}

       --database-ncharacter-set=DATABASE_NCHARACTER_SET
          The national character set for the database. The default is
          AL16UTF16.

       --database-pluggable-id=DATABASE_PLUGGABLE_ID
          The ID of the pluggable database associated with the Database. The ID
          must be unique within the project and location.

       --database-pluggable-name=DATABASE_PLUGGABLE_NAME
          The pluggable database associated with the Database. The name must
          begin with an alphabetic character and can contain a maximum of
          thirty alphanumeric characters.

       --database-tde-wallet-password=DATABASE_TDE_WALLET_PASSWORD
          The TDE wallet password for the database. Note: Only one of
          tde_wallet_password_secret_version or tde_wallet_password can be
          populated.

       SecretVersion resource - The resource name of a secret version in Secret
       Manager which contains the TDE wallet password for the database. Format:
       projects/{project}/secrets/{secret}/versions/{version}. Note: Only one
       of tde_wallet_password_secret_version or tde_wallet_password can be
       populated. This represents a Cloud resource. (NOTE) Some attributes are
       not given arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --database-tde-wallet-password-secret-version
          on the command line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the secret attribute:
        + provide the argument --database-tde-wallet-password-secret-version
          on the command line with a fully specified name;
        + provide the argument --secret on the command line.

       --database-tde-wallet-password-secret-version=DATABASE_TDE_WALLET_PASSWORD_SECRET_VERSION
          ID of the secretVersion or fully qualified identifier for the
          secretVersion.

          To set the secret-version attribute:
          + provide the argument
            --database-tde-wallet-password-secret-version on the command line.

       The properties of a Database.

       --properties-db-version=PROPERTIES_DB_VERSION
          The Oracle Database version.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Backup Options for the Database.

       --db-backup-config-auto-enabled
          If set to true, enables automatic backups on the database.

       --db-backup-config-auto-full-day=DB_BACKUP_CONFIG_AUTO_FULL_DAY
          The day of the week on which the full backup should be performed on
          the database. If no value is provided, it will default to Sunday.
          DB_BACKUP_CONFIG_AUTO_FULL_DAY must be one of:

           friday
              Friday
           monday
              Monday
           saturday
              Saturday
           sunday
              Sunday
           thursday
              Thursday
           tuesday
              Tuesday
           wednesday
              Wednesday

       --db-backup-config-auto-full-window=DB_BACKUP_CONFIG_AUTO_FULL_WINDOW
          The window in which the full backup should be performed on the
          database. If no value is provided, the default is anytime.
          DB_BACKUP_CONFIG_AUTO_FULL_WINDOW must be one of:

           slot-eight
              2:00 PM - 4:00 PM
           slot-eleven
              8:00 PM - 10:00 PM
           slot-five
              8:00 AM - 10:00 AM
           slot-four
              6:00 AM - 8:00 AM
           slot-nine
              4:00 PM - 6:00 PM
           slot-one
              12:00 AM - 2:00 AM
           slot-seven
              12:00 PM - 2:00 PM
           slot-six
              10:00 AM - 12:00 PM
           slot-ten
              6:00 PM - 8:00 PM
           slot-three
              4:00 AM - 6:00 AM
           slot-twelve
              10:00 PM - 12:00 AM
           slot-two
              2:00 AM - 4:00 AM

       --db-backup-config-auto-incremental-window=DB_BACKUP_CONFIG_AUTO_INCREMENTAL_WINDOW
          The window in which the incremental backup should be performed on the
          database. If no value is provided, the default is anytime except the
          auto full backup day. DB_BACKUP_CONFIG_AUTO_INCREMENTAL_WINDOW must
          be one of:

           slot-eight
              2:00 PM - 4:00 PM
           slot-eleven
              8:00 PM - 10:00 PM
           slot-five
              8:00 AM - 10:00 AM
           slot-four
              6:00 AM - 8:00 AM
           slot-nine
              4:00 PM - 6:00 PM
           slot-one
              12:00 AM - 2:00 AM
           slot-seven
              12:00 PM - 2:00 PM
           slot-six
              10:00 AM - 12:00 PM
           slot-ten
              6:00 PM - 8:00 PM
           slot-three
              4:00 AM - 6:00 AM
           slot-twelve
              10:00 PM - 12:00 AM
           slot-two
              2:00 AM - 4:00 AM

       --db-backup-config-deletion-policy=DB_BACKUP_CONFIG_DELETION_POLICY
          This defines when the backups will be deleted after Database
          termination. DB_BACKUP_CONFIG_DELETION_POLICY must be one of:

           delete-after-retention-period
              Keeps the backups as per the policy defined for database backups.
           delete-immediately
              Keeps the backup for predefined time i.e. 72 hours and then
              delete permanently.

       --db-backup-config-destination-details=[type=TYPE]
          Details of the database backup destinations.

           type
              The type of the database backup destination.

          Shorthand Example:

              --db-backup-config-destination-details=type=string --db-backup-config-destination-details=type=string

          JSON Example:

              --db-backup-config-destination-details='[{"type": "string"}]'

          File Example:

              --db-backup-config-destination-details=path_to_file.(yaml|json)

       --db-backup-config-retention-period-days=DB_BACKUP_CONFIG_RETENTION_PERIOD_DAYS
          The number of days an automatic backup is retained before being
          automatically deleted. This value determines the earliest point in
          time to which a database can be restored. Min: 1, Max: 60.

     Represents a time zone from the IANA Time Zone Database
     (https://www.iana.org/time-zones).

     --time-zone-id=TIME_ZONE_ID
        IANA Time Zone Database time zone. For example "America/New_York".

     --time-zone-version=TIME_ZONE_VERSION
        IANA Time Zone Database version number. For example "2019a".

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

### gcloud oracle-database db-systems delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DB_SYSTEM_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database db-systems delete - delete a DbSystem

SYNOPSIS
    gcloud oracle-database db-systems delete (DB_SYSTEM : --location=LOCATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a DbSystem.

EXAMPLES
    To delete a DbSystem with id DB_SYSTEM_ID in the location us-east4, run:

        $ gcloud oracle-database db-systems delete DB_SYSTEM_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DbSystem resource - The name of the DbSystem in the following format:
     projects/{project}/locations/{location}/dbSystems/{db_system}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument db_system on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DB_SYSTEM
          ID of the dbSystem or fully qualified identifier for the dbSystem.

          To set the db_system attribute:
          + provide the argument db_system on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dbSystem resource.

          To set the location attribute:
          + provide the argument db_system on the command line with a fully
            specified name;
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

### gcloud oracle-database db-systems describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DB_SYSTEM_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database db-systems describe - get details of a DbSystem

SYNOPSIS
    gcloud oracle-database db-systems describe
        (DB_SYSTEM : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get details of a DbSystem.

EXAMPLES
    To get a DbSystem with id DB_SYSTEM_ID in the location us-east4, run:

        $ gcloud oracle-database db-systems describe DB_SYSTEM_ID \
            --location=us-east4 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DbSystem resource - The name of the DbSystem in the following format:
     projects/{project}/locations/{location}/dbSystems/{db_system}. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument db_system on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DB_SYSTEM
          ID of the dbSystem or fully qualified identifier for the dbSystem.

          To set the db_system attribute:
          + provide the argument db_system on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dbSystem resource.

          To set the location attribute:
          + provide the argument db_system on the command line with a fully
            specified name;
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

### gcloud oracle-database db-systems list

```text
NAME
    gcloud oracle-database db-systems list - list all DbSystems

SYNOPSIS
    gcloud oracle-database db-systems list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all DbSystems.

EXAMPLES
    To list all DbSystems in the location us-east4 for a given DbSystem with id
    my-db-system, run:

        $ gcloud oracle-database db-systems list --location=us-east4

REQUIRED FLAGS
     Location resource - The parent value for DbSystems in the following
     format: projects/{project}/locations/{location}. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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

### gcloud oracle-database db-systems update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`DB_SYSTEM_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud oracle-database db-systems update - update labels of a DbSystem

SYNOPSIS
    gcloud oracle-database db-systems update (DB_SYSTEM : --location=LOCATION)
        [--async] [--request-id=REQUEST_ID]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update labels of a DbSystem. Only labels can be updated on this resource;
    use --update-labels, --remove-labels or --clear-labels to manage them.

EXAMPLES
    To add or update labels on a DbSystem with id DB_SYSTEM_ID in the location
    us-east4, run:

        $ gcloud oracle-database db-systems update DB_SYSTEM_ID \
            --location=us-east4 --update-labels=env=prod,team=oasis \
            --project=PROJECT_ID

    To remove the label team from the DbSystem, run:

        $ gcloud oracle-database db-systems update DB_SYSTEM_ID \
            --location=us-east4 --remove-labels=team \
            --project=PROJECT_ID

    To clear all labels from the DbSystem, run:

        $ gcloud oracle-database db-systems update DB_SYSTEM_ID \
            --location=us-east4 --clear-labels \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     DbSystem resource - Identifier. The name of the DbSystem resource in the
     following format:
     projects/{project}/locations/{region}/dbSystems/{db_system} The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument db_system on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       DB_SYSTEM
          ID of the dbSystem or fully qualified identifier for the dbSystem.

          To set the db_system attribute:
          + provide the argument db_system on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the dbSystem resource.

          To set the location attribute:
          + provide the argument db_system on the command line with a fully
            specified name;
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

     Update labels.

     At most one of these can be specified:

       --labels=[LABELS,...]
          Set labels to new value. The labels or tags associated with the
          DbSystem.

           KEY
              Keys must start with a lowercase character and contain only
              hyphens (-), underscores (_), lowercase characters, and numbers.

           VALUE
              Values must contain only hyphens (-), underscores (_), lowercase
              characters, and numbers.

          Shorthand Example:

              --labels=string=string

          JSON Example:

              --labels='{"string": "string"}'

          File Example:

              --labels=path_to_file.(yaml|json)

       Or at least one of these can be specified:

         --update-labels=[UPDATE_LABELS,...]
            Update labels value or add key value pair. The labels or tags
            associated with the DbSystem.

             KEY
                Keys must start with a lowercase character and contain only
                hyphens (-), underscores (_), lowercase characters, and
                numbers.

             VALUE
                Values must contain only hyphens (-), underscores (_),
                lowercase characters, and numbers.

            Shorthand Example:

                --update-labels=string=string

            JSON Example:

                --update-labels='{"string": "string"}'

            File Example:

                --update-labels=path_to_file.(yaml|json)

         At most one of these can be specified:

           --clear-labels
              Clear labels value and set to empty map.

           --remove-labels=REMOVE_LABELS
              Remove existing value from map labels. Sets remove_labels value.

              Shorthand Example:

                  --remove-labels=string,string

              JSON Example:

                  --remove-labels=["string"]

              File Example:

                  --remove-labels=path_to_file.(yaml|json)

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
| `gcloud oracle-database db-systems create` | `DB_SYSTEM` | POSITIONAL ARGUMENTS | ID of the dbSystem or fully qualified identifier for the dbSystem. |
| `gcloud oracle-database db-systems create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name for the System db. |
| `gcloud oracle-database db-systems create` | `--odb-subnet=ODB_SUBNET` | REQUIRED FLAGS | ID of the odbSubnet or fully qualified identifier for the odbSubnet. |
| `gcloud oracle-database db-systems create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database db-systems create` | `--gcp-oracle-zone=GCP_ORACLE_ZONE` | OPTIONAL FLAGS | The GCP Oracle zone where Oracle DbSystem is hosted. |
| `gcloud oracle-database db-systems create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | The labels or tags associated with the DbSystem. |
| `gcloud oracle-database db-systems create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[db\_system, odb-network, odb-subnet\], provides fallback value for resource location attribute. |
| `gcloud oracle-database db-systems create` | `--odb-network=ODB_NETWORK` | OPTIONAL FLAGS | For resources \[odb-network, odb-subnet\], provides fallback value for resource odb-network attribute. |
| `gcloud oracle-database db-systems create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud oracle-database db-systems create` | `--secret=SECRET` | OPTIONAL FLAGS | For resources \[database-admin-password-secret-version, database-tde-wallet-password-secret-version\], provides fallback value for resource secret attribute. |
| `gcloud oracle-database db-systems create` | `--properties-compute-count=PROPERTIES_COMPUTE_COUNT` | OPTIONAL FLAGS | The number of CPU cores to enable for the DbSystem. |
| `gcloud oracle-database db-systems create` | `--properties-database-edition=PROPERTIES_DATABASE_EDITION` | OPTIONAL FLAGS | The database edition of the DbSystem. |
| `gcloud oracle-database db-systems create` | `--properties-initial-data-storage-size-gb=PROPERTIES_INITIAL_DATA_STORAGE_SIZE_GB` | OPTIONAL FLAGS | The initial data storage size in GB. |
| `gcloud oracle-database db-systems create` | `--properties-license-model=PROPERTIES_LICENSE_MODEL` | OPTIONAL FLAGS | The license model of the DbSystem. |
| `gcloud oracle-database db-systems create` | `--properties-shape=PROPERTIES_SHAPE` | OPTIONAL FLAGS | Shape of DB System. |
| `gcloud oracle-database db-systems create` | `--properties-ssh-public-keys=[PROPERTIES_SSH_PUBLIC_KEYS,...]` | OPTIONAL FLAGS | SSH public keys to be stored with the DbSystem. |
| `gcloud oracle-database db-systems create` | `--db-system-options-storage-management=DB_SYSTEM_OPTIONS_STORAGE_MANAGEMENT` | OPTIONAL FLAGS | The storage option used in DB system. |
| `gcloud oracle-database db-systems create` | `--properties-compute-model=PROPERTIES_COMPUTE_MODEL` | OPTIONAL FLAGS | The compute model of the DbSystem. |
| `gcloud oracle-database db-systems create` | `--properties-data-storage-size-gb=PROPERTIES_DATA_STORAGE_SIZE_GB` | OPTIONAL FLAGS | The data storage size in GB that is currently available to DbSystems. |
| `gcloud oracle-database db-systems create` | `--properties-domain=PROPERTIES_DOMAIN` | OPTIONAL FLAGS | The host domain name of the DbSystem. |
| `gcloud oracle-database db-systems create` | `--properties-hostname-prefix=PROPERTIES_HOSTNAME_PREFIX` | OPTIONAL FLAGS | Prefix for DB System host names. |
| `gcloud oracle-database db-systems create` | `--properties-memory-size-gb=PROPERTIES_MEMORY_SIZE_GB` | OPTIONAL FLAGS | The memory size in GB. |
| `gcloud oracle-database db-systems create` | `--properties-node-count=PROPERTIES_NODE_COUNT` | OPTIONAL FLAGS | The number of nodes to launch for a virtual machine DbSystem. |
| `gcloud oracle-database db-systems create` | `--properties-private-ip=PROPERTIES_PRIVATE_IP` | OPTIONAL FLAGS | The private IP address of the DbSystem. |
| `gcloud oracle-database db-systems create` | `--properties-reco-storage-size-gb=PROPERTIES_RECO_STORAGE_SIZE_GB` | OPTIONAL FLAGS | The reco/redo storage size in GB. |
| `gcloud oracle-database db-systems create` | `--data-collection-options-is-diagnostics-events-enabled` | OPTIONAL FLAGS | Indicates whether to enable data collection for diagnostics. |
| `gcloud oracle-database db-systems create` | `--data-collection-options-is-incident-logs-enabled` | OPTIONAL FLAGS | Indicates whether to enable incident logs and trace collection. |
| `gcloud oracle-database db-systems create` | `--db-home-version=DB_HOME_VERSION` | OPTIONAL FLAGS | A valid Oracle Database version. |
| `gcloud oracle-database db-systems create` | `--db-home-display-name=DB_HOME_DISPLAY_NAME` | OPTIONAL FLAGS | The display name for the Database Home. |
| `gcloud oracle-database db-systems create` | `--db-home-is-unified-auditing-enabled` | OPTIONAL FLAGS | Whether unified auditing is enabled for the Database Home. |
| `gcloud oracle-database db-systems create` | `--database-admin-password=DATABASE_ADMIN_PASSWORD` | OPTIONAL FLAGS | The password for the default ADMIN user. |
| `gcloud oracle-database db-systems create` | `--database-admin-password-secret-version=DATABASE_ADMIN_PASSWORD_SECRET_VERSION` | OPTIONAL FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud oracle-database db-systems create` | `--database-character-set=DATABASE_CHARACTER_SET` | OPTIONAL FLAGS | The character set for the database. |
| `gcloud oracle-database db-systems create` | `--database-db-home-name=DATABASE_DB_HOME_NAME` | OPTIONAL FLAGS | The name of the DbHome resource associated with the Database. |
| `gcloud oracle-database db-systems create` | `--database-db-name=DATABASE_DB_NAME` | OPTIONAL FLAGS | The database name. |
| `gcloud oracle-database db-systems create` | `--database-db-unique-name=DATABASE_DB_UNIQUE_NAME` | OPTIONAL FLAGS | The DB\_UNIQUE\_NAME of the Oracle Database being backed up. |
| `gcloud oracle-database db-systems create` | `--database-id=DATABASE_ID` | OPTIONAL FLAGS | The database ID of the Database. |
| `gcloud oracle-database db-systems create` | `--database-name=DATABASE_NAME` | OPTIONAL FLAGS | Identifier. |
| `gcloud oracle-database db-systems create` | `--database-ncharacter-set=DATABASE_NCHARACTER_SET` | OPTIONAL FLAGS | The national character set for the database. |
| `gcloud oracle-database db-systems create` | `--database-pluggable-id=DATABASE_PLUGGABLE_ID` | OPTIONAL FLAGS | The ID of the pluggable database associated with the Database. |
| `gcloud oracle-database db-systems create` | `--database-pluggable-name=DATABASE_PLUGGABLE_NAME` | OPTIONAL FLAGS | The pluggable database associated with the Database. |
| `gcloud oracle-database db-systems create` | `--database-tde-wallet-password=DATABASE_TDE_WALLET_PASSWORD` | OPTIONAL FLAGS | The TDE wallet password for the database. |
| `gcloud oracle-database db-systems create` | `--database-tde-wallet-password-secret-version=DATABASE_TDE_WALLET_PASSWORD_SECRET_VERSION` | OPTIONAL FLAGS | ID of the secretVersion or fully qualified identifier for the secretVersion. |
| `gcloud oracle-database db-systems create` | `--properties-db-version=PROPERTIES_DB_VERSION` | OPTIONAL FLAGS | The Oracle Database version. |
| `gcloud oracle-database db-systems create` | `--db-backup-config-auto-enabled` | OPTIONAL FLAGS | If set to true, enables automatic backups on the database. |
| `gcloud oracle-database db-systems create` | `--db-backup-config-auto-full-day=DB_BACKUP_CONFIG_AUTO_FULL_DAY` | OPTIONAL FLAGS | The day of the week on which the full backup should be performed on the database. |
| `gcloud oracle-database db-systems create` | `--db-backup-config-auto-full-window=DB_BACKUP_CONFIG_AUTO_FULL_WINDOW` | OPTIONAL FLAGS | The window in which the full backup should be performed on the database. |
| `gcloud oracle-database db-systems create` | `--db-backup-config-auto-incremental-window=DB_BACKUP_CONFIG_AUTO_INCREMENTAL_WINDOW` | OPTIONAL FLAGS | The window in which the incremental backup should be performed on the database. |
| `gcloud oracle-database db-systems create` | `--db-backup-config-deletion-policy=DB_BACKUP_CONFIG_DELETION_POLICY` | OPTIONAL FLAGS | This defines when the backups will be deleted after Database termination. |
| `gcloud oracle-database db-systems create` | `--db-backup-config-destination-details=[type=TYPE]` | OPTIONAL FLAGS | Details of the database backup destinations. |
| `gcloud oracle-database db-systems create` | `--db-backup-config-retention-period-days=DB_BACKUP_CONFIG_RETENTION_PERIOD_DAYS` | OPTIONAL FLAGS | The number of days an automatic backup is retained before being automatically deleted. |
| `gcloud oracle-database db-systems create` | `--time-zone-id=TIME_ZONE_ID` | OPTIONAL FLAGS | IANA Time Zone Database time zone. |
| `gcloud oracle-database db-systems create` | `--time-zone-version=TIME_ZONE_VERSION` | OPTIONAL FLAGS | IANA Time Zone Database version number. |
| `gcloud oracle-database db-systems delete` | `DB_SYSTEM` | POSITIONAL ARGUMENTS | ID of the dbSystem or fully qualified identifier for the dbSystem. |
| `gcloud oracle-database db-systems delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dbSystem resource. |
| `gcloud oracle-database db-systems delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database db-systems delete` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database db-systems describe` | `DB_SYSTEM` | POSITIONAL ARGUMENTS | ID of the dbSystem or fully qualified identifier for the dbSystem. |
| `gcloud oracle-database db-systems describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dbSystem resource. |
| `gcloud oracle-database db-systems list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud oracle-database db-systems list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud oracle-database db-systems list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud oracle-database db-systems list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud oracle-database db-systems list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud oracle-database db-systems list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud oracle-database db-systems update` | `DB_SYSTEM` | POSITIONAL ARGUMENTS | ID of the dbSystem or fully qualified identifier for the dbSystem. |
| `gcloud oracle-database db-systems update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the dbSystem resource. |
| `gcloud oracle-database db-systems update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud oracle-database db-systems update` | `--request-id=REQUEST_ID` | FLAGS | An optional ID to identify the request. |
| `gcloud oracle-database db-systems update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud oracle-database db-systems update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud oracle-database db-systems update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud oracle-database db-systems update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`DATABASE_PLUGGABLE_ID`, `DB_SYSTEM_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud oracle-database db-systems create --properties-compute-model ocpu`: "Deprecated: This option is not supported. Please use ECPU instead. The compute model is physical.".
- Incorrect example: the `create` examples pass `--properties-db-home-db-version` and `--properties-db-system-initial-storage-size`, which are not flags of this command; gcloud 593.0.0 rejects them ("unrecognized arguments: --properties-db-home-db-version=xx.0.0.0 (did you mean '--properties-db-version'?) --properties-db-system-initial-storage-size=1000 (did you mean '--properties-initial-data-storage-size-gb'?)"). Build the command from the SYNOPSIS and flags on this page.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/oracle-database/db-systems (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

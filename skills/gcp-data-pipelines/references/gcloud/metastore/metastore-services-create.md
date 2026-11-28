---
source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/create
---

# gcloud metastore services create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud metastore services create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the YAML example in the `--network-config-from-file` description is written as in the flag definition (`consumers:` with `- subnetwork:` items; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud metastore services create - create a Dataproc Metastore service

SYNOPSIS
    gcloud metastore services create (SERVICE : --location=LOCATION) [--async]
        [--autoscaling-enabled] [--data-catalog-sync]
        [--database-type=DATABASE_TYPE; default="mysql"]
        [--deletion-protection] [--encryption-kms-key=ENCRYPTION_KMS_KEY]
        [--endpoint-protocol=ENDPOINT_PROTOCOL; default="thrift"]
        [--hive-metastore-version=HIVE_METASTORE_VERSION]
        [--labels=[KEY=VALUE,...]] [--port=PORT; default=9083]
        [--release-channel=RELEASE_CHANNEL; default="stable"]
        [--tags=[KEY=VALUE,...]]
        [--auxiliary-versions=[AUXILIARY_VERSIONS,...]
          | --auxiliary-versions-from-file=AUXILIARY_VERSIONS_FROM_FILE]
        [--consumer-subnetworks=[CONSUMER_SUBNETWORKS,...] | --network=NETWORK
          | --network-config-from-file=NETWORK_CONFIG_FROM_FILE]
        [--hive-metastore-configs=[KEY=VALUE,...]
          | --hive-metastore-configs-from-file=PATH_TO_FILE]
        [--instance-size=INSTANCE_SIZE | --scaling-factor=SCALING_FACTOR
          | --tier=TIER | --max-scaling-factor=MAX_SCALING_FACTOR
          --min-scaling-factor=MIN_SCALING_FACTOR]
        [--kerberos-principal=KERBEROS_PRINCIPAL
          --keytab=KEYTAB --krb5-config=KRB5_CONFIG]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [--scheduled-backup-configs-from-file=PATH_TO_FILE
          | --enable-scheduled-backup
          --scheduled-backup-cron=SCHEDULED_BACKUP_CRON
          --scheduled-backup-location=SCHEDULED_BACKUP_LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Dataproc Metastore service with the given name and
    configurations.

    If run asynchronously with --async, exits after printing one operation name
    that can be used to poll the status of the creation via:

        gcloud metastore operations describe

EXAMPLES
    To create a Dataproc Metastore service with the name my-metastore-service
    in location us-central using a non default port 9090, run:

        $ gcloud metastore services create my-metastore-service \
          --location=us-central1 --port=9090 \
          --project=PROJECT_ID

    To create a Dataproc Metastore service with the name my-metastore-service
    in location us-central using a non default network foo, run:

        $ gcloud metastore services create my-metastore-service \
          --location=us-central1 --network=foo \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Service resource - Arguments and flags that specify the Dataproc Metastore
     service you want to create. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument service on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SERVICE
          ID of the service or fully qualified identifier for the service.

          To set the service attribute:
          + provide the argument service on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the Dataproc Metastore service.

          If not specified, will use default metastore/location.

          To set the location attribute:
          + provide the argument service on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property metastore/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --autoscaling-enabled
        A boolean flag to determine whether Dataproc Metastore autoscaling
        should be enabled, false if unspecified.

        The default minimum and maximum scaling factors are 0.1 and 6.0,
        respectively.

        The minimum and maximum scaling factors can be specified using
        --min-scaling-factor and --max-scaling-factor.

     --data-catalog-sync
        A boolean flag to determine whether Dataproc Metastore metadata sync to
        Data Catalog should be enabled, false if unspecified. Mutually
        exclusive with flag --encryption-kms-key.

     --database-type=DATABASE_TYPE; default="mysql"
        The type of database the Dataproc Metastore service will store data in.
        DATABASE_TYPE must be one of:

         mysql
            MYSQL database type is a Dataproc Metastore service backed by MySQL
            CloudSQL.

         spanner
            SPANNER database type is a Dataproc Metastore service backed by
            Cloud Spanner.

     --deletion-protection
        Flag that enables delete protection on Dataproc Metastore instance to
        prevent accidental deletions of the instance. Use --deletion-protection
        to enable.

     Encryption configuration for the metastore service.

     --encryption-kms-key=ENCRYPTION_KMS_KEY
        The name of the Cloud KMS key to use for customer data encryption.
        Cannot be changed once the service is created. Mutually exclusive with
        flag --data-catalog-sync. This can be provided as a fully-qualified
        URL, or a relative name in the form
        projects/{project_id}/locations/{location}/keyRings/{key_ring_id}/cryptoKeys/{crypto_key_id}.

     --endpoint-protocol=ENDPOINT_PROTOCOL; default="thrift"
        The protocol to use for the metastore service endpoint. If unspecified,
        defaults to THRIFT. ENDPOINT_PROTOCOL must be one of:

         grpc
            The modernized GRPC protocol.

         thrift
            The legacy Apache THRIFT protocol.

     --hive-metastore-version=HIVE_METASTORE_VERSION
        The Hive metastore schema version. The supported versions of a location
        are listed via:

            gcloud metastore locations describe

        If unspecified, the default version chosen by the server will be used.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --port=PORT; default=9083
        The TCP port on which the Metastore service will listen. If
        unspecified, the default port 9083 will be used.

     --release-channel=RELEASE_CHANNEL; default="stable"
        The release channel of the service. RELEASE_CHANNEL must be one of:

         canary
            The CANARY release channel contains the newest features, which may
            be unstable and subject to unresolved issues with no known
            workarounds. Services using the CANARY release channel are not
            subject to any SLAs.

         stable
            The STABLE release channel contains features that are considered
            stable and have been validated for production use.

     --tags=[KEY=VALUE,...]
        List of tag KEY=VALUE pairs to add.

     Auxiliary versions configuration for the Dataproc Metastore service. When
     specified, a secondary Hive metastore service is created along with the
     primary service.

     At most one of these can be specified:

       --auxiliary-versions=[AUXILIARY_VERSIONS,...]
          Comma-separated list of auxiliary Hive metastore versions to deploy.
          Auxiliary Hive metastore versions must be less than the primary Hive
          metastore service's version.

       --auxiliary-versions-from-file=AUXILIARY_VERSIONS_FROM_FILE
          Path to a YAML file containing the auxiliary versions configuration
          for Dataproc Metastore instance. The file should contain a unique
          auxiliary service name and auxiliary version that is lower than the
          primary service version. The primary version's Hive metastore configs
          are applied to the auxiliary version. Additional Hive metastore
          configs can be specified for the auxiliary version using
          "config_overrides". If a specified config property has already been
          overridden in the primary Hive metastore version's configs, the
          auxiliary version's override takes precedence. The contents of the
          file should be structured as follows:

          YAML:

                - name: aux-service1
                  version: x.y.z
                  config_overrides:
                    key1: value1
                    key2: value2
                  ...
                - name: aux-service2
                  version: x.y.z
                  config_overrides:
                    key1: value1
                    key2: value2
                  ...
                ...

     Network configuration for the metastore service.

     At most one of these can be specified:

       --consumer-subnetworks=[CONSUMER_SUBNETWORKS,...]
          The list of subnetworks from which the service can be accessed. This
          can be the subnetwork's ID, fully-qualified URL, or relative name in
          the form
          projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork}.

       --network=NETWORK
          The name of the network on which the service can be accessed. This
          can be the network's ID, fully-qualified URL, or relative name in the
          form projects/{project_id}/global/networks/{network}. If "network",
          "consumer-subnetworks" and "network-config" are unspecified, the
          "default" network will be used.

       --network-config-from-file=NETWORK_CONFIG_FROM_FILE
          Path to a YAML file containing the network configuration for Dataproc
          Metastore instance. The contents of the file should be structured as
          follows:

          YAML:

              consumers:
              - subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}
              - subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}
              ...

     Configuration properties specific to running Hive metastore software as
     the metastore service.

     At most one of these can be specified:

       --hive-metastore-configs=[KEY=VALUE,...]
          A mapping of Hive metastore configuration key-value pairs to apply to
          the Hive metastore.

       --hive-metastore-configs-from-file=PATH_TO_FILE
          Path to a XML file containing a mapping of Hive metastore
          configuration key-value pairs to apply to the Hive metastore.

          For example:

              hive-site.xml
                  <configuration>
                    <property>
                      <name>hive.metastore.warehouse.dir</name>
                      <value>${test.warehouse.dir}</value>
                      <description></description>
                    </property>
                  </configuration>

          Use a full or relative path to a local file containing the value of
          hive_metastore_configs.

     The instance size of the Dataproc Metastore instance.

     At most one of these can be specified:

       --instance-size=INSTANCE_SIZE
          The instance size of the service. INSTANCE_SIZE must be one of:

           extra-large
              Extra large instance size, maps to a scaling factor of 6.0.

           extra-small
              Extra small instance size, maps to a scaling factor of 0.1.

           large
              Large instance size, maps to a scaling factor of 3.0.

           medium
              Medium instance size, maps to a scaling factor of 1.0.

           small
              Small instance size, maps to a scaling factor of 0.5.

       --scaling-factor=SCALING_FACTOR
          The scaling factor of the service. Can be one of [0.1, 0.2, 0.3, 0.4,
          0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0].

       --tier=TIER
          The tier of the service. TIER must be one of:

           developer
              The developer tier provides limited scalability and no fault
              tolerance. Good for low-cost proof-of-concept.

           enterprise
              The enterprise tier provides multi-zone high availability, and
              sufficient scalability for enterprise-level Dataproc Metastore
              workloads.

       Or at least one of these can be specified:

         The autoscaling configuration of the Dataproc Metastore instance.

         --max-scaling-factor=MAX_SCALING_FACTOR
            The maximum scaling factor allowed by the autoscaler. Can be one of
            [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 2.0, 3.0, 4.0,
            5.0, 6.0]. The default value is 6.0.

         --min-scaling-factor=MIN_SCALING_FACTOR
            The minimum scaling factor allowed by the autoscaler. Can be one of
            [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 2.0, 3.0, 4.0,
            5.0, 6.0]. The default value is 0.1.

     Information used to configure the Hive metastore service as a service
     principal in a Kerberos realm.

     --kerberos-principal=KERBEROS_PRINCIPAL
        A Kerberos principal that exists in the KDC to authenticate as. A
        typical principal is of the form "primary/instance@REALM", but there is
        no exact format.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --keytab=KEYTAB
        A Kerberos keytab file that can be used to authenticate a service
        principal with a Kerberos Key Distribution Center. This is a Secret
        Manager secret version, and can be fully-qualified URL, or relative
        name in the form
        projects/{project_id}/secrets/{secret_id}/versions/{version_id}.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --krb5-config=KRB5_CONFIG
        A Cloud Storage URI that specifies the path to a krb5.conf file. It is
        of the form gs://{bucket_name}/path/krb5.conf, although the file does
        not need to be named krb5.conf explicitly.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     The one hour maintenance window that specifies when Dataproc Metastore may
     perform system maintenance operation to the service, in UTC time.

     --maintenance-window-day=MAINTENANCE_WINDOW_DAY
        The day of week when the window starts, e.g., sun.
        MAINTENANCE_WINDOW_DAY must be one of: fri, mon, sat, sun, thu, tue,
        wed.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR
        The hour of day (0-23) when the window starts.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     Scheduled backup configurations to enable a scheduled backup of the
     metastore service.

     At most one of these can be specified:

       --scheduled-backup-configs-from-file=PATH_TO_FILE
          Path to a JSON file containing a mapping of scheduled backup
          configurations key-value pairs to apply to the scheduled backup.

          For example:

              backup_configs.json
                  {
                    "enabled": true,
                    "cron_schedule": "0 * * * *",
                    "backup_location": "gs://example-bucket",
                    "time_zone": "UTC"
                  }

          Use a full or relative path to a local file containing the value of
          scheduled_backup_configs.

       Or at least one of these can be specified:

         Scheduled backup configurations to enable a scheduled backup of the
         metastore service.

         --enable-scheduled-backup
            Enable or disable scheduled backups for the Metastore service.

         --scheduled-backup-cron=SCHEDULED_BACKUP_CRON
            Specify the frequency of a scheduled backup of the metastore
            service.

         --scheduled-backup-location=SCHEDULED_BACKUP_LOCATION
            Set the Cloud Storage URI to store the scheduled backups of the
            metastore service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the metastore/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataproc-metastore/docs

NOTES
    These variants are also available:

        $ gcloud alpha metastore services create

        $ gcloud beta metastore services create
```

### gcloud beta metastore services create

```text
NAME
    gcloud beta metastore services create - create a Dataproc Metastore service

SYNOPSIS
    gcloud beta metastore services create (SERVICE : --location=LOCATION)
        [--async] [--autoscaling-enabled] [--data-catalog-sync]
        [--database-type=DATABASE_TYPE; default="mysql"]
        [--deletion-protection]
        [--endpoint-protocol=ENDPOINT_PROTOCOL; default="thrift"]
        [--hive-metastore-version=HIVE_METASTORE_VERSION]
        [--labels=[KEY=VALUE,...]] [--port=PORT; default=9083]
        [--release-channel=RELEASE_CHANNEL; default="stable"]
        [--tags=[KEY=VALUE,...]]
        [--auxiliary-versions=[AUXILIARY_VERSIONS,...]
          | --auxiliary-versions-from-file=AUXILIARY_VERSIONS_FROM_FILE]
        [--consumer-subnetworks=[CONSUMER_SUBNETWORKS,...] | --network=NETWORK
          | --network-config-from-file=NETWORK_CONFIG_FROM_FILE]
        [--encryption-kms-key=ENCRYPTION_KMS_KEY
          | --encryption-kms-keys=[ENCRYPTION_KMS_KEYS,...]]
        [--hive-metastore-configs=[KEY=VALUE,...]
          | --hive-metastore-configs-from-file=PATH_TO_FILE]
        [--instance-size=INSTANCE_SIZE | --scaling-factor=SCALING_FACTOR
          | --tier=TIER | --max-scaling-factor=MAX_SCALING_FACTOR
          --min-scaling-factor=MIN_SCALING_FACTOR]
        [--kerberos-principal=KERBEROS_PRINCIPAL
          --keytab=KEYTAB --krb5-config=KRB5_CONFIG]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [--scheduled-backup-configs-from-file=PATH_TO_FILE
          | --enable-scheduled-backup
          --scheduled-backup-cron=SCHEDULED_BACKUP_CRON
          --scheduled-backup-location=SCHEDULED_BACKUP_LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha metastore services create

```text
NAME
    gcloud alpha metastore services create - create a Dataproc Metastore
        service

SYNOPSIS
    gcloud alpha metastore services create (SERVICE : --location=LOCATION)
        [--async] [--autoscaling-enabled] [--data-catalog-sync]
        [--database-type=DATABASE_TYPE; default="mysql"]
        [--deletion-protection]
        [--endpoint-protocol=ENDPOINT_PROTOCOL; default="thrift"]
        [--hive-metastore-version=HIVE_METASTORE_VERSION]
        [--labels=[KEY=VALUE,...]] [--port=PORT; default=9083]
        [--release-channel=RELEASE_CHANNEL; default="stable"]
        [--tags=[KEY=VALUE,...]]
        [--auxiliary-versions=[AUXILIARY_VERSIONS,...]
          | --auxiliary-versions-from-file=AUXILIARY_VERSIONS_FROM_FILE]
        [--consumer-subnetworks=[CONSUMER_SUBNETWORKS,...] | --network=NETWORK
          | --network-config-from-file=NETWORK_CONFIG_FROM_FILE]
        [--encryption-kms-key=ENCRYPTION_KMS_KEY
          | --encryption-kms-keys=[ENCRYPTION_KMS_KEYS,...]]
        [--hive-metastore-configs=[KEY=VALUE,...]
          | --hive-metastore-configs-from-file=PATH_TO_FILE]
        [--instance-size=INSTANCE_SIZE | --scaling-factor=SCALING_FACTOR
          | --tier=TIER | --max-scaling-factor=MAX_SCALING_FACTOR
          --min-scaling-factor=MIN_SCALING_FACTOR]
        [--kerberos-principal=KERBEROS_PRINCIPAL
          --keytab=KEYTAB --krb5-config=KRB5_CONFIG]
        [--maintenance-window-day=MAINTENANCE_WINDOW_DAY
          --maintenance-window-hour=MAINTENANCE_WINDOW_HOUR]
        [--scheduled-backup-configs-from-file=PATH_TO_FILE
          | --enable-scheduled-backup
          --scheduled-backup-cron=SCHEDULED_BACKUP_CRON
          --scheduled-backup-location=SCHEDULED_BACKUP_LOCATION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud metastore services create` | `SERVICE` | POSITIONAL ARGUMENTS | ID of the service or fully qualified identifier for the service. |
| `gcloud metastore services create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataproc Metastore service. |
| `gcloud metastore services create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud metastore services create` | `--autoscaling-enabled` | FLAGS | A boolean flag to determine whether Dataproc Metastore autoscaling should be enabled, false if unspecified. |
| `gcloud metastore services create` | `--data-catalog-sync` | FLAGS | A boolean flag to determine whether Dataproc Metastore metadata sync to Data Catalog should be enabled, false if unspecified. |
| `gcloud metastore services create` | `--database-type=DATABASE_TYPE` | FLAGS | The type of database the Dataproc Metastore service will store data in. Default: "mysql". |
| `gcloud metastore services create` | `--deletion-protection` | FLAGS | Flag that enables delete protection on Dataproc Metastore instance to prevent accidental deletions of the instance. |
| `gcloud metastore services create` | `--encryption-kms-key=ENCRYPTION_KMS_KEY` | FLAGS | The name of the Cloud KMS key to use for customer data encryption. |
| `gcloud metastore services create` | `--endpoint-protocol=ENDPOINT_PROTOCOL` | FLAGS | The protocol to use for the metastore service endpoint. Default: "thrift". |
| `gcloud metastore services create` | `--hive-metastore-version=HIVE_METASTORE_VERSION` | FLAGS | The Hive metastore schema version. |
| `gcloud metastore services create` | `--labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud metastore services create` | `--port=PORT` | FLAGS | The TCP port on which the Metastore service will listen. Default: 9083. |
| `gcloud metastore services create` | `--release-channel=RELEASE_CHANNEL` | FLAGS | The release channel of the service. Default: "stable". |
| `gcloud metastore services create` | `--tags=[KEY=VALUE,...]` | FLAGS | List of tag KEY=VALUE pairs to add. |
| `gcloud metastore services create` | `--auxiliary-versions=[AUXILIARY_VERSIONS,...]` | FLAGS | Comma-separated list of auxiliary Hive metastore versions to deploy. |
| `gcloud metastore services create` | `--auxiliary-versions-from-file=AUXILIARY_VERSIONS_FROM_FILE` | FLAGS | Path to a YAML file containing the auxiliary versions configuration for Dataproc Metastore instance. |
| `gcloud metastore services create` | `--consumer-subnetworks=[CONSUMER_SUBNETWORKS,...]` | FLAGS | The list of subnetworks from which the service can be accessed. |
| `gcloud metastore services create` | `--network=NETWORK` | FLAGS | The name of the network on which the service can be accessed. |
| `gcloud metastore services create` | `--network-config-from-file=NETWORK_CONFIG_FROM_FILE` | FLAGS | Path to a YAML file containing the network configuration for Dataproc Metastore instance. |
| `gcloud metastore services create` | `--hive-metastore-configs=[KEY=VALUE,...]` | FLAGS | A mapping of Hive metastore configuration key-value pairs to apply to the Hive metastore. |
| `gcloud metastore services create` | `--hive-metastore-configs-from-file=PATH_TO_FILE` | FLAGS | Path to a XML file containing a mapping of Hive metastore configuration key-value pairs to apply to the Hive metastore. |
| `gcloud metastore services create` | `--instance-size=INSTANCE_SIZE` | FLAGS | The instance size of the service. |
| `gcloud metastore services create` | `--scaling-factor=SCALING_FACTOR` | FLAGS | The scaling factor of the service. |
| `gcloud metastore services create` | `--tier=TIER` | FLAGS | The tier of the service. |
| `gcloud metastore services create` | `--max-scaling-factor=MAX_SCALING_FACTOR` | FLAGS | The maximum scaling factor allowed by the autoscaler. |
| `gcloud metastore services create` | `--min-scaling-factor=MIN_SCALING_FACTOR` | FLAGS | The minimum scaling factor allowed by the autoscaler. |
| `gcloud metastore services create` | `--kerberos-principal=KERBEROS_PRINCIPAL` | FLAGS | A Kerberos principal that exists in the KDC to authenticate as. |
| `gcloud metastore services create` | `--keytab=KEYTAB` | FLAGS | A Kerberos keytab file that can be used to authenticate a service principal with a Kerberos Key Distribution Center. |
| `gcloud metastore services create` | `--krb5-config=KRB5_CONFIG` | FLAGS | A Cloud Storage URI that specifies the path to a krb5.conf file. |
| `gcloud metastore services create` | `--maintenance-window-day=MAINTENANCE_WINDOW_DAY` | FLAGS | The day of week when the window starts, e.g., sun. |
| `gcloud metastore services create` | `--maintenance-window-hour=MAINTENANCE_WINDOW_HOUR` | FLAGS | The hour of day (0-23) when the window starts. |
| `gcloud metastore services create` | `--scheduled-backup-configs-from-file=PATH_TO_FILE` | FLAGS | Path to a JSON file containing a mapping of scheduled backup configurations key-value pairs to apply to the scheduled backup. |
| `gcloud metastore services create` | `--enable-scheduled-backup` | FLAGS | Enable or disable scheduled backups for the Metastore service. |
| `gcloud metastore services create` | `--scheduled-backup-cron=SCHEDULED_BACKUP_CRON` | FLAGS | Specify the frequency of a scheduled backup of the metastore service. |
| `gcloud metastore services create` | `--scheduled-backup-location=SCHEDULED_BACKUP_LOCATION` | FLAGS | Set the Cloud Storage URI to store the scheduled backups of the metastore service. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the YAML example in the `--network-config-from-file` description of `gcloud metastore services create` reads "YAML: consumers: + subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id} + subnetwork: ... ..." in the help, which is not valid YAML. The flag definition (`help_text` of `network-config-from-file` in `surface/metastore/services/create.yaml` of Google Cloud CLI 593.0.0) writes "YAML:" followed by the lines `consumers:`, `- subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}` (twice) and `...`; the help rendering joined the first two lines and turned the `- ` items into `+ ` bullets. This page writes the example as in the definition (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/metastore/services/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

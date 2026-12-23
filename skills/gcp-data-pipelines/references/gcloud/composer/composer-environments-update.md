---
source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/update
---

# gcloud composer environments update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud composer environments update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`ENVIRONMENT_ID --location=LOCATION --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=LOCATION`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud composer environments update - update properties of a Cloud Composer
        environment

SYNOPSIS
    gcloud composer environments update (ENVIRONMENT : --location=LOCATION)
        (--airflow-database-retention-days=AIRFLOW_DATABASE_RETENTION_DAYS
          | --cloud-sql-machine-type=CLOUD_SQL_MACHINE_TYPE
          | --disable-high-resilience | --disable-logs-in-cloud-logging-only
          | --disable-private-environment | --enable-high-resilience
          | --enable-logs-in-cloud-logging-only | --enable-private-environment
          | --environment-size=ENVIRONMENT_SIZE | --node-count=NODE_COUNT
          | --rollback-image-version | --support-web-server-plugins
          | --web-server-machine-type=WEB_SERVER_MACHINE_TYPE
          | --airflow-version=AIRFLOW_VERSION | --image-version=IMAGE_VERSION
          | --clear-maintenance-window
          | --maintenance-window-end=MAINTENANCE_WINDOW_END
          --maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE
          --maintenance-window-start=MAINTENANCE_WINDOW_START
          | --disable-cloud-data-lineage-integration
          | --enable-cloud-data-lineage-integration
          | --disable-master-authorized-networks
          --enable-master-authorized-networks
          --master-authorized-networks=[NETWORK,...]
          | --disable-private-builds-only | --enable-private-builds-only
          | --disable-scheduled-snapshot-creation
          | --enable-scheduled-snapshot-creation
          --snapshot-creation-schedule=SNAPSHOT_CREATION_SCHEDULE
          --snapshot-location=SNAPSHOT_LOCATION
          --snapshot-schedule-timezone=SNAPSHOT_SCHEDULE_TIMEZONE
          | --disable-vpc-connectivity
          | --network-attachment=NETWORK_ATTACHMENT
          | [--network=NETWORK : --subnetwork=SUBNETWORK]
          | --max-workers=MAX_WORKERS --min-workers=MIN_WORKERS
          --scheduler-count=SCHEDULER_COUNT --scheduler-cpu=SCHEDULER_CPU
          --scheduler-memory=SCHEDULER_MEMORY
          --scheduler-storage=SCHEDULER_STORAGE --web-server-cpu=WEB_SERVER_CPU
          --web-server-memory=WEB_SERVER_MEMORY
          --web-server-storage=WEB_SERVER_STORAGE --worker-cpu=WORKER_CPU
          --worker-memory=WORKER_MEMORY --worker-storage=WORKER_STORAGE
          --dag-processor-count=DAG_PROCESSOR_COUNT
          --dag-processor-cpu=DAG_PROCESSOR_CPU
          --dag-processor-memory=DAG_PROCESSOR_MEMORY
          --dag-processor-storage=DAG_PROCESSOR_STORAGE --disable-triggerer
          | --enable-triggerer --triggerer-count=TRIGGERER_COUNT
          --triggerer-cpu=TRIGGERER_CPU --triggerer-memory=TRIGGERER_MEMORY
          | --update-airflow-configs=[KEY=VALUE,...] --clear-airflow-configs
          | --remove-airflow-configs=[KEY,...]
          | --update-env-variables=[NAME=VALUE,...] --clear-env-variables
          | --remove-env-variables=[NAME,...]
          | --update-labels=[KEY=VALUE,...] --clear-labels
          | --remove-labels=[KEY,...]
          | --update-pypi-packages-from-file=UPDATE_PYPI_PACKAGES_FROM_FILE
          | --update-pypi-package=PACKAGE[EXTRAS_LIST]VERSION_SPECIFIER
          --clear-pypi-packages | --remove-pypi-packages=[PACKAGE,...]
          | --update-web-server-allow-ip=[description=DESCRIPTION],
          [ip_range=IP_RANGE] | --web-server-allow-all | --web-server-deny-all)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update properties of a Cloud Composer environment.

EXAMPLES
    To update the Cloud Composer environment named env-1 to have 8 Airflow
    workers, and not have the production label, run:

        $ gcloud composer environments update env-1 --node-count=8 \
            --remove-labels=production \
            --project=PROJECT_ID \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Environment resource - The environment to update. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument environment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument environment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

REQUIRED FLAGS
     The update type.

     Exactly one of these must be specified:

       --airflow-database-retention-days=AIRFLOW_DATABASE_RETENTION_DAYS
          The number of days for the Airflow database retention period. If set
          to 0, the Airflow database retention mechanism will be disabled.

       --cloud-sql-machine-type=CLOUD_SQL_MACHINE_TYPE
          Cloud SQL machine type used by the Airflow database. The list of
          available machine types is available here:
          https://cloud.google.com/composer/pricing#db-machine-types.

       --disable-high-resilience
          Disable high resilience, supported for Composer 2 Environments.

       --disable-logs-in-cloud-logging-only
          Disable logs in cloud logging only, supported for Composer 2
          Environments.

       --disable-private-environment
          Enable internet connection from any Composer component, supported in
          Composer 3 environments or greater.

       --enable-high-resilience
          Enable high resilience, supported for Composer 2 Environments.

       --enable-logs-in-cloud-logging-only
          Enable logs in cloud logging only, supported for Composer 2
          Environments.

       --enable-private-environment
          Disable internet connection from any Composer component, supported in
          Composer 3 environments or greater.

       --environment-size=ENVIRONMENT_SIZE
          Size of the environment. Unspecified means that the default option
          will be chosen. ENVIRONMENT_SIZE must be one of: extra-large, large,
          medium, small, unspecified.

       --node-count=NODE_COUNT
          The new number of nodes running the environment. Must be >= 3.

       --rollback-image-version
          Roll back the environment to the previous image version in-place,
          supported in Composer 3 environments or greater.

       --support-web-server-plugins
          Enable the support for web server plugins, supported in Composer 3 or
          greater.

       --web-server-machine-type=WEB_SERVER_MACHINE_TYPE
          machine type used by the Airflow web server. The list of available
          machine types is available here:
          https://cloud.google.com/composer/pricing.

       Or at most one of these can be specified:

         Group of arguments for performing in-place environment upgrades.

         --airflow-version=AIRFLOW_VERSION
            Upgrade the environment to a later Apache Airflow version in-place.

            Must be of the form X[.Y[.Z]], where [] denotes optional fragments.
            Examples: 2, 2.3, 2.3.4.

            The Apache Airflow version is a semantic version or an alias in the
            form of major or major.minor version numbers, resolved to the
            latest matching Apache Airflow version supported in the current
            Cloud Composer version. The resolved version is stored in the
            upgraded environment.

         --image-version=IMAGE_VERSION
            Upgrade the environment to a later version in-place.

            The image version encapsulates the versions of both Cloud Composer
            and Apache Airflow. Must be of the form
            composer-A[.B.C[-D.E]]-airflow-X[.Y[.Z]], where [] denotes optional
            fragments.

            Examples: composer-2-airflow-2, composer-2-airflow-2.2,
            composer-2.1.2-airflow-2.3.4.

            The Cloud Composer portion of the image version is a semantic
            version or an alias in the form of major version number or latest,
            resolved to the current Cloud Composer version. The Apache Airflow
            portion of the image version is a semantic version or an alias in
            the form of major or major.minor version numbers, resolved to the
            latest matching Apache Airflow version supported in the given Cloud
            Composer version. The resolved versions are stored in the upgraded
            environment.

       Or at most one of these can be specified:

         Group of arguments for setting the maintenance window value during
         update.

         --clear-maintenance-window
            Clears the maintenance window settings. Can be specified for
            Composer 3 or greater.

         Or at least one of these can be specified:

           Group of arguments for setting the maintenance window value.

           --maintenance-window-end=MAINTENANCE_WINDOW_END
              End time of the mantenance window in the form of the full date.
              Only the time of the day is used as a reference for an ending
              time of the window with a provided recurrence. Specified date
              must take place after the one specified as a start date, the
              difference between will be used as a length of a single
              maintenance window. See $ gcloud topic datetimes for information
              on time formats.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE
              An RFC 5545 RRULE, specifying how the maintenance window will
              recur. The minimum requirement for the length of the maintenance
              window is 12 hours a week. Only FREQ=DAILY and FREQ=WEEKLY rules
              are supported.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --maintenance-window-start=MAINTENANCE_WINDOW_START
              Start time of the mantenance window in the form of the full date.
              Only the time of the day is used as a reference for a starting
              time of the window with a provided recurrence. See $ gcloud topic
              datetimes for information on time formats.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

       Or at least one of these can be specified:

         Group of arguments for setting Cloud Data Lineage integration
         configuration in Composer 2.

         At most one of these can be specified:

           --disable-cloud-data-lineage-integration
              Disable Cloud Data Lineage integration, supported for Composer 2
              Environments.

           --enable-cloud-data-lineage-integration
              Enable Cloud Data Lineage integration, supported for Composer 2
              Environments.

       Or at least one of these can be specified:

         Group of arguments for setting master authorized networks
         configuration.

         --disable-master-authorized-networks
            Disable Master Authorized Networks feature
            (https://cloud.google.com/kubernetes-engine/docs/how-to/authorized-networks)
            in the Composer Environment's GKE cluster.

         --enable-master-authorized-networks
            Enable Master Authorized Networks feature
            (https://cloud.google.com/kubernetes-engine/docs/how-to/authorized-networks)
            in the Composer Environment's GKE cluster.

         --master-authorized-networks=[NETWORK,...]
            Comma separated Master Authorized Networks specified in CIDR
            notation.

            Cannot be specified unless --enable-master-authorized-networks is
            also specified.

       Or at most one of these can be specified:

         --disable-private-builds-only
            Builds performed during operations that install Python packages
            have an access to the internet, supported in Composer 3 or greater.

         --enable-private-builds-only
            Builds performed during operations that install Python packages
            have only private connectivity to Google services, supported in
            Composer 3 or greater.

       Or at most one of these can be specified:

         Group of arguments used during update of scheduled snapshots settings
         in Composer 2.0.32 or greater.

         --disable-scheduled-snapshot-creation
            Disables automated snapshots creation. Can be specified for
            Composer 2.0.32 or greater.

         Or at least one of these can be specified:

           Group of arguments for setting scheduled snapshots settings in
           Composer 2.0.32 or greater.

           --enable-scheduled-snapshot-creation
              When specified, snapshots of the environment will be created
              according to a schedule. Can be specified for Composer 2.0.32 or
              greater.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --snapshot-creation-schedule=SNAPSHOT_CREATION_SCHEDULE
              Cron expression specifying when snapshots of the environment
              should be created. Can be specified for Composer 2.0.32 or
              greater.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --snapshot-location=SNAPSHOT_LOCATION
              The Cloud Storage location for storing automatically created
              snapshots. Can be specified for Composer 2.0.32 or greater.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --snapshot-schedule-timezone=SNAPSHOT_SCHEDULE_TIMEZONE
              Timezone that sets the context to interpret
              snapshot_creation_schedule. Can be specified for Composer 2.0.32
              or greater.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

       Or at most one of these can be specified:

         --disable-vpc-connectivity
            Disable connectivity with a user's VPC network, supported in
            Composer 3 environments or greater.

         --network-attachment=NETWORK_ATTACHMENT
            Cloud Composer Network Attachment, which provides connectivity with
            a user's VPC network, supported in Composer 3 environments or
            greater.

         Or at least one of these can be specified:

           Virtual Private Cloud networking

           --network=NETWORK
              The Compute Engine Network to which the environment will be
              connected. If a 'Custom Subnet Network' is provided, --subnetwork
              must be specified as well.

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --subnetwork=SUBNETWORK
              The Compute Engine Subnetwork
              (https://cloud.google.com/compute/docs/subnetworks) to which the
              environment will be connected.

       Or at least one of these can be specified:

         Group of arguments for setting workloads configuration in Composer 2.X
         or greater (--scheduler-count flag is available for Composer 1.X as
         well).

         --max-workers=MAX_WORKERS
            Maximum number of workers in the Environment.

         --min-workers=MIN_WORKERS
            Minimum number of workers in the Environment.

         --scheduler-count=SCHEDULER_COUNT
            Number of schedulers, supported in the Environments with Airflow
            2.0.1 and later.

         --scheduler-cpu=SCHEDULER_CPU
            CPU allocated to Airflow scheduler.

         --scheduler-memory=SCHEDULER_MEMORY
            Memory allocated to Airflow scheduler, ex. 600MB, 3GB, 2. If units
            are not provided, defaults to GB.

         --scheduler-storage=SCHEDULER_STORAGE
            Storage allocated to Airflow scheduler, ex. 600MB, 3GB, 2. If units
            are not provided, defaults to GB.

         --web-server-cpu=WEB_SERVER_CPU
            CPU allocated to each Airflow web server

         --web-server-memory=WEB_SERVER_MEMORY
            Memory allocated to Airflow web server, ex. 600MB, 3GB, 2. If units
            are not provided, defaults to GB.

         --web-server-storage=WEB_SERVER_STORAGE
            Storage allocated to Airflow web server, ex. 600MB, 3GB, 2. If
            units are not provided, defaults to GB.

         --worker-cpu=WORKER_CPU
            CPU allocated to each Airflow worker

         --worker-memory=WORKER_MEMORY
            Memory allocated to Airflow worker, ex. 600MB, 3GB, 2. If units are
            not provided, defaults to GB.

         --worker-storage=WORKER_STORAGE
            Storage allocated to Airflow worker, ex. 600MB, 3GB, 2. If units
            are not provided, defaults to GB.

         Group of arguments for setting dag processor settings in Composer 3 or
         greater.

         --dag-processor-count=DAG_PROCESSOR_COUNT
            Number of dag processors, supported in Composer 3 environments or
            greater.

         --dag-processor-cpu=DAG_PROCESSOR_CPU
            CPU allocated to Airflow dag processor, supported in Composer 3
            environments or greater.

         --dag-processor-memory=DAG_PROCESSOR_MEMORY
            Memory allocated to Airflow dag processor, ex. 1GB, 3GB, 2. If
            units are not provided, defaults to GB, supported in Composer 3
            environments or greater.

         --dag-processor-storage=DAG_PROCESSOR_STORAGE
            Storage allocated to Airflow dag processor, ex. 600MB, 3GB, 2. If
            units are not provided, defaults to GB, supported in Composer 3
            environments or greater.

         Group of arguments for setting triggerer settings in Composer 2.0.31
         or greater.

         At most one of these can be specified:

           --disable-triggerer
              (DEPRECATED) Disable a triggerer, supported in the Environments
              with Composer 2.0.31 and Airflow 2.2.5 and greater.

              This flag is deprecated. Use --triggerer-count 0 instead.

           Or at least one of these can be specified:

             Group of arguments for setting triggerer settings during update in
             Composer 2.0.31 or greater.

             --enable-triggerer
                (DEPRECATED) Enable use of a triggerer, supported in the
                Environments with Composer 2.0.31 and Airflow 2.2.5 and
                greater.

                This flag is deprecated. Use --triggerer-count instead.

             --triggerer-count=TRIGGERER_COUNT
                Number of triggerers, supported in the Environments with
                Composer 2.0.31 and Airflow 2.2.5 and greater.

             --triggerer-cpu=TRIGGERER_CPU
                CPU allocated to Airflow triggerer. Supported in the
                Environments with Composer 2.0.31 and Airflow 2.2.5 and
                greater.

             --triggerer-memory=TRIGGERER_MEMORY
                Memory allocated to Airflow triggerer, ex. 512MB, 3GB, 2. If
                units are not provided, defaults to GB. Supported in the
                Environments with Composer 2.0.31 and Airflow 2.2.5 and
                greater.

       Or at least one of these can be specified:

         Group of arguments for modifying the Airflow configuration.

         --update-airflow-configs=[KEY=VALUE,...]
            A list of Airflow config override KEY=VALUE pairs to set. If a
            config override exists, its value is updated; otherwise, a new
            config override is created.

            KEYs should specify the configuration section and property name,
            separated by a hyphen, for example core-print_stats_interval. The
            section may not contain a closing square brace or period. The
            property name must be non-empty and may not contain an equals sign,
            semicolon, or period. By convention, property names are spelled
            with snake_case. VALUEs may contain any character.

         Arguments available for item removal.

         At most one of these can be specified:

           --clear-airflow-configs
              Removes all Airflow config overrides from the environment.

           --remove-airflow-configs=[KEY,...]
              A list of Airflow config override keys to remove.

       Or at least one of these can be specified:

         Group of arguments for modifying environment variables.

         --update-env-variables=[NAME=VALUE,...]
            A list of environment variable NAME=VALUE pairs to set and provide
            to the Airflow scheduler, worker, and webserver processes. If an
            environment variable exists, its value is updated; otherwise, a new
            environment variable is created.

            NAMEs are the environment variable names and may contain upper and
            lowercase letters, digits, and underscores; they must not begin
            with a digit.

            User-specified environment variables should not be used to set
            Airflow configuration properties. Instead use the
            --update-airflow-configs flag.

         Arguments available for item removal.

         At most one of these can be specified:

           --clear-env-variables
              Removes all environment variables from the environment.

              Environment variables that have system-provided defaults cannot
              be unset with the --remove-env-variables or --clear-env-variables
              flags; only the user-supplied overrides will be removed.

           --remove-env-variables=[NAME,...]
              A list of environment variables to remove.

              Environment variables that have system-provided defaults cannot
              be unset with the --remove-env-variables or --clear-env-variables
              flags; only the user-supplied overrides will be removed.

       Or at least one of these can be specified:

         Group of arguments for modifying environment labels.

         --update-labels=[KEY=VALUE,...]
            List of label KEY=VALUE pairs to update. If a label exists, its
            value is modified. Otherwise, a new label is created.

            Keys must start with a lowercase character and contain only hyphens
            (-), underscores (_), lowercase characters, and numbers. Values
            must contain only hyphens (-), underscores (_), lowercase
            characters, and numbers.

         At most one of these can be specified:

           --clear-labels
              Remove all labels. If --update-labels is also specified then
              --clear-labels is applied first.

              For example, to remove all labels:

                  $ gcloud composer environments update ENVIRONMENT_ID --location=LOCATION --project=PROJECT_ID --clear-labels

              To remove all existing labels and create two new labels, foo and
              baz:

                  $ gcloud composer environments update ENVIRONMENT_ID --location=LOCATION --project=PROJECT_ID --clear-labels \
                    --update-labels foo=bar,baz=qux

           --remove-labels=[KEY,...]
              List of label keys to remove. If a label does not exist it is
              silently ignored. If --update-labels is also specified then
              --update-labels is applied first.

       Or at most one of these can be specified:

         Group of arguments for modifying the PyPI package configuration.

         --update-pypi-packages-from-file=UPDATE_PYPI_PACKAGES_FROM_FILE
            The path to a file containing a list of PyPI packages to install in
            the environment. Each line in the file should contain a package
            specification in the format of the update-pypi-package argument
            defined above. The path can be a local file path or a Google Cloud
            Storage file path (Cloud Storage file path starts with 'gs://').

         Or at least one of these can be specified:

           --update-pypi-package=PACKAGE[EXTRAS_LIST]VERSION_SPECIFIER
              A PyPI package to add to the environment. If a package exists,
              its value is updated; otherwise, a new package is installed.

              The value takes the form of:
              PACKAGE[EXTRAS_LIST]VERSION_SPECIFIER, as one would specify in a
              pip requirements file.

              PACKAGE is specified as a package name, such as numpy.
              EXTRAS_LIST is a comma-delimited list of PEP 508 distribution
              extras that may be empty, in which case the enclosing square
              brackets may be omitted. VERSION_SPECIFIER is an optional PEP 440
              version specifier. If both EXTRAS_LIST and VERSION_SPECIFIER are
              omitted, the = and everything to the right may be left empty.

              This is a repeated argument that can be specified multiple times
              to update multiple packages. If PACKAGE appears more than once,
              the last value will be used.

           Arguments available for item removal.

           At most one of these can be specified:

             --clear-pypi-packages
                Removes all PyPI packages from the environment.

                PyPI packages that are required by the environment's core
                software cannot be uninstalled with the --remove-pypi-packages
                or --clear-pypi-packages flags.

             --remove-pypi-packages=[PACKAGE,...]
                A list of PyPI package names to remove.

                PyPI packages that are required by the environment's core
                software cannot be uninstalled with the --remove-pypi-packages
                or --clear-pypi-packages flags.

       Or at most one of these can be specified:

         --update-web-server-allow-ip=[description=DESCRIPTION],[ip_range=IP_RANGE]
            Specifies a list of IPv4 or IPv6 ranges that will be allowed to
            access the Airflow web server. By default, all IPs are allowed to
            access the web server.

             ip_range
                IPv4 or IPv6 range of addresses allowed to access the Airflow
                web server.

             description
                An optional description of the IP range.

         --web-server-allow-all
            Allows all IP addresses to access the Airflow web server.

         --web-server-deny-all
            Denies all incoming traffic to the Airflow web server.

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

        $ gcloud alpha composer environments update

        $ gcloud beta composer environments update
```

### gcloud beta composer environments update

```text
NAME
    gcloud beta composer environments update - update properties of a Cloud
        Composer environment

SYNOPSIS
    gcloud beta composer environments update
        (ENVIRONMENT : --location=LOCATION)
        (--airflow-database-retention-days=AIRFLOW_DATABASE_RETENTION_DAYS
          | --cloud-run-functions-routing=CLOUD_RUN_FUNCTIONS_ROUTING
          | --cloud-sql-machine-type=CLOUD_SQL_MACHINE_TYPE
          | --disable-high-resilience | --disable-logs-in-cloud-logging-only
          | --disable-private-environment | --enable-high-resilience
          | --enable-logs-in-cloud-logging-only | --enable-private-environment
          | --environment-size=ENVIRONMENT_SIZE | --node-count=NODE_COUNT
          | --rollback-image-version | --support-web-server-plugins
          | --web-server-machine-type=WEB_SERVER_MACHINE_TYPE
          | --airflow-version=AIRFLOW_VERSION | --image-version=IMAGE_VERSION
          | --clear-maintenance-window
          | --maintenance-window-end=MAINTENANCE_WINDOW_END
          --maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE
          --maintenance-window-start=MAINTENANCE_WINDOW_START
          | --disable-cloud-data-lineage-integration
          | --enable-cloud-data-lineage-integration
          | --disable-master-authorized-networks
          --enable-master-authorized-networks
          --master-authorized-networks=[NETWORK,...]
          | --disable-private-builds-only | --enable-private-builds-only
          | --disable-scheduled-snapshot-creation
          | --enable-scheduled-snapshot-creation
          --snapshot-creation-schedule=SNAPSHOT_CREATION_SCHEDULE
          --snapshot-location=SNAPSHOT_LOCATION
          --snapshot-schedule-timezone=SNAPSHOT_SCHEDULE_TIMEZONE
          | --disable-vpc-connectivity
          | --network-attachment=NETWORK_ATTACHMENT
          | [--network=NETWORK : --subnetwork=SUBNETWORK]
          | --max-workers=MAX_WORKERS --min-workers=MIN_WORKERS
          --scheduler-count=SCHEDULER_COUNT --scheduler-cpu=SCHEDULER_CPU
          --scheduler-memory=SCHEDULER_MEMORY
          --scheduler-storage=SCHEDULER_STORAGE --web-server-cpu=WEB_SERVER_CPU
          --web-server-memory=WEB_SERVER_MEMORY
          --web-server-storage=WEB_SERVER_STORAGE --worker-cpu=WORKER_CPU
          --worker-memory=WORKER_MEMORY --worker-storage=WORKER_STORAGE
          --dag-processor-count=DAG_PROCESSOR_COUNT
          --dag-processor-cpu=DAG_PROCESSOR_CPU
          --dag-processor-memory=DAG_PROCESSOR_MEMORY
          --dag-processor-storage=DAG_PROCESSOR_STORAGE --disable-triggerer
          | --enable-triggerer --triggerer-count=TRIGGERER_COUNT
          --triggerer-cpu=TRIGGERER_CPU --triggerer-memory=TRIGGERER_MEMORY
          | --update-airflow-configs=[KEY=VALUE,...] --clear-airflow-configs
          | --remove-airflow-configs=[KEY,...]
          | --update-env-variables=[NAME=VALUE,...] --clear-env-variables
          | --remove-env-variables=[NAME,...]
          | --update-labels=[KEY=VALUE,...] --clear-labels
          | --remove-labels=[KEY,...]
          | --update-pypi-packages-from-file=UPDATE_PYPI_PACKAGES_FROM_FILE
          | --update-pypi-package=PACKAGE[EXTRAS_LIST]VERSION_SPECIFIER
          --clear-pypi-packages | --remove-pypi-packages=[PACKAGE,...]
          | --update-web-server-allow-ip=[description=DESCRIPTION],
          [ip_range=IP_RANGE] | --web-server-allow-all | --web-server-deny-all)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha composer environments update

```text
NAME
    gcloud alpha composer environments update - update properties of a Cloud
        Composer environment

SYNOPSIS
    gcloud alpha composer environments update
        (ENVIRONMENT : --location=LOCATION)
        (--airflow-database-retention-days=AIRFLOW_DATABASE_RETENTION_DAYS
          | --cloud-run-functions-routing=CLOUD_RUN_FUNCTIONS_ROUTING
          | --cloud-sql-machine-type=CLOUD_SQL_MACHINE_TYPE
          | --disable-high-resilience | --disable-logs-in-cloud-logging-only
          | --disable-private-environment | --enable-high-resilience
          | --enable-logs-in-cloud-logging-only | --enable-private-environment
          | --environment-size=ENVIRONMENT_SIZE | --node-count=NODE_COUNT
          | --rollback-image-version | --support-web-server-plugins
          | --web-server-machine-type=WEB_SERVER_MACHINE_TYPE
          | --airflow-version=AIRFLOW_VERSION | --image-version=IMAGE_VERSION
          | --clear-maintenance-window
          | --maintenance-window-end=MAINTENANCE_WINDOW_END
          --maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE
          --maintenance-window-start=MAINTENANCE_WINDOW_START
          | --disable-cloud-data-lineage-integration
          | --enable-cloud-data-lineage-integration
          | --disable-master-authorized-networks
          --enable-master-authorized-networks
          --master-authorized-networks=[NETWORK,...]
          | --disable-private-builds-only | --enable-private-builds-only
          | --disable-scheduled-snapshot-creation
          | --enable-scheduled-snapshot-creation
          --snapshot-creation-schedule=SNAPSHOT_CREATION_SCHEDULE
          --snapshot-location=SNAPSHOT_LOCATION
          --snapshot-schedule-timezone=SNAPSHOT_SCHEDULE_TIMEZONE
          | --disable-vpc-connectivity
          | --network-attachment=NETWORK_ATTACHMENT
          | [--network=NETWORK : --subnetwork=SUBNETWORK]
          | --max-workers=MAX_WORKERS --min-workers=MIN_WORKERS
          --scheduler-count=SCHEDULER_COUNT --scheduler-cpu=SCHEDULER_CPU
          --scheduler-memory=SCHEDULER_MEMORY
          --scheduler-storage=SCHEDULER_STORAGE --web-server-cpu=WEB_SERVER_CPU
          --web-server-memory=WEB_SERVER_MEMORY
          --web-server-storage=WEB_SERVER_STORAGE --worker-cpu=WORKER_CPU
          --worker-memory=WORKER_MEMORY --worker-storage=WORKER_STORAGE
          --dag-processor-count=DAG_PROCESSOR_COUNT
          --dag-processor-cpu=DAG_PROCESSOR_CPU
          --dag-processor-memory=DAG_PROCESSOR_MEMORY
          --dag-processor-storage=DAG_PROCESSOR_STORAGE --disable-triggerer
          | --enable-triggerer --triggerer-count=TRIGGERER_COUNT
          --triggerer-cpu=TRIGGERER_CPU --triggerer-memory=TRIGGERER_MEMORY
          | --update-airflow-configs=[KEY=VALUE,...] --clear-airflow-configs
          | --remove-airflow-configs=[KEY,...]
          | --update-env-variables=[NAME=VALUE,...] --clear-env-variables
          | --remove-env-variables=[NAME,...]
          | --update-labels=[KEY=VALUE,...] --clear-labels
          | --remove-labels=[KEY,...]
          | --update-pypi-packages-from-file=UPDATE_PYPI_PACKAGES_FROM_FILE
          | --update-pypi-package=PACKAGE[EXTRAS_LIST]VERSION_SPECIFIER
          --clear-pypi-packages | --remove-pypi-packages=[PACKAGE,...]
          | --update-web-server-allow-ip=[description=DESCRIPTION],
          [ip_range=IP_RANGE] | --web-server-allow-all | --web-server-deny-all)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud composer environments update` | `ENVIRONMENT` | POSITIONAL ARGUMENTS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Region where Composer environment runs or in which to create the environment. |
| `gcloud composer environments update` | `--airflow-database-retention-days=AIRFLOW_DATABASE_RETENTION_DAYS` | REQUIRED FLAGS | The number of days for the Airflow database retention period. |
| `gcloud composer environments update` | `--cloud-sql-machine-type=CLOUD_SQL_MACHINE_TYPE` | REQUIRED FLAGS | Cloud SQL machine type used by the Airflow database. |
| `gcloud composer environments update` | `--disable-high-resilience` | REQUIRED FLAGS | Disable high resilience, supported for Composer 2 Environments. |
| `gcloud composer environments update` | `--disable-logs-in-cloud-logging-only` | REQUIRED FLAGS | Disable logs in cloud logging only, supported for Composer 2 Environments. |
| `gcloud composer environments update` | `--disable-private-environment` | REQUIRED FLAGS | Enable internet connection from any Composer component, supported in Composer 3 environments or greater. |
| `gcloud composer environments update` | `--enable-high-resilience` | REQUIRED FLAGS | Enable high resilience, supported for Composer 2 Environments. |
| `gcloud composer environments update` | `--enable-logs-in-cloud-logging-only` | REQUIRED FLAGS | Enable logs in cloud logging only, supported for Composer 2 Environments. |
| `gcloud composer environments update` | `--enable-private-environment` | REQUIRED FLAGS | Disable internet connection from any Composer component, supported in Composer 3 environments or greater. |
| `gcloud composer environments update` | `--environment-size=ENVIRONMENT_SIZE` | REQUIRED FLAGS | Size of the environment. |
| `gcloud composer environments update` | `--node-count=NODE_COUNT` | REQUIRED FLAGS | The new number of nodes running the environment. |
| `gcloud composer environments update` | `--rollback-image-version` | REQUIRED FLAGS | Roll back the environment to the previous image version in-place, supported in Composer 3 environments or greater. |
| `gcloud composer environments update` | `--support-web-server-plugins` | REQUIRED FLAGS | Enable the support for web server plugins, supported in Composer 3 or greater. |
| `gcloud composer environments update` | `--web-server-machine-type=WEB_SERVER_MACHINE_TYPE` | REQUIRED FLAGS | machine type used by the Airflow web server. |
| `gcloud composer environments update` | `--airflow-version=AIRFLOW_VERSION` | REQUIRED FLAGS | Upgrade the environment to a later Apache Airflow version in-place. |
| `gcloud composer environments update` | `--image-version=IMAGE_VERSION` | REQUIRED FLAGS | Upgrade the environment to a later version in-place. |
| `gcloud composer environments update` | `--clear-maintenance-window` | REQUIRED FLAGS | Clears the maintenance window settings. |
| `gcloud composer environments update` | `--maintenance-window-end=MAINTENANCE_WINDOW_END` | REQUIRED FLAGS | End time of the mantenance window in the form of the full date. |
| `gcloud composer environments update` | `--maintenance-window-recurrence=MAINTENANCE_WINDOW_RECURRENCE` | REQUIRED FLAGS | An RFC 5545 RRULE, specifying how the maintenance window will recur. |
| `gcloud composer environments update` | `--maintenance-window-start=MAINTENANCE_WINDOW_START` | REQUIRED FLAGS | Start time of the mantenance window in the form of the full date. |
| `gcloud composer environments update` | `--disable-cloud-data-lineage-integration` | REQUIRED FLAGS | Disable Cloud Data Lineage integration, supported for Composer 2 Environments. |
| `gcloud composer environments update` | `--enable-cloud-data-lineage-integration` | REQUIRED FLAGS | Enable Cloud Data Lineage integration, supported for Composer 2 Environments. |
| `gcloud composer environments update` | `--disable-master-authorized-networks` | REQUIRED FLAGS | Disable Master Authorized Networks feature (https://cloud.google.com/kubernetes-engine/docs/how-to/authorized-networks) in the Composer Environment's GKE cluster. |
| `gcloud composer environments update` | `--enable-master-authorized-networks` | REQUIRED FLAGS | Enable Master Authorized Networks feature (https://cloud.google.com/kubernetes-engine/docs/how-to/authorized-networks) in the Composer Environment's GKE cluster. |
| `gcloud composer environments update` | `--master-authorized-networks=[NETWORK,...]` | REQUIRED FLAGS | Comma separated Master Authorized Networks specified in CIDR notation. |
| `gcloud composer environments update` | `--disable-private-builds-only` | REQUIRED FLAGS | Builds performed during operations that install Python packages have an access to the internet, supported in Composer 3 or greater. |
| `gcloud composer environments update` | `--enable-private-builds-only` | REQUIRED FLAGS | Builds performed during operations that install Python packages have only private connectivity to Google services, supported in Composer 3 or greater. |
| `gcloud composer environments update` | `--disable-scheduled-snapshot-creation` | REQUIRED FLAGS | Disables automated snapshots creation. |
| `gcloud composer environments update` | `--enable-scheduled-snapshot-creation` | REQUIRED FLAGS | When specified, snapshots of the environment will be created according to a schedule. |
| `gcloud composer environments update` | `--snapshot-creation-schedule=SNAPSHOT_CREATION_SCHEDULE` | REQUIRED FLAGS | Cron expression specifying when snapshots of the environment should be created. |
| `gcloud composer environments update` | `--snapshot-location=SNAPSHOT_LOCATION` | REQUIRED FLAGS | The Cloud Storage location for storing automatically created snapshots. |
| `gcloud composer environments update` | `--snapshot-schedule-timezone=SNAPSHOT_SCHEDULE_TIMEZONE` | REQUIRED FLAGS | Timezone that sets the context to interpret snapshot\_creation\_schedule. |
| `gcloud composer environments update` | `--disable-vpc-connectivity` | REQUIRED FLAGS | Disable connectivity with a user's VPC network, supported in Composer 3 environments or greater. |
| `gcloud composer environments update` | `--network-attachment=NETWORK_ATTACHMENT` | REQUIRED FLAGS | Cloud Composer Network Attachment, which provides connectivity with a user's VPC network, supported in Composer 3 environments or greater. |
| `gcloud composer environments update` | `--network=NETWORK` | REQUIRED FLAGS | The Compute Engine Network to which the environment will be connected. |
| `gcloud composer environments update` | `--subnetwork=SUBNETWORK` | REQUIRED FLAGS | The Compute Engine Subnetwork (https://cloud.google.com/compute/docs/subnetworks) to which the environment will be connected. |
| `gcloud composer environments update` | `--max-workers=MAX_WORKERS` | REQUIRED FLAGS | Maximum number of workers in the Environment. |
| `gcloud composer environments update` | `--min-workers=MIN_WORKERS` | REQUIRED FLAGS | Minimum number of workers in the Environment. |
| `gcloud composer environments update` | `--scheduler-count=SCHEDULER_COUNT` | REQUIRED FLAGS | Number of schedulers, supported in the Environments with Airflow 2.0.1 and later. |
| `gcloud composer environments update` | `--scheduler-cpu=SCHEDULER_CPU` | REQUIRED FLAGS | CPU allocated to Airflow scheduler. |
| `gcloud composer environments update` | `--scheduler-memory=SCHEDULER_MEMORY` | REQUIRED FLAGS | Memory allocated to Airflow scheduler, ex. 600MB, 3GB, 2. |
| `gcloud composer environments update` | `--scheduler-storage=SCHEDULER_STORAGE` | REQUIRED FLAGS | Storage allocated to Airflow scheduler, ex. 600MB, 3GB, 2. |
| `gcloud composer environments update` | `--web-server-cpu=WEB_SERVER_CPU` | REQUIRED FLAGS | CPU allocated to each Airflow web server |
| `gcloud composer environments update` | `--web-server-memory=WEB_SERVER_MEMORY` | REQUIRED FLAGS | Memory allocated to Airflow web server, ex. 600MB, 3GB, 2. |
| `gcloud composer environments update` | `--web-server-storage=WEB_SERVER_STORAGE` | REQUIRED FLAGS | Storage allocated to Airflow web server, ex. 600MB, 3GB, 2. |
| `gcloud composer environments update` | `--worker-cpu=WORKER_CPU` | REQUIRED FLAGS | CPU allocated to each Airflow worker |
| `gcloud composer environments update` | `--worker-memory=WORKER_MEMORY` | REQUIRED FLAGS | Memory allocated to Airflow worker, ex. 600MB, 3GB, 2. |
| `gcloud composer environments update` | `--worker-storage=WORKER_STORAGE` | REQUIRED FLAGS | Storage allocated to Airflow worker, ex. 600MB, 3GB, 2. |
| `gcloud composer environments update` | `--dag-processor-count=DAG_PROCESSOR_COUNT` | REQUIRED FLAGS | Number of dag processors, supported in Composer 3 environments or greater. |
| `gcloud composer environments update` | `--dag-processor-cpu=DAG_PROCESSOR_CPU` | REQUIRED FLAGS | CPU allocated to Airflow dag processor, supported in Composer 3 environments or greater. |
| `gcloud composer environments update` | `--dag-processor-memory=DAG_PROCESSOR_MEMORY` | REQUIRED FLAGS | Memory allocated to Airflow dag processor, ex. 1GB, 3GB, 2. |
| `gcloud composer environments update` | `--dag-processor-storage=DAG_PROCESSOR_STORAGE` | REQUIRED FLAGS | Storage allocated to Airflow dag processor, ex. 600MB, 3GB, 2. |
| `gcloud composer environments update` | `--disable-triggerer` | REQUIRED FLAGS | (DEPRECATED) Disable a triggerer, supported in the Environments with Composer 2.0.31 and Airflow 2.2.5 and greater. |
| `gcloud composer environments update` | `--enable-triggerer` | REQUIRED FLAGS | (DEPRECATED) Enable use of a triggerer, supported in the Environments with Composer 2.0.31 and Airflow 2.2.5 and greater. |
| `gcloud composer environments update` | `--triggerer-count=TRIGGERER_COUNT` | REQUIRED FLAGS | Number of triggerers, supported in the Environments with Composer 2.0.31 and Airflow 2.2.5 and greater. |
| `gcloud composer environments update` | `--triggerer-cpu=TRIGGERER_CPU` | REQUIRED FLAGS | CPU allocated to Airflow triggerer. |
| `gcloud composer environments update` | `--triggerer-memory=TRIGGERER_MEMORY` | REQUIRED FLAGS | Memory allocated to Airflow triggerer, ex. 512MB, 3GB, 2. |
| `gcloud composer environments update` | `--update-airflow-configs=[KEY=VALUE,...]` | REQUIRED FLAGS | A list of Airflow config override KEY=VALUE pairs to set. |
| `gcloud composer environments update` | `--clear-airflow-configs` | REQUIRED FLAGS | Removes all Airflow config overrides from the environment. |
| `gcloud composer environments update` | `--remove-airflow-configs=[KEY,...]` | REQUIRED FLAGS | A list of Airflow config override keys to remove. |
| `gcloud composer environments update` | `--update-env-variables=[NAME=VALUE,...]` | REQUIRED FLAGS | A list of environment variable NAME=VALUE pairs to set and provide to the Airflow scheduler, worker, and webserver processes. |
| `gcloud composer environments update` | `--clear-env-variables` | REQUIRED FLAGS | Removes all environment variables from the environment. |
| `gcloud composer environments update` | `--remove-env-variables=[NAME,...]` | REQUIRED FLAGS | A list of environment variables to remove. |
| `gcloud composer environments update` | `--update-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud composer environments update` | `--clear-labels` | REQUIRED FLAGS | Remove all labels. |
| `gcloud composer environments update` | `--remove-labels=[KEY,...]` | REQUIRED FLAGS | List of label keys to remove. |
| `gcloud composer environments update` | `--update-pypi-packages-from-file=UPDATE_PYPI_PACKAGES_FROM_FILE` | REQUIRED FLAGS | The path to a file containing a list of PyPI packages to install in the environment. |
| `gcloud composer environments update` | `--update-pypi-package=PACKAGE[EXTRAS_LIST]VERSION_SPECIFIER` | REQUIRED FLAGS | A PyPI package to add to the environment. |
| `gcloud composer environments update` | `--clear-pypi-packages` | REQUIRED FLAGS | Removes all PyPI packages from the environment. |
| `gcloud composer environments update` | `--remove-pypi-packages=[PACKAGE,...]` | REQUIRED FLAGS | A list of PyPI package names to remove. |
| `gcloud composer environments update` | `--update-web-server-allow-ip=[description=DESCRIPTION],[ip_range=IP_RANGE]` | REQUIRED FLAGS | Specifies a list of IPv4 or IPv6 ranges that will be allowed to access the Airflow web server. |
| `gcloud composer environments update` | `--web-server-allow-all` | REQUIRED FLAGS | Allows all IP addresses to access the Airflow web server. |
| `gcloud composer environments update` | `--web-server-deny-all` | REQUIRED FLAGS | Denies all incoming traffic to the Airflow web server. |
| `gcloud composer environments update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=LOCATION`.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud composer environments update` (added: `ENVIRONMENT_ID --location=LOCATION --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud composer environments update --disable-triggerer`: "This flag is deprecated. Use --triggerer-count 0 instead."; `gcloud composer environments update --enable-triggerer`: "This flag is deprecated. Use --triggerer-count instead.".
- Incompatible flags: the `gcloud composer environments update env-1 --node-count=8 --remove-labels=production` example combines `--node-count` and `--remove-labels`, which belong to the group that the help heads "Exactly one of these must be specified"; gcloud 593.0.0 rejects it ("Exactly one of (...) must be specified."). Run one command per change: `--node-count=8` in one `update` and `--remove-labels=production` in another (with the same `--location` and project).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): the Managed Service for Apache Airflow documentation says "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." and "On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; the successor is Managed Airflow (Gen 3) (formerly Cloud Composer 3), or a later Managed Airflow (Gen 2) version.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

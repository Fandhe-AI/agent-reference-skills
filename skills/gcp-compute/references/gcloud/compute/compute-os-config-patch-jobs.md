---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/os-config/patch-jobs
---

# gcloud compute os-config patch-jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute os-config patch-jobs cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config patch-jobs cancel - cancel a specific OS patch job
        which must currently be active

SYNOPSIS
    gcloud compute os-config patch-jobs cancel PATCH_JOB [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To cancel the patch job job1, run:

        $ gcloud compute os-config patch-jobs cancel job1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Patch job resource - Patch job to cancel. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument patch_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PATCH_JOB
          ID of the patch_job or fully qualified identifier for the patch_job.

          To set the patch_job attribute:
          + provide the argument patch_job on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta compute os-config patch-jobs cancel
```

### gcloud compute os-config patch-jobs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config patch-jobs describe - describe a specified OS
        patch job

SYNOPSIS
    gcloud compute os-config patch-jobs describe PATCH_JOB
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To check the status of the patch job job1, run:

        $ gcloud compute os-config patch-jobs describe job1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Patch job resource - Patch job to describe. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument patch_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PATCH_JOB
          ID of the patch_job or fully qualified identifier for the patch_job.

          To set the patch_job attribute:
          + provide the argument patch_job on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta compute os-config patch-jobs describe
```

### gcloud compute os-config patch-jobs execute

Adapted (not in the official docs): in this help text, the `execute` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute os-config patch-jobs execute - execute an OS patch on the
        specified VM instances

SYNOPSIS
    gcloud compute os-config patch-jobs execute
        (--instance-filter-all | --instance-filter-group-labels=[KEY=VALUE,...]
          --instance-filter-name-prefixes=[INSTANCE_FILTER_NAME_PREFIXES,...]
          --instance-filter-names=[INSTANCE_FILTER_NAMES,...]
          --instance-filter-zones=[INSTANCE_FILTER_ZONES,...]) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME] [--dry-run]
        [--duration=DURATION] [--mig-instances-allowed]
        [--reboot-config=REBOOT_CONFIG] [--skip-unpatchable-vms]
        [--apt-dist --apt-excludes=[APT_EXCLUDES,...]
          | --apt-exclusive-packages=[APT_EXCLUSIVE_PACKAGES,...]]
        [--post-patch-linux-executable=POST_PATCH_LINUX_EXECUTABLE
          --post-patch-linux-success-codes=[POST_PATCH_LINUX_SUCCESS_CODES,
          ...]]
        [--post-patch-windows-executable=POST_PATCH_WINDOWS_EXECUTABLE
          --post-patch-windows-success-codes=[POST_PATCH_WINDOWS_SUCCESS_CODES,
          ...]]
        [--pre-patch-linux-executable=PRE_PATCH_LINUX_EXECUTABLE
          --pre-patch-linux-success-codes=[PRE_PATCH_LINUX_SUCCESS_CODES,...]]
        [--pre-patch-windows-executable=PRE_PATCH_WINDOWS_EXECUTABLE
          --pre-patch-windows-success-codes=[PRE_PATCH_WINDOWS_SUCCESS_CODES,
          ...]]
        [--rollout-mode=ROLLOUT_MODE
          --rollout-disruption-budget=ROLLOUT_DISRUPTION_BUDGET
          | --rollout-disruption-budget-percent=ROLLOUT_DISRUPTION_BUDGET_PERCENT]
        [--windows-exclusive-patches=[WINDOWS_EXCLUSIVE_PATCHES,...]
          | --windows-classifications=[WINDOWS_CLASSIFICATIONS,...]
          --windows-excludes=[WINDOWS_EXCLUDES,...]]
        [--yum-exclusive-packages=[YUM_EXCLUSIVE_PACKAGES,...]
          | --yum-excludes=[YUM_EXCLUDES,...] --yum-minimal --yum-security]
        [--zypper-exclusive-patches=[ZYPPER_EXCLUSIVE_PATCHES,...]
          | --zypper-categories=[ZYPPER_CATEGORIES,...]
          --zypper-excludes=[ZYPPER_EXCLUDES,...]
          --zypper-severities=[ZYPPER_SEVERITIES,...]
          --zypper-with-optional --zypper-with-update] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Execute an OS patch on the specified VM instances.

EXAMPLES
    To start a patch job named my patch job that patches all instances in the
    current project, run:

        $ gcloud compute os-config patch-jobs execute \
        --display-name="my patch job" --instance-filter-all \
        --project=PROJECT_ID

    To patch an instance named instance-1 in the us-east1-b zone, run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-names="zones/us-east1-b/instances/instance-1" \
        --project=PROJECT_ID

    To patch all instances in the us-central1-b and europe-west1-d zones, run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-zones="us-central1-b,europe-west1-d" \
        --project=PROJECT_ID

    To patch all instances where the env label is test and app label is web,
    run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-group-labels="env=test,app=web" \
        --project=PROJECT_ID

    To patch all instances where the env label is test and app label is web or
    where the env label is staging and app label is web, run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-group-labels="env=test,app=web" \
        --instance-filter-group-labels="env=staging,app=web" \
        --project=PROJECT_ID

    To apply security and critical patches to Windows instances with the prefix
    windows- in the instance name, run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-name-prefixes="windows-" \
        --windows-classifications=SECURITY,CRITICAL \
        --project=PROJECT_ID

    To update only KB4339284 on Windows instances with the prefix windows- in
    the instance name, run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-name-prefixes="windows-" \
        --windows-exclusive-patches=4339284 \
        --project=PROJECT_ID

    To patch all instances in the current project and specify scripts to run
    pre-patch and post-patch, run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-all \
        --pre-patch-linux-executable="/bin/script" \
        --pre-patch-linux-success-codes=0,200 \
        --pre-patch-windows-executable="C:\Users\user\script.ps1" \
        --post-patch-linux-executable="gs://my-bucket/linux-script#123" \
        --post-patch-windows-executable="gs://my-bucket/windows-script#678" \
        --project=PROJECT_ID

    To patch all instances zone-by-zone with no more than 50 percent of the
    instances in the same zone disrupted at a given time, run:

        $ gcloud compute os-config patch-jobs execute \
        --instance-filter-all --rollout-mode=zone-by-zone \
        --rollout-disruption-budget-percent=50 \
        --project=PROJECT_ID

REQUIRED FLAGS
     Filters for selecting which instances to patch:

     Exactly one of these must be specified:

       --instance-filter-all
          A filter that targets all instances in the project.

       Or at least one of these can be specified:

         Individual filters. The targeted instances must meet all criteria
         specified.

         --instance-filter-group-labels=[KEY=VALUE,...]
            A filter that represents a label set. Targeted instances must have
            all specified labels in this set. For example, "env=prod and
            app=web".

            This flag can be repeated. Targeted instances must have at least
            one of these label sets. This allows targeting of disparate groups,
            for example, "(env=prod and app=web) or (env=staging and app=web)".

         --instance-filter-name-prefixes=[INSTANCE_FILTER_NAME_PREFIXES,...]
            A filter that targets instances whose name starts with one of these
            prefixes. For example, "prod-".

         --instance-filter-names=[INSTANCE_FILTER_NAMES,...]
            A filter that targets instances of any of the specified names.
            Instances are specified by the URI in the form
            "zones/<ZONE>/instances/<INSTANCE_NAME>",
            "projects/<PROJECT_ID>/zones/<ZONE>/instances/<INSTANCE_NAME>", or
            "https://www.googleapis.com/compute/v1/projects/<PROJECT_ID>/zones/<ZONE>/instances/<INSTANCE_NAME>".

         --instance-filter-zones=[INSTANCE_FILTER_ZONES,...]
            A filter that targets instances in any of the specified zones.
            Leave empty to target instances in any zone.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        Textual description of the patch job.

     --display-name=DISPLAY_NAME
        Display name for this patch job. This does not have to be unique.

     --dry-run
        Whether to execute this patch job as a dry run. If this patch job is a
        dry run, instances are contacted, but the patch is not run.

     --duration=DURATION
        Total duration in which the patch job must complete. If the patch does
        not complete in this time, the process times out. While some instances
        might still be running the patch, they will not continue to work after
        completing the current step. See $ gcloud topic datetimes for
        information on specifying absolute time durations.

        If unspecified, the job stays active until all instances complete the
        patch.

     --mig-instances-allowed
        If set, patching of VMs that are part of a managed instance group (MIG)
        is allowed.

     --reboot-config=REBOOT_CONFIG
        Post-patch reboot configuration for the patch job execution, specified
        as a string enum. Supported values are always (unconditionally reboots
        the machine after the update completes), default (allows the OS Config
        agent to decide if a reboot is necessary by checking system signals
        such as registry keys or /var/run/reboot-required), and never (prevents
        the machine from rebooting after the update completes). REBOOT_CONFIG
        must be one of:

         always
            Always reboot the machine after the update completes.
         default
            The agent decides if a reboot is necessary by checking signals such
            as registry keys or '/var/run/reboot-required'.
         never
            Never reboot the machine after the update completes.

     --skip-unpatchable-vms
        Enables enhanced reporting for the patch job. If this flag is set:

        1. The patch job skips instances that cannot be patched and reports
        them as SKIPPED. An instance cannot be patched for two reasons:
        * The instance runs Container-Optimized OS (COS), which cannot be
          patched.
        * The instance is part of a managed instance group (MIG), and
          patching MIG instances is disabled in the patch job's configuration
          (--mig-instances-allowed flag is not set).

        2. The patch job is reported as SUCCEEDED if it completes without
        errors, even if some instances are SKIPPED.

        3. The patch job is reported as COMPLETED_WITH_INACTIVE_VMS if it
        completes without errors, but does not patch instances that are
        INACTIVE.

     Settings for machines running Apt:

     --apt-dist
        If specified, machines running Apt use the apt-get dist-upgrade
        command; otherwise the apt-get upgrade command is used.

     At most one of these can be specified:

       --apt-excludes=[APT_EXCLUDES,...]
          Comma-separated list of exact Apt package names to exclude from the
          update process (for example, apache2,nginx). During execution on
          Debian or Ubuntu instances, the specified packages are bypassed while
          all other eligible packages are upgraded. Provide the precise package
          names without version constraints or wildcard characters.

       --apt-exclusive-packages=[APT_EXCLUSIVE_PACKAGES,...]
          An exclusive list of packages to be updated. These are the only
          packages that will be updated. If these packages are not installed,
          they will be ignored.

     Post-patch step settings for Linux machines:

     --post-patch-linux-executable=POST_PATCH_LINUX_EXECUTABLE
        A set of commands to run on a Linux machine after an OS patch
        completes. Commands must be supplied in a file. If the file contains a
        shell script, include the shebang line.

        The path to the file must be supplied in one of the following formats:

        An absolute path of the file on the local filesystem.

        A URI for a Google Cloud Storage object with a generation number.

     --post-patch-linux-success-codes=[POST_PATCH_LINUX_SUCCESS_CODES,...]
        Additional exit codes that the executable can return to indicate a
        successful run. The default exit code for success is 0.

     Post-patch step settings for Windows machines:

     --post-patch-windows-executable=POST_PATCH_WINDOWS_EXECUTABLE
        A set of commands to run on a Windows machine after an OS patch
        completes. Commands must be supplied in a file. If the file contains a
        PowerShell script, include the .ps1 file extension. The PowerShell
        script executes with flags -NonInteractive, -NoProfile, and
        -ExecutionPolicy Bypass.

        The path to the file must be supplied in one of the following formats:

        An absolute path of the file on the local filesystem.

        A URI for a Google Cloud Storage object with a generation number.

     --post-patch-windows-success-codes=[POST_PATCH_WINDOWS_SUCCESS_CODES,...]
        Additional exit codes that the executable can return to indicate a
        successful run. The default exit code for success is 0.

     Pre-patch step settings for Linux machines:

     --pre-patch-linux-executable=PRE_PATCH_LINUX_EXECUTABLE
        A set of commands to run on a Linux machine before an OS patch begins.
        Commands must be supplied in a file. If the file contains a shell
        script, include the shebang line.

        The path to the file must be supplied in one of the following formats:

        An absolute path of the file on the local filesystem.

        A URI for a Google Cloud Storage object with a generation number.

     --pre-patch-linux-success-codes=[PRE_PATCH_LINUX_SUCCESS_CODES,...]
        Additional exit codes that the executable can return to indicate a
        successful run. The default exit code for success is 0.

     Pre-patch step settings for Windows machines:

     --pre-patch-windows-executable=PRE_PATCH_WINDOWS_EXECUTABLE
        A set of commands to run on a Windows machine before an OS patch
        begins. Commands must be supplied in a file. If the file contains a
        PowerShell script, include the .ps1 file extension. The PowerShell
        script executes with flags -NonInteractive, -NoProfile, and
        -ExecutionPolicy Bypass.

        The path to the file must be supplied in one of the following formats:

        An absolute path of the file on the local filesystem.

        A URI for a Google Cloud Storage object with a generation number.

     --pre-patch-windows-success-codes=[PRE_PATCH_WINDOWS_SUCCESS_CODES,...]
        Additional exit codes that the executable can return to indicate a
        successful run. The default exit code for success is 0.

     Rollout configurations for this patch job:

     --rollout-mode=ROLLOUT_MODE
        Mode of the rollout. ROLLOUT_MODE must be one of:

         concurrent-zones
            Patches are applied to VMs in all zones at the same time.
         zone-by-zone
            Patches are applied one zone at a time. The patch job begins in the
            region with the lowest number of targeted VMs. Within the region,
            patching begins in the zone with the lowest number of targeted VMs.
            If multiple regions (or zones within a region) have the same number
            of targeted VMs, a tie-breaker is achieved by sorting the regions
            or zones in alphabetical order.

     Disruption budget for this rollout. A running VM with an active agent is
     considered disrupted if its patching operation fails anytime between the
     time the agent is notified until the patch process completes.

     At most one of these can be specified:

       --rollout-disruption-budget=ROLLOUT_DISRUPTION_BUDGET
          Number of VMs per zone to disrupt at any given moment.

       --rollout-disruption-budget-percent=ROLLOUT_DISRUPTION_BUDGET_PERCENT
          Percentage of VMs per zone to disrupt at any given moment. The number
          of VMs calculated from multiplying the percentage by the total number
          of VMs in a zone is rounded up.

     Settings for machines running Windows:

     At most one of these can be specified:

       --windows-exclusive-patches=[WINDOWS_EXCLUSIVE_PATCHES,...]
          An exclusive list of Knowledge Base (KB) IDs to be updated. These are
          the only patches that will be updated.

       Or at least one of these can be specified:

         Windows patch options

         --windows-classifications=[WINDOWS_CLASSIFICATIONS,...]
            List of classifications to use to restrict the Windows update. Only
            patches of the given classifications are applied. If omitted, a
            default Windows update is performed. For more information on
            classifications, see:
            https://support.microsoft.com/en-us/help/824684.
            WINDOWS_CLASSIFICATIONS must be one of: critical, security,
            definition, driver, feature-pack, service-pack, tool,
            update-rollup, update.

         --windows-excludes=[WINDOWS_EXCLUDES,...]
            Optional list of Knowledge Base (KB) IDs to exclude from the update
            operation.

     Settings for machines running Yum:

     At most one of these can be specified:

       --yum-exclusive-packages=[YUM_EXCLUSIVE_PACKAGES,...]
          An exclusive list of packages to be updated. These are the only
          packages that will be updated. If these packages are not installed,
          they will be ignored.

       Or at least one of these can be specified:

         Yum patch options

         --yum-excludes=[YUM_EXCLUDES,...]
            Optional list of packages to exclude from updating. If this
            argument is specified, machines running Yum exclude the given list
            of packages using the Yum --exclude flag.

         --yum-minimal
            If specified, machines running Yum use the command yum
            update-minimal; otherwise the patch uses yum-update.

         --yum-security
            If specified, machines running Yum append the --security flag to
            the patch command.

     Settings for machines running Zypper:

     At most one of these can be specified:

       --zypper-exclusive-patches=[ZYPPER_EXCLUSIVE_PATCHES,...]
          An exclusive list of patches to be updated. These are the only
          patches that will be installed using the 'zypper patch
          patch:<patch_name>' command.

       Or at least one of these can be specified:

         Zypper patch options

         --zypper-categories=[ZYPPER_CATEGORIES,...]
            If specified, machines running Zypper install only patches with the
            specified categories. Categories include security, recommended, and
            feature.

         --zypper-excludes=[ZYPPER_EXCLUDES,...]
            List of Zypper patches to exclude from the patch job.

         --zypper-severities=[ZYPPER_SEVERITIES,...]
            If specified, machines running Zypper install only patch with the
            specified severities. Severities include critical, important,
            moderate, and low.

         --zypper-with-optional
            If specified, machines running Zypper add the --with-optional flag
            to zypper patch.

         --zypper-with-update
            If specified, machines running Zypper add the --with-update flag to
            zypper patch.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta compute os-config patch-jobs execute
```

### gcloud compute os-config patch-jobs list

```text
NAME
    gcloud compute os-config patch-jobs list - list ongoing and completed patch
        jobs

SYNOPSIS
    gcloud compute os-config patch-jobs list [--filter=EXPRESSION]
        [--limit=LIMIT; default=10] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list patch jobs in the current project, run:

        $ gcloud compute os-config patch-jobs list

LIST COMMAND FLAGS
     --filter=EXPRESSION
        Apply a Boolean filter EXPRESSION to each resource item to be listed.
        If the expression evaluates True, then that item is listed. For more
        details and examples of filter expressions, run $ gcloud topic filters.
        This flag interacts with other flags that are applied in this order:
        --flatten, --sort-by, --filter, --limit.

     --limit=LIMIT; default=10
        Maximum number of resources to list. The default is 10. This flag
        interacts with other flags that are applied in this order: --flatten,
        --sort-by, --filter, --limit.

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
    This variant is also available:

        $ gcloud beta compute os-config patch-jobs list
```

### gcloud compute os-config patch-jobs list-instance-details

```text
NAME
    gcloud compute os-config patch-jobs list-instance-details - list the
        instance details for an OS patch job

SYNOPSIS
    gcloud compute os-config patch-jobs list-instance-details PATCH_JOB
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the instance details for each instance in the patch job job1, run:

        $ gcloud compute os-config patch-jobs list-instance-details job1

POSITIONAL ARGUMENTS
     Patch job resource - Patch job to list instance details. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument patch_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PATCH_JOB
          ID of the patch_job or fully qualified identifier for the patch_job.

          To set the patch_job attribute:
          + provide the argument patch_job on the command line.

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta compute os-config patch-jobs list-instance-details
```

### gcloud beta compute os-config patch-jobs cancel

```text
NAME
    gcloud beta compute os-config patch-jobs cancel - cancel a specific OS
        patch job which must currently be active

SYNOPSIS
    gcloud beta compute os-config patch-jobs cancel PATCH_JOB
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config patch-jobs describe

```text
NAME
    gcloud beta compute os-config patch-jobs describe - describe a specified OS
        patch job

SYNOPSIS
    gcloud beta compute os-config patch-jobs describe PATCH_JOB
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config patch-jobs execute

```text
NAME
    gcloud beta compute os-config patch-jobs execute - execute an OS patch on
        the specified VM instances

SYNOPSIS
    gcloud beta compute os-config patch-jobs execute
        (--instance-filter-all | --instance-filter-group-labels=[KEY=VALUE,...]
          --instance-filter-name-prefixes=[INSTANCE_FILTER_NAME_PREFIXES,...]
          --instance-filter-names=[INSTANCE_FILTER_NAMES,...]
          --instance-filter-zones=[INSTANCE_FILTER_ZONES,...]) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME] [--dry-run]
        [--duration=DURATION] [--mig-instances-allowed]
        [--reboot-config=REBOOT_CONFIG] [--skip-unpatchable-vms]
        [--apt-dist --apt-excludes=[APT_EXCLUDES,...]
          | --apt-exclusive-packages=[APT_EXCLUSIVE_PACKAGES,...]]
        [--post-patch-linux-executable=POST_PATCH_LINUX_EXECUTABLE
          --post-patch-linux-success-codes=[POST_PATCH_LINUX_SUCCESS_CODES,
          ...]]
        [--post-patch-windows-executable=POST_PATCH_WINDOWS_EXECUTABLE
          --post-patch-windows-success-codes=[POST_PATCH_WINDOWS_SUCCESS_CODES,
          ...]]
        [--pre-patch-linux-executable=PRE_PATCH_LINUX_EXECUTABLE
          --pre-patch-linux-success-codes=[PRE_PATCH_LINUX_SUCCESS_CODES,...]]
        [--pre-patch-windows-executable=PRE_PATCH_WINDOWS_EXECUTABLE
          --pre-patch-windows-success-codes=[PRE_PATCH_WINDOWS_SUCCESS_CODES,
          ...]]
        [--rollout-mode=ROLLOUT_MODE
          --rollout-disruption-budget=ROLLOUT_DISRUPTION_BUDGET
          | --rollout-disruption-budget-percent=ROLLOUT_DISRUPTION_BUDGET_PERCENT]
        [--windows-exclusive-patches=[WINDOWS_EXCLUSIVE_PATCHES,...]
          | --windows-classifications=[WINDOWS_CLASSIFICATIONS,...]
          --windows-excludes=[WINDOWS_EXCLUDES,...]]
        [--yum-exclusive-packages=[YUM_EXCLUSIVE_PACKAGES,...]
          | --yum-excludes=[YUM_EXCLUDES,...] --yum-minimal --yum-security]
        [--zypper-exclusive-patches=[ZYPPER_EXCLUSIVE_PATCHES,...]
          | --zypper-categories=[ZYPPER_CATEGORIES,...]
          --zypper-excludes=[ZYPPER_EXCLUDES,...]
          --zypper-severities=[ZYPPER_SEVERITIES,...]
          --zypper-with-optional --zypper-with-update] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config patch-jobs list

```text
NAME
    gcloud beta compute os-config patch-jobs list - list ongoing and completed
        patch jobs

SYNOPSIS
    gcloud beta compute os-config patch-jobs list [--filter=EXPRESSION]
        [--limit=LIMIT; default=10] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute os-config patch-jobs list-instance-details

```text
NAME
    gcloud beta compute os-config patch-jobs list-instance-details - list the
        instance details for an OS patch job

SYNOPSIS
    gcloud beta compute os-config patch-jobs list-instance-details PATCH_JOB
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute os-config patch-jobs cancel` | `PATCH_JOB` | POSITIONAL ARGUMENTS | ID of the patch\_job or fully qualified identifier for the patch\_job. |
| `gcloud compute os-config patch-jobs describe` | `PATCH_JOB` | POSITIONAL ARGUMENTS | ID of the patch\_job or fully qualified identifier for the patch\_job. |
| `gcloud compute os-config patch-jobs execute` | `--instance-filter-all` | REQUIRED FLAGS | A filter that targets all instances in the project. |
| `gcloud compute os-config patch-jobs execute` | `--instance-filter-group-labels=[KEY=VALUE,...]` | REQUIRED FLAGS | A filter that represents a label set. |
| `gcloud compute os-config patch-jobs execute` | `--instance-filter-name-prefixes=[INSTANCE_FILTER_NAME_PREFIXES,...]` | REQUIRED FLAGS | A filter that targets instances whose name starts with one of these prefixes. |
| `gcloud compute os-config patch-jobs execute` | `--instance-filter-names=[INSTANCE_FILTER_NAMES,...]` | REQUIRED FLAGS | A filter that targets instances of any of the specified names. |
| `gcloud compute os-config patch-jobs execute` | `--instance-filter-zones=[INSTANCE_FILTER_ZONES,...]` | REQUIRED FLAGS | A filter that targets instances in any of the specified zones. |
| `gcloud compute os-config patch-jobs execute` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute os-config patch-jobs execute` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Textual description of the patch job. |
| `gcloud compute os-config patch-jobs execute` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name for this patch job. |
| `gcloud compute os-config patch-jobs execute` | `--dry-run` | OPTIONAL FLAGS | Whether to execute this patch job as a dry run. |
| `gcloud compute os-config patch-jobs execute` | `--duration=DURATION` | OPTIONAL FLAGS | Total duration in which the patch job must complete. |
| `gcloud compute os-config patch-jobs execute` | `--mig-instances-allowed` | OPTIONAL FLAGS | If set, patching of VMs that are part of a managed instance group (MIG) is allowed. |
| `gcloud compute os-config patch-jobs execute` | `--reboot-config=REBOOT_CONFIG` | OPTIONAL FLAGS | Post-patch reboot configuration for the patch job execution, specified as a string enum. |
| `gcloud compute os-config patch-jobs execute` | `--skip-unpatchable-vms` | OPTIONAL FLAGS | Enables enhanced reporting for the patch job. |
| `gcloud compute os-config patch-jobs execute` | `--apt-dist` | OPTIONAL FLAGS | If specified, machines running Apt use the apt-get dist-upgrade command; otherwise the apt-get upgrade command is used. |
| `gcloud compute os-config patch-jobs execute` | `--apt-excludes=[APT_EXCLUDES,...]` | OPTIONAL FLAGS | Comma-separated list of exact Apt package names to exclude from the update process (for example, apache2,nginx). |
| `gcloud compute os-config patch-jobs execute` | `--apt-exclusive-packages=[APT_EXCLUSIVE_PACKAGES,...]` | OPTIONAL FLAGS | An exclusive list of packages to be updated. |
| `gcloud compute os-config patch-jobs execute` | `--post-patch-linux-executable=POST_PATCH_LINUX_EXECUTABLE` | OPTIONAL FLAGS | A set of commands to run on a Linux machine after an OS patch completes. |
| `gcloud compute os-config patch-jobs execute` | `--post-patch-linux-success-codes=[POST_PATCH_LINUX_SUCCESS_CODES,...]` | OPTIONAL FLAGS | Additional exit codes that the executable can return to indicate a successful run. |
| `gcloud compute os-config patch-jobs execute` | `--post-patch-windows-executable=POST_PATCH_WINDOWS_EXECUTABLE` | OPTIONAL FLAGS | A set of commands to run on a Windows machine after an OS patch completes. |
| `gcloud compute os-config patch-jobs execute` | `--post-patch-windows-success-codes=[POST_PATCH_WINDOWS_SUCCESS_CODES,...]` | OPTIONAL FLAGS | Additional exit codes that the executable can return to indicate a successful run. |
| `gcloud compute os-config patch-jobs execute` | `--pre-patch-linux-executable=PRE_PATCH_LINUX_EXECUTABLE` | OPTIONAL FLAGS | A set of commands to run on a Linux machine before an OS patch begins. |
| `gcloud compute os-config patch-jobs execute` | `--pre-patch-linux-success-codes=[PRE_PATCH_LINUX_SUCCESS_CODES,...]` | OPTIONAL FLAGS | Additional exit codes that the executable can return to indicate a successful run. |
| `gcloud compute os-config patch-jobs execute` | `--pre-patch-windows-executable=PRE_PATCH_WINDOWS_EXECUTABLE` | OPTIONAL FLAGS | A set of commands to run on a Windows machine before an OS patch begins. |
| `gcloud compute os-config patch-jobs execute` | `--pre-patch-windows-success-codes=[PRE_PATCH_WINDOWS_SUCCESS_CODES,...]` | OPTIONAL FLAGS | Additional exit codes that the executable can return to indicate a successful run. |
| `gcloud compute os-config patch-jobs execute` | `--rollout-mode=ROLLOUT_MODE` | OPTIONAL FLAGS | Mode of the rollout. |
| `gcloud compute os-config patch-jobs execute` | `--rollout-disruption-budget=ROLLOUT_DISRUPTION_BUDGET` | OPTIONAL FLAGS | Number of VMs per zone to disrupt at any given moment. |
| `gcloud compute os-config patch-jobs execute` | `--rollout-disruption-budget-percent=ROLLOUT_DISRUPTION_BUDGET_PERCENT` | OPTIONAL FLAGS | Percentage of VMs per zone to disrupt at any given moment. |
| `gcloud compute os-config patch-jobs execute` | `--windows-exclusive-patches=[WINDOWS_EXCLUSIVE_PATCHES,...]` | OPTIONAL FLAGS | An exclusive list of Knowledge Base (KB) IDs to be updated. |
| `gcloud compute os-config patch-jobs execute` | `--windows-classifications=[WINDOWS_CLASSIFICATIONS,...]` | OPTIONAL FLAGS | List of classifications to use to restrict the Windows update. |
| `gcloud compute os-config patch-jobs execute` | `--windows-excludes=[WINDOWS_EXCLUDES,...]` | OPTIONAL FLAGS | Optional list of Knowledge Base (KB) IDs to exclude from the update operation. |
| `gcloud compute os-config patch-jobs execute` | `--yum-exclusive-packages=[YUM_EXCLUSIVE_PACKAGES,...]` | OPTIONAL FLAGS | An exclusive list of packages to be updated. |
| `gcloud compute os-config patch-jobs execute` | `--yum-excludes=[YUM_EXCLUDES,...]` | OPTIONAL FLAGS | Optional list of packages to exclude from updating. |
| `gcloud compute os-config patch-jobs execute` | `--yum-minimal` | OPTIONAL FLAGS | If specified, machines running Yum use the command yum update-minimal; otherwise the patch uses yum-update. |
| `gcloud compute os-config patch-jobs execute` | `--yum-security` | OPTIONAL FLAGS | If specified, machines running Yum append the --security flag to the patch command. |
| `gcloud compute os-config patch-jobs execute` | `--zypper-exclusive-patches=[ZYPPER_EXCLUSIVE_PATCHES,...]` | OPTIONAL FLAGS | An exclusive list of patches to be updated. |
| `gcloud compute os-config patch-jobs execute` | `--zypper-categories=[ZYPPER_CATEGORIES,...]` | OPTIONAL FLAGS | If specified, machines running Zypper install only patches with the specified categories. |
| `gcloud compute os-config patch-jobs execute` | `--zypper-excludes=[ZYPPER_EXCLUDES,...]` | OPTIONAL FLAGS | List of Zypper patches to exclude from the patch job. |
| `gcloud compute os-config patch-jobs execute` | `--zypper-severities=[ZYPPER_SEVERITIES,...]` | OPTIONAL FLAGS | If specified, machines running Zypper install only patch with the specified severities. |
| `gcloud compute os-config patch-jobs execute` | `--zypper-with-optional` | OPTIONAL FLAGS | If specified, machines running Zypper add the --with-optional flag to zypper patch. |
| `gcloud compute os-config patch-jobs execute` | `--zypper-with-update` | OPTIONAL FLAGS | If specified, machines running Zypper add the --with-update flag to zypper patch. |
| `gcloud compute os-config patch-jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute os-config patch-jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. Default: 10. |
| `gcloud compute os-config patch-jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute os-config patch-jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute os-config patch-jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute os-config patch-jobs list-instance-details` | `PATCH_JOB` | POSITIONAL ARGUMENTS | ID of the patch\_job or fully qualified identifier for the patch\_job. |
| `gcloud compute os-config patch-jobs list-instance-details` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute os-config patch-jobs list-instance-details` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute os-config patch-jobs list-instance-details` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute os-config patch-jobs list-instance-details` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `execute` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/os-config/patch-jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

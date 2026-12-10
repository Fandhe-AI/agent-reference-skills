---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/metadata-jobs
---

# gcloud dataplex metadata-jobs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex metadata-jobs cancel

Adapted (not in the official docs): in this help text, the `cancel` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex metadata-jobs cancel - cancel a Metadata Job run

SYNOPSIS
    gcloud dataplex metadata-jobs cancel (METADATA_JOB : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Cancels an existing Metadata Job run.

EXAMPLES
    To cancel a Dataplex Metadata Job run test-metadata-job within location
    us-central1 and in project PROJECT_ID

        $ gcloud dataplex metadata-jobs cancel test-metadata-job \
           --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Metadata job resource - Arguments and flags that define the Dataplex
     metadata job you want to cancel. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument metadata_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       METADATA_JOB
          ID of the metadata job or fully qualified identifier for the metadata
          job.

          To set the metadata_job attribute:
          + provide the argument metadata_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument metadata_job on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex metadata-jobs cancel
```

### gcloud dataplex metadata-jobs create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex metadata-jobs create - create a Dataplex Metadata Job

SYNOPSIS
    gcloud dataplex metadata-jobs create [[METADATA_JOB] --location=LOCATION]
        --type=TYPE
        (--export-output-path=EXPORT_OUTPUT_PATH
          ((--export-entry-groups=[EXPORT_ENTRY_GROUPS,...]
          | --export-organization-level=EXPORT_ORGANIZATION_LEVEL
          | --export-projects=[EXPORT_PROJECTS,...])
          : --export-aspect-types=[EXPORT_ASPECT_TYPES,...]
          --export-entry-types=[EXPORT_ENTRY_TYPES,...])
          | [--import-aspect-sync-mode=IMPORT_ASPECT_SYNC_MODE
          --import-entry-sync-mode=IMPORT_ENTRY_SYNC_MODE
          --import-source-storage-uri=IMPORT_SOURCE_STORAGE_URI
          (--import-aspect-types=[IMPORT_ASPECT_TYPES,...]
          --import-entry-groups=[IMPORT_ENTRY_GROUPS,...]
          --import-entry-link-types=[IMPORT_ENTRY_LINK_TYPES,...]
          --import-entry-types=[IMPORT_ENTRY_TYPES,...]
          --import-glossaries=[IMPORT_GLOSSARIES,...]
          --import-referenced-entry-scopes=[IMPORT_REFERENCED_ENTRY_SCOPES,
          ...]) : --import-log-level=IMPORT_LOG_LEVEL
          --import-source-create-time=IMPORT_SOURCE_CREATE_TIME]) [--async]
        [--labels=[KEY=VALUE,...]] [--validate-only] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    A metadata job represents a long running job on Dataplex Catalog metadata
    entries. Some operations include importing and exporting metadata into
    entry groups through the usage of entry types and aspect types.

    The Metadata Job ID will be used to identify each configuration run. The
    Metadata Job id must follow these rules:
      o Must contain only lowercase letters, numbers, and hyphens.
      o Must start with a letter.
      o Must end with a number or a letter.
      o Must be between 1-63 characters.
      o Must be unique within the customer project / location.

EXAMPLES
    To create a Dataplex Metadata Job with type IMPORT and name my-metadata-job
    in location us-central1 with additional parameters, run:

        $ gcloud dataplex metadata-jobs create my-metadata-job \
            --location=us-central --project=PROJECT_ID --type=import \
            --import-source-storage-uri=gs://test-storage/ \
            --import-source-create-time="2019-01-23T12:34:56.123456789Z" \
            --import-entry-sync-mode=FULL \
            --import-aspect-sync-mode=INCREMENTAL \
            --import-log-level="debug" \
            --import-entry-groups=projects/PROJECT_ID/locations/us-central1/entryGroups/eg1 \
            --import-entry-types="projects/PROJECT_ID/locations/us-central1/entryTypes/et1", \
            "projects/PROJECT_ID/locations/us-central1/entryTypes/et2" \
            --import-aspect-types="projects/PROJECT_ID/locations/us-central1/aspectTypes/at1", \
            "projects/PROJECT_ID/locations/us-central1/aspectTypes/at2"

    To create a Dataplex Metadata Job with type EXPORT and name my-metadata-job
    in location us-central1 with additional parameters, run:

        $ gcloud dataplex metadata-jobs create my-metadata-job \
            --location=us-central --project=PROJECT_ID --type=export \
            --export-output-path=gs://test-storage/ \
            --export-entry-groups=projects/PROJECT_ID/locations/us-central1/entryGroups/eg1 \
            --export-entry-types="projects/PROJECT_ID/locations/us-central1/entryTypes/et1", \
            "projects/PROJECT_ID/locations/us-central1/entryTypes/et2" \
            --export-aspect-types="projects/PROJECT_ID/locations/us-central1/aspectTypes/at1", \
            "projects/PROJECT_ID/locations/us-central1/aspectTypes/at2"

POSITIONAL ARGUMENTS
     Metadata job resource - Arguments and flags that define the Dataplex
     metdata job you want to create. The arguments in this group can be used to
     specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument metadata_job on the command line with a fully
        specified name;
      * job ID is optional and will be generated if not specified with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     [METADATA_JOB]
        ID of the metadata job or fully qualified identifier for the metadata
        job.

        To set the metadata_job attribute:
        * provide the argument metadata_job on the command line;
        * job ID is optional and will be generated if not specified.

     --location=LOCATION
        The location of the Dataplex resource.

        To set the location attribute:
        * provide the argument metadata_job on the command line with a fully
          specified name;
        * job ID is optional and will be generated if not specified with a
          fully specified name;
        * provide the argument --location on the command line;
        * set the property dataplex/location.

REQUIRED FLAGS
     --type=TYPE
        Type. TYPE must be one of:

         EXPORT
            A Metadata Export Job will export entries and aspects from the
            declared Dataplex scope to the specified Cloud Storage location.
         IMPORT
            A Metadata Import Job will ingest, update, or delete entries and
            aspects into the declared Dataplex entry group.

     Settings for metadata job operation.

     Exactly one of these must be specified:

       Settings for metadata export job operation.

       --export-output-path=EXPORT_OUTPUT_PATH
          The Cloud Storage location to export metadata to.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       A boundary on the scope of impact that the metadata export job can have.

       At least one of these must be specified:

         --export-aspect-types=[EXPORT_ASPECT_TYPES,...]
            The list of aspect types to export metadata from.

         --export-entry-types=[EXPORT_ENTRY_TYPES,...]
            The list of entry types to export metadata from.

         The scope of resources to export metadata from.

         Exactly one of these must be specified:

           --export-entry-groups=[EXPORT_ENTRY_GROUPS,...]
              The list of entry groups to export metadata from.

           --export-organization-level=EXPORT_ORGANIZATION_LEVEL
              Whether to export metadata at the organization level.

           --export-projects=[EXPORT_PROJECTS,...]
              The list of projects to export metadata from.

       Settings for metadata import job operation.

       --import-aspect-sync-mode=IMPORT_ASPECT_SYNC_MODE
          Type. IMPORT_ASPECT_SYNC_MODE must be one of:

           FULL
              All resources in the job's scope are modified. If a resource
              exists in Dataplex but isn't included in the metadata import
              file, the resource is deleted when you run the metadata job. Use
              this mode to perform a full sync of the set of entries in the job
              scope.
           INCREMENTAL
              Only the entries and aspects that are explicitly included in the
              metadata import file are modified. Use this mode to modify a
              subset of resources while leaving unreferenced resources
              unchanged.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --import-entry-sync-mode=IMPORT_ENTRY_SYNC_MODE
          Type. IMPORT_ENTRY_SYNC_MODE must be one of:

           FULL
              All resources in the job's scope are modified. If a resource
              exists in Dataplex but isn't included in the metadata import
              file, the resource is deleted when you run the metadata job. Use
              this mode to perform a full sync of the set of entries in the job
              scope.
           INCREMENTAL
              Only the entries and aspects that are explicitly included in the
              metadata import file are modified. Use this mode to modify a
              subset of resources while leaving unreferenced resources
              unchanged.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --import-source-storage-uri=IMPORT_SOURCE_STORAGE_URI
          The Dataplex source storage URI to import metadata from.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --import-log-level=IMPORT_LOG_LEVEL
          Type. IMPORT_LOG_LEVEL must be one of:

           DEBUG
              Debug-level logging. Captures detailed logs for each import item.
              Use debug-level logging to troubleshoot issues with specific
              import items. For example, use debug-level logging to identify
              resources that are missing from the job scope, entries or aspects
              that don't conform to the associated entry type or aspect type,
              or other misconfigurations with the metadata import file..
           INFO
              Info-level logging. Captures logs at the overall job level.
              Includes aggregate logs about import items, but doesn't specify
              which import item has an error..

       --import-source-create-time=IMPORT_SOURCE_CREATE_TIME
          Time at which the event took place. See $ gcloud topic datetimes for
          information on supported time formats.

       A boundary on the scope of impact that the metadata import job can have.

       At least one of these must be specified:

         --import-aspect-types=[IMPORT_ASPECT_TYPES,...]
            The list of aspect types to import metadata jobs into.

         --import-entry-groups=[IMPORT_ENTRY_GROUPS,...]
            The list of entry groups to import metadata jobs into.

         --import-entry-link-types=[IMPORT_ENTRY_LINK_TYPES,...]
            The list of entry link types to import metadata jobs into.

         --import-entry-types=[IMPORT_ENTRY_TYPES,...]
            The list of entry types to import metadata jobs into.

         --import-glossaries=[IMPORT_GLOSSARIES,...]
            The list of glossaries to import metadata jobs into.

         --import-referenced-entry-scopes=[IMPORT_REFERENCED_ENTRY_SCOPES,...]
            The list of referenced entry scopes to import metadata jobs into.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to add.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     --validate-only
        Validate the create action, but don't actually perform it.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha dataplex metadata-jobs create
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud dataplex metadata-jobs create my-metadata-job \
    --location=us-central1 \
    --project=PROJECT_ID \
    --type=import \
    --import-source-storage-uri=gs://test-storage/ \
    --import-source-create-time="2019-01-23T12:34:56.123456789Z" \
    --import-entry-sync-mode=FULL \
    --import-aspect-sync-mode=INCREMENTAL \
    --import-log-level="debug" \
    --import-entry-groups=projects/PROJECT_ID/locations/us-central1/entryGroups/eg1 \
    --import-entry-types="projects/PROJECT_ID/locations/us-central1/entryTypes/et1","projects/PROJECT_ID/locations/us-central1/entryTypes/et2" \
    --import-aspect-types="projects/PROJECT_ID/locations/us-central1/aspectTypes/at1","projects/PROJECT_ID/locations/us-central1/aspectTypes/at2"

gcloud dataplex metadata-jobs create my-metadata-job \
    --location=us-central1 \
    --project=PROJECT_ID \
    --type=export \
    --export-output-path=gs://test-storage/ \
    --export-entry-groups=projects/PROJECT_ID/locations/us-central1/entryGroups/eg1 \
    --export-entry-types="projects/PROJECT_ID/locations/us-central1/entryTypes/et1","projects/PROJECT_ID/locations/us-central1/entryTypes/et2" \
    --export-aspect-types="projects/PROJECT_ID/locations/us-central1/aspectTypes/at1","projects/PROJECT_ID/locations/us-central1/aspectTypes/at2"
```

### gcloud dataplex metadata-jobs describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex metadata-jobs describe - describe a Metadata Job

SYNOPSIS
    gcloud dataplex metadata-jobs describe (METADATA_JOB : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays all details of a Dataplex Metadata Job given a valid Metadata Job
    ID.

EXAMPLES
    To describe a Dataplex Metadata Job test-metadata-job within location
    us-central1 and in project PROJECT_ID

        $ gcloud dataplex metadata-jobs describe test-metadata-job \
           --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Metadata job resource - Arguments and flags that define the Dataplex
     metadata job you want to retrieve. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument metadata_job on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       METADATA_JOB
          ID of the metadata job or fully qualified identifier for the metadata
          job.

          To set the metadata_job attribute:
          + provide the argument metadata_job on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location of the Dataplex resource.

          To set the location attribute:
          + provide the argument metadata_job on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex metadata-jobs describe
```

### gcloud dataplex metadata-jobs list

```text
NAME
    gcloud dataplex metadata-jobs list - list Metadata Job resources under a
        project

SYNOPSIS
    gcloud dataplex metadata-jobs list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Metadata Job resource under a specific project and location.

EXAMPLES
    To List Metadata Jobs in project test-dataplex at location us-central1

        $ gcloud dataplex metadata-jobs list --location=us-central1 \
          --project=test-dataplex

FLAGS
     Location resource - Location in which to list Metadata Jobs. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property dataplex/location with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * set the property dataplex/location.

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
    This command uses the dataplex/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/dataplex/docs

NOTES
    This variant is also available:

        $ gcloud alpha dataplex metadata-jobs list
```

### gcloud alpha dataplex metadata-jobs cancel

```text
NAME
    gcloud alpha dataplex metadata-jobs cancel - cancel a Metadata Job run

SYNOPSIS
    gcloud alpha dataplex metadata-jobs cancel
        (METADATA_JOB : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex metadata-jobs create

```text
NAME
    gcloud alpha dataplex metadata-jobs create - create a Dataplex Metadata Job

SYNOPSIS
    gcloud alpha dataplex metadata-jobs create
        [[METADATA_JOB] --location=LOCATION] --type=TYPE
        (--export-output-path=EXPORT_OUTPUT_PATH
          ((--export-entry-groups=[EXPORT_ENTRY_GROUPS,...]
          | --export-organization-level=EXPORT_ORGANIZATION_LEVEL
          | --export-projects=[EXPORT_PROJECTS,...])
          : --export-aspect-types=[EXPORT_ASPECT_TYPES,...]
          --export-entry-types=[EXPORT_ENTRY_TYPES,...])
          | [--import-aspect-sync-mode=IMPORT_ASPECT_SYNC_MODE
          --import-entry-sync-mode=IMPORT_ENTRY_SYNC_MODE
          --import-source-storage-uri=IMPORT_SOURCE_STORAGE_URI
          (--import-aspect-types=[IMPORT_ASPECT_TYPES,...]
          --import-entry-groups=[IMPORT_ENTRY_GROUPS,...]
          --import-entry-link-types=[IMPORT_ENTRY_LINK_TYPES,...]
          --import-entry-types=[IMPORT_ENTRY_TYPES,...]
          --import-glossaries=[IMPORT_GLOSSARIES,...]
          --import-referenced-entry-scopes=[IMPORT_REFERENCED_ENTRY_SCOPES,
          ...]) : --import-log-level=IMPORT_LOG_LEVEL
          --import-source-create-time=IMPORT_SOURCE_CREATE_TIME]) [--async]
        [--labels=[KEY=VALUE,...]] [--validate-only] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex metadata-jobs describe

```text
NAME
    gcloud alpha dataplex metadata-jobs describe - describe a Metadata Job

SYNOPSIS
    gcloud alpha dataplex metadata-jobs describe
        (METADATA_JOB : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataplex metadata-jobs list

```text
NAME
    gcloud alpha dataplex metadata-jobs list - list Metadata Job resources
        under a project

SYNOPSIS
    gcloud alpha dataplex metadata-jobs list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dataplex metadata-jobs cancel` | `METADATA_JOB` | POSITIONAL ARGUMENTS | ID of the metadata job or fully qualified identifier for the metadata job. |
| `gcloud dataplex metadata-jobs cancel` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex metadata-jobs create` | `[METADATA_JOB]` | POSITIONAL ARGUMENTS | ID of the metadata job or fully qualified identifier for the metadata job. |
| `gcloud dataplex metadata-jobs create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the Dataplex resource. |
| `gcloud dataplex metadata-jobs create` | `--type=TYPE` | REQUIRED FLAGS | Type. |
| `gcloud dataplex metadata-jobs create` | `--export-output-path=EXPORT_OUTPUT_PATH` | REQUIRED FLAGS | The Cloud Storage location to export metadata to. |
| `gcloud dataplex metadata-jobs create` | `--export-aspect-types=[EXPORT_ASPECT_TYPES,...]` | REQUIRED FLAGS | The list of aspect types to export metadata from. |
| `gcloud dataplex metadata-jobs create` | `--export-entry-types=[EXPORT_ENTRY_TYPES,...]` | REQUIRED FLAGS | The list of entry types to export metadata from. |
| `gcloud dataplex metadata-jobs create` | `--export-entry-groups=[EXPORT_ENTRY_GROUPS,...]` | REQUIRED FLAGS | The list of entry groups to export metadata from. |
| `gcloud dataplex metadata-jobs create` | `--export-organization-level=EXPORT_ORGANIZATION_LEVEL` | REQUIRED FLAGS | Whether to export metadata at the organization level. |
| `gcloud dataplex metadata-jobs create` | `--export-projects=[EXPORT_PROJECTS,...]` | REQUIRED FLAGS | The list of projects to export metadata from. |
| `gcloud dataplex metadata-jobs create` | `--import-aspect-sync-mode=IMPORT_ASPECT_SYNC_MODE` | REQUIRED FLAGS | Type. |
| `gcloud dataplex metadata-jobs create` | `--import-entry-sync-mode=IMPORT_ENTRY_SYNC_MODE` | REQUIRED FLAGS | Type. |
| `gcloud dataplex metadata-jobs create` | `--import-source-storage-uri=IMPORT_SOURCE_STORAGE_URI` | REQUIRED FLAGS | The Dataplex source storage URI to import metadata from. |
| `gcloud dataplex metadata-jobs create` | `--import-log-level=IMPORT_LOG_LEVEL` | REQUIRED FLAGS | Type. |
| `gcloud dataplex metadata-jobs create` | `--import-source-create-time=IMPORT_SOURCE_CREATE_TIME` | REQUIRED FLAGS | Time at which the event took place. |
| `gcloud dataplex metadata-jobs create` | `--import-aspect-types=[IMPORT_ASPECT_TYPES,...]` | REQUIRED FLAGS | The list of aspect types to import metadata jobs into. |
| `gcloud dataplex metadata-jobs create` | `--import-entry-groups=[IMPORT_ENTRY_GROUPS,...]` | REQUIRED FLAGS | The list of entry groups to import metadata jobs into. |
| `gcloud dataplex metadata-jobs create` | `--import-entry-link-types=[IMPORT_ENTRY_LINK_TYPES,...]` | REQUIRED FLAGS | The list of entry link types to import metadata jobs into. |
| `gcloud dataplex metadata-jobs create` | `--import-entry-types=[IMPORT_ENTRY_TYPES,...]` | REQUIRED FLAGS | The list of entry types to import metadata jobs into. |
| `gcloud dataplex metadata-jobs create` | `--import-glossaries=[IMPORT_GLOSSARIES,...]` | REQUIRED FLAGS | The list of glossaries to import metadata jobs into. |
| `gcloud dataplex metadata-jobs create` | `--import-referenced-entry-scopes=[IMPORT_REFERENCED_ENTRY_SCOPES,...]` | REQUIRED FLAGS | The list of referenced entry scopes to import metadata jobs into. |
| `gcloud dataplex metadata-jobs create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud dataplex metadata-jobs create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud dataplex metadata-jobs create` | `--validate-only` | OPTIONAL FLAGS | Validate the create action, but don't actually perform it. |
| `gcloud dataplex metadata-jobs describe` | `METADATA_JOB` | POSITIONAL ARGUMENTS | ID of the metadata job or fully qualified identifier for the metadata job. |
| `gcloud dataplex metadata-jobs describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location of the Dataplex resource. |
| `gcloud dataplex metadata-jobs list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud dataplex metadata-jobs list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dataplex metadata-jobs list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dataplex metadata-jobs list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dataplex metadata-jobs list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dataplex metadata-jobs list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `cancel` / `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (the runnable form; the help text above keeps the official wording except the lines marked Adapted): the `create` examples say "in location us-central1" and use entry groups in `locations/us-central1`, but pass `--location=us-central`; the runnable form uses `--location=us-central1`.
- Corrected from the official docs (the runnable form; the help text above keeps the official wording except the lines marked Adapted): the `create` examples separate the values of `--import-entry-types`, `--import-aspect-types`, `--export-entry-types` and `--export-aspect-types` with `", "` (comma and space); the flags take a comma-separated list (`--import-entry-types=[IMPORT_ENTRY_TYPES,...]`) and gcloud 593.0.0 rejects the second value as an unrecognized argument, so the runnable form removes the space.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/metadata-jobs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/executions
---

# gcloud colab executions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud colab executions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the `create` example passes `--notebook-runtime-template` instead of `--runtime-template`, which is not a flag of this command (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab executions create - create an execution

SYNOPSIS
    gcloud colab executions create
        (--display-name=DISPLAY_NAME --gcs-output-uri=GCS_OUTPUT_URI
          --notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE
          (--direct-content=DIRECT_CONTENT
          | [--dataform-repository-name=DATAFORM_REPOSITORY_NAME
          : --commit-sha=COMMIT_SHA] | [--gcs-notebook-uri=GCS_NOTEBOOK_URI
          : --generation=GENERATION]) (--service-account=SERVICE_ACCOUNT
          | --user-email=USER_EMAIL)
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h") [--async]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a notebook execution to be used on a Colab Enterprise runtime.

EXAMPLES
    To create an execution of a notebook file with Cloud Storage URI
    gs://my-bucket/my-notebook.ipynb, with an execution job display name
    my-execution, compute configured from runtime template
    my-runtime-template-id, running with service account
    my-service-account@my-project.iam.gserviceaccount.com, with results
    uploaded to Cloud Storage bucket gs://my-bucket/results, and in region
    us-central1 run:

        $ gcloud colab executions create --display-name=my-execution \
             --notebook-runtime-template=my-runtime-template-id \
             --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb \
             --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results --region=us-central1 \
             --project=PROJECT_ID

REQUIRED FLAGS
     Configuration of the execution job.

     This must be specified.

       --display-name=DISPLAY_NAME
          The display name of the execution.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --gcs-output-uri=GCS_OUTPUT_URI
          The Cloud Storage location to upload notebook execution results to.
          Format: gs://bucket-name.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       Notebook runtime template resource - The runtime template specifying the
       compute configuration for the notebook execution. The runtime template
       should be in the same region as the execution. This represents a Cloud
       resource. (NOTE) Some attributes are not given arguments in this group
       but can be set in other ways.

       To set the project attribute:
        + provide the argument --notebook-runtime-template on the command
          line with a fully specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       To set the region attribute:
        + provide the argument --notebook-runtime-template on the command
          line with a fully specified name;
        + provide the argument --region on the command line;
        + set the property colab/region.

       This must be specified.

         --notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE
            ID of the notebook runtime template or fully qualified identifier
            for the notebook runtime template.

            To set the name attribute:
            - provide the argument --notebook-runtime-template on the command
              line.

       --execution-timeout=EXECUTION_TIMEOUT; default="24h"
          The max running time of the execution job, as a duration. See '$
          gcloud topic datetimes' for details on formatting the input duration.

       Source of the notebook to execute.

       Exactly one of these must be specified:

         --direct-content=DIRECT_CONTENT
            The direct notebook content as IPYNB. This can be a local filepath
            to an .ipynb file or can be set to - to read content from stdin.

         Or at least one of these can be specified:

           The Dataform repository containing the notebook. Any notebook
           created from the Colab UI is automatically stored in a Dataform
           repository. The repository name can be found via the Dataform API by
           listing repositories in the same project and region as the notebook.

           Dataform repository resource - Unique name of the Dataform
           repository to source input notebook from. This represents a Cloud
           resource. (NOTE) Some attributes are not given arguments in this
           group but can be set in other ways.

           To set the project attribute:
            o provide the argument --dataform-repository-name on the command
              line with a fully specified name;
            o provide the argument --project on the command line;
            o set the property core/project.

           To set the region attribute:
            o provide the argument --dataform-repository-name on the command
              line with a fully specified name;
            o provide the argument --region on the command line;
            o set the property colab/region.

           This must be specified.

             --dataform-repository-name=DATAFORM_REPOSITORY_NAME
                ID of the dataform repository or fully qualified identifier for
                the dataform repository.

                To set the name attribute:
                * provide the argument --dataform-repository-name on the
                  command line.

           --commit-sha=COMMIT_SHA
              The commit SHA to read from the Dataform repository. If unset,
              the file will be read from HEAD.

         Or at least one of these can be specified:

           The Cloud Storage notebook source.

           --gcs-notebook-uri=GCS_NOTEBOOK_URI
              The Cloud Storage uri pointing to the notebook. Format:
              gs://bucket/notebook_file.ipynb

              This flag argument must be specified if any of the other
              arguments in this group are specified.

           --generation=GENERATION
              The version of the Cloud Storage object to read. If unset, the
              current version of the object will be used.

       Identity to run the execution as.

       Exactly one of these must be specified:

         --service-account=SERVICE_ACCOUNT
            The service account to run the execution as.

         --user-email=USER_EMAIL
            The user email to run the execution as. This requires the provided
            runtime template to have end user credentials enabled.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Region resource - Cloud region to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property colab/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property colab/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab executions create
```

### gcloud colab executions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXECUTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab executions delete - delete an execution

SYNOPSIS
    gcloud colab executions delete (EXECUTION : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Colab Enterprise notebook execution.

EXAMPLES
    To delete an execution with id EXECUTION_ID, in region us-central1, run:

        $ gcloud colab executions delete EXECUTION_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Notebook execution job resource - Unique resource name of the execution to
     delete. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument execution on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXECUTION
          ID of the notebook execution job or fully qualified identifier for
          the notebook execution job.

          To set the name attribute:
          + provide the argument execution on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the notebook execution job.

          To set the region attribute:
          + provide the argument execution on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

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

NOTES
    This variant is also available:

        $ gcloud beta colab executions delete
```

### gcloud colab executions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXECUTION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab executions describe - describe an execution

SYNOPSIS
    gcloud colab executions describe (EXECUTION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Colab Enterprise notebook execution.

EXAMPLES
    To describe a notebook execution with id EXECUTION_ID in region
    us-central1, run:

        $ gcloud colab executions describe EXECUTION_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Notebook execution job resource - Unique resource name of the execution to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument execution on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       EXECUTION
          ID of the notebook execution job or fully qualified identifier for
          the notebook execution job.

          To set the name attribute:
          + provide the argument execution on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the notebook execution job.

          To set the region attribute:
          + provide the argument execution on the command line with a fully
            specified name;
          + provide the argument --region on the command line;
          + set the property colab/region.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab executions describe
```

### gcloud colab executions list

```text
NAME
    gcloud colab executions list - list your Colab Enterprise notebook
        execution jobs

SYNOPSIS
    gcloud colab executions list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List your project's Colab Enterprise notebook executions in a given region.

EXAMPLES
    To list your executions in region us-central1, run:

        $ gcloud colab executions list --region=us-central1

FLAGS
     Region resource - Cloud region for which to list all executions. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * set the property colab/region with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --region=REGION
        ID of the region or fully qualified identifier for the region.

        To set the region attribute:
        * provide the argument --region on the command line;
        * set the property colab/region.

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
    This variant is also available:

        $ gcloud beta colab executions list
```

### gcloud beta colab executions create

```text
NAME
    gcloud beta colab executions create - create an execution

SYNOPSIS
    gcloud beta colab executions create
        (--display-name=DISPLAY_NAME --gcs-output-uri=GCS_OUTPUT_URI
          --notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE
          (--direct-content=DIRECT_CONTENT
          | [--dataform-repository-name=DATAFORM_REPOSITORY_NAME
          : --commit-sha=COMMIT_SHA] | [--gcs-notebook-uri=GCS_NOTEBOOK_URI
          : --generation=GENERATION]) (--service-account=SERVICE_ACCOUNT
          | --user-email=USER_EMAIL)
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h") [--async]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab executions delete

```text
NAME
    gcloud beta colab executions delete - delete an execution

SYNOPSIS
    gcloud beta colab executions delete (EXECUTION : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab executions describe

```text
NAME
    gcloud beta colab executions describe - describe an execution

SYNOPSIS
    gcloud beta colab executions describe (EXECUTION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab executions list

```text
NAME
    gcloud beta colab executions list - list your Colab Enterprise notebook
        execution jobs

SYNOPSIS
    gcloud beta colab executions list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud colab executions create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the execution. |
| `gcloud colab executions create` | `--gcs-output-uri=GCS_OUTPUT_URI` | REQUIRED FLAGS | The Cloud Storage location to upload notebook execution results to. |
| `gcloud colab executions create` | `--notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE` | REQUIRED FLAGS | ID of the notebook runtime template or fully qualified identifier for the notebook runtime template. |
| `gcloud colab executions create` | `--execution-timeout=EXECUTION_TIMEOUT` | REQUIRED FLAGS | The max running time of the execution job, as a duration. Default: "24h". |
| `gcloud colab executions create` | `--direct-content=DIRECT_CONTENT` | REQUIRED FLAGS | The direct notebook content as IPYNB. |
| `gcloud colab executions create` | `--dataform-repository-name=DATAFORM_REPOSITORY_NAME` | REQUIRED FLAGS | ID of the dataform repository or fully qualified identifier for the dataform repository. |
| `gcloud colab executions create` | `--commit-sha=COMMIT_SHA` | REQUIRED FLAGS | The commit SHA to read from the Dataform repository. |
| `gcloud colab executions create` | `--gcs-notebook-uri=GCS_NOTEBOOK_URI` | REQUIRED FLAGS | The Cloud Storage uri pointing to the notebook. |
| `gcloud colab executions create` | `--generation=GENERATION` | REQUIRED FLAGS | The version of the Cloud Storage object to read. |
| `gcloud colab executions create` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account to run the execution as. |
| `gcloud colab executions create` | `--user-email=USER_EMAIL` | REQUIRED FLAGS | The user email to run the execution as. |
| `gcloud colab executions create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab executions create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab executions delete` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the notebook execution job or fully qualified identifier for the notebook execution job. |
| `gcloud colab executions delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the notebook execution job. |
| `gcloud colab executions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab executions describe` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the notebook execution job or fully qualified identifier for the notebook execution job. |
| `gcloud colab executions describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the notebook execution job. |
| `gcloud colab executions list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab executions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud colab executions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud colab executions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud colab executions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud colab executions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`EXECUTION_ID`), also in their descriptions.
- Corrected from the official docs: the `create` example of `gcloud colab executions create` passes `--runtime-template=my-runtime-template-id`, but the flag is `--notebook-runtime-template` (SYNOPSIS and REQUIRED FLAGS: `--notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE`); gcloud 593.0.0 rejects the example ("unrecognized arguments: --runtime-template=my-runtime-template-id (did you mean '--notebook-runtime-template'?)"). This page writes `--notebook-runtime-template=my-runtime-template-id` in the example (Adapted).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/executions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

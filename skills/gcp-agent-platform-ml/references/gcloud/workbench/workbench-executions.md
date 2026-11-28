---
source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/executions
---

# gcloud workbench executions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud workbench executions create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench executions create - create a Workbench execution

SYNOPSIS
    gcloud workbench executions create --region=REGION
        (--display-name=DISPLAY_NAME --gcs-output-uri=GCS_OUTPUT_URI
          --service-account=SERVICE_ACCOUNT (--direct-content=DIRECT_CONTENT
          | [--gcs-notebook-uri=GCS_NOTEBOOK_URI : --generation=GENERATION])
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h"
          --kernel-name=KERNEL_NAME; default="python3"
          --accelerator-count=ACCELERATOR_COUNT
          --accelerator-type=ACCELERATOR_TYPE --machine-type=MACHINE_TYPE;
          default="e2-standard-4" --disk-size-gb=DISK_SIZE_GB; default=100
          --disk-type=DISK_TYPE --no-enable-internet-access
          --network=NETWORK [--subnetwork=SUBNETWORK
          : --subnetwork-region=SUBNETWORK_REGION] [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Workbench notebook execution.

EXAMPLES
    To create an execution of a notebook file with Cloud Storage URI
    gs://my-bucket/my-notebook.ipynb, with an execution job display name
    my-execution, running with service account
    my-service-account@my-project.iam.gserviceaccount.com, with results
    uploaded to Cloud Storage bucket gs://my-bucket/results, and in region
    us-central1, with a compute configuration of n1-standard-4 machine type:

        $ gcloud workbench executions create --display-name=my-execution \
             --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb \
             --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results \
             --region=us-central1 --machine-type=n1-standard-4 \
             --project=PROJECT_ID

REQUIRED FLAGS
     Region resource - Cloud region to create. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --region=REGION
          ID of the region or fully qualified identifier for the region.

          To set the region attribute:
          + provide the argument --region on the command line.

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

       --service-account=SERVICE_ACCOUNT
          The service account to run the execution as

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --execution-timeout=EXECUTION_TIMEOUT; default="24h"
          The max running time of the execution job, as a duration. See '$
          gcloud topic datetimes' for details on formatting the input duration.

       --kernel-name=KERNEL_NAME; default="python3"
          The kernel name to use for the execution.

       Source of the notebook to execute.

       Exactly one of these must be specified:

         --direct-content=DIRECT_CONTENT
            The direct notebook content as IPYNB. This can be a local filepath
            to an .ipynb file or can be set to - to read content from stdin.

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

       Compute configuration of the execution job.

       The machine configuration of the runtime.

       --accelerator-count=ACCELERATOR_COUNT
          The number of accelerators used by the runtime.

       --accelerator-type=ACCELERATOR_TYPE
          The type of hardware accelerator used by the runtime. If specified,
          --accelerator-count must also be specified. ACCELERATOR_TYPE must be
          one of: NVIDIA_TESLA_V100, NVIDIA_TESLA_T4, NVIDIA_TESLA_A100,
          NVIDIA_A100_80GB, NVIDIA_L4.

       --machine-type=MACHINE_TYPE; default="e2-standard-4"
          The Compute Engine machine type selected for the runtime.

       The configuration for the data disk of the runtime.

       --disk-size-gb=DISK_SIZE_GB; default=100
          The disk size of the runtime in GB. If specified, the --disk-type
          must also be specified. The minimum size is 10GB and the maximum is
          65536GB.

       --disk-type=DISK_TYPE
          The type of the disk. DISK_TYPE must be one of: PD_STANDARD, PD_SSD,
          PD_BALANCED, PD_EXTREME, HYPERDISK_BALANCED.

       The network configuration for the runtime.

       --enable-internet-access
          Enable public internet access for the runtime. Enabled by default,
          use --no-enable-internet-access to disable.

       Network resource - The name of the VPC that this runtime is in. This
       represents a Cloud resource. (NOTE) Some attributes are not given
       arguments in this group but can be set in other ways.

       To set the project attribute:
        + provide the argument --network on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       --network=NETWORK
          ID of the network or fully qualified identifier for the network.

          To set the network attribute:
          + provide the argument --network on the command line.

       Subnetwork resource - The name of the subnetwork that this runtime is
       in. The arguments in this group can be used to specify the attributes of
       this resource. (NOTE) Some attributes are not given arguments in this
       group but can be set in other ways.

       To set the project attribute:
        + provide the argument --subnetwork on the command line with a fully
          specified name;
        + provide the argument --project on the command line;
        + set the property core/project.

       --subnetwork=SUBNETWORK
          ID of the subnetwork or fully qualified identifier for the
          subnetwork.

          To set the subnetwork attribute:
          + provide the argument --subnetwork on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --subnetwork-region=SUBNETWORK_REGION
          Google Cloud region of this subnetwork
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the subnetwork-region attribute:
          + provide the argument --subnetwork on the command line with a
            fully specified name;
          + provide the argument --subnetwork-region on the command line.

       Key resource - The Cloud KMS encryption key (customer-managed encryption
       key) used to protect the execution. The key must be in the same region
       as the execution. If not specified, Google-managed encryption will be
       used. The arguments in this group can be used to specify the attributes
       of this resource.

       --kms-key=KMS_KEY
          ID of the key or fully qualified identifier for the key.

          To set the kms-key attribute:
          + provide the argument --kms-key on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --kms-keyring=KMS_KEYRING
          KMS keyring id of the key.

          To set the kms-keyring attribute:
          + provide the argument --kms-key on the command line with a fully
            specified name;
          + provide the argument --kms-keyring on the command line.

       --kms-location=KMS_LOCATION
          Cloud location for the key.

          To set the kms-location attribute:
          + provide the argument --kms-key on the command line with a fully
            specified name;
          + provide the argument --kms-location on the command line.

       --kms-project=KMS_PROJECT
          Cloud project id for the key.

          To set the kms-project attribute:
          + provide the argument --kms-key on the command line with a fully
            specified name;
          + provide the argument --kms-project on the command line.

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
    This variant is also available:

        $ gcloud beta workbench executions create
```

### gcloud workbench executions delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXECUTION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench executions delete - delete an execution

SYNOPSIS
    gcloud workbench executions delete (EXECUTION : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Workbench notebook execution.

EXAMPLES
    To delete an execution with id EXECUTION_ID, in region us-central1, run:

        $ gcloud workbench executions delete EXECUTION_ID \
             --region=us-central1 \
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
          + provide the argument --region on the command line.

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

        $ gcloud beta workbench executions delete
```

### gcloud workbench executions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`EXECUTION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud workbench executions describe - describe an execution

SYNOPSIS
    gcloud workbench executions describe (EXECUTION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Workbench notebook execution.

EXAMPLES
    To describe a notebook execution with id EXECUTION_ID in region
    us-central1, run:

        $ gcloud workbench executions describe EXECUTION_ID \
            --region=us-central1 \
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
          + provide the argument --region on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta workbench executions describe
```

### gcloud workbench executions list

```text
NAME
    gcloud workbench executions list - list your notebook execution jobs

SYNOPSIS
    gcloud workbench executions list --region=REGION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List your project's Workbench executions in a given region.

EXAMPLES
    To list your executions in region us-central1, run:

        $ gcloud workbench executions list --region=us-central1

REQUIRED FLAGS
     Region resource - Cloud region for which to list all executions. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --region on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --region=REGION
          ID of the region or fully qualified identifier for the region.

          To set the region attribute:
          + provide the argument --region on the command line.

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

        $ gcloud beta workbench executions list
```

### gcloud beta workbench executions create

```text
NAME
    gcloud beta workbench executions create - create a Workbench execution

SYNOPSIS
    gcloud beta workbench executions create --region=REGION
        (--display-name=DISPLAY_NAME --gcs-output-uri=GCS_OUTPUT_URI
          --service-account=SERVICE_ACCOUNT (--direct-content=DIRECT_CONTENT
          | [--gcs-notebook-uri=GCS_NOTEBOOK_URI : --generation=GENERATION])
          : --execution-timeout=EXECUTION_TIMEOUT; default="24h"
          --kernel-name=KERNEL_NAME; default="python3"
          --accelerator-count=ACCELERATOR_COUNT
          --accelerator-type=ACCELERATOR_TYPE --machine-type=MACHINE_TYPE;
          default="e2-standard-4" --disk-size-gb=DISK_SIZE_GB; default=100
          --disk-type=DISK_TYPE --no-enable-internet-access
          --network=NETWORK [--subnetwork=SUBNETWORK
          : --subnetwork-region=SUBNETWORK_REGION] [--kms-key=KMS_KEY
          : --kms-keyring=KMS_KEYRING
          --kms-location=KMS_LOCATION --kms-project=KMS_PROJECT]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench executions delete

```text
NAME
    gcloud beta workbench executions delete - delete an execution

SYNOPSIS
    gcloud beta workbench executions delete (EXECUTION : --region=REGION)
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench executions describe

```text
NAME
    gcloud beta workbench executions describe - describe an execution

SYNOPSIS
    gcloud beta workbench executions describe (EXECUTION : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta workbench executions list

```text
NAME
    gcloud beta workbench executions list - list your notebook execution jobs

SYNOPSIS
    gcloud beta workbench executions list --region=REGION [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud workbench executions create` | `--region=REGION` | REQUIRED FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud workbench executions create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the execution. |
| `gcloud workbench executions create` | `--gcs-output-uri=GCS_OUTPUT_URI` | REQUIRED FLAGS | The Cloud Storage location to upload notebook execution results to. |
| `gcloud workbench executions create` | `--service-account=SERVICE_ACCOUNT` | REQUIRED FLAGS | The service account to run the execution as |
| `gcloud workbench executions create` | `--execution-timeout=EXECUTION_TIMEOUT` | REQUIRED FLAGS | The max running time of the execution job, as a duration. Default: "24h". |
| `gcloud workbench executions create` | `--kernel-name=KERNEL_NAME` | REQUIRED FLAGS | The kernel name to use for the execution. Default: "python3". |
| `gcloud workbench executions create` | `--direct-content=DIRECT_CONTENT` | REQUIRED FLAGS | The direct notebook content as IPYNB. |
| `gcloud workbench executions create` | `--gcs-notebook-uri=GCS_NOTEBOOK_URI` | REQUIRED FLAGS | The Cloud Storage uri pointing to the notebook. |
| `gcloud workbench executions create` | `--generation=GENERATION` | REQUIRED FLAGS | The version of the Cloud Storage object to read. |
| `gcloud workbench executions create` | `--accelerator-count=ACCELERATOR_COUNT` | REQUIRED FLAGS | The number of accelerators used by the runtime. |
| `gcloud workbench executions create` | `--accelerator-type=ACCELERATOR_TYPE` | REQUIRED FLAGS | The type of hardware accelerator used by the runtime. |
| `gcloud workbench executions create` | `--machine-type=MACHINE_TYPE` | REQUIRED FLAGS | The Compute Engine machine type selected for the runtime. Default: "e2-standard-4". |
| `gcloud workbench executions create` | `--disk-size-gb=DISK_SIZE_GB` | REQUIRED FLAGS | The disk size of the runtime in GB. Default: 100. |
| `gcloud workbench executions create` | `--disk-type=DISK_TYPE` | REQUIRED FLAGS | The type of the disk. |
| `gcloud workbench executions create` | `--enable-internet-access` | REQUIRED FLAGS | Enable public internet access for the runtime. |
| `gcloud workbench executions create` | `--network=NETWORK` | REQUIRED FLAGS | ID of the network or fully qualified identifier for the network. |
| `gcloud workbench executions create` | `--subnetwork=SUBNETWORK` | REQUIRED FLAGS | ID of the subnetwork or fully qualified identifier for the subnetwork. |
| `gcloud workbench executions create` | `--subnetwork-region=SUBNETWORK_REGION` | REQUIRED FLAGS | Google Cloud region of this subnetwork https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud workbench executions create` | `--kms-key=KMS_KEY` | REQUIRED FLAGS | ID of the key or fully qualified identifier for the key. |
| `gcloud workbench executions create` | `--kms-keyring=KMS_KEYRING` | REQUIRED FLAGS | KMS keyring id of the key. |
| `gcloud workbench executions create` | `--kms-location=KMS_LOCATION` | REQUIRED FLAGS | Cloud location for the key. |
| `gcloud workbench executions create` | `--kms-project=KMS_PROJECT` | REQUIRED FLAGS | Cloud project id for the key. |
| `gcloud workbench executions create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench executions delete` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the notebook execution job or fully qualified identifier for the notebook execution job. |
| `gcloud workbench executions delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the notebook execution job. |
| `gcloud workbench executions delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud workbench executions describe` | `EXECUTION` | POSITIONAL ARGUMENTS | ID of the notebook execution job or fully qualified identifier for the notebook execution job. |
| `gcloud workbench executions describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the notebook execution job. |
| `gcloud workbench executions list` | `--region=REGION` | REQUIRED FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud workbench executions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud workbench executions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud workbench executions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud workbench executions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud workbench executions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`EXECUTION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/workbench/executions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/environments
---

# gcloud notebooks environments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud notebooks environments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds `--location=us-central1`, which the SYNOPSIS requires; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks environments create - request for creating environments

SYNOPSIS
    gcloud notebooks environments create (ENVIRONMENT : --location=LOCATION)
        ([--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG]
          | [(--vm-image-family=VM_IMAGE_FAMILY; default="common-cpu"
          | --vm-image-name=VM_IMAGE_NAME)
          : --vm-image-project=VM_IMAGE_PROJECT;
          default="deeplearning-platform-release"]) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--post-startup-script=POST_STARTUP_SCRIPT] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for creating environments.

EXAMPLES
    To create an environment with id 'example-environment' in location
    'us-central1-a' using a container repository, run:

        $ gcloud notebooks environments create example-environment \
            --location=us-central1-a \
            --container-repository=gcr.io/deeplearning-platform-release/base-cpu --container-tag=test-tag --description=test-description \
            --post-startup-script=gs://path-to-file/file-name \
            --display-name=test-display-name --async \
            --project=PROJECT_ID

    To create an environment with id 'example-environment' in location
    'us-central1-a' using a VM Image Family, run:

        $ gcloud notebooks environments create example-environment \
            --vm-image-project=deeplearning-platform-release \
            --vm-image-family=caffe1-latest-cpu-experimental \
            --project=PROJECT_ID \
            --location=us-central1

    To create an environment with id 'example-environment' in location
    'us-central1-a' using a VM Image, run:

        $ gcloud notebooks environments create example-environment \
            --location=us-central1-a \
            --vm-image-project=deeplearning-platform-release \
            --vm-image-name=tf2-2-1-cu101-notebooks-20200110 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Environment resource - User-defined unique name of this environment. The
     environment name must be 1 to 63 characters long and contain only
     lowercase letters, numeric characters, and dashes. The first character
     must be a lowercaseletter and the last character cannot be a dash. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument environment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --container-repository=CONTAINER_REPOSITORY
          The path to the container image repository. For example:
          gcr.io/{project_id}/{image_name}.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --container-tag=CONTAINER_TAG
          The tag of the container image. If not specified, this defaults to
          the latest tag.

       --vm-image-project=VM_IMAGE_PROJECT; default="deeplearning-platform-release"
          The ID of the Google Cloud project that this VM image belongs
          to.Format: projects/{project_id}.

       Exactly one of these must be specified:

         --vm-image-family=VM_IMAGE_FAMILY; default="common-cpu"
            Use this VM image family to find the image; the newest image in
            this family will be used.

         --vm-image-name=VM_IMAGE_NAME
            Use this VM image name to find the image.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        A brief description of this environment.

     --display-name=DISPLAY_NAME
        Name to display on the UI.

     --post-startup-script=POST_STARTUP_SCRIPT
        Path to a Bash script that automatically runs after a notebook instance
        fully boots up. The path must be a URL or Cloud Storage
        path(gs://path-to-file/file-name).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha notebooks environments create

        $ gcloud beta notebooks environments create
```

### gcloud notebooks environments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks environments delete - request for deleting environments

SYNOPSIS
    gcloud notebooks environments delete (ENVIRONMENT : --location=LOCATION)
        [--async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for deleting environments.

EXAMPLES
    To delete environment with id 'example-environment' in location
    'us-central1-a', run:

        $ gcloud notebooks environments delete example-environment \
            --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Environment resource - User-defined unique name of this environment. The
     environment name must be 1 to 63 characters long and contain only
     lowercase letters, numeric characters, and dashes. The first character
     must be a lowercaseletter and the last character cannot be a dash. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument environment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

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
    These variants are also available:

        $ gcloud alpha notebooks environments delete

        $ gcloud beta notebooks environments delete
```

### gcloud notebooks environments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud notebooks environments describe - request for describing
        environments

SYNOPSIS
    gcloud notebooks environments describe (ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for describing environments.

EXAMPLES
    To describe an environment with id 'example-environment' in location
    'us-central1-a', run:

        $ gcloud notebooks environments describe example-environment \
            --location=us-central1-a \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Environment resource - User-defined unique name of this environment. The
     environment name must be 1 to 63 characters long and contain only
     lowercase letters, numeric characters, and dashes. The first character
     must be a lowercaseletter and the last character cannot be a dash. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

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
          Google Cloud location of this environment
          https://cloud.google.com/compute/docs/regions-zones/#locations.

          To set the location attribute:
          + provide the argument environment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property notebooks/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha notebooks environments describe

        $ gcloud beta notebooks environments describe
```

### gcloud notebooks environments list

```text
NAME
    gcloud notebooks environments list - request for listing environments

SYNOPSIS
    gcloud notebooks environments list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Request for listing environments.

EXAMPLES
    To list environments in location 'us-central1-a', run:

        $ gcloud notebooks environments list --location=us-central1-a

FLAGS
     --location=LOCATION
        Google Cloud location of this environment:
        https://cloud.google.com/compute/docs/regions-zones/#locations.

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

        $ gcloud alpha notebooks environments list

        $ gcloud beta notebooks environments list
```

### gcloud beta notebooks environments create

```text
NAME
    gcloud beta notebooks environments create - request for creating
        environments

SYNOPSIS
    gcloud beta notebooks environments create
        (ENVIRONMENT : --location=LOCATION)
        ([--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG]
          | [(--vm-image-family=VM_IMAGE_FAMILY; default="common-cpu"
          | --vm-image-name=VM_IMAGE_NAME)
          : --vm-image-project=VM_IMAGE_PROJECT;
          default="deeplearning-platform-release"]) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--post-startup-script=POST_STARTUP_SCRIPT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks environments delete

```text
NAME
    gcloud beta notebooks environments delete - request for deleting
        environments

SYNOPSIS
    gcloud beta notebooks environments delete
        (ENVIRONMENT : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks environments describe

```text
NAME
    gcloud beta notebooks environments describe - request for describing
        environments

SYNOPSIS
    gcloud beta notebooks environments describe
        (ENVIRONMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta notebooks environments list

```text
NAME
    gcloud beta notebooks environments list - request for listing environments

SYNOPSIS
    gcloud beta notebooks environments list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks environments create

```text
NAME
    gcloud alpha notebooks environments create - request for creating
        environments

SYNOPSIS
    gcloud alpha notebooks environments create
        (ENVIRONMENT : --location=LOCATION)
        ([--container-repository=CONTAINER_REPOSITORY
          : --container-tag=CONTAINER_TAG]
          | [(--vm-image-family=VM_IMAGE_FAMILY; default="common-cpu"
          | --vm-image-name=VM_IMAGE_NAME)
          : --vm-image-project=VM_IMAGE_PROJECT;
          default="deeplearning-platform-release"]) [--async]
        [--description=DESCRIPTION] [--display-name=DISPLAY_NAME]
        [--post-startup-script=POST_STARTUP_SCRIPT] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks environments delete

```text
NAME
    gcloud alpha notebooks environments delete - request for deleting
        environments

SYNOPSIS
    gcloud alpha notebooks environments delete
        (ENVIRONMENT : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks environments describe

```text
NAME
    gcloud alpha notebooks environments describe - request for describing
        environments

SYNOPSIS
    gcloud alpha notebooks environments describe
        (ENVIRONMENT : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha notebooks environments list

```text
NAME
    gcloud alpha notebooks environments list - request for listing environments

SYNOPSIS
    gcloud alpha notebooks environments list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud notebooks environments create` | `ENVIRONMENT` | POSITIONAL ARGUMENTS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud notebooks environments create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks environments create` | `--container-repository=CONTAINER_REPOSITORY` | REQUIRED FLAGS | The path to the container image repository. |
| `gcloud notebooks environments create` | `--container-tag=CONTAINER_TAG` | REQUIRED FLAGS | The tag of the container image. |
| `gcloud notebooks environments create` | `--vm-image-project=VM_IMAGE_PROJECT` | REQUIRED FLAGS | The ID of the Google Cloud project that this VM image belongs to.Format: projects/{project\_id}. Default: "deeplearning-platform-release". |
| `gcloud notebooks environments create` | `--vm-image-family=VM_IMAGE_FAMILY` | REQUIRED FLAGS | Use this VM image family to find the image; the newest image in this family will be used. Default: "common-cpu". |
| `gcloud notebooks environments create` | `--vm-image-name=VM_IMAGE_NAME` | REQUIRED FLAGS | Use this VM image name to find the image. |
| `gcloud notebooks environments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks environments create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A brief description of this environment. |
| `gcloud notebooks environments create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Name to display on the UI. |
| `gcloud notebooks environments create` | `--post-startup-script=POST_STARTUP_SCRIPT` | OPTIONAL FLAGS | Path to a Bash script that automatically runs after a notebook instance fully boots up. |
| `gcloud notebooks environments delete` | `ENVIRONMENT` | POSITIONAL ARGUMENTS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud notebooks environments delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks environments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud notebooks environments describe` | `ENVIRONMENT` | POSITIONAL ARGUMENTS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud notebooks environments describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud location of this environment https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks environments list` | `--location=LOCATION` | FLAGS | Google Cloud location of this environment: https://cloud.google.com/compute/docs/regions-zones/#locations. |
| `gcloud notebooks environments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud notebooks environments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud notebooks environments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud notebooks environments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud notebooks environments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Examples that omit the `--location` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--location=us-central1`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: a `--region` / `--location` that this page adds where the SYNOPSIS requires it takes the value of the full resource name in the example before an "Or with flags" example, or the region or location that the description of the example names; the `REGION` / `LOCATION` placeholder is used only when neither gives one.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta notebooks environments create`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks environments delete`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks environments describe`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud beta notebooks environments list`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks environments create`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks environments delete`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks environments describe`: "This command is deprecated. Please use gcloud notebooks instead."; `gcloud alpha notebooks environments list`: "This command is deprecated. Please use gcloud notebooks instead.". Do not start new work with them; use the command that the quote names, where it names one.
- Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page says "On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed." and "Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. On March 30, 2026, all managed notebooks instances and their associated data will be deleted.", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says "On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs)." (https://docs.cloud.google.com/vertex-ai/docs/deprecations (retrieved 2026-11-28); the page still uses the future tense after that date). The successor is Workbench instances, which continue. `gcloud notebooks` calls the Notebooks API v1 (GA) or v1beta1 (alpha, beta) (`ApiVersionSelector` in `googlecloudsdk/api_lib/notebooks/util.py` of Google Cloud CLI 593.0.0); in the v1 Discovery document, `Runtime` is "The definition of a Runtime for a managed notebook instance." and `instances.migrate` "Migrates an existing User-Managed Notebook to Workbench Instances.". `gcloud workbench` calls v2 (`googlecloudsdk/api_lib/workbench/util.py`), the version of Workbench instances.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/notebooks/environments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

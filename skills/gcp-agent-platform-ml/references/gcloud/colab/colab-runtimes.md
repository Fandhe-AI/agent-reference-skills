---
source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtimes
---

# gcloud colab runtimes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud colab runtimes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtimes create - create a notebook runtime

SYNOPSIS
    gcloud colab runtimes create --display-name=DISPLAY_NAME
        --runtime-template=RUNTIME_TEMPLATE [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--region=REGION] [--runtime-id=RUNTIME_ID]
        [--runtime-user=RUNTIME_USER] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a notebook runtime that can be used to run code from your notebook
    (IPYNB file).

EXAMPLES
    To create a runtime in region 'us-central1' with the display name
    'my-runtime' and template with id 'my-template', run:

        $ gcloud colab runtimes create --region=us-central1 \
            --display-name=my-runtime --runtime-template=my-template \
            --project=PROJECT_ID

    To create a runtime for user 'USER@example.com', run:

        $ gcloud colab runtimes create --runtime-user=USER@example.com \
            --region=us-central1 --display-name=my-runtime \
            --runtime-template=my-template \
            --project=PROJECT_ID

REQUIRED FLAGS
     --display-name=DISPLAY_NAME
        The display name of the runtime to create.

     Runtime template resource - Unique name of the runtime template to
     configure the runtime with. This was optionally provided by setting
     --runtime-template-id in the create runtime-template command, or was
     system-generated if unspecified. This represents a Cloud resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument --runtime-template on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the region attribute:
      * provide the argument --runtime-template on the command line with a
        fully specified name;
      * provide the argument --region on the command line;
      * set the property colab/region.

     This must be specified.

       --runtime-template=RUNTIME_TEMPLATE
          ID of the runtime template or fully qualified identifier for the
          runtime template.

          To set the name attribute:
          + provide the argument --runtime-template on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --description=DESCRIPTION
        The description

     --labels=[KEY=VALUE,...]
        Add labels to identify and group the runtime template.

     Region resource - Cloud region to create runtime. Please see
     https://cloud.google.com/colab/docs/locations for a list of supported
     regions. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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

     --runtime-id=RUNTIME_ID
        The id of the runtime to create. If not specified, a random id will be
        generated.

     --runtime-user=RUNTIME_USER
        User email for the runtime owner. Runtimes can only be used by the
        owner. If a user is not provided, the gcloud user will be assumed to be
        the owner. The user cannot be a service account.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta colab runtimes create
```

### gcloud colab runtimes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtimes delete - delete a runtime

SYNOPSIS
    gcloud colab runtimes delete (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Colab Enterprise notebook runtime.

EXAMPLES
    To delete a runtime with id 'RUNTIME_ID' in region 'us-central1', run:

        $ gcloud colab runtimes delete RUNTIME_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - Unique name of the runtime to delete. This was
     optionally provided by setting --runtime-id in the create runtime command,
     or was system-generated if unspecified. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the name attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime.

          To set the region attribute:
          + provide the argument runtime on the command line with a fully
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

        $ gcloud beta colab runtimes delete
```

### gcloud colab runtimes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtimes describe - describe a runtime

SYNOPSIS
    gcloud colab runtimes describe (RUNTIME : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Colab Enterprise notebook runtime.

EXAMPLES
    To describe a runtime with id 'RUNTIME_ID' in region 'us-central1', run:

        $ gcloud colab runtimes describe RUNTIME_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - Unique name of the runtime to describe. This was
     optionally provided by setting --runtime-id in the create runtime command,
     or was system-generated if unspecified. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the name attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime.

          To set the region attribute:
          + provide the argument runtime on the command line with a fully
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

        $ gcloud beta colab runtimes describe
```

### gcloud colab runtimes list

```text
NAME
    gcloud colab runtimes list - list your project's runtimes

SYNOPSIS
    gcloud colab runtimes list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List your project's Colab Enterprise notebook runtimes in a given region.

EXAMPLES
    To list your runtimes in region 'us-central1', run:

        $ gcloud colab runtimes list --region=us-central1

FLAGS
     Region resource - Cloud region for which to list all runtimes. Please see
     https://cloud.google.com/colab/docs/locations for a list of supported
     regions. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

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

        $ gcloud beta colab runtimes list
```

### gcloud colab runtimes start

Adapted (not in the official docs): in this help text, the `start` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtimes start - start a stopped runtime

SYNOPSIS
    gcloud colab runtimes start (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Start a stopped Colab Enterprise notebook runtime.

EXAMPLES
    To start a runtime with id 'RUNTIME_ID' in region 'us-central1', run:

        $ gcloud colab runtimes start RUNTIME_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - Unique name of the runtime to start. This was
     optionally provided by setting --runtime-id in the create runtime command,
     or was system-generated if unspecified. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the name attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime.

          To set the region attribute:
          + provide the argument runtime on the command line with a fully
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

        $ gcloud beta colab runtimes start
```

### gcloud colab runtimes stop

Adapted (not in the official docs): in this help text, the `stop` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtimes stop - stop a runtime

SYNOPSIS
    gcloud colab runtimes stop (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Stop a Colab Enterprise notebook runtime.

EXAMPLES
    To stop a runtime with id RUNTIME_ID in region us-central1, run:

        $ gcloud colab runtimes stop RUNTIME_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - Unique name of the runtime to stop. This was optionally
     provided by setting --runtime-id in the create runtime command, or was
     system-generated if unspecified. The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the name attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime.

          To set the region attribute:
          + provide the argument runtime on the command line with a fully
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

        $ gcloud beta colab runtimes stop
```

### gcloud colab runtimes upgrade

Adapted (not in the official docs): in this help text, the `upgrade` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`RUNTIME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud colab runtimes upgrade - upgrade a runtime

SYNOPSIS
    gcloud colab runtimes upgrade (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upgrade a Colab Enterprise notebook runtime.

EXAMPLES
    To upgrade a runtime with id 'RUNTIME_ID' in region 'us-central1', run:

        $ gcloud colab runtimes upgrade RUNTIME_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Runtime resource - Unique name of the runtime to upgrade. This was
     optionally provided by setting --runtime-id in the create runtime command,
     or was system-generated if unspecified. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument runtime on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       RUNTIME
          ID of the runtime or fully qualified identifier for the runtime.

          To set the name attribute:
          + provide the argument runtime on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Cloud region for the runtime.

          To set the region attribute:
          + provide the argument runtime on the command line with a fully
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

        $ gcloud beta colab runtimes upgrade
```

### gcloud beta colab runtimes create

```text
NAME
    gcloud beta colab runtimes create - create a notebook runtime

SYNOPSIS
    gcloud beta colab runtimes create --display-name=DISPLAY_NAME
        --runtime-template=RUNTIME_TEMPLATE [--async]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [--region=REGION] [--runtime-id=RUNTIME_ID]
        [--runtime-user=RUNTIME_USER] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtimes delete

```text
NAME
    gcloud beta colab runtimes delete - delete a runtime

SYNOPSIS
    gcloud beta colab runtimes delete (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtimes describe

```text
NAME
    gcloud beta colab runtimes describe - describe a runtime

SYNOPSIS
    gcloud beta colab runtimes describe (RUNTIME : --region=REGION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtimes list

```text
NAME
    gcloud beta colab runtimes list - list your project's runtimes

SYNOPSIS
    gcloud beta colab runtimes list [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtimes start

```text
NAME
    gcloud beta colab runtimes start - start a stopped runtime

SYNOPSIS
    gcloud beta colab runtimes start (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtimes stop

```text
NAME
    gcloud beta colab runtimes stop - stop a runtime

SYNOPSIS
    gcloud beta colab runtimes stop (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta colab runtimes upgrade

```text
NAME
    gcloud beta colab runtimes upgrade - upgrade a runtime

SYNOPSIS
    gcloud beta colab runtimes upgrade (RUNTIME : --region=REGION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud colab runtimes create` | `--display-name=DISPLAY_NAME` | REQUIRED FLAGS | The display name of the runtime to create. |
| `gcloud colab runtimes create` | `--runtime-template=RUNTIME_TEMPLATE` | REQUIRED FLAGS | ID of the runtime template or fully qualified identifier for the runtime template. |
| `gcloud colab runtimes create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab runtimes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description |
| `gcloud colab runtimes create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Add labels to identify and group the runtime template. |
| `gcloud colab runtimes create` | `--region=REGION` | OPTIONAL FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab runtimes create` | `--runtime-id=RUNTIME_ID` | OPTIONAL FLAGS | The id of the runtime to create. |
| `gcloud colab runtimes create` | `--runtime-user=RUNTIME_USER` | OPTIONAL FLAGS | User email for the runtime owner. |
| `gcloud colab runtimes delete` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud colab runtimes delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime. |
| `gcloud colab runtimes delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab runtimes describe` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud colab runtimes describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime. |
| `gcloud colab runtimes list` | `--region=REGION` | FLAGS | ID of the region or fully qualified identifier for the region. |
| `gcloud colab runtimes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud colab runtimes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud colab runtimes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud colab runtimes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud colab runtimes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud colab runtimes start` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud colab runtimes start` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime. |
| `gcloud colab runtimes start` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab runtimes stop` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud colab runtimes stop` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime. |
| `gcloud colab runtimes stop` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud colab runtimes upgrade` | `RUNTIME` | POSITIONAL ARGUMENTS | ID of the runtime or fully qualified identifier for the runtime. |
| `gcloud colab runtimes upgrade` | `--region=REGION` | POSITIONAL ARGUMENTS | Cloud region for the runtime. |
| `gcloud colab runtimes upgrade` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `start` / `stop` / `upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`RUNTIME_ID`), also in their descriptions.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `USER@DOMAIN.COM` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `USER@example.com` for `USER@DOMAIN.COM`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/colab/runtimes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

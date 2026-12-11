---
source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions
---

# gcloud secrets versions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud secrets versions access

Adapted (not in the official docs): in this help text, the `access` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets versions access - access a secret version's data

SYNOPSIS
    gcloud secrets versions access (VERSION : --secret=SECRET)
        [--location=LOCATION] [--out-file=OUT-FILE-PATH] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Access the data for the specified secret version.

EXAMPLES
    Access the data for version VERSION_ID of the secret 'SECRET_ID':

        $ gcloud secrets versions access VERSION_ID --secret=SECRET_ID \
            --project=PROJECT_ID

    Note: The output will be formatted as UTF-8 which can corrupt binary
    secrets.

    To write raw bytes to a file use --out-file flag:

        $ gcloud secrets versions access VERSION_ID --secret=SECRET_ID \
            --out-file=/tmp/secret \
            --project=PROJECT_ID

    To get the raw bytes, have Google Cloud CLI print the response as
    base64-encoded and decode:

        $ gcloud secrets versions access VERSION_ID --secret=SECRET_ID \
            --project=PROJECT_ID \
            --format='get(payload.data)' | tr '_-' '/+' | base64 -d

POSITIONAL ARGUMENTS
     Version resource - Numeric secret version to access or a configured alias
     (including 'latest' to use the latest version). The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument VERSION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument VERSION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --secret=SECRET
          The secret of the version.

          To set the secret attribute:
          + provide the argument VERSION on the command line with a fully
            specified name;
          + provide the argument --secret on the command line.

FLAGS
     Location resource - The location to access secret. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

     --out-file=OUT-FILE-PATH
        File path to which secret data is written. If this flag is not provided
        secret data will be written to stdout in UTF-8 format.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets versions access
```

### gcloud secrets versions add

Adapted (not in the official docs): in this help text, the `add` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets versions add - create a new version of an existing secret

SYNOPSIS
    gcloud secrets versions add SECRET --data-file=PATH [--location=LOCATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new version of an existing secret with the provided data. The
    command will return an error if no such secret exists.

EXAMPLES
    Create a new version of an existing secret named 'my-secret' with secret
    data "s3cr3t":

        $ printf "s3cr3t" | gcloud secrets versions add SECRET_ID \
            --project=PROJECT_ID --data-file=-

    Create a new version of an existing secret named 'my-secret' with secret
    data "s3cr3t" using PowerShell (Note: PowerShell will add a newline to the
    resulting secret):

        $ Write-Output "s3cr3t" | gcloud secrets versions add SECRET_ID \
            --project=PROJECT_ID --data-file=-

    Create a new version of an existing secret named 'SECRET_ID' with secret
    data from a file:

        $ gcloud secrets versions add SECRET_ID --data-file=/tmp/secret \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Secret resource - The secret to create. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument SECRET on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECRET
          ID of the secret or fully qualified identifier for the secret.

          To set the secret attribute:
          + provide the argument SECRET on the command line.

REQUIRED FLAGS
     --data-file=PATH
        File path from which to read secret data. Set this to "-" to read the
        secret data from stdin.

OPTIONAL FLAGS
     Location resource - The location to create secret version. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets versions add
```

### gcloud secrets versions describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`, `VERSION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets versions describe - describe metadata about the secret
        version

SYNOPSIS
    gcloud secrets versions describe (VERSION : --secret=SECRET)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a secret version's metadata. This command does not include the
    secret version's secret data.

EXAMPLES
    Describe version 'VERSION_ID' of the secret named 'SECRET_ID':

        $ gcloud secrets versions describe VERSION_ID --secret=SECRET_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Version resource - Numeric secret version to describe or a configured
     alias (including 'latest' to use the latest version). The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument VERSION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument VERSION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --secret=SECRET
          The secret of the version.

          To set the secret attribute:
          + provide the argument VERSION on the command line with a fully
            specified name;
          + provide the argument --secret on the command line.

FLAGS
     Location resource - The location to describe secret. This represents a
     Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets versions describe
```

### gcloud secrets versions destroy

Adapted (not in the official docs): in this help text, the `destroy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets versions destroy - destroy a secret version's metadata and
        secret data

SYNOPSIS
    gcloud secrets versions destroy (VERSION : --secret=SECRET) [--etag=ETAG]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Destroy a secret version's metadata and secret data. This action is
    irreversible.

EXAMPLES
    Destroy version VERSION_ID of the secret named SECRET_ID:

        $ gcloud secrets versions destroy VERSION_ID --secret=SECRET_ID \
            --project=PROJECT_ID

    Destroy version VERSION_ID of the secret named SECRET_ID using etag:

        $ gcloud secrets versions destroy VERSION_ID --secret=SECRET_ID --etag=123 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Version resource - Numeric secret version to destroy. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument VERSION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument VERSION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --secret=SECRET
          The secret of the version.

          To set the secret attribute:
          + provide the argument VERSION on the command line with a fully
            specified name;
          + provide the argument --secret on the command line.

FLAGS
     --etag=ETAG
        Current entity tag (ETag) of the secret version. If specified, the
        version is destroyed only if the ETag provided matches the current
        version's ETag.

     Location resource - The location to destroy . This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets versions destroy
```

### gcloud secrets versions disable

Adapted (not in the official docs): in this help text, the `disable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets versions disable - disable the version of the provided
        secret

SYNOPSIS
    gcloud secrets versions disable (VERSION : --secret=SECRET) [--etag=ETAG]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Disable the version of the provided secret. It can be re-enabled with
    gcloud secrets versions enable.

EXAMPLES
    Disable version VERSION_ID of the secret named SECRET_ID:

        $ gcloud secrets versions disable VERSION_ID --secret=SECRET_ID \
            --project=PROJECT_ID

    Disable version VERSION_ID of the secret named SECRET_ID using etag:

        $ gcloud secrets versions disable VERSION_ID --secret=SECRET_ID --etag=123 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Version resource - Numeric secret version to disable. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument VERSION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument VERSION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --secret=SECRET
          The secret of the version.

          To set the secret attribute:
          + provide the argument VERSION on the command line with a fully
            specified name;
          + provide the argument --secret on the command line.

FLAGS
     --etag=ETAG
        Current entity tag (ETag) of the secret version. If specified, the
        version is disabled only if the ETag provided matches the current
        version's ETag.

     Location resource - The location to disable. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets versions disable
```

### gcloud secrets versions enable

Adapted (not in the official docs): in this help text, the `enable` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SECRET_ID`, `VERSION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud secrets versions enable - enable the version of the provided secret

SYNOPSIS
    gcloud secrets versions enable (VERSION : --secret=SECRET) [--etag=ETAG]
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Enable the version of the provided secret. It can be disabled with gcloud
    secrets versions disable.

EXAMPLES
    Enable version VERSION_ID of the secret named SECRET_ID:

        $ gcloud secrets versions enable VERSION_ID --secret=SECRET_ID \
            --project=PROJECT_ID

    Enable version VERSION_ID of the secret named SECRET_ID using etag:

        $ gcloud secrets versions enable VERSION_ID --secret=SECRET_ID --etag=123 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Version resource - Numeric secret version to enable. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument VERSION on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       VERSION
          ID of the version or fully qualified identifier for the version.

          To set the version attribute:
          + provide the argument VERSION on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --secret=SECRET
          The secret of the version.

          To set the secret attribute:
          + provide the argument VERSION on the command line with a fully
            specified name;
          + provide the argument --secret on the command line.

FLAGS
     --etag=ETAG
        Current entity tag (ETag) of the secret version. If specified, the
        version is enabled only if the ETag provided matches the current
        version's ETag.

     Location resource - The location to enable. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta secrets versions enable
```

### gcloud secrets versions list

```text
NAME
    gcloud secrets versions list - list all versions for a secret

SYNOPSIS
    gcloud secrets versions list SECRET [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all versions and their status (For example: active/disabled/destroyed)
    for a secret.

EXAMPLES
    List all versions for the secret named 'my-secret':

        $ gcloud secrets versions list my-secret

POSITIONAL ARGUMENTS
     Secret resource - The secret from which to list versions. This represents
     a Cloud resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument SECRET on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       SECRET
          ID of the secret or fully qualified identifier for the secret.

          To set the secret attribute:
          + provide the argument SECRET on the command line.

FLAGS
     Location resource - The location to create secret. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line.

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

     --page-size=PAGE_SIZE; default=100
        Some services group resource list output into pages. This flag
        specifies the maximum number of resources per page. The default is 100.
        Paging may be applied before or after --filter and --limit depending on
        the service.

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

        $ gcloud beta secrets versions list
```

### gcloud beta secrets versions access

```text
NAME
    gcloud beta secrets versions access - access a secret version's data

SYNOPSIS
    gcloud beta secrets versions access (VERSION : --secret=SECRET)
        [--location=LOCATION] [--out-file=OUT-FILE-PATH] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets versions add

```text
NAME
    gcloud beta secrets versions add - create a new version of an existing
        secret

SYNOPSIS
    gcloud beta secrets versions add SECRET --data-file=PATH
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets versions describe

```text
NAME
    gcloud beta secrets versions describe - describe metadata about the secret
        version

SYNOPSIS
    gcloud beta secrets versions describe (VERSION : --secret=SECRET)
        [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets versions destroy

```text
NAME
    gcloud beta secrets versions destroy - destroy a secret version's metadata
        and secret data

SYNOPSIS
    gcloud beta secrets versions destroy (VERSION : --secret=SECRET)
        [--etag=ETAG] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets versions disable

```text
NAME
    gcloud beta secrets versions disable - disable the version of the provided
        secret

SYNOPSIS
    gcloud beta secrets versions disable (VERSION : --secret=SECRET)
        [--etag=ETAG] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets versions enable

```text
NAME
    gcloud beta secrets versions enable - enable the version of the provided
        secret

SYNOPSIS
    gcloud beta secrets versions enable (VERSION : --secret=SECRET)
        [--etag=ETAG] [--location=LOCATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta secrets versions list

```text
NAME
    gcloud beta secrets versions list - list all versions for a secret

SYNOPSIS
    gcloud beta secrets versions list SECRET [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE; default=100] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha secrets versions config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder, and adds `--secret=SECRET`, which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha secrets versions config export - export the configuration for
        a Secretmanager version

SYNOPSIS
    gcloud alpha secrets versions config export
        ([VERSION : --secret=SECRET] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a version, run:

        $ gcloud alpha secrets versions config export my-version \
            --project=PROJECT_ID \
            --secret=SECRET

    To export the configuration for a version to a file, run:

        $ gcloud alpha secrets versions config export my-version \
            --path=/path/to/dir/ \
            --project=PROJECT_ID \
            --secret=SECRET

    To export the configuration for a version in Terraform HCL format, run:

        $ gcloud alpha secrets versions config export my-version \
            --resource-format=terraform \
            --project=PROJECT_ID \
            --secret=SECRET

    To export the configurations for all versions within a project, run:

        $ gcloud alpha secrets versions config export --all \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud secrets versions access` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud secrets versions access` | `--secret=SECRET` | POSITIONAL ARGUMENTS | The secret of the version. |
| `gcloud secrets versions access` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets versions access` | `--out-file=OUT-FILE-PATH` | FLAGS | File path to which secret data is written. |
| `gcloud secrets versions add` | `SECRET` | POSITIONAL ARGUMENTS | ID of the secret or fully qualified identifier for the secret. |
| `gcloud secrets versions add` | `--data-file=PATH` | REQUIRED FLAGS | File path from which to read secret data. |
| `gcloud secrets versions add` | `--location=LOCATION` | OPTIONAL FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets versions describe` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud secrets versions describe` | `--secret=SECRET` | POSITIONAL ARGUMENTS | The secret of the version. |
| `gcloud secrets versions describe` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets versions destroy` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud secrets versions destroy` | `--secret=SECRET` | POSITIONAL ARGUMENTS | The secret of the version. |
| `gcloud secrets versions destroy` | `--etag=ETAG` | FLAGS | Current entity tag (ETag) of the secret version. |
| `gcloud secrets versions destroy` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets versions disable` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud secrets versions disable` | `--secret=SECRET` | POSITIONAL ARGUMENTS | The secret of the version. |
| `gcloud secrets versions disable` | `--etag=ETAG` | FLAGS | Current entity tag (ETag) of the secret version. |
| `gcloud secrets versions disable` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets versions enable` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud secrets versions enable` | `--secret=SECRET` | POSITIONAL ARGUMENTS | The secret of the version. |
| `gcloud secrets versions enable` | `--etag=ETAG` | FLAGS | Current entity tag (ETag) of the secret version. |
| `gcloud secrets versions enable` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets versions list` | `SECRET` | POSITIONAL ARGUMENTS | ID of the secret or fully qualified identifier for the secret. |
| `gcloud secrets versions list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud secrets versions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud secrets versions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud secrets versions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. Default: 100. |
| `gcloud secrets versions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud secrets versions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha secrets versions config export` | `VERSION` | POSITIONAL ARGUMENTS | ID of the version or fully qualified identifier for the version. |
| `gcloud alpha secrets versions config export` | `--secret=SECRET` | POSITIONAL ARGUMENTS | The ID of the secret. |
| `gcloud alpha secrets versions config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha secrets versions config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha secrets versions config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `access` / `add` / `destroy` / `disable` / `enable` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SECRET_ID`, `VERSION_ID`), also in their descriptions. Examples that omit the `--secret` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--secret=SECRET`.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/secrets/versions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

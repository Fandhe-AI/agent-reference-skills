---
source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/tls-inspection-policies
---

# gcloud network-security tls-inspection-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud network-security tls-inspection-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TLS_INSPECTION_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security tls-inspection-policies delete - delete TLS
        Inspection Policy

SYNOPSIS
    gcloud network-security tls-inspection-policies delete
        (TLS_INSPECTION_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete the specified TLS Inspection Policy.

EXAMPLES
    To delete a TLS Inspection Policy called 'TLS_INSPECTION_POLICY_ID', run:

        $ gcloud network-security tls-inspection-policies delete \
            TLS_INSPECTION_POLICY_ID --location=$REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Tls inspection policy resource - Name of the TLS Inspection Policy you
     want to delete. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument tls_inspection_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TLS_INSPECTION_POLICY
          ID of the tls inspection policy or fully qualified identifier for the
          tls inspection policy.

          To set the tls_inspection_policy attribute:
          + provide the argument tls_inspection_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument tls_inspection_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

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

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security tls-inspection-policies delete

        $ gcloud beta network-security tls-inspection-policies delete
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud network-security tls-inspection-policies delete TLS_INSPECTION_POLICY_ID \
    --location="${REGION}" \
    --project=PROJECT_ID
```

### gcloud network-security tls-inspection-policies export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`TLS_INSPECTION_POLICY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security tls-inspection-policies export - export TLS
        Inspection Policy

SYNOPSIS
    gcloud network-security tls-inspection-policies export
        (TLS_INSPECTION_POLICY : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Export a TLS Inspection Policy.

EXAMPLES
    To export a TLS Inspection Policy, run:

        $ gcloud network-security tls-inspection-policies export \
            TLS_INSPECTION_POLICY_ID \
            --destination=my-tls-inspection-policy.yaml --location=$REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Tls inspection policy resource - The arguments in this group can be used
     to specify the attributes of this resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument tls_inspection_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TLS_INSPECTION_POLICY
          ID of the tls inspection policy or fully qualified identifier for the
          tls inspection policy.

          To set the tls_inspection_policy attribute:
          + provide the argument tls_inspection_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument tls_inspection_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --destination=DESTINATION
        Path to a YAML file where the configuration will be exported. The
        exported data will not contain any output-only fields. Alternatively,
        you may omit this flag to write to standard output. For a schema
        describing the export/import format, see
        $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security tls-inspection-policies export

        $ gcloud beta network-security tls-inspection-policies export
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud network-security tls-inspection-policies export TLS_INSPECTION_POLICY_ID \
    --destination=my-tls-inspection-policy.yaml \
    --location="${REGION}" \
    --project=PROJECT_ID
```

### gcloud network-security tls-inspection-policies import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder; the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security tls-inspection-policies import - import TLS
        Inspection Policy

SYNOPSIS
    gcloud network-security tls-inspection-policies import
        (TLS_INSPECTION_POLICY : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Import a TLS Inspection Policy.

EXAMPLES
    To import a TLS Inspection Policy from a YAML file, run:

        $ gcloud network-security tls-inspection-policies import \
            my-tls-inspection-policy \
            --source=my-tls-inspection-policy.yaml --location=$REGION \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Tls inspection policy resource - Name of the TLS Inspection Policy to
     import. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument tls_inspection_policy on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       TLS_INSPECTION_POLICY
          ID of the tls inspection policy or fully qualified identifier for the
          tls inspection policy.

          To set the tls_inspection_policy attribute:
          + provide the argument tls_inspection_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location Id.

          To set the location attribute:
          + provide the argument tls_inspection_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --source=SOURCE
        Path to a YAML file containing the configuration export data. The YAML
        file must not contain any output-only fields. Alternatively, you may
        omit this flag to read from standard input. For a schema describing the
        export/import format, see: $CLOUDSDKROOT/lib/googlecloudsdk/schemas/...

        $CLOUDSDKROOT is can be obtained with the following command:

            $ gcloud info --format='value(installation.sdk_root)'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security tls-inspection-policies import

        $ gcloud beta network-security tls-inspection-policies import
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud network-security tls-inspection-policies import TLS_INSPECTION_POLICY_ID \
    --source=my-tls-inspection-policy.yaml \
    --location="${REGION}" \
    --project=PROJECT_ID
```

### gcloud network-security tls-inspection-policies list

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "run:" (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud network-security tls-inspection-policies list - list TLS Inspection
        Policies

SYNOPSIS
    gcloud network-security tls-inspection-policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all TLS Inspection Policies in the specified location of the current
    project.

EXAMPLES
    To list TLS Inspection Policies in the current project, run:

        $ gcloud network-security tls-inspection-policies list \
            --location=$REGION

REQUIRED FLAGS
     Location resource - The project of the TLS Inspection Policies to display.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
    This command uses the networksecurity/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/networking

NOTES
    These variants are also available:

        $ gcloud alpha network-security tls-inspection-policies list

        $ gcloud beta network-security tls-inspection-policies list
```

Adapted (not in the official docs): runnable form of the example(s) above: `$VARIABLE` placeholders are quoted and the corrections listed in Notes are applied.

```bash
gcloud network-security tls-inspection-policies list \
    --location="${REGION}"
```

### gcloud beta network-security tls-inspection-policies delete

```text
NAME
    gcloud beta network-security tls-inspection-policies delete - delete TLS
        Inspection Policy

SYNOPSIS
    gcloud beta network-security tls-inspection-policies delete
        (TLS_INSPECTION_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security tls-inspection-policies export

```text
NAME
    gcloud beta network-security tls-inspection-policies export - export TLS
        Inspection Policy

SYNOPSIS
    gcloud beta network-security tls-inspection-policies export
        (TLS_INSPECTION_POLICY : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security tls-inspection-policies import

```text
NAME
    gcloud beta network-security tls-inspection-policies import - import TLS
        Inspection Policy

SYNOPSIS
    gcloud beta network-security tls-inspection-policies import
        (TLS_INSPECTION_POLICY : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta network-security tls-inspection-policies list

```text
NAME
    gcloud beta network-security tls-inspection-policies list - list TLS
        Inspection Policies

SYNOPSIS
    gcloud beta network-security tls-inspection-policies list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security tls-inspection-policies delete

```text
NAME
    gcloud alpha network-security tls-inspection-policies delete - delete TLS
        Inspection Policy

SYNOPSIS
    gcloud alpha network-security tls-inspection-policies delete
        (TLS_INSPECTION_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security tls-inspection-policies export

```text
NAME
    gcloud alpha network-security tls-inspection-policies export - export TLS
        Inspection Policy

SYNOPSIS
    gcloud alpha network-security tls-inspection-policies export
        (TLS_INSPECTION_POLICY : --location=LOCATION)
        [--destination=DESTINATION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security tls-inspection-policies import

```text
NAME
    gcloud alpha network-security tls-inspection-policies import - import TLS
        Inspection Policy

SYNOPSIS
    gcloud alpha network-security tls-inspection-policies import
        (TLS_INSPECTION_POLICY : --location=LOCATION) [--async]
        [--source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha network-security tls-inspection-policies list

```text
NAME
    gcloud alpha network-security tls-inspection-policies list - list TLS
        Inspection Policies

SYNOPSIS
    gcloud alpha network-security tls-inspection-policies list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud network-security tls-inspection-policies delete` | `TLS_INSPECTION_POLICY` | POSITIONAL ARGUMENTS | ID of the tls inspection policy or fully qualified identifier for the tls inspection policy. |
| `gcloud network-security tls-inspection-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security tls-inspection-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security tls-inspection-policies export` | `TLS_INSPECTION_POLICY` | POSITIONAL ARGUMENTS | ID of the tls inspection policy or fully qualified identifier for the tls inspection policy. |
| `gcloud network-security tls-inspection-policies export` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security tls-inspection-policies export` | `--destination=DESTINATION` | FLAGS | Path to a YAML file where the configuration will be exported. |
| `gcloud network-security tls-inspection-policies import` | `TLS_INSPECTION_POLICY` | POSITIONAL ARGUMENTS | ID of the tls inspection policy or fully qualified identifier for the tls inspection policy. |
| `gcloud network-security tls-inspection-policies import` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location Id. |
| `gcloud network-security tls-inspection-policies import` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud network-security tls-inspection-policies import` | `--source=SOURCE` | FLAGS | Path to a YAML file containing the configuration export data. |
| `gcloud network-security tls-inspection-policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud network-security tls-inspection-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud network-security tls-inspection-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud network-security tls-inspection-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud network-security tls-inspection-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud network-security tls-inspection-policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` / `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`TLS_INSPECTION_POLICY_ID`), also in their descriptions.
- Corrected from the official docs: the help puts the `gcloud network-security tls-inspection-policies import` example on the same line as the sentence before it ("... run:        $ gcloud network-security tls-inspection-policies import ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud network-security tls-inspection-policies list` example on the same line as the sentence before it ("... run:        $ gcloud network-security tls-inspection-policies list ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/network-security/tls-inspection-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

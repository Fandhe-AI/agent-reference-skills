---
source: https://docs.cloud.google.com/sdk/gcloud/reference/run/domain-mappings
---

# gcloud run domain-mappings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud run domain-mappings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run domain-mappings create - create domain mappings for Cloud Run
        for Anthos

SYNOPSIS
    gcloud run domain-mappings create --service=SERVICE
        (--domain=DOMAIN : --namespace=NAMESPACE) [--force-override]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create domain mappings for Cloud Run for Anthos.

    For domain mapping support with fully managed Cloud Run, use gcloud beta
    run domain-mappings create.

EXAMPLES
    To create a Cloud Run domain mapping, run:

        $ gcloud run domain-mappings create --service=myapp \
          --domain=www.example.com \
          --project=PROJECT_ID

REQUIRED FLAGS
     --service=SERVICE
        Create domain mapping for the given service.

     DomainMapping resource - Domain name is the ID of DomainMapping resource.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       --domain=DOMAIN
          ID of the DomainMapping or fully qualified identifier for the
          DomainMapping.

          To set the domain attribute:
          + provide the argument --domain on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --namespace=NAMESPACE
          Specific to Cloud Run for Anthos: Kubernetes namespace for the
          DomainMapping.

          To set the namespace attribute:
          + provide the argument --domain on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line;
          + set the property run/namespace;
          + For Cloud Run on Kubernetes Engine, defaults to "default".
            Otherwise, defaults to project ID.;
          + provide the argument project on the command line;
          + set the property core/project.

OPTIONAL FLAGS
     --force-override
        Map this domain even if it is already mapped to another service.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha run domain-mappings create

        $ gcloud beta run domain-mappings create
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta run domain-mappings create \
    --service=myapp \
    --domain=www.example.com \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud run domain-mappings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run domain-mappings delete - delete domain mappings for Cloud Run
        for Anthos

SYNOPSIS
    gcloud run domain-mappings delete (--domain=DOMAIN : --namespace=NAMESPACE)
        [--[no-]async] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete domain mappings for Cloud Run for Anthos.

    For domain mapping support with fully managed Cloud Run, use gcloud beta
    run domain-mappings delete.

EXAMPLES
    To delete a Cloud Run domain mapping, run:

        $ gcloud run domain-mappings delete --domain=www.example.com \
            --project=PROJECT_ID

REQUIRED FLAGS
     DomainMapping resource - Domain name is the ID of DomainMapping resource.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       --domain=DOMAIN
          ID of the DomainMapping or fully qualified identifier for the
          DomainMapping.

          To set the domain attribute:
          + provide the argument --domain on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --namespace=NAMESPACE
          Specific to Cloud Run for Anthos: Kubernetes namespace for the
          DomainMapping.

          To set the namespace attribute:
          + provide the argument --domain on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line;
          + set the property run/namespace;
          + For Cloud Run on Kubernetes Engine, defaults to "default".
            Otherwise, defaults to project ID.;
          + provide the argument project on the command line;
          + set the property core/project.

OPTIONAL FLAGS
     --[no-]async
        Return immediately, without waiting for the operation in progress to
        complete. Defaults to --no-async. Use --async to enable and --no-async
        to disable.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha run domain-mappings delete

        $ gcloud beta run domain-mappings delete
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta run domain-mappings delete \
    --domain=www.example.com \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud run domain-mappings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud run domain-mappings describe - describe domain mappings for Cloud
        Run for Anthos

SYNOPSIS
    gcloud run domain-mappings describe
        (--domain=DOMAIN : --namespace=NAMESPACE) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe domain mappings for Cloud Run for Anthos.

    For domain mapping support with fully managed Cloud Run, use gcloud beta
    run domain-mappings describe.

EXAMPLES
    To describe a Cloud Run domain mapping, run:

        $ gcloud run domain-mappings describe --domain=www.example.com \
            --project=PROJECT_ID

REQUIRED FLAGS
     DomainMapping resource - Domain name is the ID of DomainMapping resource.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       --domain=DOMAIN
          ID of the DomainMapping or fully qualified identifier for the
          DomainMapping.

          To set the domain attribute:
          + provide the argument --domain on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --namespace=NAMESPACE
          Specific to Cloud Run for Anthos: Kubernetes namespace for the
          DomainMapping.

          To set the namespace attribute:
          + provide the argument --domain on the command line with a fully
            specified name;
          + provide the argument --namespace on the command line;
          + set the property run/namespace;
          + For Cloud Run on Kubernetes Engine, defaults to "default".
            Otherwise, defaults to project ID.;
          + provide the argument project on the command line;
          + set the property core/project.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha run domain-mappings describe

        $ gcloud beta run domain-mappings describe
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta run domain-mappings describe \
    --domain=www.example.com \
    --region=us-central1 \
    --project=PROJECT_ID
```

### gcloud run domain-mappings list

```text
NAME
    gcloud run domain-mappings list - lists domain mappings for Cloud Run for
        Anthos

SYNOPSIS
    gcloud run domain-mappings list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists domain mappings for Cloud Run for Anthos.

    For domain mapping support with fully managed Cloud Run, use gcloud beta
    run domain-mappings list.

EXAMPLES
    To list all Cloud Run domain mappings, run:

        $ gcloud run domain-mappings list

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

        $ gcloud alpha run domain-mappings list

        $ gcloud beta run domain-mappings list
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta run domain-mappings list \
    --region=us-central1
```

### gcloud beta run domain-mappings create

```text
NAME
    gcloud beta run domain-mappings create - create domain mappings

SYNOPSIS
    gcloud beta run domain-mappings create --service=SERVICE
        (--domain=DOMAIN : --namespace=NAMESPACE) [--dry-run]
        [--force-override] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run domain-mappings delete

```text
NAME
    gcloud beta run domain-mappings delete - delete domain mappings

SYNOPSIS
    gcloud beta run domain-mappings delete
        (--domain=DOMAIN : --namespace=NAMESPACE) [--[no-]async]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run domain-mappings describe

```text
NAME
    gcloud beta run domain-mappings describe - describe domain mappings

SYNOPSIS
    gcloud beta run domain-mappings describe
        (--domain=DOMAIN : --namespace=NAMESPACE) [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta run domain-mappings list

```text
NAME
    gcloud beta run domain-mappings list - lists domain mappings

SYNOPSIS
    gcloud beta run domain-mappings list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run domain-mappings create

```text
NAME
    gcloud alpha run domain-mappings create - create domain mappings

SYNOPSIS
    gcloud alpha run domain-mappings create --service=SERVICE
        (--domain=DOMAIN : --namespace=NAMESPACE) [--dry-run]
        [--force-override] [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run domain-mappings delete

```text
NAME
    gcloud alpha run domain-mappings delete - delete domain mappings

SYNOPSIS
    gcloud alpha run domain-mappings delete
        (--domain=DOMAIN : --namespace=NAMESPACE) [--[no-]async]
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run domain-mappings describe

```text
NAME
    gcloud alpha run domain-mappings describe - describe domain mappings

SYNOPSIS
    gcloud alpha run domain-mappings describe
        (--domain=DOMAIN : --namespace=NAMESPACE) [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha run domain-mappings list

```text
NAME
    gcloud alpha run domain-mappings list - lists domain mappings

SYNOPSIS
    gcloud alpha run domain-mappings list [--region=REGION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud run domain-mappings create` | `--service=SERVICE` | REQUIRED FLAGS | Create domain mapping for the given service. |
| `gcloud run domain-mappings create` | `--domain=DOMAIN` | REQUIRED FLAGS | ID of the DomainMapping or fully qualified identifier for the DomainMapping. |
| `gcloud run domain-mappings create` | `--namespace=NAMESPACE` | REQUIRED FLAGS | Specific to Cloud Run for Anthos: Kubernetes namespace for the DomainMapping. |
| `gcloud run domain-mappings create` | `--force-override` | OPTIONAL FLAGS | Map this domain even if it is already mapped to another service. |
| `gcloud run domain-mappings delete` | `--domain=DOMAIN` | REQUIRED FLAGS | ID of the DomainMapping or fully qualified identifier for the DomainMapping. |
| `gcloud run domain-mappings delete` | `--namespace=NAMESPACE` | REQUIRED FLAGS | Specific to Cloud Run for Anthos: Kubernetes namespace for the DomainMapping. |
| `gcloud run domain-mappings delete` | `--[no-]async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud run domain-mappings describe` | `--domain=DOMAIN` | REQUIRED FLAGS | ID of the DomainMapping or fully qualified identifier for the DomainMapping. |
| `gcloud run domain-mappings describe` | `--namespace=NAMESPACE` | REQUIRED FLAGS | Specific to Cloud Run for Anthos: Kubernetes namespace for the DomainMapping. |
| `gcloud run domain-mappings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud run domain-mappings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud run domain-mappings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud run domain-mappings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud run domain-mappings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the GA `domain-mappings` commands are for Cloud Run for Anthos (DESCRIPTION: "For domain mapping support with fully managed Cloud Run, use gcloud beta run domain-mappings"), and gcloud 593.0.0 refuses them on fully managed Cloud Run, the default platform ("This command group is in beta for fully managed Cloud Run; use `gcloud beta run domain-mappings`"); the runnable forms use `gcloud beta run domain-mappings` with `--region=us-central1`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/domain-mappings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

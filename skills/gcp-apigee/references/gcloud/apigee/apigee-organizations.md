---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/organizations
---

# gcloud apigee organizations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apigee organizations list

```text
NAME
    gcloud apigee organizations list - list Apigee organizations and their
        paired Cloud Platform projects

SYNOPSIS
    gcloud apigee organizations list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Apigee organizations and their paired Cloud Platform projects.

    gcloud apigee organizations list lists all organizations to which the
    user's gcloud auth credentials have access, even if they don't match the
    active Cloud Platform project.

    Apigee organizations are distinct from Cloud Platform organizations, and
    usually have a one-to-one relationship with Cloud Platform projects.

EXAMPLES
    To list all accessible organizations and their associated Cloud Platform
    projects, run:

        $ gcloud apigee organizations list

    To get a JSON array of all organizations whose Cloud Platform project names
    contain the word sandbox, run:

        $ gcloud apigee organizations list --format=json \
          --filter="project:(sandbox)"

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

        $ gcloud alpha apigee organizations list

        $ gcloud beta apigee organizations list
```

### gcloud beta apigee organizations list

```text
NAME
    gcloud beta apigee organizations list - list Apigee organizations and their
        paired Cloud Platform projects

SYNOPSIS
    gcloud beta apigee organizations list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee organizations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha apigee organizations delete - delete an Apigee organization

SYNOPSIS
    gcloud alpha apigee organizations delete ORGANIZATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an organization called ORGANIZATION_ID, run:

        $ gcloud alpha apigee organizations delete ORGANIZATION_ID \
            --project=PROJECT_ID

    To delete an organization called ORGANIZATION_ID, and print only the name of the
    launched operation, run:

        $ gcloud alpha apigee organizations delete ORGANIZATION_ID \
          --format="value(name)" \
          --project=PROJECT_ID
```

### gcloud alpha apigee organizations list

```text
NAME
    gcloud alpha apigee organizations list - list Apigee organizations and
        their paired Cloud Platform projects

SYNOPSIS
    gcloud alpha apigee organizations list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee organizations provision

Adapted (not in the official docs): in this help text, the `provision` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha apigee organizations provision - provision an Apigee SaaS
        organization

SYNOPSIS
    gcloud alpha apigee organizations provision
        --authorized-network=AUTHORIZED_NETWORK
        [--analytics-region=ANALYTICS_REGION] [--async]
        [--runtime-location=RUNTIME_LOCATION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To provision an organization for the active Cloud Platform project,
    attached to a network named default run:

        $ gcloud alpha apigee organizations provision \
          --authorized-network=default \
          --project=PROJECT_ID

    To provision an organization asynchronously and print only the name of the
    launched operation, run:

        $ gcloud alpha apigee organizations provision \
          --authorized-network=default --async --format="value(name)" \
          --project=PROJECT_ID

    To provision an organization for the project named PROJECT_ID, with analytics
    and runtimes located in us-central1, run:

        $ gcloud alpha apigee organizations provision \
          --authorized-network=default --project=PROJECT_ID \
          --analytics-region=us-central1 --runtime-location=us-central1-a
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apigee organizations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud apigee organizations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud apigee organizations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud apigee organizations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud apigee organizations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha apigee organizations delete` | `ORGANIZATION` | POSITIONAL ARGUMENTS | ID of the organization or fully qualified identifier for the organization. |
| `gcloud alpha apigee organizations provision` | `--authorized-network=AUTHORIZED_NETWORK` | REQUIRED FLAGS | Name of the network to which the provisioned organization should be attached. |
| `gcloud alpha apigee organizations provision` | `--analytics-region=ANALYTICS_REGION` | OPTIONAL FLAGS | Primary Cloud Platform region for analytics data storage. |
| `gcloud alpha apigee organizations provision` | `--async` | OPTIONAL FLAGS | If set, returns immediately and outputs a description of the long running operation that was launched. |
| `gcloud alpha apigee organizations provision` | `--runtime-location=RUNTIME_LOCATION` | OPTIONAL FLAGS | Cloud Platform location for the runtime instance. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `provision` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ORGANIZATION_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apigee/organizations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

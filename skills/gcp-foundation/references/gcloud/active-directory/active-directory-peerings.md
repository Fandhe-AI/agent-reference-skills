---
source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/peerings
---

# gcloud active-directory peerings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud active-directory peerings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NETWORK_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory peerings create - create a Managed Microsoft Active
        Directory domain peering

SYNOPSIS
    gcloud active-directory peerings create PEERING
        --authorized-network=AUTHORIZED_NETWORK --domain=DOMAIN [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a new Managed Microsoft AD domain peering with the given name using
    Google Cloud's Managed Service for Microsoft Active Directory.

    This command can fail for the following reasons:
      o A domain peering with the same name already exists.
      o The active account does not have permission to create AD domains
        peerings.
      o There is an overlap between the provided CIDR range and authorized
        network's CIDR.

EXAMPLES
    The following command creates an AD domain peering with the name
    my-peering, network NETWORK_ID and domain
    projects/PROJECT_ID/locations/global/domains/domain.com

        $ gcloud active-directory peerings create my-peering \
            --domain=projects/PROJECT_ID/locations/global/domains/domain.com \
            --authorized-network=projects/PROJECT_ID/global/networks/NETWORK_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Peering resource - Name of the managed Managed Microsoft AD domain peering
     you want to create. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PEERING
          ID of the peering or fully qualified identifier for the peering.

          To set the peering attribute:
          + provide the argument peering on the command line.

REQUIRED FLAGS
     --authorized-network=AUTHORIZED_NETWORK
        Name of the Network that is authorized to communicate with Managed
        Microsoft AD domain. This is usually the full path name of the network
        in the peer project.

     --domain=DOMAIN
        Name of the managed Managed Microsoft AD domain you want to peer to.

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

API REFERENCE
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory peerings create

        $ gcloud beta active-directory peerings create
```

### gcloud active-directory peerings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PEERING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory peerings delete - delete a Managed Microsoft Active
        Directory domain peering

SYNOPSIS
    gcloud active-directory peerings delete PEERING [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Managed Microsoft Active Directory (AD) domain peering.

    This command can fail for the following reasons:
      o The active account does not have permission to access the given AD
        domain.
      o The domain peering is no longer existed.

EXAMPLES
    The following command deletes an AD domain peering with the name
    PEERING_ID.

        $ gcloud active-directory peerings delete PEERING_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Peering resource - Name of the managed Managed Microsoft AD domain peering
     you want to delete. This represents a Cloud resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PEERING
          ID of the peering or fully qualified identifier for the peering.

          To set the peering attribute:
          + provide the argument peering on the command line.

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
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory peerings delete

        $ gcloud beta active-directory peerings delete
```

### gcloud active-directory peerings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PEERING_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory peerings describe - describe a Managed Microsoft
        Active Directory domain peering

SYNOPSIS
    gcloud active-directory peerings describe PEERING [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show metadata for a Managed Microsoft AD domain peering.

    Displays all metadata associated with a Active Directory domain peering
    given a valid domain peering name.

    This command can fail for the following reasons:
      o The specified domain peering does not exist.
      o The active account does not have permission to access the given
        domain.

EXAMPLES
    The following command gets metadata for an AD domain peering with the name
    PEERING_ID.

        $ gcloud active-directory peerings describe PEERING_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Peering resource - Name of the Managed Microsoft AD domain peering you
     want to describe. This represents a Cloud resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PEERING
          ID of the peering or fully qualified identifier for the peering.

          To set the peering attribute:
          + provide the argument peering on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory peerings describe

        $ gcloud beta active-directory peerings describe
```

### gcloud active-directory peerings list

```text
NAME
    gcloud active-directory peerings list - list all Managed Microsoft Active
        Directory domain peerings

SYNOPSIS
    gcloud active-directory peerings list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List all Managed Microsoft AD domain peerings in the given project.

    Displays associated Active Directory domain peerings.

    This command can fail for the following reasons:
      o The active account does not have permission to access the given
        domain.

EXAMPLES
    The following command lists five AD domain peerings in the project.

        $ gcloud active-directory peerings list --limit=5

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
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory peerings list

        $ gcloud beta active-directory peerings list
```

### gcloud active-directory peerings update

Adapted (not in the official docs): in this help text, the `--clear-labels` examples in the flag descriptions add the arguments that the SYNOPSIS requires and the target project (`PEERING --project=PROJECT_ID`); the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PEERING_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud active-directory peerings update - update a Managed Microsoft Active
        Directory domain peering

SYNOPSIS
    gcloud active-directory peerings update PEERING [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Managed Microsoft Active Directory (AD) domain peering.

    This command can fail for the following reasons:
      o The active account does not have permission to access the given AD
        domain.

EXAMPLES
    The following command updates an AD domain peering PEERING_ID with the
    label l1 and l2

        $ gcloud active-directory peerings update PEERING_ID \
            --update-labels=l1=1,l2=2 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Peering resource - Name of the managed Managed Microsoft AD domain you
     want to delete. This represents a Cloud resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument peering on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PEERING
          ID of the peering or fully qualified identifier for the peering.

          To set the peering attribute:
          + provide the argument peering on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud active-directory peerings update PEERING --project=PROJECT_ID --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud active-directory peerings update PEERING --project=PROJECT_ID --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the managedidentities/v1 API. The full documentation for
    this API can be found at: https://cloud.google.com/managed-microsoft-ad/

NOTES
    These variants are also available:

        $ gcloud alpha active-directory peerings update

        $ gcloud beta active-directory peerings update
```

### gcloud beta active-directory peerings create

```text
NAME
    gcloud beta active-directory peerings create - create a Managed Microsoft
        Active Directory domain peering

SYNOPSIS
    gcloud beta active-directory peerings create PEERING
        --authorized-network=AUTHORIZED_NETWORK --domain=DOMAIN [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta active-directory peerings delete

```text
NAME
    gcloud beta active-directory peerings delete - delete a Managed Microsoft
        Active Directory domain peering

SYNOPSIS
    gcloud beta active-directory peerings delete PEERING [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta active-directory peerings describe

```text
NAME
    gcloud beta active-directory peerings describe - describe a Managed
        Microsoft Active Directory domain peering

SYNOPSIS
    gcloud beta active-directory peerings describe PEERING
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta active-directory peerings list

```text
NAME
    gcloud beta active-directory peerings list - list all Managed Microsoft
        Active Directory domain peerings

SYNOPSIS
    gcloud beta active-directory peerings list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta active-directory peerings update

```text
NAME
    gcloud beta active-directory peerings update - update a Managed Microsoft
        Active Directory domain peering

SYNOPSIS
    gcloud beta active-directory peerings update PEERING [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory peerings create

```text
NAME
    gcloud alpha active-directory peerings create - create a Managed Microsoft
        Active Directory domain peering

SYNOPSIS
    gcloud alpha active-directory peerings create PEERING
        --authorized-network=AUTHORIZED_NETWORK --domain=DOMAIN [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory peerings delete

```text
NAME
    gcloud alpha active-directory peerings delete - delete a Managed Microsoft
        Active Directory domain peering

SYNOPSIS
    gcloud alpha active-directory peerings delete PEERING [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory peerings describe

```text
NAME
    gcloud alpha active-directory peerings describe - describe a Managed
        Microsoft Active Directory domain peering

SYNOPSIS
    gcloud alpha active-directory peerings describe PEERING
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory peerings list

```text
NAME
    gcloud alpha active-directory peerings list - list all Managed Microsoft
        Active Directory domain peerings

SYNOPSIS
    gcloud alpha active-directory peerings list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha active-directory peerings update

```text
NAME
    gcloud alpha active-directory peerings update - update a Managed Microsoft
        Active Directory domain peering

SYNOPSIS
    gcloud alpha active-directory peerings update PEERING [--async]
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud active-directory peerings create` | `PEERING` | POSITIONAL ARGUMENTS | ID of the peering or fully qualified identifier for the peering. |
| `gcloud active-directory peerings create` | `--authorized-network=AUTHORIZED_NETWORK` | REQUIRED FLAGS | Name of the Network that is authorized to communicate with Managed Microsoft AD domain. |
| `gcloud active-directory peerings create` | `--domain=DOMAIN` | REQUIRED FLAGS | Name of the managed Managed Microsoft AD domain you want to peer to. |
| `gcloud active-directory peerings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud active-directory peerings delete` | `PEERING` | POSITIONAL ARGUMENTS | ID of the peering or fully qualified identifier for the peering. |
| `gcloud active-directory peerings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud active-directory peerings describe` | `PEERING` | POSITIONAL ARGUMENTS | ID of the peering or fully qualified identifier for the peering. |
| `gcloud active-directory peerings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud active-directory peerings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud active-directory peerings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud active-directory peerings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud active-directory peerings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud active-directory peerings update` | `PEERING` | POSITIONAL ARGUMENTS | ID of the peering or fully qualified identifier for the peering. |
| `gcloud active-directory peerings update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud active-directory peerings update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud active-directory peerings update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud active-directory peerings update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NETWORK_ID`, `PEERING_ID`), also in their descriptions.
- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of `gcloud active-directory peerings update` (added: `PEERING --project=PROJECT_ID`) give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common labels help of gcloud); the examples here add them as the SYNOPSIS placeholders, plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property. Replace them with your values.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/active-directory/peerings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

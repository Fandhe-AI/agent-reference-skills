---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/get-named-ports
---

# gcloud compute instance-groups managed get-named-ports

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instance-groups managed get-named-ports

```text
NAME
    gcloud compute instance-groups managed get-named-ports - lists the named
        ports for an instance group resource

SYNOPSIS
    gcloud compute instance-groups managed get-named-ports NAME
        [--region=REGION | --zone=ZONE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Named ports are key:value pairs metadata representing the service name and
    the port that it's running on. Named ports can be assigned to an instance
    group, which indicates that the service is available on all instances in
    the group. This information is used by Application Load Balancers and proxy
    Network Load Balancers.

    gcloud compute instance-groups managed get-named-ports lists the named
    ports (name and port tuples) for an instance group.

EXAMPLES
    For example, to list named ports for an instance group:

        $ gcloud compute instance-groups managed get-named-ports \
            example-instance-group --zone=us-central1-a

    The above example lists named ports assigned to an instance group named
    'example-instance-group' in the us-central1-a zone.

POSITIONAL ARGUMENTS
     NAME
        Name of the instance group to operate on.

FLAGS
     At most one of these can be specified:

       --region=REGION
          Region of the instance group to operate on. If not specified, you
          might be prompted to select a region (interactive mode only).

          A list of regions can be fetched by running:

              $ gcloud compute regions list

          Overrides the default compute/region property value for this command
          invocation.

       --zone=ZONE
          Zone of the instance group to operate on. If not specified, you might
          be prompted to select a zone (interactive mode only).

          A list of zones can be fetched by running:

              $ gcloud compute zones list

          Overrides the default compute/zone property value for this command
          invocation.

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

        $ gcloud alpha compute instance-groups managed get-named-ports

        $ gcloud beta compute instance-groups managed get-named-ports
```

### gcloud beta compute instance-groups managed get-named-ports

```text
NAME
    gcloud beta compute instance-groups managed get-named-ports - lists the
        named ports for an instance group resource

SYNOPSIS
    gcloud beta compute instance-groups managed get-named-ports NAME
        [--region=REGION | --zone=ZONE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instance-groups managed get-named-ports

```text
NAME
    gcloud alpha compute instance-groups managed get-named-ports - lists the
        named ports for an instance group resource

SYNOPSIS
    gcloud alpha compute instance-groups managed get-named-ports NAME
        [--region=REGION | --zone=ZONE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instance-groups managed get-named-ports` | `NAME` | POSITIONAL ARGUMENTS | Name of the instance group to operate on. |
| `gcloud compute instance-groups managed get-named-ports` | `--region=REGION` | FLAGS | Region of the instance group to operate on. |
| `gcloud compute instance-groups managed get-named-ports` | `--zone=ZONE` | FLAGS | Zone of the instance group to operate on. |
| `gcloud compute instance-groups managed get-named-ports` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute instance-groups managed get-named-ports` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute instance-groups managed get-named-ports` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute instance-groups managed get-named-ports` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute instance-groups managed get-named-ports` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instance-groups/managed/get-named-ports (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

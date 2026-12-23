---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/list
---

# gcloud compute images list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute images list

```text
NAME
    gcloud compute images list - list Google Compute Engine images

SYNOPSIS
    gcloud compute images list [NAME ...] [--preview-images]
        [--regexp=REGEXP, -r REGEXP] [--show-deprecated] [--no-standard-images]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute images list displays all Google Compute Engine images in a
    project.

EXAMPLES
    To list all images in a project in table form, run:

        $ gcloud compute images list

    To list the URIs of all images in a project, run:

        $ gcloud compute images list --uri

    To list the names of images older than one year from oldest to newest (-P1Y
    is an ISO8601 duration (https://en.wikipedia.org/wiki/ISO_8601)):

        $ gcloud compute images list --format="value(NAME)" \
            --filter="creationTimestamp < -P1Y"

POSITIONAL ARGUMENTS
     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --preview-images
        Show images that are in limited preview. The preview image projects
        are: (none)

     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     --show-deprecated
        If set, deprecated images are shown in the list output. By default,
        images marked as deprecated are hidden from standard list results. This
        flag takes no arguments.

        Example:

            $ gcloud compute images list --project=debian-cloud --show-deprecated

     --standard-images
        List images from public image projects. The public image projects that
        are available include the following: cos-cloud, debian-cloud,
        rocky-linux-cloud, ubuntu-os-cloud, almalinux-cloud, centos-cloud,
        fedora-coreos-cloud, opensuse-cloud, oracle-linux-cloud, rhel-cloud,
        rhel-sap-cloud, rocky-linux-accelerator-cloud, suse-cloud,
        suse-sap-cloud, ubuntu-os-accelerator-images, ubuntu-os-pro-cloud,
        windows-cloud, windows-sql-cloud. Enabled by default, use
        --no-standard-images to disable.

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

        $ gcloud alpha compute images list

        $ gcloud beta compute images list
```

### gcloud beta compute images list

```text
NAME
    gcloud beta compute images list - list Google Compute Engine images

SYNOPSIS
    gcloud beta compute images list [NAME ...] [--image-zone=IMAGE_ZONE]
        [--preview-images] [--regexp=REGEXP, -r REGEXP] [--show-deprecated]
        [--no-standard-images] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute images list

```text
NAME
    gcloud alpha compute images list - list Google Compute Engine images

SYNOPSIS
    gcloud alpha compute images list [NAME ...] [--image-zone=IMAGE_ZONE]
        [--preview-images] [--regexp=REGEXP, -r REGEXP] [--show-deprecated]
        [--no-standard-images] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute images list` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute images list` | `--preview-images` | FLAGS | Show images that are in limited preview. |
| `gcloud compute images list` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute images list` | `--show-deprecated` | FLAGS | If set, deprecated images are shown in the list output. |
| `gcloud compute images list` | `--standard-images` | FLAGS | List images from public image projects. |
| `gcloud compute images list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute images list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute images list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute images list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute images list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute images list NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute images list --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/images/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

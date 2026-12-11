---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/hosts
---

# gcloud compute reservations hosts

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute reservations hosts describe

Adapted (not in the official docs): in this help text, the `describe` example adds `--association=ASSOCIATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute reservations hosts describe - describe a Google Compute
        Engine host in a reservation

SYNOPSIS
    gcloud compute reservations hosts describe
        (HOST_NAME : --association=ASSOCIATION --zone=ZONE)
        [--reservation=RESERVATION] [--reservation-block=RESERVATION_BLOCK]
        [--reservation-subblock=RESERVATION_SUBBLOCK] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Google Compute Engine host in a reservation.

EXAMPLES
    To describe a host named my-host in reservation my-reservation and zone
    us-central1-a:

        $ gcloud compute reservations hosts describe my-host \
            --reservation=my-reservation --zone=us-central1-a \
            --association=ASSOCIATION

POSITIONAL ARGUMENTS
     Host resource - The name of the host to describe. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument host_name on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       HOST_NAME
          ID of the host or fully qualified identifier for the host.

          To set the host_name attribute:
          + provide the argument host_name on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --association=ASSOCIATION
          The association of the host.

          To set the association attribute:
          + provide the argument host_name on the command line with a fully
            specified name;
          + provide the argument --association on the command line;
          + Fallback for association.

       --zone=ZONE
          The name of the Google Compute Engine zone.

          To set the zone attribute:
          + provide the argument host_name on the command line with a fully
            specified name;
          + provide the argument --zone on the command line;
          + set the property compute/zone.

FLAGS
     --reservation=RESERVATION
        Name of the reservation the host is associated with.

     --reservation-block=RESERVATION_BLOCK
        Name of the reservation block the host is associated with. This
        argument requires --reservation to be specified.

     --reservation-subblock=RESERVATION_SUBBLOCK
        Name of the reservation subblock the host is associated with. This
        argument requires --reservation and --reservation-block to be
        specified.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations hosts describe

        $ gcloud beta compute reservations hosts describe
```

### gcloud compute reservations hosts get-version

```text
NAME
    gcloud compute reservations hosts get-version - get software versions for a
        Compute Engine host in a reservation

SYNOPSIS
    gcloud compute reservations hosts get-version HOST_NAME [--async]
        [--current] [--reservation=RESERVATION]
        [--reservation-block=RESERVATION_BLOCK] [--target] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Get software versions for a Compute Engine host in a reservation.

EXAMPLES
    To get software versions for a host named my-host in reservation
    my-reservation and zone us-central1-a, run:

        $ gcloud compute reservations hosts get-version my-host \
            --reservation=my-reservation --zone=us-central1-a

POSITIONAL ARGUMENTS
     HOST_NAME
        Name of the host to get version setting for.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --current
        Include current SBOM selection in the result.

     --reservation=RESERVATION
        Name of the reservation the host is associated with.

     --reservation-block=RESERVATION_BLOCK
        Name of the reservation block the host is associated with.

     --target
        Include target SBOM selection in the result.

     --zone=ZONE
        Zone of the host to get version setting for. If not specified and the
        compute/zone property isn't set, you might be prompted to select a zone
        (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations hosts get-version

        $ gcloud beta compute reservations hosts get-version
```

### gcloud compute reservations hosts list

```text
NAME
    gcloud compute reservations hosts list - list Google Compute Engine hosts
        for a reservation

SYNOPSIS
    gcloud compute reservations hosts list [--reservation=RESERVATION]
        [--reservation-block=RESERVATION_BLOCK]
        [--reservation-subblock=RESERVATION_SUBBLOCK] [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Google Compute Engine hosts in a given project and zone, filtered by
    reservation.

EXAMPLES
    To list hosts in reservation my-reservation and zone us-central1-a:

        $ gcloud compute reservations hosts list \
            --reservation=my-reservation --zone=us-central1-a

FLAGS
     --reservation=RESERVATION
        Name of the reservation the hosts are associated with.

     --reservation-block=RESERVATION_BLOCK
        Name of the reservation block the hosts are associated with. This
        argument requires --reservation to be specified.

     --reservation-subblock=RESERVATION_SUBBLOCK
        Name of the reservation subblock the hosts are associated with. This
        argument requires --reservation and --reservation-block to be
        specified.

     Zone resource - The zone to list hosts for. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --zone on the command line with a fully
        specified name;
      * set the property compute/zone with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --zone=ZONE
        ID of the zone or fully qualified identifier for the zone.

        To set the zone attribute:
        * provide the argument --zone on the command line;
        * set the property compute/zone.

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
    This command uses the compute/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/compute/

NOTES
    These variants are also available:

        $ gcloud alpha compute reservations hosts list

        $ gcloud beta compute reservations hosts list
```

### gcloud beta compute reservations hosts describe

```text
NAME
    gcloud beta compute reservations hosts describe - describe a Google Compute
        Engine host in a reservation

SYNOPSIS
    gcloud beta compute reservations hosts describe
        (HOST_NAME : --association=ASSOCIATION --zone=ZONE)
        [--reservation=RESERVATION] [--reservation-block=RESERVATION_BLOCK]
        [--reservation-subblock=RESERVATION_SUBBLOCK] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations hosts get-version

```text
NAME
    gcloud beta compute reservations hosts get-version - get software versions
        for a Compute Engine host in a reservation

SYNOPSIS
    gcloud beta compute reservations hosts get-version HOST_NAME [--async]
        [--current] [--reservation=RESERVATION]
        [--reservation-block=RESERVATION_BLOCK] [--target] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute reservations hosts list

```text
NAME
    gcloud beta compute reservations hosts list - list Google Compute Engine
        hosts for a reservation

SYNOPSIS
    gcloud beta compute reservations hosts list [--reservation=RESERVATION]
        [--reservation-block=RESERVATION_BLOCK]
        [--reservation-subblock=RESERVATION_SUBBLOCK] [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations hosts describe

```text
NAME
    gcloud alpha compute reservations hosts describe - describe a Google
        Compute Engine host in a reservation

SYNOPSIS
    gcloud alpha compute reservations hosts describe
        (HOST_NAME : --association=ASSOCIATION --zone=ZONE)
        [--reservation=RESERVATION] [--reservation-block=RESERVATION_BLOCK]
        [--reservation-subblock=RESERVATION_SUBBLOCK] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations hosts get-version

```text
NAME
    gcloud alpha compute reservations hosts get-version - get software versions
        for a Compute Engine host in a reservation

SYNOPSIS
    gcloud alpha compute reservations hosts get-version HOST_NAME [--async]
        [--current] [--reservation=RESERVATION]
        [--reservation-block=RESERVATION_BLOCK] [--target] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute reservations hosts list

```text
NAME
    gcloud alpha compute reservations hosts list - list Google Compute Engine
        hosts for a reservation

SYNOPSIS
    gcloud alpha compute reservations hosts list [--reservation=RESERVATION]
        [--reservation-block=RESERVATION_BLOCK]
        [--reservation-subblock=RESERVATION_SUBBLOCK] [--zone=ZONE]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute reservations hosts describe` | `HOST_NAME` | POSITIONAL ARGUMENTS | ID of the host or fully qualified identifier for the host. |
| `gcloud compute reservations hosts describe` | `--association=ASSOCIATION` | POSITIONAL ARGUMENTS | The association of the host. |
| `gcloud compute reservations hosts describe` | `--zone=ZONE` | POSITIONAL ARGUMENTS | The name of the Google Compute Engine zone. |
| `gcloud compute reservations hosts describe` | `--reservation=RESERVATION` | FLAGS | Name of the reservation the host is associated with. |
| `gcloud compute reservations hosts describe` | `--reservation-block=RESERVATION_BLOCK` | FLAGS | Name of the reservation block the host is associated with. |
| `gcloud compute reservations hosts describe` | `--reservation-subblock=RESERVATION_SUBBLOCK` | FLAGS | Name of the reservation subblock the host is associated with. |
| `gcloud compute reservations hosts get-version` | `HOST_NAME` | POSITIONAL ARGUMENTS | Name of the host to get version setting for. |
| `gcloud compute reservations hosts get-version` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud compute reservations hosts get-version` | `--current` | FLAGS | Include current SBOM selection in the result. |
| `gcloud compute reservations hosts get-version` | `--reservation=RESERVATION` | FLAGS | Name of the reservation the host is associated with. |
| `gcloud compute reservations hosts get-version` | `--reservation-block=RESERVATION_BLOCK` | FLAGS | Name of the reservation block the host is associated with. |
| `gcloud compute reservations hosts get-version` | `--target` | FLAGS | Include target SBOM selection in the result. |
| `gcloud compute reservations hosts get-version` | `--zone=ZONE` | FLAGS | Zone of the host to get version setting for. |
| `gcloud compute reservations hosts list` | `--reservation=RESERVATION` | FLAGS | Name of the reservation the hosts are associated with. |
| `gcloud compute reservations hosts list` | `--reservation-block=RESERVATION_BLOCK` | FLAGS | Name of the reservation block the hosts are associated with. |
| `gcloud compute reservations hosts list` | `--reservation-subblock=RESERVATION_SUBBLOCK` | FLAGS | Name of the reservation subblock the hosts are associated with. |
| `gcloud compute reservations hosts list` | `--zone=ZONE` | FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud compute reservations hosts list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute reservations hosts list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute reservations hosts list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute reservations hosts list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute reservations hosts list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--association`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--association=ASSOCIATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/reservations/hosts (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/list-bgp-routes
---

# gcloud compute routers list-bgp-routes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute routers list-bgp-routes

```text
NAME
    gcloud compute routers list-bgp-routes - list routes advertised and learned
        on individual BGP sessions, both pre- and post-policy evaluation

SYNOPSIS
    gcloud compute routers list-bgp-routes NAME --address-family=ADDRESS_FAMILY
        --peer=PEER --route-direction=ROUTE_DIRECTION
        [--destination-range=CIDR_RANGE] [--no-policy-applied]
        [--region=REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute routers list-bgp-routes lists routes advertised and learned
    on individual BGP sessions, both pre- and post-policy evaluation.

EXAMPLES
    To list inbound BGP routes limited to IPv4 addess family from a router
    my-router BGP peer my-bgp-peer in region us-central1, run:

        $ gcloud compute routers list-bgp-routes my-router \
          --region=us-central1 --address-family=IPV4 --peer=my-bgp-peer \
          --route-direction=INBOUND"

POSITIONAL ARGUMENTS
     NAME
        Name of the router to list.

REQUIRED FLAGS
     --address-family=ADDRESS_FAMILY
        Limit results to routes learned for this Address Family Identifier.
        ADDRESS_FAMILY must be one of:

         IPV4
            Interface with IPv4-based BGP.
         IPV6
            Interface with IPv6-based BGP.

     --peer=PEER
        Limit results to routes learned from this peer (name).

     --route-direction=ROUTE_DIRECTION
        Limit results to routes in this direction. ROUTE_DIRECTION must be one
        of:

         INBOUND
            Learned routes.
         OUTBOUND
            Advertised routes.

FLAGS
     --destination-range=CIDR_RANGE
        IPv4 or IPv6 destination network prefix, in CIDR notation (for example,
        10.0.0.0/24 or 2001:db8::/32), used to filter the returned BGP routes.

     --policy-applied
        If set, returns BGP routes after routing policy evaluation
        (post-policy) instead of raw pre-policy routes. Enabled by default, use
        --no-policy-applied to disable.

     --region=REGION
        Region of the router to list. If not specified, you might be prompted
        to select a region (interactive mode only).

        To avoid prompting when this flag is omitted, you can set the
        compute/region property:

            $ gcloud config set compute/region REGION

        A list of regions can be fetched by running:

            $ gcloud compute regions list

        To unset the property, run:

            $ gcloud config unset compute/region

        Alternatively, the region can be stored in the environment variable
        CLOUDSDK_COMPUTE_REGION.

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

        $ gcloud alpha compute routers list-bgp-routes

        $ gcloud beta compute routers list-bgp-routes
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud compute routers list-bgp-routes my-router \
    --region=us-central1 \
    --address-family=IPV4 \
    --peer=my-bgp-peer \
    --route-direction=INBOUND
```

### gcloud beta compute routers list-bgp-routes

```text
NAME
    gcloud beta compute routers list-bgp-routes - list routes advertised and
        learned on individual BGP sessions, both pre- and post-policy
        evaluation

SYNOPSIS
    gcloud beta compute routers list-bgp-routes NAME
        --address-family=ADDRESS_FAMILY --peer=PEER
        --route-direction=ROUTE_DIRECTION [--destination-range=CIDR_RANGE]
        [--no-policy-applied] [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute routers list-bgp-routes

```text
NAME
    gcloud alpha compute routers list-bgp-routes - list routes advertised and
        learned on individual BGP sessions, both pre- and post-policy
        evaluation

SYNOPSIS
    gcloud alpha compute routers list-bgp-routes NAME
        --address-family=ADDRESS_FAMILY --peer=PEER
        --route-direction=ROUTE_DIRECTION [--destination-range=CIDR_RANGE]
        [--no-policy-applied] [--region=REGION] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute routers list-bgp-routes` | `NAME` | POSITIONAL ARGUMENTS | Name of the router to list. |
| `gcloud compute routers list-bgp-routes` | `--address-family=ADDRESS_FAMILY` | REQUIRED FLAGS | Limit results to routes learned for this Address Family Identifier. |
| `gcloud compute routers list-bgp-routes` | `--peer=PEER` | REQUIRED FLAGS | Limit results to routes learned from this peer (name). |
| `gcloud compute routers list-bgp-routes` | `--route-direction=ROUTE_DIRECTION` | REQUIRED FLAGS | Limit results to routes in this direction. |
| `gcloud compute routers list-bgp-routes` | `--destination-range=CIDR_RANGE` | FLAGS | IPv4 or IPv6 destination network prefix, in CIDR notation (for example, 10.0.0.0/24 or 2001:db8::/32), used to filter the returned BGP routes. |
| `gcloud compute routers list-bgp-routes` | `--policy-applied` | FLAGS | If set, returns BGP routes after routing policy evaluation (post-policy) instead of raw pre-policy routes. |
| `gcloud compute routers list-bgp-routes` | `--region=REGION` | FLAGS | Region of the router to list. |
| `gcloud compute routers list-bgp-routes` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute routers list-bgp-routes` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute routers list-bgp-routes` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute routers list-bgp-routes` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute routers list-bgp-routes` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the example ends with a stray unmatched `"` after `--route-direction=INBOUND`; the runnable form drops it.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/routers/list-bgp-routes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

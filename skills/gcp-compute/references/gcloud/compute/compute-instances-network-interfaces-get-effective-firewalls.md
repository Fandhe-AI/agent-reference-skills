---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/network-interfaces/get-effective-firewalls
---

# gcloud compute instances network-interfaces get-effective-firewalls

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute instances network-interfaces get-effective-firewalls

```text
NAME
    gcloud compute instances network-interfaces get-effective-firewalls - get
        the effective firewalls for a Compute Engine virtual machine network
        interface

SYNOPSIS
    gcloud compute instances network-interfaces get-effective-firewalls
        INSTANCE_NAME [NAME ...]
        [--network-interface=NETWORK_INTERFACE; default="nic0"]
        [--regexp=REGEXP, -r REGEXP] [--zone=ZONE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute instances network-interfaces get-effective-firewalls is used
    to get the effective firewalls applied to the network interfaces of a
    Compute Engine virtual machine.

EXAMPLES
    To get the effective firewalls of instance with name example-instance, run:

        $ gcloud compute instances network-interfaces \
            get-effective-firewalls example-instance

    To show all fields of the firewall rules, please show in JSON format with
    option --format=json

    To see more firewall rule fields in table format, run the following for
    "example-instance":

        $ gcloud compute instances network-interfaces \
            get-effective-firewalls example-instance --format="table(
          type,
          firewall_policy_name,
          rule_type,
          priority,
          action,
          direction,
          ip_ranges.list():label=IP_RANGES,
          target_svc_acct,
          enableLogging,
          description,
          name,
          disabled,
          target_tags,
          src_svc_acct,
          src_tags,
          ruleTupleCount,
          targetResources:label=TARGET_RESOURCES)"

POSITIONAL ARGUMENTS
     INSTANCE_NAME
        Name of the instance to operate on. For details on valid instance
        names, refer to the criteria documented under the field 'name' at:
        https://cloud.google.com/compute/docs/reference/rest/v1/instances

     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --network-interface=NETWORK_INTERFACE; default="nic0"
        The name of the network interface to get the effective firewalls for.

     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

     --zone=ZONE
        Zone of the instance to operate on. If not specified, you might be
        prompted to select a zone (interactive mode only). gcloud attempts to
        identify the appropriate zone by searching for resources in your
        currently active project. If the zone cannot be determined, gcloud
        prompts you for a selection with all available Google Cloud Platform
        zones.

        To avoid prompting when this flag is omitted, the user can set the
        compute/zone property:

            $ gcloud config set compute/zone ZONE

        A list of zones can be fetched by running:

            $ gcloud compute zones list

        To unset the property, run:

            $ gcloud config unset compute/zone

        Alternatively, the zone can be stored in the environment variable
        CLOUDSDK_COMPUTE_ZONE.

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

        $ gcloud alpha compute instances network-interfaces \
            get-effective-firewalls

        $ gcloud beta compute instances network-interfaces \
            get-effective-firewalls
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud compute instances network-interfaces get-effective-firewalls example-instance \
    --format="table( type, firewall_policy_name, rule_type, priority, action, direction, ip_ranges.list():label=IP_RANGES, target_svc_acct, enableLogging, description, name, disabled, target_tags, src_svc_acct, src_tags, ruleTupleCount, targetResources:label=TARGET_RESOURCES)"
```

### gcloud beta compute instances network-interfaces get-effective-firewalls

```text
NAME
    gcloud beta compute instances network-interfaces get-effective-firewalls -
        get the effective firewalls for a Compute Engine virtual machine
        network interface

SYNOPSIS
    gcloud beta compute instances network-interfaces get-effective-firewalls
        INSTANCE_NAME [NAME ...]
        [--network-interface=NETWORK_INTERFACE; default="nic0"]
        [--regexp=REGEXP, -r REGEXP] [--zone=ZONE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute instances network-interfaces get-effective-firewalls

```text
NAME
    gcloud alpha compute instances network-interfaces get-effective-firewalls -
        get the effective firewalls for a Compute Engine virtual machine
        network interface

SYNOPSIS
    gcloud alpha compute instances network-interfaces get-effective-firewalls
        INSTANCE_NAME [NAME ...]
        [--network-interface=NETWORK_INTERFACE; default="nic0"]
        [--regexp=REGEXP, -r REGEXP] [--zone=ZONE] [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `INSTANCE_NAME` | POSITIONAL ARGUMENTS | Name of the instance to operate on. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--network-interface=NETWORK_INTERFACE` | FLAGS | The name of the network interface to get the effective firewalls for. Default: "nic0". |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--zone=ZONE` | FLAGS | Zone of the instance to operate on. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute instances network-interfaces get-effective-firewalls` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud compute instances network-interfaces get-effective-firewalls NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute instances network-interfaces get-effective-firewalls --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/instances/network-interfaces/get-effective-firewalls (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

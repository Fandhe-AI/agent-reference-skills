---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/networks/list-ip-owners
---

# gcloud compute networks list-ip-owners

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha compute networks list-ip-owners

```text
NAME
    gcloud alpha compute networks list-ip-owners - list IP owners in a network

SYNOPSIS
    gcloud alpha compute networks list-ip-owners NAME
        [--ip-cidr-range=IP_CIDR_RANGE] [--owner-projects=OWNER_PROJECTS]
        [--owner-types=OWNER_TYPES] [--subnet-name=SUBNET_NAME]
        [--subnet-region=SUBNET_REGION] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    List all IP owners in a network:

        $ gcloud alpha compute networks list-ip-owners my-network

    List IP owners only for given owner types:

        $ gcloud alpha compute networks list-ip-owners my-network \
            --owner-types=instance,address,forwardingRule

    List IP owners only for given owner projects:

        $ gcloud alpha compute networks list-ip-owners my-network \
            --owner-projects=p1,p2

    List IP owners only for given subnet:

        $ gcloud alpha compute networks list-ip-owners my-network \
            --subnet-name=subnet-1 --subnet-region=us-central1

    List IP owners whose IP ranges overlap with the given IP CIDR range:

        $ gcloud alpha compute networks list-ip-owners my-network \
            --ip-cidr-range=10.128.10.130/30
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha compute networks list-ip-owners` | `NAME` | POSITIONAL ARGUMENTS | The name of the network. |
| `gcloud alpha compute networks list-ip-owners` | `--ip-cidr-range=IP_CIDR_RANGE` | FLAGS | Only return IP owners whose IP ranges overlap with the IP CIDR range. |
| `gcloud alpha compute networks list-ip-owners` | `--owner-projects=OWNER_PROJECTS` | FLAGS | Only return IP owners in the projects. |
| `gcloud alpha compute networks list-ip-owners` | `--owner-types=OWNER_TYPES` | FLAGS | Only return IP owners of the types, which can be any combination of instance, address, forwardingRule, subnetwork, or network. |
| `gcloud alpha compute networks list-ip-owners` | `--subnet-name=SUBNET_NAME` | FLAGS | Only return IP owners in the subnets with the name. |
| `gcloud alpha compute networks list-ip-owners` | `--subnet-region=SUBNET_REGION` | FLAGS | Only return IP owners in the subnets of the region. |
| `gcloud alpha compute networks list-ip-owners` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha compute networks list-ip-owners` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha compute networks list-ip-owners` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha compute networks list-ip-owners` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha compute networks list-ip-owners` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/compute/networks/list-ip-owners (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

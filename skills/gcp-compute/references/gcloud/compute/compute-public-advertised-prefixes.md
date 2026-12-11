---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/public-advertised-prefixes
---

# gcloud compute public-advertised-prefixes

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute public-advertised-prefixes create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-advertised-prefixes create - creates a Compute Engine
        public advertised prefix

SYNOPSIS
    gcloud compute public-advertised-prefixes create NAME --range=RANGE
        [--description=DESCRIPTION] [--dns-verification-ip=DNS_VERIFICATION_IP]
        [--ipv6-access-type=IPV6_ACCESS_TYPE] [--pdp-scope=PDP_SCOPE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a public advertised prefix:

        $ gcloud compute public-advertised-prefixes create \
            NAME_ID --range=120.120.10.0/24 \
            --dns-verification-ip=120.120.10.15 \
            --project=PROJECT_ID

    To create a v2 public advertised prefix:

        $ gcloud compute public-advertised-prefixes create \
            NAME_ID --range=120.120.10.0/24 \
            --dns-verification-ip=120.120.10.15 --pdp-scope=REGIONAL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public advertised prefix to operate on.

REQUIRED FLAGS
     --range=RANGE
        IP range allocated to this public advertised prefix, in CIDR format.

OPTIONAL FLAGS
     --description=DESCRIPTION
        Description of this public advertised prefix.

     --dns-verification-ip=DNS_VERIFICATION_IP
        IP address to use for verification. It must be within the IP range
        specified in --range.

     --ipv6-access-type=IPV6_ACCESS_TYPE
        Specifies the IPv6 access type of the public advertised prefix.
        IPV6_ACCESS_TYPE must be one of: internal, external.

     --pdp-scope=PDP_SCOPE
        Specifies how child public delegated prefix will be scoped. PDP_SCOPE
        must be one of: GLOBAL, REGIONAL.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-advertised-prefixes create

        $ gcloud beta compute public-advertised-prefixes create
```

### gcloud compute public-advertised-prefixes delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-advertised-prefixes delete - deletes a Compute Engine
        public advertised prefix

SYNOPSIS
    gcloud compute public-advertised-prefixes delete NAME
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a public advertised prefix:

        $ gcloud compute public-advertised-prefixes delete \
            NAME_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public advertised prefix to operate on.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-advertised-prefixes delete

        $ gcloud beta compute public-advertised-prefixes delete
```

### gcloud compute public-advertised-prefixes describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-advertised-prefixes describe - describes a Compute
        Engine public advertised prefix

SYNOPSIS
    gcloud compute public-advertised-prefixes describe NAME
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a public advertised prefix:

        $ gcloud compute public-advertised-prefixes describe NAME_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public advertised prefix to operate on.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-advertised-prefixes describe

        $ gcloud beta compute public-advertised-prefixes describe
```

### gcloud compute public-advertised-prefixes list

```text
NAME
    gcloud compute public-advertised-prefixes list - list Google Compute Engine
        public advertised prefixes

SYNOPSIS
    gcloud compute public-advertised-prefixes list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute public-advertised-prefixes list displays all Google Compute
    Engine public advertised prefixes in a project.

EXAMPLES
    To list all public advertised prefixes in a project in table form, run:

        $ gcloud compute public-advertised-prefixes list

    To list the URIs of all public advertised prefixes in a project, run:

        $ gcloud compute public-advertised-prefixes list --uri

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

        $ gcloud alpha compute public-advertised-prefixes list

        $ gcloud beta compute public-advertised-prefixes list
```

### gcloud compute public-advertised-prefixes update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute public-advertised-prefixes update - updates a Compute Engine
        public advertised prefix

SYNOPSIS
    gcloud compute public-advertised-prefixes update NAME
        (--announce-prefix | --status=STATUS | --withdraw-prefix)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a public advertised prefix:

        $ gcloud compute public-advertised-prefixes update NAME_ID \
            --status=ptr-configured \
            --project=PROJECT_ID

    To announce a public advertised prefix:

        $ gcloud compute public-advertised-prefixes update NAME_ID \
            --announce-prefix \
            --project=PROJECT_ID

    To withdraw a public advertised prefix:

        $ gcloud compute public-advertised-prefixes update NAME_ID \
            --withdraw-prefix \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the public advertised prefix to operate on.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --announce-prefix
          Specify if the prefix will be announced. Default is false.

       --status=STATUS
          The status of public advertised prefix. STATUS must be (only one
          value is supported): ptr-configured.

       --withdraw-prefix
          Specify if the prefix will be withdrawn. Default is false.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute public-advertised-prefixes update

        $ gcloud beta compute public-advertised-prefixes update
```

### gcloud beta compute public-advertised-prefixes create

```text
NAME
    gcloud beta compute public-advertised-prefixes create - creates a Compute
        Engine public advertised prefix

SYNOPSIS
    gcloud beta compute public-advertised-prefixes create NAME --range=RANGE
        [--description=DESCRIPTION] [--dns-verification-ip=DNS_VERIFICATION_IP]
        [--ipv6-access-type=IPV6_ACCESS_TYPE] [--network-tier=NETWORK_TIER]
        [--pdp-scope=PDP_SCOPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-advertised-prefixes delete

```text
NAME
    gcloud beta compute public-advertised-prefixes delete - deletes a Compute
        Engine public advertised prefix

SYNOPSIS
    gcloud beta compute public-advertised-prefixes delete NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-advertised-prefixes describe

```text
NAME
    gcloud beta compute public-advertised-prefixes describe - describes a
        Compute Engine public advertised prefix

SYNOPSIS
    gcloud beta compute public-advertised-prefixes describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-advertised-prefixes list

```text
NAME
    gcloud beta compute public-advertised-prefixes list - list Google Compute
        Engine public advertised prefixes

SYNOPSIS
    gcloud beta compute public-advertised-prefixes list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute public-advertised-prefixes update

```text
NAME
    gcloud beta compute public-advertised-prefixes update - updates a Compute
        Engine public advertised prefix

SYNOPSIS
    gcloud beta compute public-advertised-prefixes update NAME
        (--announce-prefix | --status=STATUS | --withdraw-prefix)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-advertised-prefixes create

```text
NAME
    gcloud alpha compute public-advertised-prefixes create - creates a Compute
        Engine public advertised prefix

SYNOPSIS
    gcloud alpha compute public-advertised-prefixes create NAME --range=RANGE
        [--description=DESCRIPTION] [--dns-verification-ip=DNS_VERIFICATION_IP]
        [--ipv6-access-type=IPV6_ACCESS_TYPE] [--network-tier=NETWORK_TIER]
        [--pdp-scope=PDP_SCOPE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-advertised-prefixes delete

```text
NAME
    gcloud alpha compute public-advertised-prefixes delete - deletes a Compute
        Engine public advertised prefix

SYNOPSIS
    gcloud alpha compute public-advertised-prefixes delete NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-advertised-prefixes describe

```text
NAME
    gcloud alpha compute public-advertised-prefixes describe - describes a
        Compute Engine public advertised prefix

SYNOPSIS
    gcloud alpha compute public-advertised-prefixes describe NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-advertised-prefixes list

```text
NAME
    gcloud alpha compute public-advertised-prefixes list - list Google Compute
        Engine public advertised prefixes

SYNOPSIS
    gcloud alpha compute public-advertised-prefixes list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute public-advertised-prefixes update

```text
NAME
    gcloud alpha compute public-advertised-prefixes update - updates a Compute
        Engine public advertised prefix

SYNOPSIS
    gcloud alpha compute public-advertised-prefixes update NAME
        (--announce-prefix | --status=STATUS | --withdraw-prefix)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute public-advertised-prefixes create` | `NAME` | POSITIONAL ARGUMENTS | Name of the public advertised prefix to operate on. |
| `gcloud compute public-advertised-prefixes create` | `--range=RANGE` | REQUIRED FLAGS | IP range allocated to this public advertised prefix, in CIDR format. |
| `gcloud compute public-advertised-prefixes create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of this public advertised prefix. |
| `gcloud compute public-advertised-prefixes create` | `--dns-verification-ip=DNS_VERIFICATION_IP` | OPTIONAL FLAGS | IP address to use for verification. |
| `gcloud compute public-advertised-prefixes create` | `--ipv6-access-type=IPV6_ACCESS_TYPE` | OPTIONAL FLAGS | Specifies the IPv6 access type of the public advertised prefix. |
| `gcloud compute public-advertised-prefixes create` | `--pdp-scope=PDP_SCOPE` | OPTIONAL FLAGS | Specifies how child public delegated prefix will be scoped. |
| `gcloud compute public-advertised-prefixes delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the public advertised prefix to operate on. |
| `gcloud compute public-advertised-prefixes describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the public advertised prefix to operate on. |
| `gcloud compute public-advertised-prefixes list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute public-advertised-prefixes list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute public-advertised-prefixes list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute public-advertised-prefixes list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute public-advertised-prefixes list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute public-advertised-prefixes update` | `NAME` | POSITIONAL ARGUMENTS | Name of the public advertised prefix to operate on. |
| `gcloud compute public-advertised-prefixes update` | `--announce-prefix` | REQUIRED FLAGS | Specify if the prefix will be announced. |
| `gcloud compute public-advertised-prefixes update` | `--status=STATUS` | REQUIRED FLAGS | The status of public advertised prefix. |
| `gcloud compute public-advertised-prefixes update` | `--withdraw-prefix` | REQUIRED FLAGS | Specify if the prefix will be withdrawn. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/public-advertised-prefixes (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

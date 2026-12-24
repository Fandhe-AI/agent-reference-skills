---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/list-rules
---

# gcloud compute org-security-policies list-rules

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute org-security-policies list-rules

```text
NAME
    gcloud compute org-security-policies list-rules - list the rules of a
        Compute Engine organization security policy

SYNOPSIS
    gcloud compute org-security-policies list-rules SECURITY_POLICY [NAME ...]
        [--organization=ORGANIZATION] [--regexp=REGEXP, -r REGEXP]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies list-rules is used to list the rules
    of an organization security policy.

EXAMPLES
    To list the rules of an organization security policy with ID 123456789,
    run:

        $ gcloud compute org-security-policies list-rules 123456789

    To list all the fields of the rules of an organization security policy with
    ID 123456789, run:

        $ gcloud compute org-security-policies list-rules list-rules \
            123456789 --format="table(
          priority,
          action,
          direction,
          match.config.srcIpRanges.list():label=SRC_RANGES,
          match.config.destIpRanges.list():label=DEST_RANGES,
          match.config.layer4Configs.map().org_firewall_rule().list():label=PORT_RANGES,
          targetServiceAccounts.list():label=TARGET_SVC_ACCT,
          targetResources:label=TARGET_RESOURCES,
          ruleTupleCount,
          enableLogging,
          description)"

POSITIONAL ARGUMENTS
     SECURITY_POLICY
        Short name or numeric ID of the organization security policy for which
        to list rules. This argument accepts either the user-defined short name
        of the policy (for example, my-org-policy, which requires
        --organization) or the system-generated numeric identifier (for
        example, 123456789).

     [NAME ...]
        (DEPRECATED) If provided, show details for the specified names and/or
        URIs of resources.

        Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )"
        instead.

FLAGS
     --organization=ORGANIZATION
        Organization which the organization security policy belongs to. Must be
        set if SECURITY_POLICY is display name.

     --regexp=REGEXP, -r REGEXP
        (DEPRECATED) Regular expression to filter the names of the results on.
        Any names that do not match the entire regular expression will be
        filtered out.

        Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.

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

        $ gcloud alpha compute org-security-policies list-rules

        $ gcloud beta compute org-security-policies list-rules
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute org-security-policies list-rules 123456789 \
    --format="table( priority, action, direction, match.config.srcIpRanges.list():label=SRC_RANGES, match.config.destIpRanges.list():label=DEST_RANGES, match.config.layer4Configs.map().org_firewall_rule().list():label=PORT_RANGES, targetServiceAccounts.list():label=TARGET_SVC_ACCT, targetResources:label=TARGET_RESOURCES, ruleTupleCount, enableLogging, description)"
```

### gcloud beta compute org-security-policies list-rules

```text
NAME
    gcloud beta compute org-security-policies list-rules - list the rules of a
        Compute Engine organization security policy

SYNOPSIS
    gcloud beta compute org-security-policies list-rules SECURITY_POLICY
        [NAME ...] [--organization=ORGANIZATION] [--regexp=REGEXP, -r REGEXP]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies list-rules

```text
NAME
    gcloud alpha compute org-security-policies list-rules - list the rules of a
        Compute Engine organization security policy

SYNOPSIS
    gcloud alpha compute org-security-policies list-rules SECURITY_POLICY
        [NAME ...] [--organization=ORGANIZATION] [--regexp=REGEXP, -r REGEXP]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute org-security-policies list-rules` | `SECURITY_POLICY` | POSITIONAL ARGUMENTS | Short name or numeric ID of the organization security policy for which to list rules. |
| `gcloud compute org-security-policies list-rules` | `[NAME ...]` | POSITIONAL ARGUMENTS | (DEPRECATED) If provided, show details for the specified names and/or URIs of resources. |
| `gcloud compute org-security-policies list-rules` | `--organization=ORGANIZATION` | FLAGS | Organization which the organization security policy belongs to. |
| `gcloud compute org-security-policies list-rules` | `--regexp=REGEXP, -r REGEXP` | FLAGS | (DEPRECATED) Regular expression to filter the names of the results on. |
| `gcloud compute org-security-policies list-rules` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute org-security-policies list-rules` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute org-security-policies list-rules` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute org-security-policies list-rules` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute org-security-policies list-rules` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): `gcloud compute org-security-policies list-rules NAME`: "Argument NAME is deprecated. Use --filter="name=( 'NAME' ... )" instead."; `gcloud compute org-security-policies list-rules --regexp`: "Flag --regexp is deprecated. Use --filter="name~'REGEXP'" instead.".
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above is verbatim): the second example repeats `list-rules`, so `list-rules` is taken as SECURITY_POLICY and `123456789` as NAME; the runnable form drops the repeated word.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/list-rules (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

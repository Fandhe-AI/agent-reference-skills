---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/policies
---

# gcloud dns policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dns policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns policies create - creates a new Cloud DNS policy

SYNOPSIS
    gcloud dns policies create POLICY --description=DESCRIPTION
        --networks=[NETWORKS,...]
        [--alternative-name-servers=[NAME_SERVERS,...]]
        [--enable-dns64-all-queries] [--enable-inbound-forwarding]
        [--enable-logging]
        [--private-alternative-name-servers=[NAME_SERVERS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command creates a new Cloud DNS policy.

EXAMPLES
    To create a new policy with minimal arguments, run:

        $ gcloud dns policies create mypolicy \
            --description='My new policy test policy 5' --networks='' \
            --project=PROJECT_ID

    To create a new policy with all optional arguments, run:

        $ gcloud dns policies create mypolicy \
            --description='My new policy test policy 5' \
            --networks=network1,network2 \
            --alternative-name-servers=192.168.1.1,192.168.1.2 \
            --enable-inbound-forwarding --enable-logging \
            --enable-dns64-all-queries \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The policy to create. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

REQUIRED FLAGS
     --description=DESCRIPTION
        A description of the policy.

     --networks=[NETWORKS,...]
        The comma separated list of network names to associate with the policy.

OPTIONAL FLAGS
     --alternative-name-servers=[NAME_SERVERS,...]
        List of alternative name servers to forward to. Non-RFC1918 addresses
        will forward to the target through the Internet.RFC1918 addresses will
        forward through the VPC.

     --enable-dns64-all-queries
        Specifies whether to allow networks bound to this policy to use DNS64
        for IPv6-only VM instances.

     --enable-inbound-forwarding
        Specifies whether to allow networks bound to this policy to receive DNS
        queries sent by VMs or applications over VPN connections. Defaults to
        False.

     --enable-logging
        Specifies whether to enable query logging. Defaults to False.

     --private-alternative-name-servers=[NAME_SERVERS,...]
        List of alternative name servers to forward to. All addresses specified
        for this parameter will be reached through the VPC.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns policies create

        $ gcloud beta dns policies create
```

### gcloud dns policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns policies delete - deletes a Cloud DNS policy

SYNOPSIS
    gcloud dns policies delete POLICY [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Deletes a Cloud DNS policy.

EXAMPLES
    To delete a policy, run:

        $ gcloud dns policies delete mypolicy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The name of the policy you want to delete. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dns/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/dns/docs

NOTES
    These variants are also available:

        $ gcloud alpha dns policies delete

        $ gcloud beta dns policies delete
```

### gcloud dns policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns policies describe - describes a Cloud DNS policy

SYNOPSIS
    gcloud dns policies describe POLICY [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describes details of a Cloud DNS policy.

EXAMPLES
    To describe a policy, run:

        $ gcloud dns policies describe mypolicy \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The name of the policy you want to describe. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the dns/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/dns/docs

NOTES
    These variants are also available:

        $ gcloud alpha dns policies describe

        $ gcloud beta dns policies describe
```

### gcloud dns policies list

```text
NAME
    gcloud dns policies list - view the list of all your Cloud DNS policies

SYNOPSIS
    gcloud dns policies list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays the list of all Cloud DNS policies in a given project.

EXAMPLES
    To see the list of all policies, run:

        $ gcloud dns policies list

    To see the list of first 10 policies, run:

        $ gcloud dns policies list --limit=10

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
    This command uses the dns/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/dns/docs

NOTES
    These variants are also available:

        $ gcloud alpha dns policies list

        $ gcloud beta dns policies list
```

### gcloud dns policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dns policies update - update an existing Cloud DNS policy

SYNOPSIS
    gcloud dns policies update POLICY
        [--alternative-name-servers=[NAME_SERVERS,...]]
        [--description=DESCRIPTION] [--[no-]enable-dns64-all-queries]
        [--enable-inbound-forwarding] [--enable-logging]
        [--networks=[NETWORKS,...]]
        [--private-alternative-name-servers=[NAME_SERVERS,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update an existing Cloud DNS policy.

EXAMPLES
    To change the description of a policy, run:

        $ gcloud dns policies update mypolicy --description="Hello, world!" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Policy resource - The policy to update. This represents a Cloud resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument policy on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       POLICY
          ID of the policy or fully qualified identifier for the policy.

          To set the policy attribute:
          + provide the argument policy on the command line.

FLAGS
     --alternative-name-servers=[NAME_SERVERS,...]
        List of alternative name servers to forward to. Non-RFC1918 addresses
        will forward to the target through the Internet.RFC1918 addresses will
        forward through the VPC.

     --description=DESCRIPTION
        A description of the policy.

     --[no-]enable-dns64-all-queries
        Specifies whether to allow networks bound to this policy to use DNS64
        for IPv6-only VM instances. Use --enable-dns64-all-queries to enable
        and --no-enable-dns64-all-queries to disable.

     --enable-inbound-forwarding
        Specifies whether to allow networks bound to this policy to receive DNS
        queries sent by VMs or applications over VPN connections. Defaults to
        False.

     --enable-logging
        Specifies whether to enable query logging. Defaults to False.

     --networks=[NETWORKS,...]
        The comma separated list of network names to associate with the policy.

     --private-alternative-name-servers=[NAME_SERVERS,...]
        List of alternative name servers to forward to. All addresses specified
        for this parameter will be reached through the VPC.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha dns policies update

        $ gcloud beta dns policies update
```

### gcloud beta dns policies create

```text
NAME
    gcloud beta dns policies create - creates a new Cloud DNS policy

SYNOPSIS
    gcloud beta dns policies create POLICY --description=DESCRIPTION
        --networks=[NETWORKS,...]
        [--alternative-name-servers=[NAME_SERVERS,...]]
        [--enable-dns64-all-queries] [--enable-inbound-forwarding]
        [--enable-logging] [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-alternative-name-servers=[NAME_SERVERS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns policies delete

```text
NAME
    gcloud beta dns policies delete - deletes a Cloud DNS policy

SYNOPSIS
    gcloud beta dns policies delete POLICY [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns policies describe

```text
NAME
    gcloud beta dns policies describe - describes a Cloud DNS policy

SYNOPSIS
    gcloud beta dns policies describe POLICY [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns policies list

```text
NAME
    gcloud beta dns policies list - view the list of all your Cloud DNS
        policies

SYNOPSIS
    gcloud beta dns policies list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta dns policies update

```text
NAME
    gcloud beta dns policies update - update an existing Cloud DNS policy

SYNOPSIS
    gcloud beta dns policies update POLICY
        [--alternative-name-servers=[NAME_SERVERS,...]]
        [--description=DESCRIPTION] [--[no-]enable-dns64-all-queries]
        [--enable-inbound-forwarding] [--enable-logging]
        [--networks=[NETWORKS,...]]
        [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-alternative-name-servers=[NAME_SERVERS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns policies config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha dns policies config export - export the configuration for a
        Dns policy

SYNOPSIS
    gcloud alpha dns policies config export ([POLICY]] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a policy, run:

        $ gcloud alpha dns policies config export my-policy \
            --project=PROJECT_ID

    To export the configuration for a policy to a file, run:

        $ gcloud alpha dns policies config export my-policy \
            --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a policy in Terraform HCL format, run:

        $ gcloud alpha dns policies config export my-policy \
            --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all policies within a project, run:

        $ gcloud alpha dns policies config export --all \
            --project=PROJECT_ID
```

### gcloud alpha dns policies create

```text
NAME
    gcloud alpha dns policies create - creates a new Cloud DNS policy

SYNOPSIS
    gcloud alpha dns policies create POLICY --description=DESCRIPTION
        --networks=[NETWORKS,...]
        [--alternative-name-servers=[NAME_SERVERS,...]]
        [--enable-dns64-all-queries] [--enable-inbound-forwarding]
        [--enable-logging] [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-alternative-name-servers=[NAME_SERVERS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns policies delete

```text
NAME
    gcloud alpha dns policies delete - deletes a Cloud DNS policy

SYNOPSIS
    gcloud alpha dns policies delete POLICY [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns policies describe

```text
NAME
    gcloud alpha dns policies describe - describes a Cloud DNS policy

SYNOPSIS
    gcloud alpha dns policies describe POLICY [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns policies list

```text
NAME
    gcloud alpha dns policies list - view the list of all your Cloud DNS
        policies

SYNOPSIS
    gcloud alpha dns policies list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dns policies update

```text
NAME
    gcloud alpha dns policies update - update an existing Cloud DNS policy

SYNOPSIS
    gcloud alpha dns policies update POLICY
        [--alternative-name-servers=[NAME_SERVERS,...]]
        [--description=DESCRIPTION] [--[no-]enable-dns64-all-queries]
        [--enable-inbound-forwarding] [--enable-logging]
        [--networks=[NETWORKS,...]]
        [--outbound-endpoints=[OUTBOUND_ENDPOINTS,...]]
        [--private-alternative-name-servers=[NAME_SERVERS,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud dns policies create` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud dns policies create` | `--description=DESCRIPTION` | REQUIRED FLAGS | A description of the policy. |
| `gcloud dns policies create` | `--networks=[NETWORKS,...]` | REQUIRED FLAGS | The comma separated list of network names to associate with the policy. |
| `gcloud dns policies create` | `--alternative-name-servers=[NAME_SERVERS,...]` | OPTIONAL FLAGS | List of alternative name servers to forward to. |
| `gcloud dns policies create` | `--enable-dns64-all-queries` | OPTIONAL FLAGS | Specifies whether to allow networks bound to this policy to use DNS64 for IPv6-only VM instances. |
| `gcloud dns policies create` | `--enable-inbound-forwarding` | OPTIONAL FLAGS | Specifies whether to allow networks bound to this policy to receive DNS queries sent by VMs or applications over VPN connections. |
| `gcloud dns policies create` | `--enable-logging` | OPTIONAL FLAGS | Specifies whether to enable query logging. |
| `gcloud dns policies create` | `--private-alternative-name-servers=[NAME_SERVERS,...]` | OPTIONAL FLAGS | List of alternative name servers to forward to. |
| `gcloud dns policies delete` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud dns policies describe` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud dns policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud dns policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud dns policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud dns policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud dns policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud dns policies update` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud dns policies update` | `--alternative-name-servers=[NAME_SERVERS,...]` | FLAGS | List of alternative name servers to forward to. |
| `gcloud dns policies update` | `--description=DESCRIPTION` | FLAGS | A description of the policy. |
| `gcloud dns policies update` | `--[no-]enable-dns64-all-queries` | FLAGS | Specifies whether to allow networks bound to this policy to use DNS64 for IPv6-only VM instances. |
| `gcloud dns policies update` | `--enable-inbound-forwarding` | FLAGS | Specifies whether to allow networks bound to this policy to receive DNS queries sent by VMs or applications over VPN connections. |
| `gcloud dns policies update` | `--enable-logging` | FLAGS | Specifies whether to enable query logging. |
| `gcloud dns policies update` | `--networks=[NETWORKS,...]` | FLAGS | The comma separated list of network names to associate with the policy. |
| `gcloud dns policies update` | `--private-alternative-name-servers=[NAME_SERVERS,...]` | FLAGS | List of alternative name servers to forward to. |
| `gcloud alpha dns policies config export` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha dns policies config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha dns policies config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha dns policies config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `export` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dns/policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

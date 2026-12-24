---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-edge-security-services
---

# gcloud compute network-edge-security-services

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute network-edge-security-services create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-edge-security-services create - create a Compute
        Engine network edge security service

SYNOPSIS
    gcloud compute network-edge-security-services create NAME
        [--description=DESCRIPTION] [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-edge-security-services create is used to create
    network edge security services.

EXAMPLES
    To create a network edge security service with the name 'NAME_ID' in
    region 'us-central1', run:

        $ gcloud compute network-edge-security-services create NAME_ID \
            --region=us-central1 \
            --project=PROJECT_ID

    To create a network edge security service with the name 'NAME_ID' with
    security policy 'my-policy' attached in region 'us-central1', run:

        $ gcloud compute network-edge-security-services create NAME_ID \
            --security-policy=my-policy --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network edge security service to create.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the network edge security service.

     --region=REGION
        Region of the network edge security service to create. Overrides the
        default compute/region property value for this command invocation.

     --security-policy=SECURITY_POLICY
        Name or URI of an existing Google Cloud Armor security policy to
        associate with this network edge security service. This value must be
        provided as a standard string referencing the policy resource, rather
        than a complex configuration file or inline policy definition.

     --security-policy-region=SECURITY_POLICY_REGION
        Google Cloud region of the security policy to operate on, formatted as
        a plain string (for example, us-central1). This value overrides the
        default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-edge-security-services create

        $ gcloud beta compute network-edge-security-services create
```

### gcloud compute network-edge-security-services delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-edge-security-services delete - delete network edge
        security services

SYNOPSIS
    gcloud compute network-edge-security-services delete NAME [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-edge-security-services delete deletes Compute Engine
    network edge security services.

EXAMPLES
    To delete a network edge security service with the name 'NAME_ID' in
    region 'us-central1', run:

        $ gcloud compute network-edge-security-services delete NAME_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network edge security service to delete.

FLAGS
     --region=REGION
        Region of the network edge security service to delete. Overrides the
        default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-edge-security-services delete

        $ gcloud beta compute network-edge-security-services delete
```

### gcloud compute network-edge-security-services describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-edge-security-services describe - describe a Compute
        Engine network edge security service

SYNOPSIS
    gcloud compute network-edge-security-services describe NAME
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-edge-security-services describe displays all data
    associated with a Compute Engine network edge security service in a
    project.

EXAMPLES
    To describe a network edge security service with the name 'NAME_ID' in
    region 'us-central1', run:

        $ gcloud compute network-edge-security-services describe \
            NAME_ID --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network edge security service to describe.

FLAGS
     --region=REGION
        Region of the network edge security service to describe. Overrides the
        default compute/region property value for this command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-edge-security-services describe

        $ gcloud beta compute network-edge-security-services describe
```

### gcloud compute network-edge-security-services list

```text
NAME
    gcloud compute network-edge-security-services list - list Google Compute
        Engine network edge security services

SYNOPSIS
    gcloud compute network-edge-security-services list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-edge-security-services list displays all Google
    Compute Engine network edge security services in a project.

    By default, network edge security services from all regions are listed. The
    results can be narrowed down using a filter: --filter="region:( REGION ...
    )".

EXAMPLES
    To list all network edge security services in a project in table form, run:

        $ gcloud compute network-edge-security-services list

    To list the URIs of all network edge security services in a project, run:

        $ gcloud compute network-edge-security-services list --uri

    To list all network edge security services in the us-central1 and
    europe-west1 regions, run:

        $ gcloud compute network-edge-security-services list \
            --filter="region:( us-central1 europe-west1 )"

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

        $ gcloud alpha compute network-edge-security-services list

        $ gcloud beta compute network-edge-security-services list
```

### gcloud compute network-edge-security-services update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`NAME_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute network-edge-security-services update - update a network
        edge security service

SYNOPSIS
    gcloud compute network-edge-security-services update NAME
        [--description=DESCRIPTION] [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute network-edge-security-services update is used to update
    network edge security services.

EXAMPLES
    To attach a new security policy 'my-policy' to a network edge security
    service with the name 'NAME_ID' in region 'us-central1', run:

        $ gcloud compute network-edge-security-services update NAME_ID \
            --security-policy=my-policy --region=us-central1 \
            --project=PROJECT_ID

    To remove the security policy attached to a network edge security service
    with the name 'NAME_ID' in region 'us-central1', run:

        $ gcloud compute network-edge-security-services update NAME_ID \
            --security-policy="" --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the network edge security service to update.

FLAGS
     --description=DESCRIPTION
        An optional, textual description for the network edge security service.

     --region=REGION
        Region of the network edge security service to update. Overrides the
        default compute/region property value for this command invocation.

     --security-policy=SECURITY_POLICY
        Name or URI of the security policy to attach to this network edge
        security service. This value is provided as a simple text string
        representing the name or URI of the existing policy. To remove the
        currently attached policy from the network edge security service, set
        the flag value to an empty string ("").

     --security-policy-region=SECURITY_POLICY_REGION
        Google Cloud region of the security policy to operate on, formatted as
        a standard geographic region string (for example, us-central1). This
        value explicitly overrides the default compute/region property value
        for this specific command invocation.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute network-edge-security-services update

        $ gcloud beta compute network-edge-security-services update
```

### gcloud beta compute network-edge-security-services create

```text
NAME
    gcloud beta compute network-edge-security-services create - create a
        Compute Engine network edge security service

SYNOPSIS
    gcloud beta compute network-edge-security-services create NAME
        [--description=DESCRIPTION] [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-edge-security-services delete

```text
NAME
    gcloud beta compute network-edge-security-services delete - delete network
        edge security services

SYNOPSIS
    gcloud beta compute network-edge-security-services delete NAME
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-edge-security-services describe

```text
NAME
    gcloud beta compute network-edge-security-services describe - describe a
        Compute Engine network edge security service

SYNOPSIS
    gcloud beta compute network-edge-security-services describe NAME
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-edge-security-services list

```text
NAME
    gcloud beta compute network-edge-security-services list - list Google
        Compute Engine network edge security services

SYNOPSIS
    gcloud beta compute network-edge-security-services list
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute network-edge-security-services update

```text
NAME
    gcloud beta compute network-edge-security-services update - update a
        network edge security service

SYNOPSIS
    gcloud beta compute network-edge-security-services update NAME
        [--description=DESCRIPTION] [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-edge-security-services create

```text
NAME
    gcloud alpha compute network-edge-security-services create - create a
        Compute Engine network edge security service

SYNOPSIS
    gcloud alpha compute network-edge-security-services create NAME
        [--description=DESCRIPTION] [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-edge-security-services delete

```text
NAME
    gcloud alpha compute network-edge-security-services delete - delete network
        edge security services

SYNOPSIS
    gcloud alpha compute network-edge-security-services delete NAME
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-edge-security-services describe

```text
NAME
    gcloud alpha compute network-edge-security-services describe - describe a
        Compute Engine network edge security service

SYNOPSIS
    gcloud alpha compute network-edge-security-services describe NAME
        [--region=REGION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-edge-security-services list

```text
NAME
    gcloud alpha compute network-edge-security-services list - list Google
        Compute Engine network edge security services

SYNOPSIS
    gcloud alpha compute network-edge-security-services list
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute network-edge-security-services update

```text
NAME
    gcloud alpha compute network-edge-security-services update - update a
        network edge security service

SYNOPSIS
    gcloud alpha compute network-edge-security-services update NAME
        [--description=DESCRIPTION] [--region=REGION]
        [--security-policy=SECURITY_POLICY]
        [--security-policy-region=SECURITY_POLICY_REGION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute network-edge-security-services create` | `NAME` | POSITIONAL ARGUMENTS | Name of the network edge security service to create. |
| `gcloud compute network-edge-security-services create` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the network edge security service. |
| `gcloud compute network-edge-security-services create` | `--region=REGION` | FLAGS | Region of the network edge security service to create. |
| `gcloud compute network-edge-security-services create` | `--security-policy=SECURITY_POLICY` | FLAGS | Name or URI of an existing Google Cloud Armor security policy to associate with this network edge security service. |
| `gcloud compute network-edge-security-services create` | `--security-policy-region=SECURITY_POLICY_REGION` | FLAGS | Google Cloud region of the security policy to operate on, formatted as a plain string (for example, us-central1). |
| `gcloud compute network-edge-security-services delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the network edge security service to delete. |
| `gcloud compute network-edge-security-services delete` | `--region=REGION` | FLAGS | Region of the network edge security service to delete. |
| `gcloud compute network-edge-security-services describe` | `NAME` | POSITIONAL ARGUMENTS | Name of the network edge security service to describe. |
| `gcloud compute network-edge-security-services describe` | `--region=REGION` | FLAGS | Region of the network edge security service to describe. |
| `gcloud compute network-edge-security-services list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute network-edge-security-services list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute network-edge-security-services list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute network-edge-security-services list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute network-edge-security-services list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud compute network-edge-security-services update` | `NAME` | POSITIONAL ARGUMENTS | Name of the network edge security service to update. |
| `gcloud compute network-edge-security-services update` | `--description=DESCRIPTION` | FLAGS | An optional, textual description for the network edge security service. |
| `gcloud compute network-edge-security-services update` | `--region=REGION` | FLAGS | Region of the network edge security service to update. |
| `gcloud compute network-edge-security-services update` | `--security-policy=SECURITY_POLICY` | FLAGS | Name or URI of the security policy to attach to this network edge security service. |
| `gcloud compute network-edge-security-services update` | `--security-policy-region=SECURITY_POLICY_REGION` | FLAGS | Google Cloud region of the security policy to operate on, formatted as a standard geographic region string (for example, us-central1). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; the name that a `create` example gives to the new resource is also written as a placeholder) are written as placeholders (`NAME_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/network-edge-security-services (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

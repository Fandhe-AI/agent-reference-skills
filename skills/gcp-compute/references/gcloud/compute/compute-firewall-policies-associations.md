---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/associations
---

# gcloud compute firewall-policies associations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute firewall-policies associations create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`FIREWALL_POLICY_ID`, `FOLDER_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies associations create - create a new
        association between a firewall policy and an organization or folder
        resource

SYNOPSIS
    gcloud compute firewall-policies associations create
        --firewall-policy=FIREWALL_POLICY [--folder=FOLDER] [--name=NAME]
        [--organization=ORGANIZATION] [--replace-association-on-target]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies associations create is used to create
    organization firewall policy associations. An organization firewall policy
    is a set of rules that controls access to various resources.

EXAMPLES
    To associate an organization firewall policy under folder with ID
    ``FIREWALL_POLICY_ID" to folder ``FOLDER_ID", run:

        $ gcloud compute firewall-policies associations create \
            --firewall-policy=FIREWALL_POLICY_ID --folder=FOLDER_ID

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Unique security policy ID or short name of the hierarchical firewall
        policy to associate with the target resource. This value must be
        formatted either as a numeric string or a valid resource name,
        corresponding to an existing, active firewall policy within the
        organization or folder.

OPTIONAL FLAGS
     --folder=FOLDER
        ID of the folder with which the association is created.

     --name=NAME
        Name to identify this association. If unspecified, the name will be set
        to "organization-{ORGANIZATION_ID}" or "folder-{FOLDER_ID}".

     --organization=ORGANIZATION
        ID of the organization in which the firewall policy is to be
        associated. Must be set if FIREWALL_POLICY is short name.

     --replace-association-on-target
        By default, if you attempt to insert an association to an organization
        or folder resource that is already associated with a firewall policy
        the method will fail. If this is set, the existing association will be
        deleted at the same time that the new association is created.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies associations create

        $ gcloud beta compute firewall-policies associations create
```

### gcloud compute firewall-policies associations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FIREWALL_POLICY_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute firewall-policies associations delete - delete a Compute
        Engine organization firewall policy association

SYNOPSIS
    gcloud compute firewall-policies associations delete NAME
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies associations delete is used to delete
    organization firewall policy association.

EXAMPLES
    To delete an association with name ``example-association" of an
    organization firewall policy with ID ``FIREWALL_POLICY_ID", run:

        $ gcloud compute firewall-policies associations delete \
            example-association --firewall-policy=FIREWALL_POLICY_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the association to delete.

REQUIRED FLAGS
     --firewall-policy=FIREWALL_POLICY
        Short name or numeric ID of the firewall policy that contains the
        association targeted for deletion. Acceptable formats include a
        user-defined string representing the policy's short name (for example,
        my-policy) or a numeric string representing its globally unique ID (for
        example, 123456789).

OPTIONAL FLAGS
     --organization=ORGANIZATION
        ID of the organization in which the firewall policy is to be detached.
        Must be set if FIREWALL_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute firewall-policies associations delete

        $ gcloud beta compute firewall-policies associations delete
```

### gcloud compute firewall-policies associations list

```text
NAME
    gcloud compute firewall-policies associations list - list the associations
        of an organization or folder resource

SYNOPSIS
    gcloud compute firewall-policies associations list
        (--folder=FOLDER | --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute firewall-policies associations list is used to list the
    associations of an organization or folder resource.

EXAMPLES
    To list the associations of the folder with ID ``987654321", run:

        $ gcloud compute firewall-policies associations list \
            --folder=987654321

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER
          ID of the folder with which the association is listed.

       --organization=ORGANIZATION
          ID of the organization with which the association is listed.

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

        $ gcloud alpha compute firewall-policies associations list

        $ gcloud beta compute firewall-policies associations list
```

### gcloud beta compute firewall-policies associations create

```text
NAME
    gcloud beta compute firewall-policies associations create - create a new
        association between a firewall policy and an organization or folder
        resource

SYNOPSIS
    gcloud beta compute firewall-policies associations create
        --firewall-policy=FIREWALL_POLICY [--folder=FOLDER] [--name=NAME]
        [--organization=ORGANIZATION] [--replace-association-on-target]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute firewall-policies associations delete

```text
NAME
    gcloud beta compute firewall-policies associations delete - delete a
        Compute Engine organization firewall policy association

SYNOPSIS
    gcloud beta compute firewall-policies associations delete NAME
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute firewall-policies associations list

```text
NAME
    gcloud beta compute firewall-policies associations list - list the
        associations of an organization or folder resource

SYNOPSIS
    gcloud beta compute firewall-policies associations list
        (--folder=FOLDER | --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies associations create

```text
NAME
    gcloud alpha compute firewall-policies associations create - create a new
        association between a firewall policy and an organization or folder
        resource

SYNOPSIS
    gcloud alpha compute firewall-policies associations create
        --firewall-policy=FIREWALL_POLICY [--folder=FOLDER] [--name=NAME]
        [--organization=ORGANIZATION] [--replace-association-on-target]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies associations delete

```text
NAME
    gcloud alpha compute firewall-policies associations delete - delete a
        Compute Engine organization firewall policy association

SYNOPSIS
    gcloud alpha compute firewall-policies associations delete NAME
        --firewall-policy=FIREWALL_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute firewall-policies associations list

```text
NAME
    gcloud alpha compute firewall-policies associations list - list the
        associations of an organization or folder resource

SYNOPSIS
    gcloud alpha compute firewall-policies associations list
        (--folder=FOLDER | --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute firewall-policies associations create` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Unique security policy ID or short name of the hierarchical firewall policy to associate with the target resource. |
| `gcloud compute firewall-policies associations create` | `--folder=FOLDER` | OPTIONAL FLAGS | ID of the folder with which the association is created. |
| `gcloud compute firewall-policies associations create` | `--name=NAME` | OPTIONAL FLAGS | Name to identify this association. |
| `gcloud compute firewall-policies associations create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | ID of the organization in which the firewall policy is to be associated. |
| `gcloud compute firewall-policies associations create` | `--replace-association-on-target` | OPTIONAL FLAGS | By default, if you attempt to insert an association to an organization or folder resource that is already associated with a firewall policy the method will fail. |
| `gcloud compute firewall-policies associations delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the association to delete. |
| `gcloud compute firewall-policies associations delete` | `--firewall-policy=FIREWALL_POLICY` | REQUIRED FLAGS | Short name or numeric ID of the firewall policy that contains the association targeted for deletion. |
| `gcloud compute firewall-policies associations delete` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | ID of the organization in which the firewall policy is to be detached. |
| `gcloud compute firewall-policies associations list` | `--folder=FOLDER` | REQUIRED FLAGS | ID of the folder with which the association is listed. |
| `gcloud compute firewall-policies associations list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | ID of the organization with which the association is listed. |
| `gcloud compute firewall-policies associations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute firewall-policies associations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute firewall-policies associations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute firewall-policies associations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute firewall-policies associations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FIREWALL_POLICY_ID`, `FOLDER_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-policies/associations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

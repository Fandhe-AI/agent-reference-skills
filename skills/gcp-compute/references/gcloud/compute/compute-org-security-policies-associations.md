---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/associations
---

# gcloud compute org-security-policies associations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute org-security-policies associations create

Adapted (not in the official docs): in this help text, the `create` example names the existing resources with placeholders (`FOLDER_ID`, `SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies associations create - create a new
        association between a security policy and an organization or folder
        resource

SYNOPSIS
    gcloud compute org-security-policies associations create
        --security-policy=SECURITY_POLICY
        [--excluded-folders=[EXCLUDED_FOLDERS,...]]
        [--excluded-projects=[EXCLUDED_PROJECTS,...]] [--name=NAME]
        [--organization=ORGANIZATION] [--replace-association-on-target]
        [--folder=FOLDER | --project-number=PROJECT_NUMBER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies associations create is used to create
    organization security policy associations. An organization security policy
    is a set of rules that controls access to various resources.

    This command has billing implications. Projects in the hierarchy with
    effective hierarchical security policies will be automatically enrolled
    into Cloud Armor Enterprise if not already enrolled.

EXAMPLES
    To associate an organization security policy under folder with ID SECURITY_POLICY_ID
    to folder FOLDER_ID, run:

        $ gcloud compute org-security-policies associations create \
            --security-policy=SECURITY_POLICY_ID --folder=FOLDER_ID

REQUIRED FLAGS
     --security-policy=SECURITY_POLICY
        Unique numeric ID or short name of the organization security policy to
        associate with the target resource. This value must reference an
        existing organization security policy using either its numeric ID (for
        example, 1234567890) or its short name (if --organization is also
        specified). The specified policy provides the security rules evaluated
        for the associated organization, folder, or project.

OPTIONAL FLAGS
     --excluded-folders=[EXCLUDED_FOLDERS,...]
        List of folders to exclude from the application of this security
        policy. Folders should be specified in the form "folders/123".

     --excluded-projects=[EXCLUDED_PROJECTS,...]
        List of projects to exclude from the application of this security
        policy. Projects should be specified in the form "projects/123".

     --name=NAME
        Name to identify this association. If unspecified, the name will be set
        to "organization-{ORGANIZATION_ID}" or "folder-{FOLDER_ID}".

     --organization=ORGANIZATION
        ID of the organization to associate the security policy with. Must be
        set if SECURITY_POLICY is short name.

     --replace-association-on-target
        By default, if you attempt to insert an association to an organization
        or folder resource that is already associated with a security policy
        the method will fail. If this is set, the existing association will be
        deleted at the same time that the new association is created.

     At most one of these can be specified:

       --folder=FOLDER
          ID of the folder to associate the security policy with.

       --project-number=PROJECT_NUMBER
          Project number to associate the security policy with.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies associations create

        $ gcloud beta compute org-security-policies associations create
```

### gcloud compute org-security-policies associations delete

Adapted (not in the official docs): in this help text, the `delete` example names the existing resources with placeholders (`SECURITY_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute org-security-policies associations delete - delete a Compute
        Engine organization security policy association

SYNOPSIS
    gcloud compute org-security-policies associations delete NAME
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies associations delete is used to delete
    organization security policy association.

EXAMPLES
    To delete an association with name example-association of an organization
    security policy with ID SECURITY_POLICY_ID, run:

        $ gcloud compute org-security-policies associations delete \
            example-association --security-policy=SECURITY_POLICY_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the association to delete.

REQUIRED FLAGS
     --security-policy=SECURITY_POLICY
        Short name or numeric identifier of the organization security policy
        containing the association to delete. This must be provided as a simple
        string representing the assigned short name (for example,
        my-org-policy, which requires --organization) or the unique numeric
        policy ID (for example, 123456789).

OPTIONAL FLAGS
     --organization=ORGANIZATION
        ID of the organization in which the security policy is to be detached.
        Must be set if SECURITY_POLICY is short name.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute org-security-policies associations delete

        $ gcloud beta compute org-security-policies associations delete
```

### gcloud compute org-security-policies associations list

```text
NAME
    gcloud compute org-security-policies associations list - list the
        associations of an organization or folder resource

SYNOPSIS
    gcloud compute org-security-policies associations list
        (--folder=FOLDER | --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute org-security-policies associations list is used to list the
    associations of an organization or folder resource.

EXAMPLES
    To list the associations of the folder with ID 987654321, run:

        $ gcloud compute org-security-policies associations list \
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

        $ gcloud alpha compute org-security-policies associations list

        $ gcloud beta compute org-security-policies associations list
```

### gcloud beta compute org-security-policies associations create

```text
NAME
    gcloud beta compute org-security-policies associations create - create a
        new association between a security policy and an organization or folder
        resource

SYNOPSIS
    gcloud beta compute org-security-policies associations create
        --security-policy=SECURITY_POLICY
        [--excluded-folders=[EXCLUDED_FOLDERS,...]]
        [--excluded-projects=[EXCLUDED_PROJECTS,...]] [--name=NAME]
        [--organization=ORGANIZATION] [--replace-association-on-target]
        [--folder=FOLDER | --project-number=PROJECT_NUMBER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute org-security-policies associations delete

```text
NAME
    gcloud beta compute org-security-policies associations delete - delete a
        Compute Engine organization security policy association

SYNOPSIS
    gcloud beta compute org-security-policies associations delete NAME
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta compute org-security-policies associations list

```text
NAME
    gcloud beta compute org-security-policies associations list - list the
        associations of an organization or folder resource

SYNOPSIS
    gcloud beta compute org-security-policies associations list
        (--folder=FOLDER | --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies associations create

```text
NAME
    gcloud alpha compute org-security-policies associations create - create a
        new association between a security policy and an organization or folder
        resource

SYNOPSIS
    gcloud alpha compute org-security-policies associations create
        --security-policy=SECURITY_POLICY
        [--excluded-folders=[EXCLUDED_FOLDERS,...]]
        [--excluded-projects=[EXCLUDED_PROJECTS,...]] [--name=NAME]
        [--organization=ORGANIZATION] [--replace-association-on-target]
        [--folder=FOLDER | --project-number=PROJECT_NUMBER]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies associations delete

```text
NAME
    gcloud alpha compute org-security-policies associations delete - delete a
        Compute Engine organization security policy association

SYNOPSIS
    gcloud alpha compute org-security-policies associations delete NAME
        --security-policy=SECURITY_POLICY [--organization=ORGANIZATION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute org-security-policies associations list

```text
NAME
    gcloud alpha compute org-security-policies associations list - list the
        associations of an organization or folder resource

SYNOPSIS
    gcloud alpha compute org-security-policies associations list
        (--folder=FOLDER | --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute org-security-policies associations create` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Unique numeric ID or short name of the organization security policy to associate with the target resource. |
| `gcloud compute org-security-policies associations create` | `--excluded-folders=[EXCLUDED_FOLDERS,...]` | OPTIONAL FLAGS | List of folders to exclude from the application of this security policy. |
| `gcloud compute org-security-policies associations create` | `--excluded-projects=[EXCLUDED_PROJECTS,...]` | OPTIONAL FLAGS | List of projects to exclude from the application of this security policy. |
| `gcloud compute org-security-policies associations create` | `--name=NAME` | OPTIONAL FLAGS | Name to identify this association. |
| `gcloud compute org-security-policies associations create` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | ID of the organization to associate the security policy with. |
| `gcloud compute org-security-policies associations create` | `--replace-association-on-target` | OPTIONAL FLAGS | By default, if you attempt to insert an association to an organization or folder resource that is already associated with a security policy the method will fail. |
| `gcloud compute org-security-policies associations create` | `--folder=FOLDER` | OPTIONAL FLAGS | ID of the folder to associate the security policy with. |
| `gcloud compute org-security-policies associations create` | `--project-number=PROJECT_NUMBER` | OPTIONAL FLAGS | Project number to associate the security policy with. |
| `gcloud compute org-security-policies associations delete` | `NAME` | POSITIONAL ARGUMENTS | Name of the association to delete. |
| `gcloud compute org-security-policies associations delete` | `--security-policy=SECURITY_POLICY` | REQUIRED FLAGS | Short name or numeric identifier of the organization security policy containing the association to delete. |
| `gcloud compute org-security-policies associations delete` | `--organization=ORGANIZATION` | OPTIONAL FLAGS | ID of the organization in which the security policy is to be detached. |
| `gcloud compute org-security-policies associations list` | `--folder=FOLDER` | REQUIRED FLAGS | ID of the folder with which the association is listed. |
| `gcloud compute org-security-policies associations list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | ID of the organization with which the association is listed. |
| `gcloud compute org-security-policies associations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud compute org-security-policies associations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud compute org-security-policies associations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud compute org-security-policies associations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud compute org-security-policies associations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` and `delete` examples in `gcloud help` name existing resources with fixed IDs, so a copied command could act on a same-named resource. These commands are scoped by the policy ID or `--organization`, not by `--project`, so no `--project` is added. Replace the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same ID and organization as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) are written as placeholders (`FOLDER_ID`, `SECURITY_POLICY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/org-security-policies/associations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

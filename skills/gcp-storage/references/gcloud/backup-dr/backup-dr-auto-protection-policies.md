---
source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/auto-protection-policies
---

# gcloud backup-dr auto-protection-policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud backup-dr auto-protection-policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`BACKUP_PLAN_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr auto-protection-policies create - create a Backup and DR
        AutoProtectionPolicy

SYNOPSIS
    gcloud backup-dr auto-protection-policies create
        (AUTO_PROTECTION_POLICY : --location=LOCATION)
        --backup-plan-details=[backup-plan=BACKUP-PLAN],
          [resource-type=RESOURCE-TYPE] --criteria=key=KEY,values=VALUES
        [--async] [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Backup and DR AutoProtectionPolicy.

EXAMPLES
    To create an AutoProtectionPolicy 'my-policy' in 'us-central1' with a
    criteria label, run:

        # gcloud-disable-gdu-domain
        $ gcloud backup-dr auto-protection-policies create my-policy \
            --location=us-central1 --criteria=key=environment,values=prod \
            --description="My Policy" \
            --backup-plan-details="resource-type=compute.googleapis.com/Instance,backup-plan=projects/PROJECT_ID/locations/us-central1/backupPlans/BACKUP_PLAN_ID" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutoProtectionPolicy resource - Name of the AutoProtectionPolicy to
     create. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument auto_protection_policy on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTO_PROTECTION_POLICY
          ID of the AutoProtectionPolicy or fully qualified identifier for the
          AutoProtectionPolicy.

          To set the name attribute:
          + provide the argument auto_protection_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the AutoProtectionPolicy.

          To set the location attribute:
          + provide the argument auto_protection_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --backup-plan-details=[backup-plan=BACKUP-PLAN],[resource-type=RESOURCE-TYPE]
        Backup plan details in format resource-type=VALUE,backup-plan=VALUE.
        This flag can be repeated to specify multiple backup plans.

     --criteria=key=KEY,values=VALUES
        Criteria of the policy in format key=KEY,values=VALUE.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --description=DESCRIPTION
        Description for the policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Create a Backup and DR AutoProtectionPolicy.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr auto-protection-policies create

        $ gcloud beta backup-dr auto-protection-policies create
```

### gcloud backup-dr auto-protection-policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTO_PROTECTION_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr auto-protection-policies delete - delete a Backup and DR
        AutoProtectionPolicy

SYNOPSIS
    gcloud backup-dr auto-protection-policies delete
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a Backup and DR AutoProtectionPolicy.

EXAMPLES
    To delete an AutoProtectionPolicy 'AUTO_PROTECTION_POLICY_ID' in 'us-central1', run:

        $ gcloud backup-dr auto-protection-policies delete AUTO_PROTECTION_POLICY_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Auto protection policy resource - Name of the AutoProtectionPolicy to
     delete. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument auto_protection_policy on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTO_PROTECTION_POLICY
          ID of the auto_protection_policy or fully qualified identifier for
          the auto_protection_policy.

          To set the auto_protection_policy attribute:
          + provide the argument auto_protection_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument auto_protection_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr auto-protection-policies delete

        $ gcloud beta backup-dr auto-protection-policies delete
```

### gcloud backup-dr auto-protection-policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTO_PROTECTION_POLICY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr auto-protection-policies describe - describe a Backup and
        DR AutoProtectionPolicy

SYNOPSIS
    gcloud backup-dr auto-protection-policies describe
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Backup and DR AutoProtectionPolicy.

EXAMPLES
    To describe an AutoProtectionPolicy 'AUTO_PROTECTION_POLICY_ID' in 'us-central1', run:

        $ gcloud backup-dr auto-protection-policies describe AUTO_PROTECTION_POLICY_ID \
            --location=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Auto protection policy resource - Name of the AutoProtectionPolicy to
     describe. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument auto_protection_policy on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTO_PROTECTION_POLICY
          ID of the auto_protection_policy or fully qualified identifier for
          the auto_protection_policy.

          To set the auto_protection_policy attribute:
          + provide the argument auto_protection_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the resource.

          To set the location attribute:
          + provide the argument auto_protection_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr auto-protection-policies describe

        $ gcloud beta backup-dr auto-protection-policies describe
```

### gcloud backup-dr auto-protection-policies list

```text
NAME
    gcloud backup-dr auto-protection-policies list - list Backup and DR
        AutoProtectionPolicies

SYNOPSIS
    gcloud backup-dr auto-protection-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List Backup and DR AutoProtectionPolicies.

EXAMPLES
    To list Backup and DR AutoProtectionPolicies across all locations, run:

        $ gcloud backup-dr auto-protection-policies list

    To list Backup and DR AutoProtectionPolicies strictly in 'us-central1',
    run:

        $ gcloud backup-dr auto-protection-policies list \
            --location=us-central1

FLAGS
     Location resource - The location to list AutoProtectionPolicies. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * default is all locations with a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     --location=LOCATION
        ID of the location or fully qualified identifier for the location.

        To set the location attribute:
        * provide the argument --location on the command line;
        * default is all locations .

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

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the backupdr/v1 API. The full documentation for this API
    can be found at: https://cloud.google.com/backup-disaster-recovery

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr auto-protection-policies list

        $ gcloud beta backup-dr auto-protection-policies list
```

### gcloud backup-dr auto-protection-policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`AUTO_PROTECTION_POLICY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud backup-dr auto-protection-policies update - update a Backup and DR
        AutoProtectionPolicy

SYNOPSIS
    gcloud backup-dr auto-protection-policies update
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [--async]
        [--backup-plan-details=[backup-plan=BACKUP-PLAN],
          [resource-type=RESOURCE-TYPE]] [--criteria=key=KEY,values=VALUES]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a Backup and DR AutoProtectionPolicy.

EXAMPLES
    To update the description of an AutoProtectionPolicy 'AUTO_PROTECTION_POLICY_ID' in
    'us-central1', run:

        $ gcloud backup-dr auto-protection-policies update AUTO_PROTECTION_POLICY_ID \
            --location=us-central1 --description="Updated Policy" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AutoProtectionPolicy resource - Name of the AutoProtectionPolicy to
     update. The arguments in this group can be used to specify the attributes
     of this resource. (NOTE) Some attributes are not given arguments in this
     group but can be set in other ways.

     To set the project attribute:
      * provide the argument auto_protection_policy on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTO_PROTECTION_POLICY
          ID of the AutoProtectionPolicy or fully qualified identifier for the
          AutoProtectionPolicy.

          To set the name attribute:
          + provide the argument auto_protection_policy on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location of the AutoProtectionPolicy.

          To set the location attribute:
          + provide the argument auto_protection_policy on the command line
            with a fully specified name;
          + provide the argument --location on the command line.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete. The default is True. Enabled by default, use --no-async to
        disable.

     --backup-plan-details=[backup-plan=BACKUP-PLAN],[resource-type=RESOURCE-TYPE]
        Backup plan details in format resource-type=VALUE,backup-plan=VALUE.

     --criteria=key=KEY,values=VALUES
        Criteria of the policy in format key=KEY,values=VALUE.

     --description=DESCRIPTION
        Description for the policy.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

BRIEF
    Update a Backup and DR AutoProtectionPolicy.

NOTES
    These variants are also available:

        $ gcloud alpha backup-dr auto-protection-policies update

        $ gcloud beta backup-dr auto-protection-policies update
```

### gcloud beta backup-dr auto-protection-policies create

```text
NAME
    gcloud beta backup-dr auto-protection-policies create - create a Backup and
        DR AutoProtectionPolicy

SYNOPSIS
    gcloud beta backup-dr auto-protection-policies create
        (AUTO_PROTECTION_POLICY : --location=LOCATION)
        --backup-plan-details=[backup-plan=BACKUP-PLAN],
          [resource-type=RESOURCE-TYPE] --criteria=key=KEY,values=VALUES
        [--async] [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr auto-protection-policies delete

```text
NAME
    gcloud beta backup-dr auto-protection-policies delete - delete a Backup and
        DR AutoProtectionPolicy

SYNOPSIS
    gcloud beta backup-dr auto-protection-policies delete
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr auto-protection-policies describe

```text
NAME
    gcloud beta backup-dr auto-protection-policies describe - describe a Backup
        and DR AutoProtectionPolicy

SYNOPSIS
    gcloud beta backup-dr auto-protection-policies describe
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr auto-protection-policies list

```text
NAME
    gcloud beta backup-dr auto-protection-policies list - list Backup and DR
        AutoProtectionPolicies

SYNOPSIS
    gcloud beta backup-dr auto-protection-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta backup-dr auto-protection-policies update

```text
NAME
    gcloud beta backup-dr auto-protection-policies update - update a Backup and
        DR AutoProtectionPolicy

SYNOPSIS
    gcloud beta backup-dr auto-protection-policies update
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [--async]
        [--backup-plan-details=[backup-plan=BACKUP-PLAN],
          [resource-type=RESOURCE-TYPE]] [--criteria=key=KEY,values=VALUES]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr auto-protection-policies create

```text
NAME
    gcloud alpha backup-dr auto-protection-policies create - create a Backup
        and DR AutoProtectionPolicy

SYNOPSIS
    gcloud alpha backup-dr auto-protection-policies create
        (AUTO_PROTECTION_POLICY : --location=LOCATION)
        --backup-plan-details=[backup-plan=BACKUP-PLAN],
          [resource-type=RESOURCE-TYPE] --criteria=key=KEY,values=VALUES
        [--async] [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr auto-protection-policies delete

```text
NAME
    gcloud alpha backup-dr auto-protection-policies delete - delete a Backup
        and DR AutoProtectionPolicy

SYNOPSIS
    gcloud alpha backup-dr auto-protection-policies delete
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr auto-protection-policies describe

```text
NAME
    gcloud alpha backup-dr auto-protection-policies describe - describe a
        Backup and DR AutoProtectionPolicy

SYNOPSIS
    gcloud alpha backup-dr auto-protection-policies describe
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr auto-protection-policies list

```text
NAME
    gcloud alpha backup-dr auto-protection-policies list - list Backup and DR
        AutoProtectionPolicies

SYNOPSIS
    gcloud alpha backup-dr auto-protection-policies list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha backup-dr auto-protection-policies update

```text
NAME
    gcloud alpha backup-dr auto-protection-policies update - update a Backup
        and DR AutoProtectionPolicy

SYNOPSIS
    gcloud alpha backup-dr auto-protection-policies update
        (AUTO_PROTECTION_POLICY : --location=LOCATION) [--async]
        [--backup-plan-details=[backup-plan=BACKUP-PLAN],
          [resource-type=RESOURCE-TYPE]] [--criteria=key=KEY,values=VALUES]
        [--description=DESCRIPTION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud backup-dr auto-protection-policies create` | `AUTO_PROTECTION_POLICY` | POSITIONAL ARGUMENTS | ID of the AutoProtectionPolicy or fully qualified identifier for the AutoProtectionPolicy. |
| `gcloud backup-dr auto-protection-policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the AutoProtectionPolicy. |
| `gcloud backup-dr auto-protection-policies create` | `--backup-plan-details=[backup-plan=BACKUP-PLAN],[resource-type=RESOURCE-TYPE]` | REQUIRED FLAGS | Backup plan details in format resource-type=VALUE,backup-plan=VALUE. |
| `gcloud backup-dr auto-protection-policies create` | `--criteria=key=KEY,values=VALUES` | REQUIRED FLAGS | Criteria of the policy in format key=KEY,values=VALUE. |
| `gcloud backup-dr auto-protection-policies create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr auto-protection-policies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description for the policy. |
| `gcloud backup-dr auto-protection-policies delete` | `AUTO_PROTECTION_POLICY` | POSITIONAL ARGUMENTS | ID of the auto\_protection\_policy or fully qualified identifier for the auto\_protection\_policy. |
| `gcloud backup-dr auto-protection-policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr auto-protection-policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr auto-protection-policies describe` | `AUTO_PROTECTION_POLICY` | POSITIONAL ARGUMENTS | ID of the auto\_protection\_policy or fully qualified identifier for the auto\_protection\_policy. |
| `gcloud backup-dr auto-protection-policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the resource. |
| `gcloud backup-dr auto-protection-policies list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud backup-dr auto-protection-policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud backup-dr auto-protection-policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud backup-dr auto-protection-policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud backup-dr auto-protection-policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud backup-dr auto-protection-policies update` | `AUTO_PROTECTION_POLICY` | POSITIONAL ARGUMENTS | ID of the AutoProtectionPolicy or fully qualified identifier for the AutoProtectionPolicy. |
| `gcloud backup-dr auto-protection-policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location of the AutoProtectionPolicy. |
| `gcloud backup-dr auto-protection-policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud backup-dr auto-protection-policies update` | `--backup-plan-details=[backup-plan=BACKUP-PLAN],[resource-type=RESOURCE-TYPE]` | FLAGS | Backup plan details in format resource-type=VALUE,backup-plan=VALUE. |
| `gcloud backup-dr auto-protection-policies update` | `--criteria=key=KEY,values=VALUES` | FLAGS | Criteria of the policy in format key=KEY,values=VALUE. |
| `gcloud backup-dr auto-protection-policies update` | `--description=DESCRIPTION` | FLAGS | Description for the policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`AUTO_PROTECTION_POLICY_ID`, `BACKUP_PLAN_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/backup-dr/auto-protection-policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

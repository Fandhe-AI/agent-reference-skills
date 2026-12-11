---
source: https://docs.cloud.google.com/sdk/gcloud/reference/quotas/preferences
---

# gcloud quotas preferences

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud quotas preferences create

```text
NAME
    gcloud quotas preferences create - create a new QuotaPreference that
        declares the desired value for a quota

SYNOPSIS
    gcloud quotas preferences create --preferred-value=PREFERRED_VALUE
        --quota-id=QUOTA_ID --service=SERVICE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER)
        [--allow-high-percentage-quota-decrease]
        [--allow-quota-decrease-below-usage] [--dimensions=[KEY=VALUE,...]]
        [--email=EMAIL] [--justification=JUSTIFICATION]
        [--preference-id=PREFERENCE_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a quota preference in region us-central1 that applies to the
    default_limit quota under service example.googleapis.com for
    projects/12321, run:

        $ gcloud quotas preferences create \
            --service=example.googleapis.com --project=12321 \
            --quota-id=default_limit --preferred-value=100 \
            --dimensions=region=us-central1 \
            --preference-id=example_default-limit_us-central1

    To create a quota preference under service example.googleapis.com for
    organizations/789 with random preference ID, run:

        $ gcloud quotas preferences create \
            --service=example.googleapis.com --organization=789 \
            --quota-id=default_limit --preferred-value=200

REQUIRED FLAGS
     --preferred-value=PREFERRED_VALUE
        Preferred value. Must be greater than or equal to -1. If set to -1, it
        means the value is "unlimited".

     --quota-id=QUOTA_ID
        ID of the quota, which is unique within the service.

     --service=SERVICE
        Name of the service in which the quota is defined.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the quota preference to create.

       --organization=ORGANIZATION_ID
          Organization of the quota preference to create.

       --project=PROJECT_ID_OR_NUMBER
          Project of the quota preference to create.

OPTIONAL FLAGS
     --allow-high-percentage-quota-decrease
        If specified, allows you to reduce your effective limit by more than 10
        percent. Default is false.

     --allow-quota-decrease-below-usage
        If specified, allows you to reduce your effective limit below your
        quota usage. Default is false.

     --dimensions=[KEY=VALUE,...]
        Dimensions of the quota.

     --email=EMAIL
        An optional email address that can be used for quota related
        communication between the Google Cloud and the user in case the Google
        Cloud needs further information to make a decision on whether the user
        preferred quota can be granted. The Google account for the email
        address must have quota update permission for the project, folder or
        organization this quota preference is for. If no contact email address
        is provided, or the provided email address does not have the required
        quota update permission, the quota preference request will be denied in
        case further information is required to make a decision.

     --justification=JUSTIFICATION
        A short statement to justify quota increase requests.

     --preference-id=PREFERENCE_ID
        ID of the Quota Preference object, must be unique under its parent.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha quotas preferences create

        $ gcloud beta quotas preferences create
```

### gcloud quotas preferences describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PREFERENCE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud quotas preferences describe - get details about a single
        QuotaPreference

SYNOPSIS
    gcloud quotas preferences describe PREFERENCE_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details about quota preference PREFERENCE_ID for projects/12321,
    run:

        $ gcloud quotas preferences describe PREFERENCE_ID --project=12321
        $ gcloud quotas preferences describe PREFERENCE_ID \
            --project=PROJECT_ID

    To get the details about quota preference PREFERENCE_ID for folders/123,
    run:

        $ gcloud quotas preferences describe PREFERENCE_ID --folder=123

POSITIONAL ARGUMENTS
     PREFERENCE_ID
        ID of the Quota Preference object, must be unique under its parent.

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the quota preference to describe.

       --organization=ORGANIZATION_ID
          Organization of the quota preference to describe.

       --project=PROJECT_ID_OR_NUMBER
          Project of the quota preference to describe.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha quotas preferences describe

        $ gcloud beta quotas preferences describe
```

### gcloud quotas preferences list

```text
NAME
    gcloud quotas preferences list - list QuotaPreferences in a given project,
        folder or organization

SYNOPSIS
    gcloud quotas preferences list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [--reconciling-only]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the quota preferences for projects/12321, run:

        $ gcloud quotas preferences list --project=12321
        $ gcloud quotas preferences list --project=my-project-id

    To list first 10 quota preferences ordered by create time for folder/123,
    run:

        $ gcloud quotas preferences list --folder=123 --page-size=10 \
            --sort-by=create_time

    To list all quota preferences in unresolved state in region us-central1 for
    organization/789, run:

        $ gcloud quotas preferences list --organization=789 \
            --filter=dimensions.region:us-central1 --reconciling-only

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the quota preferences to list.

       --organization=ORGANIZATION_ID
          Organization of the quota preferences to list.

       --project=PROJECT_ID_OR_NUMBER
          Project of the quota preferences to list.

FLAGS
     --reconciling-only
        If specified, only displays quota preferences in unresolved states.
        Default is false.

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

        $ gcloud alpha quotas preferences list

        $ gcloud beta quotas preferences list
```

### gcloud quotas preferences update

Adapted (not in the official docs): in this help text, the `update` example names the existing resources with placeholders (`PREFERENCE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud quotas preferences update - update the parameters of a single
        QuotaPreference

SYNOPSIS
    gcloud quotas preferences update PREFERENCE_ID
        --preferred-value=PREFERRED_VALUE --quota-id=QUOTA_ID --service=SERVICE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER)
        [--allow-high-percentage-quota-decrease] [--allow-missing]
        [--allow-quota-decrease-below-usage] [--dimensions=[KEY=VALUE,...]]
        [--email=EMAIL] [--justification=JUSTIFICATION] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command updates an existing or creates a new QuotaPreference. It can
    updates the config in any states, not just the ones pending approval.

EXAMPLES
    To update a quota preference with id PREFERENCE_ID in region us-central1
    that applies to the default_limit quota for projects/12321, run:

        $ gcloud quotas preferences update PREFERENCE_ID \
            --service=example.googleapis.com --project=12321 \
            --quota-id=default_limit --preferred-value=100 \
            --dimensions=region=us-central1

    To create a new quota preference for organizations/789, run:

        $ gcloud quotas preferences update PREFERENCE_ID \
            --service=example.googleapis.com --organization=789 \
            --quota-id=default_limit --preferred-value=200 --allow-missing

POSITIONAL ARGUMENTS
     PREFERENCE_ID
        ID of the Quota Preference object, must be unique under its parent.

REQUIRED FLAGS
     --preferred-value=PREFERRED_VALUE
        Preferred value. Must be greater than or equal to -1. If set to -1, it
        means the value is "unlimited".

     --quota-id=QUOTA_ID
        ID of the quota, which is unique within the service.

     --service=SERVICE
        Name of the service in which the quota is defined.

     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder of the quota preference to update.

       --organization=ORGANIZATION_ID
          Organization of the quota preference to update.

       --project=PROJECT_ID_OR_NUMBER
          Project of the quota preference to update.

OPTIONAL FLAGS
     --allow-high-percentage-quota-decrease
        If specified, allows you to reduce your effective limit by more than 10
        percent. Default is false.

     --allow-missing
        If specified and the quota preference is not found, a new one will be
        created. Default is false.

     --allow-quota-decrease-below-usage
        If specified, allows you to reduce your effective limit below your
        quota usage. Default is false.

     --dimensions=[KEY=VALUE,...]
        Dimensions of the quota.

     --email=EMAIL
        An optional email address that can be used for quota related
        communication between the Google Cloud and the user in case the Google
        Cloud needs further information to make a decision on whether the user
        preferred quota can be granted. The Google account for the email
        address must have quota update permission for the project, folder or
        organization this quota preference is for. If no contact email address
        is provided, or the provided email address does not have the required
        quota update permission, the quota preference request will be denied in
        case further information is required to make a decision.

     --justification=JUSTIFICATION
        A short statement to justify quota increase requests.

     --validate-only
        If specified, only validates the request, but does not actually update.
        Note that a request being valid does not mean that the request is
        guaranteed to be fulfilled. Default is false.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha quotas preferences update

        $ gcloud beta quotas preferences update
```

### gcloud beta quotas preferences create

```text
NAME
    gcloud beta quotas preferences create - create a new QuotaPreference that
        declares the desired value for a quota

SYNOPSIS
    gcloud beta quotas preferences create --preferred-value=PREFERRED_VALUE
        --quota-id=QUOTA_ID --service=SERVICE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER)
        [--allow-high-percentage-quota-decrease]
        [--allow-quota-decrease-below-usage] [--dimensions=[KEY=VALUE,...]]
        [--email=EMAIL] [--justification=JUSTIFICATION]
        [--preference-id=PREFERENCE_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta quotas preferences describe

```text
NAME
    gcloud beta quotas preferences describe - get details about a single
        QuotaPreference

SYNOPSIS
    gcloud beta quotas preferences describe PREFERENCE_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta quotas preferences list

```text
NAME
    gcloud beta quotas preferences list - list QuotaPreferences in a given
        project, folder or organization

SYNOPSIS
    gcloud beta quotas preferences list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [--reconciling-only]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta quotas preferences update

```text
NAME
    gcloud beta quotas preferences update - update the parameters of a single
        QuotaPreference

SYNOPSIS
    gcloud beta quotas preferences update PREFERENCE_ID
        --preferred-value=PREFERRED_VALUE --quota-id=QUOTA_ID --service=SERVICE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER)
        [--allow-high-percentage-quota-decrease] [--allow-missing]
        [--allow-quota-decrease-below-usage] [--dimensions=[KEY=VALUE,...]]
        [--email=EMAIL] [--justification=JUSTIFICATION] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha quotas preferences create

```text
NAME
    gcloud alpha quotas preferences create - create a new QuotaPreference that
        declares the desired value for a quota

SYNOPSIS
    gcloud alpha quotas preferences create --preferred-value=PREFERRED_VALUE
        --quota-id=QUOTA_ID --service=SERVICE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER)
        [--allow-high-percentage-quota-decrease]
        [--allow-quota-decrease-below-usage] [--dimensions=[KEY=VALUE,...]]
        [--email=EMAIL] [--justification=JUSTIFICATION]
        [--preference-id=PREFERENCE_ID] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha quotas preferences describe

```text
NAME
    gcloud alpha quotas preferences describe - get details about a single
        QuotaPreference

SYNOPSIS
    gcloud alpha quotas preferences describe PREFERENCE_ID
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha quotas preferences list

```text
NAME
    gcloud alpha quotas preferences list - list QuotaPreferences in a given
        project, folder or organization

SYNOPSIS
    gcloud alpha quotas preferences list
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER) [--reconciling-only]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha quotas preferences update

```text
NAME
    gcloud alpha quotas preferences update - update the parameters of a single
        QuotaPreference

SYNOPSIS
    gcloud alpha quotas preferences update PREFERENCE_ID
        --preferred-value=PREFERRED_VALUE --quota-id=QUOTA_ID --service=SERVICE
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID_OR_NUMBER)
        [--allow-high-percentage-quota-decrease] [--allow-missing]
        [--allow-quota-decrease-below-usage] [--dimensions=[KEY=VALUE,...]]
        [--email=EMAIL] [--justification=JUSTIFICATION] [--validate-only]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud quotas preferences create` | `--preferred-value=PREFERRED_VALUE` | REQUIRED FLAGS | Preferred value. |
| `gcloud quotas preferences create` | `--quota-id=QUOTA_ID` | REQUIRED FLAGS | ID of the quota, which is unique within the service. |
| `gcloud quotas preferences create` | `--service=SERVICE` | REQUIRED FLAGS | Name of the service in which the quota is defined. |
| `gcloud quotas preferences create` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the quota preference to create. |
| `gcloud quotas preferences create` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the quota preference to create. |
| `gcloud quotas preferences create` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project of the quota preference to create. |
| `gcloud quotas preferences create` | `--allow-high-percentage-quota-decrease` | OPTIONAL FLAGS | If specified, allows you to reduce your effective limit by more than 10 percent. |
| `gcloud quotas preferences create` | `--allow-quota-decrease-below-usage` | OPTIONAL FLAGS | If specified, allows you to reduce your effective limit below your quota usage. |
| `gcloud quotas preferences create` | `--dimensions=[KEY=VALUE,...]` | OPTIONAL FLAGS | Dimensions of the quota. |
| `gcloud quotas preferences create` | `--email=EMAIL` | OPTIONAL FLAGS | An optional email address that can be used for quota related communication between the Google Cloud and the user in case the Google Cloud needs further information to make a decision on whether the user preferred quota can be granted. |
| `gcloud quotas preferences create` | `--justification=JUSTIFICATION` | OPTIONAL FLAGS | A short statement to justify quota increase requests. |
| `gcloud quotas preferences create` | `--preference-id=PREFERENCE_ID` | OPTIONAL FLAGS | ID of the Quota Preference object, must be unique under its parent. |
| `gcloud quotas preferences describe` | `PREFERENCE_ID` | POSITIONAL ARGUMENTS | ID of the Quota Preference object, must be unique under its parent. |
| `gcloud quotas preferences describe` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the quota preference to describe. |
| `gcloud quotas preferences describe` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the quota preference to describe. |
| `gcloud quotas preferences describe` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project of the quota preference to describe. |
| `gcloud quotas preferences list` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the quota preferences to list. |
| `gcloud quotas preferences list` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the quota preferences to list. |
| `gcloud quotas preferences list` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project of the quota preferences to list. |
| `gcloud quotas preferences list` | `--reconciling-only` | FLAGS | If specified, only displays quota preferences in unresolved states. |
| `gcloud quotas preferences list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud quotas preferences list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud quotas preferences list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud quotas preferences list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud quotas preferences list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud quotas preferences update` | `PREFERENCE_ID` | POSITIONAL ARGUMENTS | ID of the Quota Preference object, must be unique under its parent. |
| `gcloud quotas preferences update` | `--preferred-value=PREFERRED_VALUE` | REQUIRED FLAGS | Preferred value. |
| `gcloud quotas preferences update` | `--quota-id=QUOTA_ID` | REQUIRED FLAGS | ID of the quota, which is unique within the service. |
| `gcloud quotas preferences update` | `--service=SERVICE` | REQUIRED FLAGS | Name of the service in which the quota is defined. |
| `gcloud quotas preferences update` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder of the quota preference to update. |
| `gcloud quotas preferences update` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization of the quota preference to update. |
| `gcloud quotas preferences update` | `--project=PROJECT_ID_OR_NUMBER` | REQUIRED FLAGS | Project of the quota preference to update. |
| `gcloud quotas preferences update` | `--allow-high-percentage-quota-decrease` | OPTIONAL FLAGS | If specified, allows you to reduce your effective limit by more than 10 percent. |
| `gcloud quotas preferences update` | `--allow-missing` | OPTIONAL FLAGS | If specified and the quota preference is not found, a new one will be created. |
| `gcloud quotas preferences update` | `--allow-quota-decrease-below-usage` | OPTIONAL FLAGS | If specified, allows you to reduce your effective limit below your quota usage. |
| `gcloud quotas preferences update` | `--dimensions=[KEY=VALUE,...]` | OPTIONAL FLAGS | Dimensions of the quota. |
| `gcloud quotas preferences update` | `--email=EMAIL` | OPTIONAL FLAGS | An optional email address that can be used for quota related communication between the Google Cloud and the user in case the Google Cloud needs further information to make a decision on whether the user preferred quota can be granted. |
| `gcloud quotas preferences update` | `--justification=JUSTIFICATION` | OPTIONAL FLAGS | A short statement to justify quota increase requests. |
| `gcloud quotas preferences update` | `--validate-only` | OPTIONAL FLAGS | If specified, only validates the request, but does not actually update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Adapted from the official docs: in the `update` example, the existing preference is named with the `PREFERENCE_ID` placeholder, also in the description sentence, so that the example does not name a concrete resource ID; replace it with the ID of the preference to change, and check it first with the `describe` example for the same project, location and ID.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/quotas/preferences (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

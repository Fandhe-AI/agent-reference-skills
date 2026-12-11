---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/oauth-brands
---

# gcloud iap oauth-brands

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iap oauth-brands create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap oauth-brands create - create a Cloud OAuth brand for the project

SYNOPSIS
    gcloud iap oauth-brands create --application_title=APPLICATION_TITLE
        --support_email=SUPPORT_EMAIL [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-brands create is used to create a Cloud OAuth brand for
    the project. The brand is 'internal only', meaning OAuth clients created
    under it only accept requests from users who belong to the same G Suite
    account as the project. The brand is created in unreviewed status. Your
    domain will not appear on the OAuth consent screen until it is reviewed
    after you manually start a review process in Google Cloud Platform Console.
    Note that the 'internal only' setting can be manually changed in Google
    Cloud Platform Console
    (https://console.cloud.google.com/apis/credentials/consent). A project can
    only have one brand.

EXAMPLES
    To create a Cloud OAuth brand for the current project, run:

        $ gcloud iap oauth-brands create \
          --application_title=APPLICATION_TITLE \
          --support_email=SUPPORT_EMAIL \
          --project=PROJECT_ID

    To create a Cloud OAuth brand for the project PROJECT_ID, run:

        $ gcloud iap oauth-brands create \
          --application_title=APPLICATION_TITLE \
          --support_email=SUPPORT_EMAIL --project=PROJECT_ID

REQUIRED FLAGS
     --application_title=APPLICATION_TITLE
        Application name displayed on the OAuth consent screen.

     --support_email=SUPPORT_EMAIL
        Support email displayed on the OAuth consent screen.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-brands create

        $ gcloud beta iap oauth-brands create
```

### gcloud iap oauth-brands describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iap oauth-brands describe - describe a Cloud OAuth brand

SYNOPSIS
    gcloud iap oauth-brands describe NAME [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-brands describe is used to describe a Cloud OAuth brand.

EXAMPLES
    To describe a Cloud OAuth brand with name NAME, run:

        $ gcloud iap oauth-brands describe NAME \
            --project=PROJECT_ID

    To describe a Cloud OAuth brand with name NAME inside project PROJECT_ID,
    run:

        $ gcloud iap oauth-brands describe NAME --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Brand resource - Name of the Cloud OAuth brand to describe. This
     represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument name on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       NAME
          ID of the brand or fully qualified identifier for the brand.

          To set the brand attribute:
          + provide the argument name on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-brands describe

        $ gcloud beta iap oauth-brands describe
```

### gcloud iap oauth-brands list

```text
NAME
    gcloud iap oauth-brands list - list Cloud OAuth brands in the project

SYNOPSIS
    gcloud iap oauth-brands list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    (DEPRECATED) This command is deprecated and will be non-functional after
    the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will
    discontinue support for the IAP OAuth Admin APIs. New projects will not be
    able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be
    permanently shut down. Access to this feature will no longer be available.

    gcloud iap oauth-brands list is used to list the Cloud OAuth brand in the
    project.

EXAMPLES
    To list all Cloud OAuth brands in the current project, run:

        $ gcloud iap oauth-brands list

    To list all Cloud OAuth brands in the project PROJECT_ID, run:

        $ gcloud iap oauth-brands list --project=PROJECT_ID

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
    This command uses the iap/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iap

NOTES
    These variants are also available:

        $ gcloud alpha iap oauth-brands list

        $ gcloud beta iap oauth-brands list
```

### gcloud beta iap oauth-brands create

```text
NAME
    gcloud beta iap oauth-brands create - create a Cloud OAuth brand for the
        project

SYNOPSIS
    gcloud beta iap oauth-brands create --application_title=APPLICATION_TITLE
        --support_email=SUPPORT_EMAIL [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap oauth-brands describe

```text
NAME
    gcloud beta iap oauth-brands describe - describe a Cloud OAuth brand

SYNOPSIS
    gcloud beta iap oauth-brands describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta iap oauth-brands list

```text
NAME
    gcloud beta iap oauth-brands list - list Cloud OAuth brands in the project

SYNOPSIS
    gcloud beta iap oauth-brands list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-brands create

```text
NAME
    gcloud alpha iap oauth-brands create - create a Cloud OAuth brand for the
        project

SYNOPSIS
    gcloud alpha iap oauth-brands create --application_title=APPLICATION_TITLE
        --support_email=SUPPORT_EMAIL [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-brands describe

```text
NAME
    gcloud alpha iap oauth-brands describe - describe a Cloud OAuth brand

SYNOPSIS
    gcloud alpha iap oauth-brands describe NAME [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iap oauth-brands list

```text
NAME
    gcloud alpha iap oauth-brands list - list Cloud OAuth brands in the project

SYNOPSIS
    gcloud alpha iap oauth-brands list [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iap oauth-brands create` | `--application_title=APPLICATION_TITLE` | REQUIRED FLAGS | Application name displayed on the OAuth consent screen. |
| `gcloud iap oauth-brands create` | `--support_email=SUPPORT_EMAIL` | REQUIRED FLAGS | Support email displayed on the OAuth consent screen. |
| `gcloud iap oauth-brands describe` | `NAME` | POSITIONAL ARGUMENTS | ID of the brand or fully qualified identifier for the brand. |
| `gcloud iap oauth-brands list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud iap oauth-brands list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud iap oauth-brands list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud iap oauth-brands list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated (quoted from the 593.0.0 help; the migration target is the one the help names): `gcloud iap oauth-brands create`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud iap oauth-brands describe`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud iap oauth-brands list`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available.".
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud beta iap oauth-brands create`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud beta iap oauth-brands describe`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud beta iap oauth-brands list`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-brands create`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-brands describe`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available."; `gcloud alpha iap oauth-brands list`: "This command is deprecated and will be non-functional after the IAP OAuth Admin APIs are turned down. Jan 19, 2026: Google will discontinue support for the IAP OAuth Admin APIs. New projects will not be able to use these APIs. March 19, 2026: The IAP OAuth Admin APIs will be permanently shut down. Access to this feature will no longer be available.". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iap/oauth-brands (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

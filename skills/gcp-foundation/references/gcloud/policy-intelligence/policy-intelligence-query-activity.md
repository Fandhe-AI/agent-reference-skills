---
source: https://docs.cloud.google.com/sdk/gcloud/reference/policy-intelligence/query-activity
---

# gcloud policy-intelligence query-activity

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud policy-intelligence query-activity

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud policy-intelligence query-activity - query activities on cloud
        resource

SYNOPSIS
    gcloud policy-intelligence query-activity --activity-type=ACTIVITY_TYPE
        --project=PROJECT [--limit=LIMIT; default=1000]
        [--page-size=PAGE_SIZE; default=500] [--query-filter=QUERY_FILTER]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Query activities with certain types of specific container resource. For
    --activity-type, supported values are:
      o serviceAccountLastAuthentication
      o serviceAccountKeyLastAuthentication

EXAMPLES
    To query serviceAccountKeyLastAuthentication activities of a project, run:

        $ gcloud policy-intelligence query-activity \
            --activity-type=serviceAccountKeyLastAuthentication \
            --project=project-id

    To query serviceAccountLastAuthentication activities of a project with no
    limit, run:

        $ gcloud policy-intelligence query-activity \
            --activity-type=serviceAccountLastAuthentication \
            --project=project-id --limit=unlimited

    To query serviceAccountLastAuthentication with filtering on certain service
    account, run:

        $ gcloud policy-intelligence query-activity \
            --activity-type=serviceAccountLastAuthentication \
            --project=project-id \
            --query-filter='activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name@project-id.iam.gserviceaccount.com"'

    To query serviceAccountLastAuthentication with filtering on multiple
    service accounts, run:

        $ gcloud policy-intelligence query-activity \
            --activity-type=serviceAccountLastAuthentication \
            --project=project-id \
            --query-filter='activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-1@project-id.iam.gserviceaccount.com" OR
         activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-2@project-id.iam.gserviceaccount.com" OR
         activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-3@project-id.iam.gserviceaccount.com"'

REQUIRED FLAGS
     --activity-type=ACTIVITY_TYPE
        Type of the activities. ACTIVITY_TYPE must be one of:
        serviceAccountLastAuthentication, serviceAccountKeyLastAuthentication.

     --project=PROJECT
        The project ID or number to query the activities.

OPTIONAL FLAGS
     --limit=LIMIT; default=1000
        Max number of query result. Default to be 1000 and max to be unlimited,
        i.e., --limit=unlimited.

     --page-size=PAGE_SIZE; default=500
        Max page size for each http response. Default to be 500 and max to be
        1000.

     --query-filter=QUERY_FILTER
        Filter on activities, separated by "OR" if multiple filters are
        specified. At most 10 filter restrictions are supported in the
        query-filter. e.g.
        --query-filter='activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-1@project-id.iam.gserviceaccount.com"
        OR
        activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-2@project-id.iam.gserviceaccount.com"'

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined.

```bash
gcloud policy-intelligence query-activity \
    --activity-type=serviceAccountLastAuthentication \
    --project=project-id \
    --query-filter='activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name@project-id.iam.gserviceaccount.com"'

gcloud policy-intelligence query-activity \
    --activity-type=serviceAccountLastAuthentication \
    --project=project-id \
    --query-filter='activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-1@project-id.iam.gserviceaccount.com" OR activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-2@project-id.iam.gserviceaccount.com" OR activities.full_resource_name="//iam.googleapis.com/projects/project-id/serviceAccounts/service-account-name-3@project-id.iam.gserviceaccount.com"'
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud policy-intelligence query-activity` | `--activity-type=ACTIVITY_TYPE` | REQUIRED FLAGS | Type of the activities. |
| `gcloud policy-intelligence query-activity` | `--project=PROJECT` | REQUIRED FLAGS | The project ID or number to query the activities. |
| `gcloud policy-intelligence query-activity` | `--limit=LIMIT` | OPTIONAL FLAGS | Max number of query result. Default: 1000. |
| `gcloud policy-intelligence query-activity` | `--page-size=PAGE_SIZE` | OPTIONAL FLAGS | Max page size for each http response. Default: 500. |
| `gcloud policy-intelligence query-activity` | `--query-filter=QUERY_FILTER` | OPTIONAL FLAGS | Filter on activities, separated by "OR" if multiple filters are specified. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/policy-intelligence/query-activity (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

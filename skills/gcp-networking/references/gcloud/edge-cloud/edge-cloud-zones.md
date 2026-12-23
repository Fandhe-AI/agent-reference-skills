---
source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/zones
---

# gcloud edge-cloud zones

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud edge-cloud zones describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ZONE_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud zones describe - describe a Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud zones describe ZONE --location=LOCATION
        (--organization=ORGANIZATION | --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Displays details about a specific Google Distributed Cloud zone.

EXAMPLES
    To describe a zone named ZONE_ID in organization 1234567890 and location
    us-central1, run:

        $ gcloud edge-cloud zones describe ZONE_ID --location=us-central1 \
            --organization=1234567890

    To describe a zone named another-zone in project PROJECT_ID and
    location us-central1, run:

        $ gcloud edge-cloud zones describe another-zone \
            --location=us-central1 --project=PROJECT_ID

POSITIONAL ARGUMENTS
     ZONE
        Google Distributed Cloud zone name to describe.

REQUIRED FLAGS
     --location=LOCATION
        Google Cloud Platform location.

     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Google Distributed Cloud organization number for the zone.

       --project=PROJECT
          Google Cloud Platform project ID for the zone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud zones describe
```

### gcloud edge-cloud zones get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud zones get-iam-policy - get IAM policy for a project on
        the Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud zones get-iam-policy (ZONE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Gets the IAM policy for a project on the Google Distributed Cloud zone.

EXAMPLES
    To get the IAM policy for a project called PROJECT_ID on the Google
    Distributed Cloud zone sample-zone in location us-central1, run:

        $ gcloud edge-cloud zones get-iam-policy sample-zone \
            --project=PROJECT_ID --location=us-central1

POSITIONAL ARGUMENTS
     Zone resource - Google Distributed Cloud zone. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument zone on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument zone on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument zone on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud zones get-iam-policy
```

### gcloud edge-cloud zones list

```text
NAME
    gcloud edge-cloud zones list - list Google Distributed Cloud zones

SYNOPSIS
    gcloud edge-cloud zones list --location=LOCATION
        (--organization=ORGANIZATION | --project=PROJECT) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists Google Distributed Cloud zones enabled in a given location for either
    an organization or a project.

EXAMPLES
    To list GDC zones in organization 1234567890 and location us-central1, run:

        $ gcloud edge-cloud zones list --location=us-central1 \
            --organization=1234567890

    To list GDC zones in project my-sample-project and location us-central1,
    run:

        $ gcloud edge-cloud zones list --location=us-central1 \
            --project=my-sample-project

REQUIRED FLAGS
     --location=LOCATION
        Google Cloud Platform location.

     Exactly one of these must be specified:

       --organization=ORGANIZATION
          Google Distributed Cloud organization number to list zones for.

       --project=PROJECT
          Google Cloud Platform project ID to list zones for.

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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud zones list
```

### gcloud edge-cloud zones roles list

```text
NAME
    gcloud edge-cloud zones roles list - lists the roles for a project on the
        Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud zones roles list (--zone=ZONE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Lists the roles for a project on the Google Distributed Cloud zone.

EXAMPLES
    To list the roles for a project called sample-project on the Google
    Distributed Cloud zone sample-zone in location us-central1, run:

        $ gcloud edge-cloud zones roles list --zone=sample-zone \
            --project=sample-project --location=us-central1

REQUIRED FLAGS
     Zone resource - Google Distributed Cloud zone. The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --zone=ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument --zone on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument --zone on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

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
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud zones roles list
```

### gcloud edge-cloud zones set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud edge-cloud zones set-iam-policy - set IAM policy for a project on
        the Google Distributed Cloud zone

SYNOPSIS
    gcloud edge-cloud zones set-iam-policy POLICY_FILE
        (--zone=ZONE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Sets the IAM policy for a project on the Google Distributed Cloud zone.

POSITIONAL ARGUMENTS
     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

REQUIRED FLAGS
     Zone resource - Google Distributed Cloud zone The arguments in this group
     can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument --zone on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --zone=ZONE
          ID of the zone or fully qualified identifier for the zone.

          To set the zone attribute:
          + provide the argument --zone on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          The global location name.

          To set the location attribute:
          + provide the argument --zone on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the edgecontainer/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/edge-cloud

NOTES
    This variant is also available:

        $ gcloud alpha edge-cloud zones set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud edge-cloud zones get-iam-policy sample-zone \
    --project=PROJECT_ID \
    --location=us-central1
```

### gcloud alpha edge-cloud zones add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha edge-cloud zones add-iam-policy-binding - add an IAM policy
        binding to a Google Distributed Cloud connected zone

SYNOPSIS
    gcloud alpha edge-cloud zones add-iam-policy-binding
        (ZONE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To grant ROLE_ID to a service account on zone
    sample-zone, run:

        $ gcloud alpha edge-cloud zones add-iam-policy-binding sample-zone \
            --project=sample-project --location=us-central1 \
            --member='serviceAccount:projects/sample-project/locations/us-central1/serviceAccounts/sample-sa' \
            --role='ROLE_ID'
```

### gcloud alpha edge-cloud zones describe

```text
NAME
    gcloud alpha edge-cloud zones describe - describe a Google Distributed
        Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud zones describe ZONE --location=LOCATION
        (--organization=ORGANIZATION | --project=PROJECT)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud zones get-iam-policy

```text
NAME
    gcloud alpha edge-cloud zones get-iam-policy - get IAM policy for a project
        on the Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud zones get-iam-policy (ZONE : --location=LOCATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud zones list

```text
NAME
    gcloud alpha edge-cloud zones list - list Google Distributed Cloud zones

SYNOPSIS
    gcloud alpha edge-cloud zones list --location=LOCATION
        (--organization=ORGANIZATION | --project=PROJECT) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud zones remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha edge-cloud zones remove-iam-policy-binding - remove an IAM
        policy binding from a GDC connected zone

SYNOPSIS
    gcloud alpha edge-cloud zones remove-iam-policy-binding
        (ZONE : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To revoke ROLE_ID from a service account on zone
    sample-zone, run:

        $ gcloud alpha edge-cloud zones remove-iam-policy-binding \
            sample-zone --project=sample-project --location=us-central1 \
            --member='serviceAccount:projects/sample-project/locations/us-central1/serviceAccounts/sample-sa' \
            --role='ROLE_ID'
```

### gcloud alpha edge-cloud zones roles list

```text
NAME
    gcloud alpha edge-cloud zones roles list - lists the roles for a project on
        the Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud zones roles list
        (--zone=ZONE : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha edge-cloud zones set-iam-policy

```text
NAME
    gcloud alpha edge-cloud zones set-iam-policy - set IAM policy for a project
        on the Google Distributed Cloud zone

SYNOPSIS
    gcloud alpha edge-cloud zones set-iam-policy POLICY_FILE
        (--zone=ZONE : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud edge-cloud zones describe` | `ZONE` | POSITIONAL ARGUMENTS | Google Distributed Cloud zone name to describe. |
| `gcloud edge-cloud zones describe` | `--location=LOCATION` | REQUIRED FLAGS | Google Cloud Platform location. |
| `gcloud edge-cloud zones describe` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Google Distributed Cloud organization number for the zone. |
| `gcloud edge-cloud zones describe` | `--project=PROJECT` | REQUIRED FLAGS | Google Cloud Platform project ID for the zone. |
| `gcloud edge-cloud zones get-iam-policy` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud edge-cloud zones get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud edge-cloud zones get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud zones get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud zones get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud zones get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud zones list` | `--location=LOCATION` | REQUIRED FLAGS | Google Cloud Platform location. |
| `gcloud edge-cloud zones list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Google Distributed Cloud organization number to list zones for. |
| `gcloud edge-cloud zones list` | `--project=PROJECT` | REQUIRED FLAGS | Google Cloud Platform project ID to list zones for. |
| `gcloud edge-cloud zones list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud zones list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud zones list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud zones list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud zones list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud edge-cloud zones roles list` | `--zone=ZONE` | REQUIRED FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud edge-cloud zones roles list` | `--location=LOCATION` | REQUIRED FLAGS | The global location name. |
| `gcloud edge-cloud zones roles list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud edge-cloud zones roles list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud edge-cloud zones roles list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud edge-cloud zones roles list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud edge-cloud zones roles list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud edge-cloud zones set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud edge-cloud zones set-iam-policy` | `--zone=ZONE` | REQUIRED FLAGS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud edge-cloud zones set-iam-policy` | `--location=LOCATION` | REQUIRED FLAGS | The global location name. |
| `gcloud alpha edge-cloud zones add-iam-policy-binding` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud alpha edge-cloud zones add-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud alpha edge-cloud zones add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud alpha edge-cloud zones add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud alpha edge-cloud zones remove-iam-policy-binding` | `ZONE` | POSITIONAL ARGUMENTS | ID of the zone or fully qualified identifier for the zone. |
| `gcloud alpha edge-cloud zones remove-iam-policy-binding` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The global location name. |
| `gcloud alpha edge-cloud zones remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to remove the binding for. |
| `gcloud alpha edge-cloud zones remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | The role to remove the principal from. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/aiplatform.geminiDeveloper` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/edge-cloud/zones (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

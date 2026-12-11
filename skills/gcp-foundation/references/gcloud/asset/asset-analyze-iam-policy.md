---
source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/analyze-iam-policy
---

# gcloud asset analyze-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud asset analyze-iam-policy

Adapted (not in the official docs): in this help text, the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud asset analyze-iam-policy - analyzes IAM policies that match a
        request

SYNOPSIS
    gcloud asset analyze-iam-policy
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--access-time=ACCESS_TIME]
        [--full-resource-name=FULL_RESOURCE_NAME] [--identity=IDENTITY]
        [--saved-analysis-query=SAVED_ANALYSIS_QUERY]
        [--analyze-service-account-impersonation
          --execution-timeout=EXECUTION_TIMEOUT --expand-groups
          --expand-resources --expand-roles
          --output-group-edges --output-resource-edges --show-response]
        [--permissions=[PERMISSIONS,...] --roles=[ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Analyzes IAM policies that match a request.

EXAMPLES
    To find out which users have been granted the iam.serviceAccounts.actAs
    permission on a service account, run:

        $ gcloud asset analyze-iam-policy --organization=YOUR_ORG_ID \
            --full-resource-name=YOUR_SERVICE_ACCOUNT_FULL_RESOURCE_NAME \
            --permissions='iam.serviceAccounts.actAs'

    To find out which resources a user can access, run:

        $ gcloud asset analyze-iam-policy --organization=YOUR_ORG_ID \
            --identity='user:u1@example.com'

    To find out which roles or permissions a user has been granted on a
    project, run:

        $ gcloud asset analyze-iam-policy --organization=YOUR_ORG_ID \
            --full-resource-name=YOUR_PROJECT_FULL_RESOURCE_NAME \
            --identity='user:u1@example.com'

    To find out which users have been granted the iam.serviceAccounts.actAs
    permission on any applicable resources, run:

        $ gcloud asset analyze-iam-policy --organization=YOUR_ORG_ID \
            --permissions='iam.serviceAccounts.actAs'

REQUIRED FLAGS
     Exactly one of these must be specified:

       --folder=FOLDER_ID
          Folder ID on which to perform the analysis. Only policies defined at
          or below this folder will be targeted in the analysis.

       --organization=ORGANIZATION_ID
          Organization ID on which to perform the analysis. Only policies
          defined at or below this organization will be targeted in the
          analysis.

       --project=PROJECT_ID
          Project ID or number on which to perform the analysis. Only policies
          defined at or below this project will be targeted in the analysis.

OPTIONAL FLAGS
     The hypothetical context to evaluate IAM conditions.

     --access-time=ACCESS_TIME
        The hypothetical access timestamp to evaluate IAM conditions.

     Specifies a resource for analysis. Leaving it empty means ANY.

     --full-resource-name=FULL_RESOURCE_NAME
        The full resource name.

     Specifies an identity for analysis. Leaving it empty means ANY.

     --identity=IDENTITY
        The identity appearing in the form of principals in the IAM policy
        binding.

     Specifies the name of a saved analysis query.

     --saved-analysis-query=SAVED_ANALYSIS_QUERY
        The name of a saved query. When a saved_analysis_query is provided, its
        query content will be used as the base query. Other flags' values will
        override the base query to compose the final query to run. IDs might be
        in one of the following formats:
        * projects/project_number/savedQueries/saved_query_id
          folders/folder_number/savedQueries/saved_query_id
          organizations/organization_number/savedQueries/saved_query_id

     The analysis options.

     --analyze-service-account-impersonation
        If true, the response will include access analysis from identities to
        resources via service account impersonation. This is a very expensive
        operation, because many derived queries will be executed. We highly
        recommend you use AnalyzeIamPolicyLongrunning rpc instead. Default is
        false.

     --execution-timeout=EXECUTION_TIMEOUT
        The amount of time the executable has to complete. See JSON
        representation of Duration
        (https://developers.google.com/protocol-buffers/docs/proto3#json).
        Deafult is empty.

     --expand-groups
        If true, the identities section of the result will expand any Google
        groups appearing in an IAM policy binding. Default is false.

     --expand-resources
        If true, the resource section of the result will expand any resource
        attached to an IAM policy to include resources lower in the resource
        hierarchy. Default is false.

     --expand-roles
        If true, the access section of result will expand any roles appearing
        in IAM policy bindings to include their permissions. Default is false.

     --output-group-edges
        If true, the result will output the relevant membership relationships
        between groups. Default is false.

     --output-resource-edges
        If true, the result will output the relevant parent/child relationships
        between resources. Default is false.

     --show-response
        If true, the response will be showed as-is in the command output.

     Specifies roles or permissions for analysis. Leaving it empty means ANY.

     --permissions=[PERMISSIONS,...]
        The permissions to appear in the result.

     --roles=[ROLES,...]
        The roles to appear in the result.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha asset analyze-iam-policy

        $ gcloud beta asset analyze-iam-policy
```

### gcloud beta asset analyze-iam-policy

```text
NAME
    gcloud beta asset analyze-iam-policy - BETA version, Analyzes IAM policies
        that match a request

SYNOPSIS
    gcloud beta asset analyze-iam-policy
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--access-time=ACCESS_TIME]
        [--full-resource-name=FULL_RESOURCE_NAME] [--identity=IDENTITY]
        [--saved-analysis-query=SAVED_ANALYSIS_QUERY]
        [--analyze-service-account-impersonation
          --execution-timeout=EXECUTION_TIMEOUT --expand-groups
          --expand-resources --expand-roles
          --output-group-edges --output-resource-edges --show-response]
        [--permissions=[PERMISSIONS,...] --roles=[ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha asset analyze-iam-policy

```text
NAME
    gcloud alpha asset analyze-iam-policy - ALPHA version, Analyzes IAM
        policies that match a request

SYNOPSIS
    gcloud alpha asset analyze-iam-policy
        (--folder=FOLDER_ID | --organization=ORGANIZATION_ID
          | --project=PROJECT_ID) [--access-time=ACCESS_TIME]
        [--full-resource-name=FULL_RESOURCE_NAME] [--identity=IDENTITY]
        [--saved-analysis-query=SAVED_ANALYSIS_QUERY]
        [--analyze-service-account-impersonation
          --execution-timeout=EXECUTION_TIMEOUT --expand-groups
          --expand-resources --expand-roles --include-deny-policy-analysis
          --output-group-edges --output-resource-edges --show-response]
        [--permissions=[PERMISSIONS,...] --roles=[ROLES,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud asset analyze-iam-policy` | `--folder=FOLDER_ID` | REQUIRED FLAGS | Folder ID on which to perform the analysis. |
| `gcloud asset analyze-iam-policy` | `--organization=ORGANIZATION_ID` | REQUIRED FLAGS | Organization ID on which to perform the analysis. |
| `gcloud asset analyze-iam-policy` | `--project=PROJECT_ID` | REQUIRED FLAGS | Project ID or number on which to perform the analysis. |
| `gcloud asset analyze-iam-policy` | `--access-time=ACCESS_TIME` | OPTIONAL FLAGS | The hypothetical access timestamp to evaluate IAM conditions. |
| `gcloud asset analyze-iam-policy` | `--full-resource-name=FULL_RESOURCE_NAME` | OPTIONAL FLAGS | The full resource name. |
| `gcloud asset analyze-iam-policy` | `--identity=IDENTITY` | OPTIONAL FLAGS | The identity appearing in the form of principals in the IAM policy binding. |
| `gcloud asset analyze-iam-policy` | `--saved-analysis-query=SAVED_ANALYSIS_QUERY` | OPTIONAL FLAGS | The name of a saved query. |
| `gcloud asset analyze-iam-policy` | `--analyze-service-account-impersonation` | OPTIONAL FLAGS | If true, the response will include access analysis from identities to resources via service account impersonation. |
| `gcloud asset analyze-iam-policy` | `--execution-timeout=EXECUTION_TIMEOUT` | OPTIONAL FLAGS | The amount of time the executable has to complete. |
| `gcloud asset analyze-iam-policy` | `--expand-groups` | OPTIONAL FLAGS | If true, the identities section of the result will expand any Google groups appearing in an IAM policy binding. |
| `gcloud asset analyze-iam-policy` | `--expand-resources` | OPTIONAL FLAGS | If true, the resource section of the result will expand any resource attached to an IAM policy to include resources lower in the resource hierarchy. |
| `gcloud asset analyze-iam-policy` | `--expand-roles` | OPTIONAL FLAGS | If true, the access section of result will expand any roles appearing in IAM policy bindings to include their permissions. |
| `gcloud asset analyze-iam-policy` | `--output-group-edges` | OPTIONAL FLAGS | If true, the result will output the relevant membership relationships between groups. |
| `gcloud asset analyze-iam-policy` | `--output-resource-edges` | OPTIONAL FLAGS | If true, the result will output the relevant parent/child relationships between resources. |
| `gcloud asset analyze-iam-policy` | `--show-response` | OPTIONAL FLAGS | If true, the response will be showed as-is in the command output. |
| `gcloud asset analyze-iam-policy` | `--permissions=[PERMISSIONS,...]` | OPTIONAL FLAGS | The permissions to appear in the result. |
| `gcloud asset analyze-iam-policy` | `--roles=[ROLES,...]` | OPTIONAL FLAGS | The roles to appear in the result. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `u1@foo.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `u1@example.com` for `u1@foo.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/analyze-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

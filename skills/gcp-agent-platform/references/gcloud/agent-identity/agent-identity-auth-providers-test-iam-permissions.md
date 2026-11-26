---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/test-iam-permissions
---

# gcloud agent-identity auth-providers test-iam-permissions

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-identity auth-providers test-iam-permissions

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers test-iam-permissions - test IAM
        permissions for an Agent Identity authProvider

SYNOPSIS
    gcloud agent-identity auth-providers test-iam-permissions
        (AUTH_PROVIDER : --location=LOCATION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Returns permissions that a caller has on the specified resource.

EXAMPLES
    To test if the caller has 'agentidentity.authProviders.get' permission on
    an authProvider, run:

        $ gcloud agent-identity auth-providers test-iam-permissions \
            my-auth-provider --location=us-central1 \
            --permissions=agentidentity.authProviders.get \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     AuthProvider resource - The authProvider for which to test permissions.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument auth_provider on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       AUTH_PROVIDER
          ID of the authProvider or fully qualified identifier for the
          authProvider.

          To set the auth_provider attribute:
          + provide the argument auth_provider on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the authProvider resource.

          To set the location attribute:
          + provide the argument auth_provider on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --permissions=[PERMISSIONS,...]
        The permissions to test.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the agentidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/iam/docs/

NOTES
    These variants are also available:

        $ gcloud alpha agent-identity auth-providers test-iam-permissions

        $ gcloud beta agent-identity auth-providers test-iam-permissions
```

### gcloud beta agent-identity auth-providers test-iam-permissions

```text
NAME
    gcloud beta agent-identity auth-providers test-iam-permissions - test IAM
        permissions for an Agent Identity authProvider

SYNOPSIS
    gcloud beta agent-identity auth-providers test-iam-permissions
        (AUTH_PROVIDER : --location=LOCATION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers test-iam-permissions

```text
NAME
    gcloud alpha agent-identity auth-providers test-iam-permissions - test IAM
        permissions for an Agent Identity authProvider

SYNOPSIS
    gcloud alpha agent-identity auth-providers test-iam-permissions
        (AUTH_PROVIDER : --location=LOCATION) --permissions=[PERMISSIONS,...]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Group | Description |
| --- | --- | --- | --- | --- |
| `gcloud agent-identity auth-providers test-iam-permissions` | `AUTH_PROVIDER` | POSITIONAL ARGUMENTS | This must be specified. | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud agent-identity auth-providers test-iam-permissions` | `--location=LOCATION` | POSITIONAL ARGUMENTS | This must be specified. | The location id of the authProvider resource. |
| `gcloud agent-identity auth-providers test-iam-permissions` | `--permissions=[PERMISSIONS,...]` | REQUIRED FLAGS | — | The permissions to test. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description, verbatim. Group lists, from the outermost, the conditions that the help gives for the groups an argument is nested in (for example "This must be specified. / At most one of these can be specified:") and the first sentence of the help line that introduces its sub-group (for example "Configuration for 3-legged OAuth (3LO) authentication."): a condition such as "At most one of these" applies to the sub-groups listed under it, and the flags of one sub-group are used together; a flag in REQUIRED FLAGS is required only as those conditions say; sub-groups and the conditions inside each description (such as "must be specified if any of the other arguments in this group are specified") are in the help text. Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples only; the rest of the help text above is verbatim): the `test-iam-permissions` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/test-iam-permissions (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

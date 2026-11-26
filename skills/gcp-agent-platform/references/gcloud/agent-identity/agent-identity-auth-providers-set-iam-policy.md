---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/set-iam-policy
---

# gcloud agent-identity auth-providers set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-identity auth-providers set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud agent-identity auth-providers set-iam-policy - set the IAM policy
        for an Agent Identity authProvider

SYNOPSIS
    gcloud agent-identity auth-providers set-iam-policy
        (AUTH_PROVIDER : --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command replaces the existing IAM policy for an authProvider, given an
    authProvider and a file encoded in JSON or YAML that contains the IAM
    policy.

POSITIONAL ARGUMENTS
     AuthProvider resource - The authProvider for which to set the IAM policy.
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

     POLICY_FILE
        Path to a local JSON or YAML formatted file containing a valid policy.

        The output of the get-iam-policy command is a valid file, as is any
        JSON or YAML file conforming to the structure of a Policy
        (https://cloud.google.com/iam/reference/rest/v1/Policy).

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

        $ gcloud alpha agent-identity auth-providers set-iam-policy

        $ gcloud beta agent-identity auth-providers set-iam-policy
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud agent-identity auth-providers get-iam-policy my-auth-provider \
    --location=us-central1 \
    --project=PROJECT_ID
```

### gcloud beta agent-identity auth-providers set-iam-policy

```text
NAME
    gcloud beta agent-identity auth-providers set-iam-policy - set the IAM
        policy for an Agent Identity authProvider

SYNOPSIS
    gcloud beta agent-identity auth-providers set-iam-policy
        (AUTH_PROVIDER : --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers set-iam-policy

```text
NAME
    gcloud alpha agent-identity auth-providers set-iam-policy - set the IAM
        policy for an Agent Identity authProvider

SYNOPSIS
    gcloud alpha agent-identity auth-providers set-iam-policy
        (AUTH_PROVIDER : --location=LOCATION) POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Group | Description |
| --- | --- | --- | --- | --- |
| `gcloud agent-identity auth-providers set-iam-policy` | `AUTH_PROVIDER` | POSITIONAL ARGUMENTS | This must be specified. | ID of the authProvider or fully qualified identifier for the authProvider. |
| `gcloud agent-identity auth-providers set-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | This must be specified. | The location id of the authProvider resource. |
| `gcloud agent-identity auth-providers set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | This must be specified. | Path to a local JSON or YAML formatted file containing a valid policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description, verbatim. Group lists, from the outermost, the conditions that the help gives for the groups an argument is nested in (for example "This must be specified. / At most one of these can be specified:") and the first sentence of the help line that introduces its sub-group (for example "Configuration for 3-legged OAuth (3LO) authentication."): a condition such as "At most one of these" applies to the sub-groups listed under it, and the flags of one sub-group are used together; a flag in REQUIRED FLAGS is required only as those conditions say; sub-groups and the conditions inside each description (such as "must be specified if any of the other arguments in this group are specified") are in the help text. Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Text taken verbatim (except the examples marked Adapted (see the Removed line above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Removed line above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

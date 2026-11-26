---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/set-iam-policy
---

# gcloud agent-identity auth-providers set-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-identity auth-providers set-iam-policy

Adapted (not in the official docs): in the EXAMPLES of this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`) and first save the current policy of the same resource with `get-iam-policy` into the policy file; the rest of the help text is verbatim (see Notes).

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

EXAMPLES
    The following command will read an IAM policy defined in a JSON file
    'policy.json' and set it for an authProvider with identifier
    'my-auth-provider' and location 'us-central1':

        $ gcloud agent-identity auth-providers get-iam-policy \
            my-auth-provider --location=us-central1 \
            --project=PROJECT_ID \
            --format=json > policy.json

        $ gcloud agent-identity auth-providers set-iam-policy \
            my-auth-provider policy.json --location=us-central1 \
            --project=PROJECT_ID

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

## Notes

- Corrected from the official docs (IAM policy examples only; the rest of the help text above is verbatim): the `set-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named resource in another project could get the binding changed or its whole policy replaced; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Read-modify-write (not in the official examples): `set-iam-policy` replaces the whole policy with the file, so a file without the existing bindings revokes them. The examples here first save the current policy of the same resource with the matching `get-iam-policy` command into the policy file (the POLICY_FILE description says "The output of the get-iam-policy command is a valid file"); keep its bindings, conditions and `etag`, edit only the bindings you need, and then run `set-iam-policy` with that file; with the `etag` in the file, the call fails if the policy changed in the meantime instead of overwriting the concurrent change.
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/set-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

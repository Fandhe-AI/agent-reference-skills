---
source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/remove-iam-policy-binding
---

# gcloud agent-identity auth-providers remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud agent-identity auth-providers remove-iam-policy-binding

```text
NAME
    gcloud agent-identity auth-providers remove-iam-policy-binding - remove IAM
        policy binding from an Agent Identity authProvider

SYNOPSIS
    gcloud agent-identity auth-providers remove-iam-policy-binding
        (AUTH_PROVIDER : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from the IAM policy of an Agent Identity
    authProvider. One binding consists of a member, and a role.

EXAMPLES
    To remove an IAM policy binding for the role of 'roles/agentidentity.user'
    for the user 'test-user@gmail.com' with authProvider 'my-auth-provider' and
    location 'us-central1', run:

        $ gcloud agent-identity auth-providers remove-iam-policy-binding \
            my-auth-provider --location='us-central1' \
            --member='user:test-user@gmail.com' \
            --role='roles/agentidentity.user'

POSITIONAL ARGUMENTS
     AuthProvider resource - The authProvider for which to remove the IAM
     policy binding. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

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
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@gmail.com, group:admins@example.com,
        serviceAccount:test123@example.domain.com, or
        domain:example.domain.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@gmail.com?uid=123456789012345678901.

        Some resources also accept the following special values:
        * allUsers - Special identifier that represents anyone who is on the
          internet, with or without a Google account.
        * allAuthenticatedUsers - Special identifier that represents anyone
          who is authenticated with a Google account or a service account.

     --role=ROLE
        The role to remove the principal from.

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

        $ gcloud alpha agent-identity auth-providers \
            remove-iam-policy-binding

        $ gcloud beta agent-identity auth-providers remove-iam-policy-binding
```

### gcloud beta agent-identity auth-providers remove-iam-policy-binding

```text
NAME
    gcloud beta agent-identity auth-providers remove-iam-policy-binding -
        remove IAM policy binding from an Agent Identity authProvider

SYNOPSIS
    gcloud beta agent-identity auth-providers remove-iam-policy-binding
        (AUTH_PROVIDER : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha agent-identity auth-providers remove-iam-policy-binding

```text
NAME
    gcloud alpha agent-identity auth-providers remove-iam-policy-binding -
        remove IAM policy binding from an Agent Identity authProvider

SYNOPSIS
    gcloud alpha agent-identity auth-providers remove-iam-policy-binding
        (AUTH_PROVIDER : --location=LOCATION) --member=PRINCIPAL --role=ROLE
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Target project: the `remove-iam-policy-binding` examples on this page (verbatim from `gcloud help`) pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property; pass `--project=PROJECT_ID` or the fully qualified resource name so that a same-named resource in another project does not get the binding changed.
- Example principal: the IAM examples on this page use `test-user@gmail.com` (verbatim from `gcloud help`), an address on a real email domain rather than a reserved example domain; replace it with the principal you have approval to grant or remove before running the example, because running it unchanged binds the role for that account if it exists (use a reserved `example.com` address only for syntax checks).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/agent-identity/auth-providers/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

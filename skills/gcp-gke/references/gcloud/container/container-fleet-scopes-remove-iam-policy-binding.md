---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/scopes/remove-iam-policy-binding
---

# gcloud container fleet scopes remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet scopes remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use placeholders for principals on real email domains and use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes); the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet scopes remove-iam-policy-binding - remove IAM policy
        binding of a Fleet Scope

SYNOPSIS
    gcloud container fleet scopes remove-iam-policy-binding SCOPE
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an IAM policy binding from the IAM policy of a scope. One binding
    consists of a member, and a role.

EXAMPLES
    To remove an IAM policy binding for the role of 'ROLE_ID'
    for the user 'PRINCIPAL_EMAIL' with scope 'my-scope', run:

        $ gcloud container fleet scopes remove-iam-policy-binding my-scope \
            --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID'

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.

POSITIONAL ARGUMENTS
     Scope resource - The scope for which to remove IAM policy binding from.
     This represents a Cloud resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument scope on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument scope on the command line with a fully specified
        name;
      * global is the only supported location.

     This must be specified.

       SCOPE
          ID of the scope or fully qualified identifier for the scope.

          To set the scope attribute:
          + provide the argument scope on the command line.

REQUIRED FLAGS
     --member=PRINCIPAL
        The principal to remove the binding for. Should be of the form
        user|group|serviceAccount:email or domain:domain.

        Examples: user:test-user@example.com, group:admins@example.com,
        serviceAccount:SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com, or
        domain:example.com.

        Deleted principals have an additional deleted: prefix and a ?uid=UID
        suffix, where UID is a unique identifier for the principal. Example:
        deleted:user:test-user@example.com?uid=123456789012345678901.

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
    This command uses the gkehub/v1 API. The full documentation for this API
    can be found at:
    https://cloud.google.com/anthos/multicluster-management/connect/registering-a-cluster

NOTES
    These variants are also available:

        $ gcloud alpha container fleet scopes remove-iam-policy-binding

        $ gcloud beta container fleet scopes remove-iam-policy-binding
```

### gcloud beta container fleet scopes remove-iam-policy-binding

```text
NAME
    gcloud beta container fleet scopes remove-iam-policy-binding - remove IAM
        policy binding of a Fleet Scope

SYNOPSIS
    gcloud beta container fleet scopes remove-iam-policy-binding SCOPE
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet scopes remove-iam-policy-binding

```text
NAME
    gcloud alpha container fleet scopes remove-iam-policy-binding - remove IAM
        policy binding of a Fleet Scope

SYNOPSIS
    gcloud alpha container fleet scopes remove-iam-policy-binding SCOPE
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Role ID: `gcloud help` writes `roles/gkehub.scopeUser` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/scopes/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

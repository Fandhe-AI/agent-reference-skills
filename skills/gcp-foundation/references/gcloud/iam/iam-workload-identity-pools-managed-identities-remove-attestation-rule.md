---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/managed-identities/remove-attestation-rule
---

# gcloud iam workload-identity-pools managed-identities remove-attestation-rule

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workload-identity-pools managed-identities remove-attestation-rule

Adapted (not in the official docs): in this help text, the `remove-attestation-rule` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MANAGED_IDENTITY_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workload-identity-pools managed-identities
        remove-attestation-rule - remove an attestation rule on a workload
        identity pool managed identity

SYNOPSIS
    gcloud iam workload-identity-pools managed-identities
        remove-attestation-rule
        (MANAGED_IDENTITY : --location=LOCATION --namespace=NAMESPACE
          --workload-identity-pool=WORKLOAD_IDENTITY_POOL)
        --google-cloud-resource=GOOGLE_CLOUD_RESOURCE [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove an attestation rule on a workload identity pool managed identity.

EXAMPLES
    The following command removes an attestation rule with a Google Cloud
    resource on a workload identity pool managed identity MANAGED_IDENTITY_ID.

        $ gcloud iam workload-identity-pools managed-identities \
            remove-attestation-rule MANAGED_IDENTITY_ID \
            --namespace="my-namespace" \
            --workload-identity-pool="my-workload-identity-pool" \
            --location="global" \
            --google-cloud-resource="//compute.googleapis.com/projects/PROJECT_ID/type/Instance/attached_service_account.uid/12345" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload identity pool managed identity resource - The workload identity
     pool managed identity to remove attestation rule on. The arguments in this
     group can be used to specify the attributes of this resource. (NOTE) Some
     attributes are not given arguments in this group but can be set in other
     ways.

     To set the project attribute:
      * provide the argument managed_identity on the command line with a
        fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       MANAGED_IDENTITY
          ID of the workload identity pool managed identity or fully qualified
          identifier for the workload identity pool managed identity.

          To set the managed_identity attribute:
          + provide the argument managed_identity on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument managed_identity on the command line with a
            fully specified name;
          + provide the argument --location on the command line.

       --namespace=NAMESPACE
          The ID to use for the namespace. This value must be 2-63 characters,
          and may contain the characters [a-z0-9-]. The prefix gcp- is reserved
          for use by Google, and may not be specified.

          To set the namespace attribute:
          + provide the argument managed_identity on the command line with a
            fully specified name;
          + provide the argument --namespace on the command line.

       --workload-identity-pool=WORKLOAD_IDENTITY_POOL
          The ID to use for the pool, which becomes the final component of the
          resource name. This value should be 4-32 characters, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the workload-identity-pool attribute:
          + provide the argument managed_identity on the command line with a
            fully specified name;
          + provide the argument --workload-identity-pool on the command
            line.

REQUIRED FLAGS
     --google-cloud-resource=GOOGLE_CLOUD_RESOURCE
        A single workload operating on Google Cloud. This will be set in the
        attestation rule to be added.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workload-identity-pools managed-identities remove-attestation-rule` | `MANAGED_IDENTITY` | POSITIONAL ARGUMENTS | ID of the workload identity pool managed identity or fully qualified identifier for the workload identity pool managed identity. |
| `gcloud iam workload-identity-pools managed-identities remove-attestation-rule` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam workload-identity-pools managed-identities remove-attestation-rule` | `--namespace=NAMESPACE` | POSITIONAL ARGUMENTS | The ID to use for the namespace. |
| `gcloud iam workload-identity-pools managed-identities remove-attestation-rule` | `--workload-identity-pool=WORKLOAD_IDENTITY_POOL` | POSITIONAL ARGUMENTS | The ID to use for the pool, which becomes the final component of the resource name. |
| `gcloud iam workload-identity-pools managed-identities remove-attestation-rule` | `--google-cloud-resource=GOOGLE_CLOUD_RESOURCE` | REQUIRED FLAGS | A single workload operating on Google Cloud. |
| `gcloud iam workload-identity-pools managed-identities remove-attestation-rule` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `remove-attestation-rule` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`MANAGED_IDENTITY_ID`, `PROJECT_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/managed-identities/remove-attestation-rule (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

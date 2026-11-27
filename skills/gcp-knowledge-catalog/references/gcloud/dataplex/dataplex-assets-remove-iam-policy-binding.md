---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/assets/remove-iam-policy-binding
---

# gcloud dataplex assets remove-iam-policy-binding

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud dataplex assets remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use placeholders for principals on real email domains; the other email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud dataplex assets remove-iam-policy-binding - remove IAM policy
        binding from a Dataplex asset resource

SYNOPSIS
    gcloud dataplex assets remove-iam-policy-binding
        (ASSET : --lake=LAKE --location=LOCATION --zone=ZONE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Remove IAM policy binding from a Dataplex asset resource.

EXAMPLES
    To remove an IAM policy binding for the role of roles/dataplex.viewer for
    the user test-user@example.com from asset test-asset in zone test-zone in
    lake test-lake in location us-central, run:

        $ gcloud dataplex assets remove-iam-policy-binding test-asset \
            --location=us-central1 --lake=test-lake --zone=test-zone \
            --role=roles/dataplex.viewer --member=user:PRINCIPAL_EMAIL

    See https://cloud.google.com/dataplex/docs/iam-roles for details of policy
    role and member types.

POSITIONAL ARGUMENTS
     Assets resource - Arguments and flags that define the Dataplex asset you
     want to remove IAM policy binding from. The arguments in this group can be
     used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument asset on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ASSET
          ID of the assets or fully qualified identifier for the assets.

          To set the asset attribute:
          + provide the argument asset on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --lake=LAKE
          The identifier of the Dataplex lake resource.

          To set the lake attribute:
          + provide the argument asset on the command line with a fully
            specified name;
          + provide the argument --lake on the command line.

       --location=LOCATION
          The location of the Dataplex resource.

          To set the location attribute:
          + provide the argument asset on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property dataplex/location.

       --zone=ZONE
          The identifier of the Dataplex zone resource.

          To set the zone attribute:
          + provide the argument asset on the command line with a fully
            specified name;
          + provide the argument --zone on the command line.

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

NOTES
    This variant is also available:

        $ gcloud alpha dataplex assets remove-iam-policy-binding
```

### gcloud alpha dataplex assets remove-iam-policy-binding

```text
NAME
    gcloud alpha dataplex assets remove-iam-policy-binding - remove IAM policy
        binding from a Dataplex asset resource

SYNOPSIS
    gcloud alpha dataplex assets remove-iam-policy-binding
        (ASSET : --lake=LAKE --location=LOCATION --zone=ZONE)
        --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `test-user@gmail.com`, `test123@example.domain.com`, `domain:example.domain.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `test-user@example.com` for `test-user@gmail.com`, `SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com` for `test123@example.domain.com`, `domain:example.com` for `domain:example.domain.com`.
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `foo@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `foo@gmail.com` (replace it with the principal you have approval to change).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataplex/assets/remove-iam-policy-binding (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

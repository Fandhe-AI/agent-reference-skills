---
source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/single-tenant-hsm/create
---

# gcloud kms single-tenant-hsm create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud kms single-tenant-hsm create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud kms single-tenant-hsm create - create a single tenant HSM instance

SYNOPSIS
    gcloud kms single-tenant-hsm create --location=LOCATION
        --total-approver-count=TOTAL_APPROVER_COUNT [--key-portability-enabled]
        [--single-tenant-hsm-instance-id=SINGLE_TENANT_HSM_INSTANCE_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a single tenant HSM instance within the
    location us-central1 with a total approver count of 3:

        $ gcloud kms single-tenant-hsm create --location=us-central1 \
            --total-approver-count=3 \
            --project=PROJECT_ID

    The following command creates a single tenant HSM instance within the
    location us-central1 with a total approver count of 3, and the single
    tenant HSM instance ID my_stchi:

        $ gcloud kms single-tenant-hsm create --location=us-central1 \
            --total-approver-count=3 \
            --single-tenant-hsm-instance-id=my_stchi \
            --project=PROJECT_ID

REQUIRED FLAGS
     Location resource - The KMS location resource. This represents a Cloud
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --location on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       --location=LOCATION
          ID of the location or fully qualified identifier for the location.

          To set the location attribute:
          + provide the argument --location on the command line.

     --total-approver-count=TOTAL_APPROVER_COUNT
        The total number of approvers. This is the N value used for M of N
        quorum auth. Must be greater than or equal to 3 and less than or equal
        to 16.

OPTIONAL FLAGS
     --key-portability-enabled
        If set, the single tenant HSM instance will be able to perform key
        portability operations.

     --single-tenant-hsm-instance-id=SINGLE_TENANT_HSM_INSTANCE_ID
        Specify an ID for the single tenant HSM instance. It must be unique
        within a location and match the regular expression [a-zA-Z0-9-]{1,63}.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha kms single-tenant-hsm create

        $ gcloud beta kms single-tenant-hsm create
```

### gcloud beta kms single-tenant-hsm create

```text
NAME
    gcloud beta kms single-tenant-hsm create - create a single tenant HSM
        instance

SYNOPSIS
    gcloud beta kms single-tenant-hsm create --location=LOCATION
        --total-approver-count=TOTAL_APPROVER_COUNT [--key-portability-enabled]
        [--single-tenant-hsm-instance-id=SINGLE_TENANT_HSM_INSTANCE_ID]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha kms single-tenant-hsm create

```text
NAME
    gcloud alpha kms single-tenant-hsm create - create a single tenant HSM
        instance

SYNOPSIS
    gcloud alpha kms single-tenant-hsm create --location=LOCATION
        --total-approver-count=TOTAL_APPROVER_COUNT [--key-portability-enabled]
        [--single-tenant-hsm-instance-id=SINGLE_TENANT_HSM_INSTANCE_ID]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud kms single-tenant-hsm create` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud kms single-tenant-hsm create` | `--total-approver-count=TOTAL_APPROVER_COUNT` | REQUIRED FLAGS | The total number of approvers. |
| `gcloud kms single-tenant-hsm create` | `--key-portability-enabled` | OPTIONAL FLAGS | If set, the single tenant HSM instance will be able to perform key portability operations. |
| `gcloud kms single-tenant-hsm create` | `--single-tenant-hsm-instance-id=SINGLE_TENANT_HSM_INSTANCE_ID` | OPTIONAL FLAGS | Specify an ID for the single tenant HSM instance. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (the help text above differs only where marked Adapted): the second `create` example passes `--single-tenant-hsm-instance-id=my_stchi`, but the `--single-tenant-hsm-instance-id` description on this page says the ID must "match the regular expression [a-zA-Z0-9-]{1,63}", which does not allow `_`. Adapted (not in the official docs): `gcloud kms single-tenant-hsm create --location=us-central1 --total-approver-count=3 --single-tenant-hsm-instance-id=my-stchi`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/kms/single-tenant-hsm/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

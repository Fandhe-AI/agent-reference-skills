---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/scim-tenants/delete
---

# gcloud iam workforce-pools providers scim-tenants delete

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workforce-pools providers scim-tenants delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `WORKFORCE_POOL_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workforce-pools providers scim-tenants delete - delete an IAM
        workforce identity pool provider SCIM tenant

SYNOPSIS
    gcloud iam workforce-pools providers scim-tenants delete
        (SCIM_TENANT : --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL) [--hard-delete]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete an existing SCIM tenant associated with a specific workforce
    identity pool provider. This operation marks the tenant for deletion, and
    it may be recoverable using the undelete command for a period.

EXAMPLES
    To delete a SCIM tenant with ID SCIM_TENANT_ID under provider PROVIDER_ID
    in pool WORKFORCE_POOL_ID located in global:

        $ gcloud iam workforce-pools providers scim-tenants delete \
            SCIM_TENANT_ID --location=global --workforce-pool=WORKFORCE_POOL_ID \
            --provider=PROVIDER_ID \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workforce pool provider scim tenant resource - The SCIM tenant to delete.
     The arguments in this group can be used to specify the attributes of this
     resource.

     This must be specified.

       SCIM_TENANT
          ID of the workforce pool provider scim tenant or fully qualified
          identifier for the workforce pool provider scim tenant.

          To set the scim_tenant attribute:
          + provide the argument scim_tenant on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location for the workforce pool.

          To set the location attribute:
          + provide the argument scim_tenant on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --provider=PROVIDER
          The ID to use for the workforce pool provider, which becomes the
          final component of the resource name. This value must be unique
          within the workforce pool, 4-32 characters in length, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the provider attribute:
          + provide the argument scim_tenant on the command line with a fully
            specified name;
          + provide the argument --provider on the command line.

       --workforce-pool=WORKFORCE_POOL
          The ID to use for the workforce pool, which becomes the final
          component of the resource name. This value must be a globally unique
          string of 6 to 63 lowercase letters, digits, or hyphens. It must
          start with a letter, and cannot have a trailing hyphen. The prefix
          gcp- is reserved for use by Google, and may not be specified.

          To set the workforce-pool attribute:
          + provide the argument scim_tenant on the command line with a fully
            specified name;
          + provide the argument --workforce-pool on the command line.

FLAGS
     --hard-delete
        Deletes the SCIM tenant immediately. This operation cannot be undone.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the iam/v1 API. The full documentation for this API can
    be found at: https://cloud.google.com/iam/

NOTES
    These variants are also available:

        $ gcloud alpha iam workforce-pools providers scim-tenants delete

        $ gcloud beta iam workforce-pools providers scim-tenants delete
```

### gcloud beta iam workforce-pools providers scim-tenants delete

```text
NAME
    gcloud beta iam workforce-pools providers scim-tenants delete - delete an
        IAM workforce identity pool provider SCIM tenant

SYNOPSIS
    gcloud beta iam workforce-pools providers scim-tenants delete
        (SCIM_TENANT : --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL) [--hard-delete]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workforce-pools providers scim-tenants delete

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants delete - delete an
        IAM workforce identity pool provider SCIM tenant

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants delete
        (SCIM_TENANT : --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL) [--hard-delete]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workforce-pools providers scim-tenants delete` | `SCIM_TENANT` | POSITIONAL ARGUMENTS | ID of the workforce pool provider scim tenant or fully qualified identifier for the workforce pool provider scim tenant. |
| `gcloud iam workforce-pools providers scim-tenants delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud iam workforce-pools providers scim-tenants delete` | `--provider=PROVIDER` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants delete` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud iam workforce-pools providers scim-tenants delete` | `--hard-delete` | FLAGS | Deletes the SCIM tenant immediately. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `WORKFORCE_POOL_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workforce-pools/providers/scim-tenants/delete (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

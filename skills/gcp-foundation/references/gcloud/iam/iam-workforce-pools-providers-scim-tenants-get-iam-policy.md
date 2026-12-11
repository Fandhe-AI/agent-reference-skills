---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/iam/workforce-pools/providers/scim-tenants/get-iam-policy
---

# gcloud iam workforce-pools providers scim-tenants get-iam-policy

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy

Adapted (not in the official docs): in this help text, the IAM policy examples name the target project (`--project=PROJECT_ID`); the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`, `SCIM_TENANT_ID`, `WORKFORCE_POOL_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy -
        get the IAM policy for a SCIM tenant

SYNOPSIS
    gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy
        (SCIM_TENANT : --location=LOCATION
          --provider=PROVIDER --workforce-pool=WORKFORCE_POOL)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command gets the IAM policy for the SCIM tenant with ID
    SCIM_TENANT_ID under provider PROVIDER_ID in pool WORKFORCE_POOL_ID located in global:

        $ gcloud alpha iam workforce-pools providers scim-tenants \
            get-iam-policy SCIM_TENANT_ID --location=global \
            --workforce-pool=WORKFORCE_POOL_ID --provider=PROVIDER_ID \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `SCIM_TENANT` | POSITIONAL ARGUMENTS | ID of the workforce pool provider scim tenant or fully qualified identifier for the workforce pool provider scim tenant. |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location for the workforce pool. |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `--provider=PROVIDER` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool provider, which becomes the final component of the resource name. |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `--workforce-pool=WORKFORCE_POOL` | POSITIONAL ARGUMENTS | The ID to use for the workforce pool, which becomes the final component of the resource name. |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha iam workforce-pools providers scim-tenants get-iam-policy` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (IAM policy examples): the `get-iam-policy` examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/iam/workforce-pools/providers/scim-tenants/get-iam-policy (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

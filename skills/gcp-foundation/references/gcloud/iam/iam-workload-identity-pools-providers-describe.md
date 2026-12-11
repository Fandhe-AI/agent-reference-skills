---
source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/providers/describe
---

# gcloud iam workload-identity-pools providers describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud iam workload-identity-pools providers describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud iam workload-identity-pools providers describe - describe a workload
        identity pool provider

SYNOPSIS
    gcloud iam workload-identity-pools providers describe
        (PROVIDER : --location=LOCATION
          --workload-identity-pool=WORKLOAD_IDENTITY_POOL)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a workload identity pool provider.

EXAMPLES
    The following command describes the workload identity pool provider with
    the ID PROVIDER_ID:

        $ gcloud iam workload-identity-pools providers describe \
            PROVIDER_ID \
            --workload-identity-pool="my-workload-identity-pool" \
            --location="global" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workload identity pool provider resource - The workload identity pool
     provider to describe. The arguments in this group can be used to specify
     the attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument provider on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       PROVIDER
          ID of the workload identity pool provider or fully qualified
          identifier for the workload identity pool provider.

          To set the provider attribute:
          + provide the argument provider on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location name.

          To set the location attribute:
          + provide the argument provider on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --workload-identity-pool=WORKLOAD_IDENTITY_POOL
          The ID to use for the pool, which becomes the final component of the
          resource name. This value should be 4-32 characters, and may contain
          the characters [a-z0-9-]. The prefix gcp- is reserved for use by
          Google, and may not be specified.

          To set the workload-identity-pool attribute:
          + provide the argument provider on the command line with a fully
            specified name;
          + provide the argument --workload-identity-pool on the command
            line.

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

        $ gcloud alpha iam workload-identity-pools providers describe

        $ gcloud beta iam workload-identity-pools providers describe
```

### gcloud beta iam workload-identity-pools providers describe

```text
NAME
    gcloud beta iam workload-identity-pools providers describe - describe a
        workload identity pool provider

SYNOPSIS
    gcloud beta iam workload-identity-pools providers describe
        (PROVIDER : --location=LOCATION
          --workload-identity-pool=WORKLOAD_IDENTITY_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha iam workload-identity-pools providers describe

```text
NAME
    gcloud alpha iam workload-identity-pools providers describe - describe a
        workload identity pool provider

SYNOPSIS
    gcloud alpha iam workload-identity-pools providers describe
        (PROVIDER : --location=LOCATION
          --workload-identity-pool=WORKLOAD_IDENTITY_POOL)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud iam workload-identity-pools providers describe` | `PROVIDER` | POSITIONAL ARGUMENTS | ID of the workload identity pool provider or fully qualified identifier for the workload identity pool provider. |
| `gcloud iam workload-identity-pools providers describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location name. |
| `gcloud iam workload-identity-pools providers describe` | `--workload-identity-pool=WORKLOAD_IDENTITY_POOL` | POSITIONAL ARGUMENTS | The ID to use for the pool, which becomes the final component of the resource name. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the provider ID `my-workload-identity-pool-provider` (34 characters) exceeds the 4-32 character limit of a provider ID, so the runnable form uses `my-provider`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/workload-identity-pools/providers/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

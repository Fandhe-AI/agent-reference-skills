---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/workload-identity/scope-tenancy-pool
---

# gcloud container fleet workload-identity scope-tenancy-pool

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet workload-identity scope-tenancy-pool set

Adapted (not in the official docs): in this help text, the `set` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet workload-identity scope-tenancy-pool set - set Scope
        Tenancy Pool

SYNOPSIS
    gcloud container fleet workload-identity scope-tenancy-pool set
        WORKLOAD_IDENTITY_POOL [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Set the scope tenancy pool for a fleet.

EXAMPLES
    To set the scope tenancy pool using a fully qualified identifier for the
    Workload Identity Pool:

        $ gcloud container fleet workload-identity scope-tenancy-pool set \
            projects/PROJECT_ID/locations/global/workloadIdentityPools/test-pool

    To set the scope tenancy pool using a Workload Identity Pool ID and
    project:

        $ gcloud container fleet workload-identity scope-tenancy-pool set \
            test-pool --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Workloadidentitypool resource - The group of arguments defining a Workload
     Identity Pool. This represents a Cloud resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument WORKLOAD_IDENTITY_POOL on the command line with
        a fully specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument WORKLOAD_IDENTITY_POOL on the command line with
        a fully specified name;
      * provide the argument --location on the command line;
      * set the property gkehub/location.

     This must be specified.

       WORKLOAD_IDENTITY_POOL
          ID of the workloadidentitypool or fully qualified identifier for the
          workloadidentitypool.

          To set the workloadidentitypool attribute:
          + provide the argument WORKLOAD_IDENTITY_POOL on the command line.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet workload-identity \
            scope-tenancy-pool set

        $ gcloud beta container fleet workload-identity scope-tenancy-pool \
            set
```

### gcloud container fleet workload-identity scope-tenancy-pool unset

Adapted (not in the official docs): in this help text, the `unset` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet workload-identity scope-tenancy-pool unset - unset
        Scope Tenancy Pool

SYNOPSIS
    gcloud container fleet workload-identity scope-tenancy-pool unset
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Unset the scope tenancy pool for a fleet.

EXAMPLES
    To unset the scope tenancy pool, run:

        $ gcloud container fleet workload-identity scope-tenancy-pool unset \
            --project=PROJECT_ID

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet workload-identity \
            scope-tenancy-pool unset

        $ gcloud beta container fleet workload-identity scope-tenancy-pool \
            unset
```

### gcloud beta container fleet workload-identity scope-tenancy-pool set

```text
NAME
    gcloud beta container fleet workload-identity scope-tenancy-pool set - set
        Scope Tenancy Pool

SYNOPSIS
    gcloud beta container fleet workload-identity scope-tenancy-pool set
        WORKLOAD_IDENTITY_POOL [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta container fleet workload-identity scope-tenancy-pool unset

```text
NAME
    gcloud beta container fleet workload-identity scope-tenancy-pool unset -
        unset Scope Tenancy Pool

SYNOPSIS
    gcloud beta container fleet workload-identity scope-tenancy-pool unset
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet workload-identity scope-tenancy-pool set

```text
NAME
    gcloud alpha container fleet workload-identity scope-tenancy-pool set - set
        Scope Tenancy Pool

SYNOPSIS
    gcloud alpha container fleet workload-identity scope-tenancy-pool set
        WORKLOAD_IDENTITY_POOL [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet workload-identity scope-tenancy-pool unset

```text
NAME
    gcloud alpha container fleet workload-identity scope-tenancy-pool unset -
        unset Scope Tenancy Pool

SYNOPSIS
    gcloud alpha container fleet workload-identity scope-tenancy-pool unset
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet workload-identity scope-tenancy-pool set` | `WORKLOAD_IDENTITY_POOL` | POSITIONAL ARGUMENTS | ID of the workloadidentitypool or fully qualified identifier for the workloadidentitypool. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `set` / `unset` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/workload-identity/scope-tenancy-pool (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

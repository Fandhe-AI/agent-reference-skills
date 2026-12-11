---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/reconcile-networking
---

# gcloud sql instances reconcile-networking

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances reconcile-networking

Adapted (not in the official docs): in this help text, the `reconcile-networking` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql instances reconcile-networking - reconciles network
        infrastructure for a Cloud SQL instance

SYNOPSIS
    gcloud sql instances reconcile-networking INSTANCE [--async] [--force]
        [--networks=[NETWORK,...]] [--psc-dns] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Reconciles network infrastructure (e.g. Service Connection Maps, Automated
    DNS Records) for a Cloud SQL instance.

EXAMPLES
    To reconcile PSC DNS networking for a Cloud SQL instance:

        $ gcloud sql instances reconcile-networking instance-foo --psc-dns \
            --project=PROJECT_ID

    To reconcile PSC DNS networking for specific consumer VPC networks:

        $ gcloud sql instances reconcile-networking instance-foo --psc-dns \
          --networks=projects/PROJECT_ID/global/networks/n1,projects/PROJECT_ID/global/networks/n2 \
          --project=PROJECT_ID

    To force PSC DNS reconciliation:

        $ gcloud sql instances reconcile-networking instance-foo --psc-dns \
          --force \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --force
        Forces service connection mapping disablement and enablement during PSC
        networking reconciliation. Bypasses safety checks and may cause
        transient connectivity disruption for connected VPCs while the
        networking settings are reapplied.

     --networks=[NETWORK,...]
        List of specific consumer VPC networks to reconcile, specified as full
        resource paths (e.g.
        projects/my-consumer-project/global/networks/prod-vpc). If omitted,
        reconciles all consumer networks associated with the instance.

     --psc-dns
        Reconciles the instance's Private Service Connect (PSC) DNS records. If
        the DNS zones or records associated with the PSC endpoints are missing
        or incorrect, they will be recreated or updated.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha sql instances reconcile-networking

        $ gcloud beta sql instances reconcile-networking
```

### gcloud beta sql instances reconcile-networking

```text
NAME
    gcloud beta sql instances reconcile-networking - reconciles network
        infrastructure for a Cloud SQL instance

SYNOPSIS
    gcloud beta sql instances reconcile-networking INSTANCE [--async] [--force]
        [--networks=[NETWORK,...]] [--psc-dns] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha sql instances reconcile-networking

```text
NAME
    gcloud alpha sql instances reconcile-networking - reconciles network
        infrastructure for a Cloud SQL instance

SYNOPSIS
    gcloud alpha sql instances reconcile-networking INSTANCE [--async]
        [--force] [--networks=[NETWORK,...]] [--psc-dns] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances reconcile-networking` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql instances reconcile-networking` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql instances reconcile-networking` | `--force` | FLAGS | Forces service connection mapping disablement and enablement during PSC networking reconciliation. |
| `gcloud sql instances reconcile-networking` | `--networks=[NETWORK,...]` | FLAGS | List of specific consumer VPC networks to reconcile, specified as full resource paths (e.g. projects/my-consumer-project/global/networks/prod-vpc). |
| `gcloud sql instances reconcile-networking` | `--psc-dns` | FLAGS | Reconciles the instance's Private Service Connect (PSC) DNS records. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `reconcile-networking` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/reconcile-networking (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

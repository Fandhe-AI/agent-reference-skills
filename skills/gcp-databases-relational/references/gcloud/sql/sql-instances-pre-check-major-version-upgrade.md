---
source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/pre-check-major-version-upgrade
---

# gcloud sql instances pre-check-major-version-upgrade

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud sql instances pre-check-major-version-upgrade

Adapted (not in the official docs): in this help text, the `pre-check-major-version-upgrade` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud sql instances pre-check-major-version-upgrade - performs pre-checks
        for a major version upgrade of a Cloud SQL instance

SYNOPSIS
    gcloud sql instances pre-check-major-version-upgrade INSTANCE
        --target-database-version=TARGET_DATABASE_VERSION [--async]
        [--max-runtime=MAX_RUNTIME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud sql instances pre-check-major-version-upgrade performs pre-checks
    for a major version upgrade of a Cloud SQL instance.

EXAMPLES
    To perform pre-checks before upgrading a PostgreSQL instance to a target
    version (supported in both GA and Beta):

        $ gcloud sql instances pre-check-major-version-upgrade \
            test-instance --target-database-version=POSTGRES_15 \
            --project=PROJECT_ID

    To perform pre-checks before upgrading a MySQL instance to a target version
    (supported in Beta only):

        $ gcloud sql instances pre-check-major-version-upgrade \
            test-instance --target-database-version=MYSQL_8_0 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     INSTANCE
        Cloud SQL instance ID.

REQUIRED FLAGS
     --target-database-version=TARGET_DATABASE_VERSION
        Target database version for the upgrade.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --max-runtime=MAX_RUNTIME
        Maximum runtime for the pre-check, for example, 10m or 2h. Only
        applicable to Cloud SQL for MySQL instances. See $ gcloud topic
        datetimes for information on duration formats.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud beta sql instances pre-check-major-version-upgrade
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta sql instances pre-check-major-version-upgrade test-instance \
    --target-database-version=MYSQL_8_0 \
    --project=PROJECT_ID
```

### gcloud beta sql instances pre-check-major-version-upgrade

```text
NAME
    gcloud beta sql instances pre-check-major-version-upgrade - performs
        pre-checks for a major version upgrade of a Cloud SQL instance

SYNOPSIS
    gcloud beta sql instances pre-check-major-version-upgrade INSTANCE
        --target-database-version=TARGET_DATABASE_VERSION [--async]
        [--max-runtime=MAX_RUNTIME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud sql instances pre-check-major-version-upgrade` | `INSTANCE` | POSITIONAL ARGUMENTS | Cloud SQL instance ID. |
| `gcloud sql instances pre-check-major-version-upgrade` | `--target-database-version=TARGET_DATABASE_VERSION` | REQUIRED FLAGS | Target database version for the upgrade. |
| `gcloud sql instances pre-check-major-version-upgrade` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud sql instances pre-check-major-version-upgrade` | `--max-runtime=MAX_RUNTIME` | OPTIONAL FLAGS | Maximum runtime for the pre-check, for example, 10m or 2h. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `pre-check-major-version-upgrade` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (applied to both the help text above, where marked Adapted, and the runnable form): the help says the MySQL pre-check is "supported in Beta only", but its example runs the GA command `gcloud sql instances pre-check-major-version-upgrade`; the runnable form runs `gcloud beta sql instances pre-check-major-version-upgrade` (the beta command exists in 593.0.0). The PostgreSQL example is supported in both GA and Beta and needs no change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/sql/instances/pre-check-major-version-upgrade (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

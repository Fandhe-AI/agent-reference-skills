---
source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/user-workloads-config-maps/list
---

# gcloud composer environments user-workloads-config-maps list

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud composer environments user-workloads-config-maps list

Adapted (not in the official docs): in this help text, the `list` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud composer environments user-workloads-config-maps list - list user
        workloads ConfigMaps

SYNOPSIS
    gcloud composer environments user-workloads-config-maps list
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List user workloads ConfigMaps.

EXAMPLES
    To list user workloads ConfigMaps of the environment named env-1, run:

        $ gcloud composer environments user-workloads-config-maps list \
            --environment=env-1 \
            --location=LOCATION

REQUIRED FLAGS
     Environment resource - The environment to list user workloads ConfigMaps.
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument --environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --environment=ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument --environment on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument --environment on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha composer environments user-workloads-config-maps list

        $ gcloud beta composer environments user-workloads-config-maps list
```

### gcloud beta composer environments user-workloads-config-maps list

```text
NAME
    gcloud beta composer environments user-workloads-config-maps list - list
        user workloads ConfigMaps

SYNOPSIS
    gcloud beta composer environments user-workloads-config-maps list
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha composer environments user-workloads-config-maps list

```text
NAME
    gcloud alpha composer environments user-workloads-config-maps list - list
        user workloads ConfigMaps

SYNOPSIS
    gcloud alpha composer environments user-workloads-config-maps list
        (--environment=ENVIRONMENT : --location=LOCATION)
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud composer environments user-workloads-config-maps list` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments user-workloads-config-maps list` | `--location=LOCATION` | REQUIRED FLAGS | Region where Composer environment runs or in which to create the environment. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): the Managed Service for Apache Airflow documentation says "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." and "On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; the successor is Managed Airflow (Gen 3) (formerly Cloud Composer 3), or a later Managed Airflow (Gen 2) version.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/user-workloads-config-maps/list (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

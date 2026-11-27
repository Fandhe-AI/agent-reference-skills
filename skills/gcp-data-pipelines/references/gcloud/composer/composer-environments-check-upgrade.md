---
source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/check-upgrade
---

# gcloud composer environments check-upgrade

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud composer environments check-upgrade

Adapted (not in the official docs): in this help text, the `check-upgrade` example adds `--location=LOCATION`, which the SYNOPSIS requires with the short ID (the project is left as the help gives it) (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud composer environments check-upgrade - check that upgrading a Cloud
        Composer environment does not result in PyPI module conflicts

SYNOPSIS
    gcloud composer environments check-upgrade
        (ENVIRONMENT : --location=LOCATION) [--async]
        [--airflow-version=AIRFLOW_VERSION | --image-version=IMAGE_VERSION]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Check that upgrading a Cloud Composer environment does not result in PyPI
    module conflicts.

EXAMPLES
    To check that upgrading to the 'composer-1.16.5-airflow-1.10.15' image        in a Cloud Composer environment named 'env-1' does not cause
        PyPI package conflicts,
        run:

        $ gcloud composer environments check-upgrade env-1 \
            --image-version=composer-1.16.5-airflow-1.10.15 \
            --location=LOCATION

POSITIONAL ARGUMENTS
     Environment resource - The environment to check upgrade for. The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument environment on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ENVIRONMENT
          ID of the environment or fully qualified identifier for the
          environment.

          To set the environment attribute:
          + provide the argument environment on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Region where Composer environment runs or in which to create the
          environment.

          To set the location attribute:
          + provide the argument environment on the command line with a fully
            specified name;
          + provide the argument --location on the command line;
          + set the property composer/location.

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     Group of arguments for performing in-place environment upgrades.

     At most one of these can be specified:

       --airflow-version=AIRFLOW_VERSION
          Upgrade the environment to a later Apache Airflow version in-place.

          Must be of the form X[.Y[.Z]], where [] denotes optional fragments.
          Examples: 2, 2.3, 2.3.4.

          The Apache Airflow version is a semantic version or an alias in the
          form of major or major.minor version numbers, resolved to the latest
          matching Apache Airflow version supported in the current Cloud
          Composer version. The resolved version is stored in the upgraded
          environment.

       --image-version=IMAGE_VERSION
          Upgrade the environment to a later version in-place.

          The image version encapsulates the versions of both Cloud Composer
          and Apache Airflow. Must be of the form
          composer-A[.B.C[-D.E]]-airflow-X[.Y[.Z]], where [] denotes optional
          fragments.

          Examples: composer-2-airflow-2, composer-2-airflow-2.2,
          composer-2.1.2-airflow-2.3.4.

          The Cloud Composer portion of the image version is a semantic version
          or an alias in the form of major version number or latest, resolved
          to the current Cloud Composer version. The Apache Airflow portion of
          the image version is a semantic version or an alias in the form of
          major or major.minor version numbers, resolved to the latest matching
          Apache Airflow version supported in the given Cloud Composer version.
          The resolved versions are stored in the upgraded environment.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha composer environments check-upgrade

        $ gcloud beta composer environments check-upgrade
```

### gcloud beta composer environments check-upgrade

```text
NAME
    gcloud beta composer environments check-upgrade - check that upgrading a
        Cloud Composer environment does not result in PyPI module conflicts

SYNOPSIS
    gcloud beta composer environments check-upgrade
        (ENVIRONMENT : --location=LOCATION) [--async]
        [--airflow-version=AIRFLOW_VERSION | --image-version=IMAGE_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha composer environments check-upgrade

```text
NAME
    gcloud alpha composer environments check-upgrade - check that upgrading a
        Cloud Composer environment does not result in PyPI module conflicts

SYNOPSIS
    gcloud alpha composer environments check-upgrade
        (ENVIRONMENT : --location=LOCATION) [--async]
        [--airflow-version=AIRFLOW_VERSION | --image-version=IMAGE_VERSION]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud composer environments check-upgrade` | `ENVIRONMENT` | POSITIONAL ARGUMENTS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud composer environments check-upgrade` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Region where Composer environment runs or in which to create the environment. |
| `gcloud composer environments check-upgrade` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud composer environments check-upgrade` | `--airflow-version=AIRFLOW_VERSION` | FLAGS | Upgrade the environment to a later Apache Airflow version in-place. |
| `gcloud composer environments check-upgrade` | `--image-version=IMAGE_VERSION` | FLAGS | Upgrade the environment to a later version in-place. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-28); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-28) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit `--location`, which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with "Error parsing [...]"); the examples here add `--location=LOCATION` and leave the project as the help gives it.
- Text taken verbatim (except the IAM policy examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha, beta, ga.
- Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): the Managed Service for Apache Airflow documentation says "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them." and "On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. Versions 2.1.x and later aren't affected by this change." (https://docs.cloud.google.com/composer/docs/composer-versioning-overview (retrieved 2026-11-28); the page still uses the future tense after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; the successor is Managed Airflow (Gen 3) (formerly Cloud Composer 3), or a later Managed Airflow (Gen 2) version.
- Examples are verbatim from `gcloud help`, except the IAM policy examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/composer/environments/check-upgrade (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

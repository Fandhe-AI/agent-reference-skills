---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/packages/describe
---

# gcloud container fleet packages describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet packages describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet packages describe - describe Package Rollouts Fleet
        Package

SYNOPSIS
    gcloud container fleet packages describe
        (FLEET_PACKAGE : --location=LOCATION) [--show-cluster-status]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe Package Rollouts Fleet Package.

EXAMPLES
    To view Fleet Package cert-manager-app in us-central1, run:

        $ gcloud container fleet packages describe cert-manager-app \
             --location=us-central1 \
             --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Fleet package resource - The Fleet Package to describe. The arguments in
     this group can be used to specify the attributes of this resource. (NOTE)
     Some attributes are not given arguments in this group but can be set in
     other ways.

     To set the project attribute:
      * provide the argument fleet_package on the command line with a fully
        specified name;
      * set the property core/project.

     This must be specified.

       FLEET_PACKAGE
          ID of the fleet-package or fully qualified identifier for the
          fleet-package.

          To set the fleet-package attribute:
          + provide the argument fleet_package on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Google Cloud zone or region for the fleet-package.

          To set the location attribute:
          + provide the argument fleet_package on the command line with a
            fully specified name;
          + provide the argument --location on the command line;
          + set the property config_delivery/location.

FLAGS
     --show-cluster-status
        Show more information about the Fleet Package.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet packages describe

        $ gcloud beta container fleet packages describe
```

### gcloud beta container fleet packages describe

```text
NAME
    gcloud beta container fleet packages describe - describe Package Rollouts
        Fleet Package

SYNOPSIS
    gcloud beta container fleet packages describe
        (FLEET_PACKAGE : --location=LOCATION) [--show-cluster-status]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet packages describe

```text
NAME
    gcloud alpha container fleet packages describe - describe Package Rollouts
        Fleet Package

SYNOPSIS
    gcloud alpha container fleet packages describe
        (FLEET_PACKAGE : --location=LOCATION) [--show-cluster-status]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet packages describe` | `FLEET_PACKAGE` | POSITIONAL ARGUMENTS | ID of the fleet-package or fully qualified identifier for the fleet-package. |
| `gcloud container fleet packages describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Google Cloud zone or region for the fleet-package. |
| `gcloud container fleet packages describe` | `--show-cluster-status` | FLAGS | Show more information about the Fleet Package. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/packages/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

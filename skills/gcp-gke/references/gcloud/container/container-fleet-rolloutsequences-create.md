---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rolloutsequences/create
---

# gcloud container fleet rolloutsequences create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet rolloutsequences create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet rolloutsequences create - create a rollout sequence
        resource

SYNOPSIS
    gcloud container fleet rolloutsequences create ROLLOUTSEQUENCE
        --stage-config=PATH_TO_FILE [--async]
        [--auto-rollout-scope=[SCOPE,...]] [--display-name=DISPLAY_NAME]
        [--ignored-clusters-selector=IGNORED_CLUSTERS_SELECTOR]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a rollout sequence resource.

EXAMPLES
    To create a rollout sequence, run:

        $ gcloud container fleet rolloutsequences create ROLLOUTSEQUENCE \
            --stage-config=path/to/config.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     RolloutSequence resource - The group of arguments defining a Rollout
     Sequence. This represents a Cloud resource. (NOTE) Some attributes are not
     given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument rolloutSequence on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     To set the location attribute:
      * provide the argument rolloutSequence on the command line with a fully
        specified name;
      * global is the only supported location.

     This must be specified.

       ROLLOUTSEQUENCE
          ID of the rolloutSequence or fully qualified identifier for the
          rolloutSequence.

          To set the rollout_sequence attribute:
          + provide the argument rolloutSequence on the command line.

REQUIRED FLAGS
     --stage-config=PATH_TO_FILE
        Path to the YAML file containing the stage configurations. The YAML
        file should contain a list of stages. Fleet projects and soak_duration
        are required. If label_selector is not specified, there is no
        filtering. A fleet project is the project where the fleet is hosted.
        Example:

            - stage:
              fleet-projects:
              # Expected format: projects/{project}
              - projects/my-dev-project
              soak-duration: 7d # Or 168h or 604800s
            - stage:
              fleet-projects:
              - projects/my-prod-project
              soak-duration: 3600s
              label-selector: resource.labels.canary=='true'
            - stage:
              fleet-projects:
              # Expected format: projects/{project}
              - projects/my-prod-project
              soak-duration: 30m

        Use a full or relative path to a local file containing the value of
        stage_config.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --auto-rollout-scope=[SCOPE,...]
        Specifies the types of upgrades for which rollouts are automatically
        created. ALL and NONE cannot be combined with other values. SCOPE must
        be one of: CONTROL_PLANE_MINOR, CONTROL_PLANE_PATCH, NODE_MINOR,
        NODE_PATCH, ALL, NONE.

     --display-name=DISPLAY_NAME
        Display name of the rollout sequence.

     --ignored-clusters-selector=IGNORED_CLUSTERS_SELECTOR
        Selector for clusters to exclude from the Rollout Sequence. Must be a
        valid Common Expression Language (CEL) expression. Example:
        "resource.labels.ignored=='true'"

     --labels=[KEY=VALUE,...]
        Labels for the rollout sequence.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet rolloutsequences create

        $ gcloud beta container fleet rolloutsequences create
```

### gcloud beta container fleet rolloutsequences create

```text
NAME
    gcloud beta container fleet rolloutsequences create - create a rollout
        sequence resource

SYNOPSIS
    gcloud beta container fleet rolloutsequences create ROLLOUTSEQUENCE
        --stage-config=PATH_TO_FILE [--async]
        [--auto-rollout-scope=[SCOPE,...]] [--display-name=DISPLAY_NAME]
        [--ignored-clusters-selector=IGNORED_CLUSTERS_SELECTOR]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet rolloutsequences create

```text
NAME
    gcloud alpha container fleet rolloutsequences create - create a rollout
        sequence resource

SYNOPSIS
    gcloud alpha container fleet rolloutsequences create ROLLOUTSEQUENCE
        --stage-config=PATH_TO_FILE [--async]
        [--auto-rollout-scope=[SCOPE,...]] [--display-name=DISPLAY_NAME]
        [--ignored-clusters-selector=IGNORED_CLUSTERS_SELECTOR]
        [--labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet rolloutsequences create` | `ROLLOUTSEQUENCE` | POSITIONAL ARGUMENTS | ID of the rolloutSequence or fully qualified identifier for the rolloutSequence. |
| `gcloud container fleet rolloutsequences create` | `--stage-config=PATH_TO_FILE` | REQUIRED FLAGS | Path to the YAML file containing the stage configurations. |
| `gcloud container fleet rolloutsequences create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container fleet rolloutsequences create` | `--auto-rollout-scope=[SCOPE,...]` | OPTIONAL FLAGS | Specifies the types of upgrades for which rollouts are automatically created. |
| `gcloud container fleet rolloutsequences create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Display name of the rollout sequence. |
| `gcloud container fleet rolloutsequences create` | `--ignored-clusters-selector=IGNORED_CLUSTERS_SELECTOR` | OPTIONAL FLAGS | Selector for clusters to exclude from the Rollout Sequence. |
| `gcloud container fleet rolloutsequences create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | Labels for the rollout sequence. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rolloutsequences/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

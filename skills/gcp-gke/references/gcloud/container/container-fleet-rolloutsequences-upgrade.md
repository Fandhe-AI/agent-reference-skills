---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rolloutsequences/upgrade
---

# gcloud container fleet rolloutsequences upgrade

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet rolloutsequences upgrade

```text
NAME
    gcloud container fleet rolloutsequences upgrade - upgrade the clusters in a
        rollout sequence resource

SYNOPSIS
    gcloud container fleet rolloutsequences upgrade ROLLOUTSEQUENCE
        (--control-plane-version=CONTROL_PLANE_VERSION
          | --node-version=NODE_VERSION) [--async] [--force]
        [--ignore-cluster-disruption-budgets] [--ignore-maintenance-policies]
        [--patch-only] [--prioritized]
        [--soak-duration-override-all-stages=SOAK_DURATION_OVERRIDE_ALL_STAGES
          | --soak-duration-overrides-per-stage=[STAGE_NUMBER=DURATION,...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Upgrade the clusters in a rollout sequence resource.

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
     Exactly one of these must be specified:

       --control-plane-version=CONTROL_PLANE_VERSION
          The GKE cluster version to upgrade the control plane to.

       --node-version=NODE_VERSION
          The GKE version to upgrade the nodes to.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --force
        Force rollout creation even if an active rollout exists on the first
        stage of the sequence.

     --ignore-cluster-disruption-budgets
        If set, the rollout will ignore the disruption budgets of the clusters.

     --ignore-maintenance-policies
        If set, the rollout will ignore any maintenance policies (Maintenance
        Windows and Maintenance Exclusions) set on the clusters.

     --patch-only
        If set, the rollout will only upgrade clusters that are already on the
        minor version of the target version, but are on an earlier patch
        version.

     --prioritized
        If set, conflicting rollouts will be paused, to allow this rollout to
        progress through the sequence. Conflicting rollouts running on the
        first stage will be canceled, to allow this rollout to be created.

     At most one of these can be specified:

       --soak-duration-override-all-stages=SOAK_DURATION_OVERRIDE_ALL_STAGES
          Overrides the soak duration for all stages of the rollout.

       --soak-duration-overrides-per-stage=[STAGE_NUMBER=DURATION,...]
          Overrides the soak duration for specific stages of the rollout, in
          the format STAGE_NUMBER=DURATION (e.g., 1=1h,2=30m).

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet rolloutsequences upgrade

        $ gcloud beta container fleet rolloutsequences upgrade
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; for each required choice it uses the first alternative (`--control-plane-version=CONTROL_PLANE_VERSION`); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud container fleet rolloutsequences upgrade ROLLOUTSEQUENCE_ID \
    --control-plane-version=CONTROL_PLANE_VERSION \
    --project=PROJECT_ID
```

### gcloud beta container fleet rolloutsequences upgrade

```text
NAME
    gcloud beta container fleet rolloutsequences upgrade - upgrade the clusters
        in a rollout sequence resource

SYNOPSIS
    gcloud beta container fleet rolloutsequences upgrade ROLLOUTSEQUENCE
        (--control-plane-version=CONTROL_PLANE_VERSION
          | --node-version=NODE_VERSION) [--async] [--force]
        [--ignore-cluster-disruption-budgets] [--ignore-maintenance-policies]
        [--patch-only] [--prioritized]
        [--soak-duration-override-all-stages=SOAK_DURATION_OVERRIDE_ALL_STAGES
          | --soak-duration-overrides-per-stage=[STAGE_NUMBER=DURATION,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet rolloutsequences upgrade

```text
NAME
    gcloud alpha container fleet rolloutsequences upgrade - upgrade the
        clusters in a rollout sequence resource

SYNOPSIS
    gcloud alpha container fleet rolloutsequences upgrade ROLLOUTSEQUENCE
        (--control-plane-version=CONTROL_PLANE_VERSION
          | --node-version=NODE_VERSION) [--async] [--force]
        [--ignore-cluster-disruption-budgets] [--ignore-maintenance-policies]
        [--patch-only] [--prioritized]
        [--soak-duration-override-all-stages=SOAK_DURATION_OVERRIDE_ALL_STAGES
          | --soak-duration-overrides-per-stage=[STAGE_NUMBER=DURATION,...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet rolloutsequences upgrade` | `ROLLOUTSEQUENCE` | POSITIONAL ARGUMENTS | ID of the rolloutSequence or fully qualified identifier for the rolloutSequence. |
| `gcloud container fleet rolloutsequences upgrade` | `--control-plane-version=CONTROL_PLANE_VERSION` | REQUIRED FLAGS | The GKE cluster version to upgrade the control plane to. |
| `gcloud container fleet rolloutsequences upgrade` | `--node-version=NODE_VERSION` | REQUIRED FLAGS | The GKE version to upgrade the nodes to. |
| `gcloud container fleet rolloutsequences upgrade` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container fleet rolloutsequences upgrade` | `--force` | OPTIONAL FLAGS | Force rollout creation even if an active rollout exists on the first stage of the sequence. |
| `gcloud container fleet rolloutsequences upgrade` | `--ignore-cluster-disruption-budgets` | OPTIONAL FLAGS | If set, the rollout will ignore the disruption budgets of the clusters. |
| `gcloud container fleet rolloutsequences upgrade` | `--ignore-maintenance-policies` | OPTIONAL FLAGS | If set, the rollout will ignore any maintenance policies (Maintenance Windows and Maintenance Exclusions) set on the clusters. |
| `gcloud container fleet rolloutsequences upgrade` | `--patch-only` | OPTIONAL FLAGS | If set, the rollout will only upgrade clusters that are already on the minor version of the target version, but are on an earlier patch version. |
| `gcloud container fleet rolloutsequences upgrade` | `--prioritized` | OPTIONAL FLAGS | If set, conflicting rollouts will be paused, to allow this rollout to progress through the sequence. |
| `gcloud container fleet rolloutsequences upgrade` | `--soak-duration-override-all-stages=SOAK_DURATION_OVERRIDE_ALL_STAGES` | OPTIONAL FLAGS | Overrides the soak duration for all stages of the rollout. |
| `gcloud container fleet rolloutsequences upgrade` | `--soak-duration-overrides-per-stage=[STAGE_NUMBER=DURATION,...]` | OPTIONAL FLAGS | Overrides the soak duration for specific stages of the rollout, in the format STAGE\_NUMBER=DURATION (e.g., 1=1h,2=30m). |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud container fleet rolloutsequences upgrade` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud container fleet rolloutsequences upgrade`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/rolloutsequences/upgrade (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

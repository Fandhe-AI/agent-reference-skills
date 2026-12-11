---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/update
---

# gcloud container fleet update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container fleet update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder, also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container fleet update - update a fleet

SYNOPSIS
    gcloud container fleet update [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE
          --binauthz-policy-bindings=[name=BINAUTHZ_POLICY]
          --security-posture=SECURITY_POSTURE
          --workload-vulnerability-scanning=WORKLOAD_VULNERABILITY_SCANNING]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command can fail for the following reasons:
      o The project specified does not exist.
      o The project specified already has a fleet.
      o The active account does not have permission to access the given
        project.

EXAMPLES
    To update the display name of the fleet in project PROJECT_ID to
    updated-name, run:

        $ gcloud container fleet update --display-name=updated-name \
            --project=PROJECT_ID

FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --display-name=DISPLAY_NAME
        Display name of the fleet to be created (optional). 4-30 characters,
        alphanumeric and [ '"!-] only.

     --update-labels=[KEY=VALUE,...]
        List of label KEY=VALUE pairs to update. If a label exists, its value
        is modified. Otherwise, a new label is created.

        Keys must start with a lowercase character and contain only hyphens
        (-), underscores (_), lowercase characters, and numbers. Values must
        contain only hyphens (-), underscores (_), lowercase characters, and
        numbers.

     Default cluster configurations to apply across the fleet.

     Binary Authorization config.

     --binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE
        Configure binary authorization mode for clusters to onboard the fleet,

            $ gcloud container fleet update \
                --binauthz-evaluation-mode=policy-bindings

        BINAUTHZ_EVALUATION_MODE must be one of: disabled, policy-bindings.

     --binauthz-policy-bindings=[name=BINAUTHZ_POLICY]
        The relative resource name of the Binary Authorization policy to audit
        and/or enforce. GKE policies have the following format:
        projects/{project_number}/platforms/gke/policies/{policy_id}.

     Security posture config.

     --security-posture=SECURITY_POSTURE
        To apply standard security posture to clusters in the fleet,

            $ gcloud container fleet update --security-posture=standard

        SECURITY_POSTURE must be one of: disabled, standard, enterprise.

     --workload-vulnerability-scanning=WORKLOAD_VULNERABILITY_SCANNING
        To apply standard vulnerability scanning to clusters in the fleet,

            $ gcloud container fleet update \
                --workload-vulnerability-scanning=standard

        WORKLOAD_VULNERABILITY_SCANNING must be one of: disabled, standard,
        enterprise.

     At most one of these can be specified:

       --clear-labels
          Remove all labels. If --update-labels is also specified then
          --clear-labels is applied first.

          For example, to remove all labels:

              $ gcloud container fleet update --clear-labels

          To remove all existing labels and create two new labels, foo and baz:

              $ gcloud container fleet update --clear-labels \
                --update-labels foo=bar,baz=qux

       --remove-labels=[KEY,...]
          List of label keys to remove. If a label does not exist it is
          silently ignored. If --update-labels is also specified then
          --update-labels is applied first.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container fleet update

        $ gcloud beta container fleet update
```

### gcloud beta container fleet update

```text
NAME
    gcloud beta container fleet update - update a fleet

SYNOPSIS
    gcloud beta container fleet update [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE
          --binauthz-policy-bindings=[name=BINAUTHZ_POLICY]
          --security-posture=SECURITY_POSTURE
          --workload-vulnerability-scanning=WORKLOAD_VULNERABILITY_SCANNING]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container fleet update

```text
NAME
    gcloud alpha container fleet update - update a fleet

SYNOPSIS
    gcloud alpha container fleet update [--async] [--display-name=DISPLAY_NAME]
        [--update-labels=[KEY=VALUE,...]]
        [--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE
          --binauthz-policy-bindings=[name=BINAUTHZ_POLICY]
          --security-posture=SECURITY_POSTURE
          --workload-vulnerability-scanning=WORKLOAD_VULNERABILITY_SCANNING]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container fleet update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud container fleet update` | `--display-name=DISPLAY_NAME` | FLAGS | Display name of the fleet to be created (optional). 4-30 characters, alphanumeric and \[ '"!-\] only. |
| `gcloud container fleet update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud container fleet update` | `--binauthz-evaluation-mode=BINAUTHZ_EVALUATION_MODE` | FLAGS | Configure binary authorization mode for clusters to onboard the fleet (example and allowed values in the help text above). |
| `gcloud container fleet update` | `--binauthz-policy-bindings=[name=BINAUTHZ_POLICY]` | FLAGS | The relative resource name of the Binary Authorization policy to audit and/or enforce. |
| `gcloud container fleet update` | `--security-posture=SECURITY_POSTURE` | FLAGS | To apply standard security posture to clusters in the fleet (example and allowed values in the help text above). |
| `gcloud container fleet update` | `--workload-vulnerability-scanning=WORKLOAD_VULNERABILITY_SCANNING` | FLAGS | To apply standard vulnerability scanning to clusters in the fleet (example and allowed values in the help text above). |
| `gcloud container fleet update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud container fleet update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/fleet/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

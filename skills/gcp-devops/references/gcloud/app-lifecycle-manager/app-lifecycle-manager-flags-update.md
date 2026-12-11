---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/update
---

# gcloud app-lifecycle-manager flags update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta app-lifecycle-manager flags update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`FLAG_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags update - update Flag

SYNOPSIS
    gcloud beta app-lifecycle-manager flags update (FLAG : --location=LOCATION)
        [--evaluation-spec=[allocations=ALLOCATIONS],[attributes=ATTRIBUTES],
          [defaultAllocation=DEFAULTALLOCATION],
          [defaultVariant=DEFAULTVARIANT],[rules=RULES]] [--state=STATE]
        [--variants=[booleanValue=BOOLEANVALUE],[description=DESCRIPTION],
          [doubleValue=DOUBLEVALUE],
          [id=ID],[integerValue=INTEGERVALUE],[stringValue=STRINGVALUE]]
        [--annotations=[ANNOTATIONS,...]
          | --update-annotations=[UPDATE_ANNOTATIONS,...] --clear-annotations
          | --remove-annotations=REMOVE_ANNOTATIONS]
        [--clear-description | --description=DESCRIPTION]
        [--clear-flag-set | --flag-set=FLAG_SET]
        [--labels=[LABELS,...]
          | --update-labels=[UPDATE_LABELS,...] --clear-labels
          | --remove-labels=REMOVE_LABELS] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To initialize a flag in the in-development state for testing, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global --state=in-development \
          --project=PROJECT_ID

    To guarantee a flag is active for a new production rollout, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global --state=active \
          --project=PROJECT_ID

    To update the variants of a boolean flag, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global \
          --variants='[{"id": "Enabled", "booleanValue": true}, {"id":
        "Disabled", "booleanValue": false}]' \
          --project=PROJECT_ID

    To mark a flag as sunsetting to signal code removal, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global --state=sunsetting \
          --description="Feature fully launched. Starting code removal." \
          --project=PROJECT_ID

    To mark a flag for cleanup (remove from Units in the next rollout), run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global --state=cleanup \
          --description="Ready for permanent deletion." \
          --project=PROJECT_ID

    To update which flag set a flag is associated with, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global --flag-set=new-flag-set \
          --project=PROJECT_ID

    To update a percentage rollout (50% Enabled) using a userID attribute, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global \
          --evaluation-spec='{"allocations": [{"id": "p10",
        "randomizedOn": "userID", "slots": [{"variant": "Disabled",
        "weight": 50}, {"variant": "Enabled", "weight": 50}]}],
        "defaultAllocation": "p10", "attributes":
        ["projects/PROJECT_ID/locations/global/flagAttributes/id-attr"]}' \
          --project=PROJECT_ID

    To add labels to a flag, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global --labels=environment=prod,team=frontend \
          --project=PROJECT_ID

    To clear optional fields, run:

        $ gcloud beta app-lifecycle-manager flags update FLAG_ID \
          --location=global --clear-description --clear-flag-set \
          --clear-labels --clear-annotations \
          --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta app-lifecycle-manager flags update` | `FLAG` | POSITIONAL ARGUMENTS | ID of the flag or fully qualified identifier for the flag. |
| `gcloud beta app-lifecycle-manager flags update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID |
| `gcloud beta app-lifecycle-manager flags update` | `--evaluation-spec=[allocations=ALLOCATIONS],[attributes=ATTRIBUTES],[defaultAllocation=DEFAULTALLOCATION],[defaultVariant=DEFAULTVARIANT],[rules=RULES]` | FLAGS | Specification of how the Flag value should be evaluated. |
| `gcloud beta app-lifecycle-manager flags update` | `--state=STATE` | FLAGS | Current state of the flag. |
| `gcloud beta app-lifecycle-manager flags update` | `--variants=[booleanValue=BOOLEANVALUE],[description=DESCRIPTION],[doubleValue=DOUBLEVALUE],[id=ID],[integerValue=INTEGERVALUE],[stringValue=STRINGVALUE]` | FLAGS | A list of variants. |
| `gcloud beta app-lifecycle-manager flags update` | `--annotations=[ANNOTATIONS,...]` | FLAGS | Set annotations to new value. |
| `gcloud beta app-lifecycle-manager flags update` | `--update-annotations=[UPDATE_ANNOTATIONS,...]` | FLAGS | Update annotations value or add key value pair. |
| `gcloud beta app-lifecycle-manager flags update` | `--clear-annotations` | FLAGS | Clear annotations value and set to empty map. |
| `gcloud beta app-lifecycle-manager flags update` | `--remove-annotations=REMOVE_ANNOTATIONS` | FLAGS | Remove existing value from map annotations. |
| `gcloud beta app-lifecycle-manager flags update` | `--clear-description` | FLAGS | Clear description value and set to null. |
| `gcloud beta app-lifecycle-manager flags update` | `--description=DESCRIPTION` | FLAGS | Set description to new value. |
| `gcloud beta app-lifecycle-manager flags update` | `--clear-flag-set` | FLAGS | Clear flag\_set value and set to null. |
| `gcloud beta app-lifecycle-manager flags update` | `--flag-set=FLAG_SET` | FLAGS | Set flag\_set to new value. |
| `gcloud beta app-lifecycle-manager flags update` | `--labels=[LABELS,...]` | FLAGS | Set labels to new value. |
| `gcloud beta app-lifecycle-manager flags update` | `--update-labels=[UPDATE_LABELS,...]` | FLAGS | Update labels value or add key value pair. |
| `gcloud beta app-lifecycle-manager flags update` | `--clear-labels` | FLAGS | Clear labels value and set to empty map. |
| `gcloud beta app-lifecycle-manager flags update` | `--remove-labels=REMOVE_LABELS` | FLAGS | Remove existing value from map labels. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`FLAG_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

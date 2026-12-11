---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/policies/update
---

# gcloud design-center spaces application-templates policies update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha design-center spaces application-templates policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `POLICY_ID`, `SPACE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha design-center spaces application-templates policies update -
        update a policy

SYNOPSIS
    gcloud alpha design-center spaces application-templates policies update
        (POLICY : --application-template=APPLICATION_TEMPLATE
          --location=LOCATION --space=SPACE) [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--policy-type=POLICY_TYPE]
        [--apply-conditions=[conditionKey=CONDITIONKEY],
          [conditionValue=CONDITIONVALUE]
          | --add-apply-conditions=[conditionKey=CONDITIONKEY],
          [conditionValue=CONDITIONVALUE] --clear-apply-conditions
          | --remove-apply-conditions=[conditionKey=CONDITIONKEY],
          [conditionValue=CONDITIONVALUE]]
        [--cloud-control-configs=[cloudControl=CLOUDCONTROL],
          [parameters=PARAMETERS]
          | --add-cloud-control-configs=[cloudControl=CLOUDCONTROL],
          [parameters=PARAMETERS] --clear-cloud-control-configs
          | --remove-cloud-control-configs=[cloudControl=CLOUDCONTROL],
          [parameters=PARAMETERS]]
        [--policy-revision-uri=POLICY_REVISION_URI | --policy-uri=POLICY_URI]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the display name to My New Policy Name for the policy POLICY_ID
    in application template APPLICATION_TEMPLATE_ID and space SPACE_ID, run:

        $ gcloud alpha design-center spaces application-templates policies \
            update POLICY_ID --application-template=APPLICATION_TEMPLATE_ID \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
            --display-name="My New Policy Name"
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha design-center spaces application-templates policies update` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha design-center spaces application-templates policies update` | `--application-template=APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | The applicationTemplate id of the policy resource. |
| `gcloud alpha design-center spaces application-templates policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policy resource. |
| `gcloud alpha design-center spaces application-templates policies update` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the policy resource. |
| `gcloud alpha design-center spaces application-templates policies update` | `--description=DESCRIPTION` | FLAGS | The policy description. |
| `gcloud alpha design-center spaces application-templates policies update` | `--display-name=DISPLAY_NAME` | FLAGS | The policy display name. |
| `gcloud alpha design-center spaces application-templates policies update` | `--policy-type=POLICY_TYPE` | FLAGS | The policy type. |
| `gcloud alpha design-center spaces application-templates policies update` | `--apply-conditions=[conditionKey=CONDITIONKEY],[conditionValue=CONDITIONVALUE]` | FLAGS | Set apply\_conditions to new value. |
| `gcloud alpha design-center spaces application-templates policies update` | `--add-apply-conditions=[conditionKey=CONDITIONKEY],[conditionValue=CONDITIONVALUE]` | FLAGS | Add new value to apply\_conditions list. |
| `gcloud alpha design-center spaces application-templates policies update` | `--clear-apply-conditions` | FLAGS | Clear apply\_conditions value and set to empty list. |
| `gcloud alpha design-center spaces application-templates policies update` | `--remove-apply-conditions=[conditionKey=CONDITIONKEY],[conditionValue=CONDITIONVALUE]` | FLAGS | Remove existing value from apply\_conditions list. |
| `gcloud alpha design-center spaces application-templates policies update` | `--cloud-control-configs=[cloudControl=CLOUDCONTROL],[parameters=PARAMETERS]` | FLAGS | Set cloud\_control\_configs to new value. |
| `gcloud alpha design-center spaces application-templates policies update` | `--add-cloud-control-configs=[cloudControl=CLOUDCONTROL],[parameters=PARAMETERS]` | FLAGS | Add new value to cloud\_control\_configs list. |
| `gcloud alpha design-center spaces application-templates policies update` | `--clear-cloud-control-configs` | FLAGS | Clear cloud\_control\_configs value and set to empty list. |
| `gcloud alpha design-center spaces application-templates policies update` | `--remove-cloud-control-configs=[cloudControl=CLOUDCONTROL],[parameters=PARAMETERS]` | FLAGS | Remove existing value from cloud\_control\_configs list. |
| `gcloud alpha design-center spaces application-templates policies update` | `--policy-revision-uri=POLICY_REVISION_URI` | FLAGS | URI of the policy revision. |
| `gcloud alpha design-center spaces application-templates policies update` | `--policy-uri=POLICY_URI` | FLAGS | URI of the policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `POLICY_ID`, `SPACE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/policies/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

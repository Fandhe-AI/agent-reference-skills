---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/policies/create
---

# gcloud design-center spaces application-templates policies create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha design-center spaces application-templates policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `SPACE_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha design-center spaces application-templates policies create -
        create a policy

SYNOPSIS
    gcloud alpha design-center spaces application-templates policies create
        (POLICY : --application-template=APPLICATION_TEMPLATE
          --location=LOCATION --space=SPACE) --policy-type=POLICY_TYPE
        [--apply-conditions=[conditionKey=CONDITIONKEY],
          [conditionValue=CONDITIONVALUE]]
        [--cloud-control-configs=[cloudControl=CLOUDCONTROL],
          [parameters=PARAMETERS]] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME]
        [--policy-revision-uri=POLICY_REVISION_URI | --policy-uri=POLICY_URI]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a policy my-policy for application template APPLICATION_TEMPLATE_ID in space
    SPACE_ID with type COMPLIANCE_FRAMEWORK and URI https://example.com/policy,
    run:

        $ gcloud alpha design-center spaces application-templates policies \
            create my-policy --application-template=APPLICATION_TEMPLATE_ID \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
            --policy-type=COMPLIANCE_FRAMEWORK \
            --policy-uri=https://example.com/policy
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha design-center spaces application-templates policies create` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha design-center spaces application-templates policies create` | `--application-template=APPLICATION_TEMPLATE` | POSITIONAL ARGUMENTS | The applicationTemplate id of the policy resource. |
| `gcloud alpha design-center spaces application-templates policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policy resource. |
| `gcloud alpha design-center spaces application-templates policies create` | `--space=SPACE` | POSITIONAL ARGUMENTS | The space id of the policy resource. |
| `gcloud alpha design-center spaces application-templates policies create` | `--policy-type=POLICY_TYPE` | REQUIRED FLAGS | The policy type. |
| `gcloud alpha design-center spaces application-templates policies create` | `--apply-conditions=[conditionKey=CONDITIONKEY],[conditionValue=CONDITIONVALUE]` | OPTIONAL FLAGS | Conditions for applying the policy. |
| `gcloud alpha design-center spaces application-templates policies create` | `--cloud-control-configs=[cloudControl=CLOUDCONTROL],[parameters=PARAMETERS]` | OPTIONAL FLAGS | Parameter values for the cloud controls of the policy's framework, grouped by cloud control. |
| `gcloud alpha design-center spaces application-templates policies create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The policy description. |
| `gcloud alpha design-center spaces application-templates policies create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | The policy display name. |
| `gcloud alpha design-center spaces application-templates policies create` | `--policy-revision-uri=POLICY_REVISION_URI` | OPTIONAL FLAGS | URI of the policy revision. |
| `gcloud alpha design-center spaces application-templates policies create` | `--policy-uri=POLICY_URI` | OPTIONAL FLAGS | URI of the policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `SPACE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/application-templates/policies/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

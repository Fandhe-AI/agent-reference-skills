---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/create
---

# gcloud app-lifecycle-manager flags create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta app-lifecycle-manager flags create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta app-lifecycle-manager flags create - create Flag

SYNOPSIS
    gcloud beta app-lifecycle-manager flags create FLAG
        --flag-value-type=FLAG_VALUE_TYPE --key=KEY --unit-kind=UNIT_KIND
        [--annotations=[ANNOTATIONS,...]] [--description=DESCRIPTION]
        [--evaluation-spec=[allocations=ALLOCATIONS],[attributes=ATTRIBUTES],
          [defaultAllocation=DEFAULTALLOCATION],
          [defaultVariant=DEFAULTVARIANT],[rules=RULES]] [--flag-set=FLAG_SET]
        [--labels=[LABELS,...]] [--location=LOCATION] [--state=STATE]
        [--variants=[booleanValue=BOOLEANVALUE],[description=DESCRIPTION],
          [doubleValue=DOUBLEVALUE],
          [id=ID],[integerValue=INTEGERVALUE],[stringValue=STRINGVALUE]]
        [--with-default-evaluation] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a simple boolean flag with a default Disabled state using
    --with-default-evaluation, run:

        $ gcloud beta app-lifecycle-manager flags create my-feature-flag \
          --key=enable_new_feature --flag-value-type=bool \
          --unit-kind=my-service-unit --with-default-evaluation \
          --location=global \
          --project=PROJECT_ID

    An equivalent command without the --with-default-evaluation shortcut
    explicitly specifies the Enabled and Disabled variants and defaultVariant:

        $ gcloud beta app-lifecycle-manager flags create my-feature-flag \
          --key=enable_new_feature --flag-value-type=bool \
          --unit-kind=my-service-unit \
          --variants='[{"id": "Enabled", "booleanValue": true}, {"id":
        "Disabled", "booleanValue": false}]' \
           --evaluation-spec='{"defaultVariant": "Disabled"}' \
           --location=global \
           --project=PROJECT_ID

    To create a simple boolean flag including a flag set, description, state,
    and the default variants and evaluation spec, run:

        $ gcloud beta app-lifecycle-manager flags create beta-feature \
          --key=beta_rollout --flag-value-type=bool \
          --unit-kind=my-service-unit --flag-set=my-flag-set \
          --description="A beta feature flag" --state=in-development \
          --with-default-evaluation --location=global \
          --project=PROJECT_ID

    To create a percentage rollout (10% Enabled) using a userID attribute, run:

        $ gcloud beta app-lifecycle-manager flags create beta-feature \
          --key=beta_rollout --flag-value-type=bool \
          --unit-kind=my-service-unit \
          --variants='[{"id": "Enabled", "booleanValue": true}, {"id":
        "Disabled", "booleanValue": false}]' \
           --evaluation-spec='{"allocations": [{"id": "p10",
        "randomizedOn": "userID", "slots": [{"variant": "Disabled",
        "weight": 90}, {"variant": "Enabled", "weight": 10}]}],
        "defaultAllocation": "p10", "attributes":
        ["projects/PROJECT_ID/locations/global/flagAttributes/id-attr"]}' \
           --location=global \
           --project=PROJECT_ID

    To create an integer flag for a retry limit, run:

        $ gcloud beta app-lifecycle-manager flags create retry-limit \
          --key=max_retries --flag-value-type=int \
          --unit-kind=my-service-unit \
          --variants='[{"id": "Low", "integerValue": 3}, {"id": "High",
        "integerValue": 10}]' \
           --evaluation-spec='{"defaultVariant": "Low"}' --location=global \
           --project=PROJECT_ID

    To create a double flag for a discount percentage, run:

        $ gcloud beta app-lifecycle-manager flags create \
          discount-percentage --key=discount_percentage \
          --flag-value-type=double --unit-kind=my-service-unit \
          --variants='[{"id": "Zero", "doubleValue": 0.0}, {"id":
        "TenPercent", "doubleValue": 0.1}, {"id": "TwentyPercent",
        "doubleValue": 0.2}]' \
           --evaluation-spec='{"defaultVariant": "Zero"}' --location=global \
           --project=PROJECT_ID

    To create a string flag for a theme color, run:

        $ gcloud beta app-lifecycle-manager flags create header-color \
          --key=header_color --flag-value-type=string \
          --unit-kind=my-service-unit \
          --variants='[{"id": "Blue", "stringValue": "blue"}, {"id":
        "Red", "stringValue": "red"}]' \
           --evaluation-spec='{"defaultVariant": "Blue"}' --location=global \
           --project=PROJECT_ID

    To create a flag with complex targeting rules using a CEL expression and
    attributes, run:

        $ gcloud beta app-lifecycle-manager flags create beta-feature \
          --key=beta_enabled --flag-value-type=bool \
          --unit-kind=my-service-unit \
          --variants='[{"id": "Enabled", "booleanValue": true}, {"id":
        "Disabled", "booleanValue": false}]' \
           --evaluation-spec='{"rules": [{"id": "internal-testers",
        "condition": "email.endsWith(\"@google.com\")", "variantId":
        "Enabled"}], "defaultVariant": "Disabled", "attributes":
        ["projects/PROJECT_ID/locations/global/flagAttributes/email-attr"]}' --location=global \
           --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta app-lifecycle-manager flags create` | `FLAG` | POSITIONAL ARGUMENTS | ID of the flag or fully qualified identifier for the flag. |
| `gcloud beta app-lifecycle-manager flags create` | `--flag-value-type=FLAG_VALUE_TYPE` | REQUIRED FLAGS | The type of the flag's value, e.g. BOOLEAN (required). |
| `gcloud beta app-lifecycle-manager flags create` | `--key=KEY` | REQUIRED FLAGS | Flag key used in client runtime evaluation (required). |
| `gcloud beta app-lifecycle-manager flags create` | `--unit-kind=UNIT_KIND` | REQUIRED FLAGS | ID of the unitKind or fully qualified identifier for the unitKind. |
| `gcloud beta app-lifecycle-manager flags create` | `--annotations=[ANNOTATIONS,...]` | OPTIONAL FLAGS | Unstructured key-value map stored with a resource that may be set by external tools to store and retrieve arbitrary metadata. |
| `gcloud beta app-lifecycle-manager flags create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | A description of the flag. |
| `gcloud beta app-lifecycle-manager flags create` | `--evaluation-spec=[allocations=ALLOCATIONS],[attributes=ATTRIBUTES],[defaultAllocation=DEFAULTALLOCATION],[defaultVariant=DEFAULTVARIANT],[rules=RULES]` | OPTIONAL FLAGS | Specification of how the Flag value should be evaluated. |
| `gcloud beta app-lifecycle-manager flags create` | `--flag-set=FLAG_SET` | OPTIONAL FLAGS | Flag set this flag belongs to. |
| `gcloud beta app-lifecycle-manager flags create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | The labels on the resource, which can be used for categorization. |
| `gcloud beta app-lifecycle-manager flags create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[flag, unit-kind\], provides fallback value for resource location attribute. |
| `gcloud beta app-lifecycle-manager flags create` | `--state=STATE` | OPTIONAL FLAGS | Current state of the flag. |
| `gcloud beta app-lifecycle-manager flags create` | `--variants=[booleanValue=BOOLEANVALUE],[description=DESCRIPTION],[doubleValue=DOUBLEVALUE],[id=ID],[integerValue=INTEGERVALUE],[stringValue=STRINGVALUE]` | OPTIONAL FLAGS | A list of variants. |
| `gcloud beta app-lifecycle-manager flags create` | `--with-default-evaluation` | OPTIONAL FLAGS | If set, populates the flag with default boolean variants (Enabled=true and Disabled=false) and sets the default variant in the evaluation spec to Disabled. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/app-lifecycle-manager/flags/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

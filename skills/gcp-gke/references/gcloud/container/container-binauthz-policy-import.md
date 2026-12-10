---
source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/policy/import
---

# gcloud container binauthz policy import

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud container binauthz policy import

Adapted (not in the official docs): in this help text, the `import` example names the target project with the `PROJECT_ID` placeholder, with the redirection after the flags; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud container binauthz policy import - import a Binary Authorization
        policy to the current project

SYNOPSIS
    gcloud container binauthz policy import POLICY_FILE [--strict-validation]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    This command accepts a description of the desired policy in the form of a
    YAML-formatted file. A representation of the current policy can be
    retrieved using the $ gcloud container binauthz policy export command. One
    method of modifying the policy is to run $ gcloud container binauthz policy
    export, dump the contents to a file, modify the policy file to reflect the
    desired new policy, and provide this modified file to $ gcloud container
    binauthz policy import.

EXAMPLES
    To update the current project's policy:

        $ gcloud container binauthz policy export --project=PROJECT_ID \
            > my_policy.yaml

        $ edit my_policy.yaml

        $ gcloud container binauthz policy import my_policy.yaml \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     POLICY_FILE
        The file containing the YAML-formatted policy description.

FLAGS
     --strict-validation
        Whether to perform additional checks on the validity of policy
        contents.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha container binauthz policy import

        $ gcloud beta container binauthz policy import
```

### gcloud beta container binauthz policy import

```text
NAME
    gcloud beta container binauthz policy import - import a Binary
        Authorization policy to the current project

SYNOPSIS
    gcloud beta container binauthz policy import POLICY_FILE
        [--strict-validation] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha container binauthz policy import

```text
NAME
    gcloud alpha container binauthz policy import - import a Binary
        Authorization policy to the current project

SYNOPSIS
    gcloud alpha container binauthz policy import POLICY_FILE
        [--strict-validation] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud container binauthz policy import` | `POLICY_FILE` | POSITIONAL ARGUMENTS | The file containing the YAML-formatted policy description. |
| `gcloud container binauthz policy import` | `--strict-validation` | FLAGS | Whether to perform additional checks on the validity of policy contents. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `import` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/container/binauthz/policy/import (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

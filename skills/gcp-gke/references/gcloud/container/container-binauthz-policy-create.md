---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/policy/create
---

# gcloud container binauthz policy create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta container binauthz policy create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`POLICY_ID`), and adds `--platform=gke` (matching `platforms/gke` in the resource name), which the SYNOPSIS requires; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta container binauthz policy create - create a Binary
        Authorization platform policy

SYNOPSIS
    gcloud beta container binauthz policy create
        (POLICY_RESOURCE_NAME : --platform=PLATFORM) --policy-file=POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a policy for GKE in the current project:

        $ gcloud beta container binauthz policy create my-policy \
          --platform=gke --policy-file=my_policy.yaml \
          --project=PROJECT_ID

    To create a policy for GKE in a specific project:

        $ gcloud beta container binauthz policy create my-policy \
          --platform=gke --project=PROJECT_ID \
          --policy-file=my_policy.yaml

    or

        $ gcloud beta container binauthz policy create \
          /projects/PROJECT_ID/platforms/gke/policies/POLICY_ID \
          --policy-file=my_policy.yaml \
          --project=PROJECT_ID \
          --platform=gke
```

### gcloud alpha container binauthz policy create

```text
NAME
    gcloud alpha container binauthz policy create - create a Binary
        Authorization platform policy

SYNOPSIS
    gcloud alpha container binauthz policy create
        (POLICY_RESOURCE_NAME : --platform=PLATFORM) --policy-file=POLICY_FILE
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta container binauthz policy create` | `POLICY_RESOURCE_NAME` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud beta container binauthz policy create` | `--platform=PLATFORM` | POSITIONAL ARGUMENTS | The platform that the policy belongs to. |
| `gcloud beta container binauthz policy create` | `--policy-file=POLICY_FILE` | REQUIRED FLAGS | The JSON or YAML file containing the new policy. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`POLICY_ID`), also in their descriptions. Examples that omit the `--platform` of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add `--platform=gke`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/container/binauthz/policy/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/remediation-intents
---

# gcloud scc remediation-intents

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha scc remediation-intents auto-remediate

```text
NAME
    gcloud alpha scc remediation-intents auto-remediate - command for
        semi-automatic remediation of SCC findings

SYNOPSIS
    gcloud alpha scc remediation-intents auto-remediate
        --git-config-path=GIT_SETTINGS --org-id=ORG_ID
        [--root-dir-path=ROOT_DIR_PATH; default="."] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Sample usage: Remediate a SCC finding for the organization 1234567890, in
    the terraform repository located at ./terraform-repo. $ {command} scc
    remediation-intents auto-remediate \        --org-id=1234567890 --root-dir-path=./terraform-repo \
        --git-config-path=./git-config.yaml
```

Adapted (not in the official docs): runnable form of the example(s) above: `{command}` is read as `gcloud alpha` and the lines wrapped by `gcloud help` are put on separate lines (Notes).

```bash
gcloud alpha scc remediation-intents auto-remediate \
    --org-id=1234567890 \
    --root-dir-path=./terraform-repo \
    --git-config-path=./git-config.yaml
```

### gcloud alpha scc remediation-intents create

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc remediation-intents create - creates a remediation intent
        resource

SYNOPSIS
    gcloud alpha scc remediation-intents create --parent=PARENT
        --workflow-type=WORKFLOW_TYPE [--async] [--finding-name=FINDING_NAME]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Sample usage: Create a manual workflow remediation intent resource: $
    {command} scc remediation-intents create \        --parent=organizations/123456789/locations/global \
        --finding-name=projects/123456789/sources/123456789/locations/global/findings/123456789 --workflow-type=manual

    Create a semi-autonomous workflow remediation intent resource: $ {command}
    scc remediation-intents create \        --parent=organizations/123456789/locations/global \
        --workflow-type=semi-autonomous
```

Adapted (not in the official docs): runnable form of the example(s) above: `{command}` is read as `gcloud alpha` and the lines wrapped by `gcloud help` are put on separate lines (Notes).

```bash
gcloud alpha scc remediation-intents create \
    --parent=organizations/123456789/locations/global \
    --finding-name=projects/123456789/sources/123456789/locations/global/findings/123456789 \
    --workflow-type=manual

gcloud alpha scc remediation-intents create \
    --parent=organizations/123456789/locations/global \
    --workflow-type=semi-autonomous
```

### gcloud alpha scc remediation-intents delete

```text
NAME
    gcloud alpha scc remediation-intents delete - deletes a remediation intent
        resource

SYNOPSIS
    gcloud alpha scc remediation-intents delete
        (REMEDIATIONINTENT : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Sample usage: Delete a remediation intent resource of name
    organizations/123456789/locations/global/remediationIntents/123: $
    {command} scc remediation-intents delete \        organizations/123456789/locations/global/remediationIntents/123
```

Adapted (not in the official docs): runnable form of the example(s) above: `{command}` is read as `gcloud alpha` and the lines wrapped by `gcloud help` are put on separate lines (Notes).

```bash
gcloud alpha scc remediation-intents delete \
    organizations/123456789/locations/global/remediationIntents/123
```

### gcloud alpha scc remediation-intents describe

```text
NAME
    gcloud alpha scc remediation-intents describe - describes a remediation
        intent resource

SYNOPSIS
    gcloud alpha scc remediation-intents describe
        (REMEDIATIONINTENT : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Sample usage: Describe a remediation intent resource of id 1234 under
    organization 12345 and location global: $ {command} scc remediation-intents
    describe \        organizations/12345/locations/global/remediationIntents/1234
```

Adapted (not in the official docs): runnable form of the example(s) above: `{command}` is read as `gcloud alpha` and the lines wrapped by `gcloud help` are put on separate lines (Notes).

```bash
gcloud alpha scc remediation-intents describe \
    organizations/12345/locations/global/remediationIntents/1234
```

### gcloud alpha scc remediation-intents list

```text
NAME
    gcloud alpha scc remediation-intents list - lists the remediation intent
        resources

SYNOPSIS
    gcloud alpha scc remediation-intents list PARENT [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Sample usage: List all remediation intent resource under parent
    organizations/123456789/locations/global: $ {command} scc
    remediation-intents list \        organizations/123456789/locations/global
```

Adapted (not in the official docs): runnable form of the example(s) above: `{command}` is read as `gcloud alpha` and the lines wrapped by `gcloud help` are put on separate lines (Notes).

```bash
gcloud alpha scc remediation-intents list \
    organizations/123456789/locations/global
```

### gcloud alpha scc remediation-intents update

Adapted (not in the official docs): in this help text, example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc remediation-intents update - updates a remediation intent
        resource

SYNOPSIS
    gcloud alpha scc remediation-intents update
        (REMEDIATIONINTENT : --location=LOCATION --organization=ORGANIZATION)
        --ri-from-file=RI_FROM_FILE [--async] [--update-mask=UPDATE_MASK]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    Sample usage: Update the remediation intent resource's state from ENQUEUED
    to IN_PROGRESS: $ {command} scc remediation-intents update \        organizations/123456789/locations/global/remediationIntents/123456789 --ri-from-file=/path/to/resource.yaml \
            --update-mask=state,remediation_input

    Update the remediation intent resource's state from ENQUEUED to IN_PROGRESS
    (with empty update mask): $ {command} scc remediation-intents update \        organizations/123456789/locations/global/remediationIntents/123456789 --ri-from-file=/path/to/resource.yaml

    Update the remediation intent resource's state from REMEDIATION_SUCCESS to
    PR_GENERATION_SUCCESS: $ {command} scc remediation-intents update \        organizations/123456789/locations/global/remediationIntents/123456789 --ri-from-file=/path/to/resource.yaml \
            --update-mask=state,remediation_artifacts

    Update the remediation intent resource's state from REMEDIATION_SUCCESS to
    PR_GENERATION_FAILED: $ {command} scc remediation-intents update \        organizations/123456789/locations/global/remediationIntents/123456789 --ri-from-file=/path/to/resource.yaml \
            --update-mask=state,error_details
```

Adapted (not in the official docs): runnable form of the example(s) above: `{command}` is read as `gcloud alpha` and the lines wrapped by `gcloud help` are put on separate lines (Notes).

```bash
gcloud alpha scc remediation-intents update \
    organizations/123456789/locations/global/remediationIntents/123456789 \
    --ri-from-file=/path/to/resource.yaml \
    --update-mask=state,remediation_input

gcloud alpha scc remediation-intents update \
    organizations/123456789/locations/global/remediationIntents/123456789 \
    --ri-from-file=/path/to/resource.yaml

gcloud alpha scc remediation-intents update \
    organizations/123456789/locations/global/remediationIntents/123456789 \
    --ri-from-file=/path/to/resource.yaml \
    --update-mask=state,remediation_artifacts

gcloud alpha scc remediation-intents update \
    organizations/123456789/locations/global/remediationIntents/123456789 \
    --ri-from-file=/path/to/resource.yaml \
    --update-mask=state,error_details
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha scc remediation-intents auto-remediate` | `--git-config-path=GIT_SETTINGS` | REQUIRED FLAGS | Path to the git config file in YAML format to raise the PR. |
| `gcloud alpha scc remediation-intents auto-remediate` | `--org-id=ORG_ID` | REQUIRED FLAGS | The Google Cloud organization ID |
| `gcloud alpha scc remediation-intents auto-remediate` | `--root-dir-path=ROOT_DIR_PATH` | OPTIONAL FLAGS | The relative path to the root directory for the terraform repository. Default: ".". |
| `gcloud alpha scc remediation-intents create` | `--parent=PARENT` | REQUIRED FLAGS | The parent resource to create the remediation intent under. |
| `gcloud alpha scc remediation-intents create` | `--workflow-type=WORKFLOW_TYPE` | REQUIRED FLAGS | Type of the workflow to be created. |
| `gcloud alpha scc remediation-intents create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha scc remediation-intents create` | `--finding-name=FINDING_NAME` | OPTIONAL FLAGS | Canonical name of the SCC finding Format: projects/{proj\_id}/sources/{src\_id}/locations/{loc\_id}/findings/{finding\_id} |
| `gcloud alpha scc remediation-intents delete` | `REMEDIATIONINTENT` | POSITIONAL ARGUMENTS | ID of the remediationIntent or fully qualified identifier for the remediationIntent. |
| `gcloud alpha scc remediation-intents delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the remediationIntent. |
| `gcloud alpha scc remediation-intents delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization for the remediationIntent. |
| `gcloud alpha scc remediation-intents delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha scc remediation-intents delete` | `--etag=ETAG` | FLAGS | Etag is an optional flag. |
| `gcloud alpha scc remediation-intents describe` | `REMEDIATIONINTENT` | POSITIONAL ARGUMENTS | ID of the remediationIntent or fully qualified identifier for the remediationIntent. |
| `gcloud alpha scc remediation-intents describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the remediationIntent. |
| `gcloud alpha scc remediation-intents describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization for the remediationIntent. |
| `gcloud alpha scc remediation-intents list` | `PARENT` | POSITIONAL ARGUMENTS | The parent resource to create the remediation intent under. |
| `gcloud alpha scc remediation-intents list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha scc remediation-intents list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha scc remediation-intents list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha scc remediation-intents list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha scc remediation-intents list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha scc remediation-intents update` | `REMEDIATIONINTENT` | POSITIONAL ARGUMENTS | ID of the remediationIntent or fully qualified identifier for the remediationIntent. |
| `gcloud alpha scc remediation-intents update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Google Cloud location for the remediationIntent. |
| `gcloud alpha scc remediation-intents update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The Google Cloud organization for the remediationIntent. |
| `gcloud alpha scc remediation-intents update` | `--ri-from-file=RI_FROM_FILE` | REQUIRED FLAGS | Path to the YAML file containing the remediation intent resource. |
| `gcloud alpha scc remediation-intents update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha scc remediation-intents update` | `--update-mask=UPDATE_MASK` | OPTIONAL FLAGS | Comma separated string containing list of fields to be updated. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (runnable forms): the examples in `gcloud help` leave `{command}` (the placeholder for the command name, read here as `gcloud alpha`) unexpanded and put a backslash after the command text on the same line as the first argument, so a copied example does not run; the runnable forms after each help text give the command name and one argument per line.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/remediation-intents (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

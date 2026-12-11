---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/artifact-guard
---

# gcloud scc artifact-guard

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha scc artifact-guard connectors create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`); the examples start on their own lines instead of after the sentences before them (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard connectors create - create a new artifact
        guard connector

SYNOPSIS
    gcloud alpha scc artifact-guard connectors create
        (CONNECTOR : --location=LOCATION --organization=ORGANIZATION)
        --pipeline-type=PIPELINE_TYPE [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a connector named my-connector in
    organizations/123/locations/global:

        $ gcloud alpha scc artifact-guard connectors create my-connector \
            --location=global --organization=ORGANIZATION_ID \
            --pipeline-type=google-cloud-build \
            --project=PROJECT_ID

    To create a connector named my-connector in projects/123/locations/global:

        $ gcloud alpha scc artifact-guard connectors create my-connector \
            --location=global --project=PROJECT_ID \
            --pipeline-type=google-cloud-build
```

### gcloud alpha scc artifact-guard connectors delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`); the example starts on its own line instead of after "organizations/123/locations/global/connectors/myConnector:" (Notes); the sentences, `OR` separators and commands are on separate lines; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard connectors delete - delete an artifact
        guard connector

SYNOPSIS
    gcloud alpha scc artifact-guard connectors delete
        (CONNECTOR : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a connector named
    organizations/123/locations/global/connectors/myConnector:

        $ gcloud alpha scc artifact-guard connectors delete \
            organizations/123/locations/global/connectors/myConnector \
            --project=PROJECT_ID

    OR

        $ gcloud alpha scc artifact-guard connectors delete myConnector \
            --location=global --organization=ORGANIZATION_ID \
            --project=PROJECT_ID
```

### gcloud alpha scc artifact-guard connectors describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the example starts on its own line instead of after "organizations/123/locations/global/connectors/myConnector:" (Notes); the sentences, `OR` separators and commands are on separate lines; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard connectors describe - describe an artifact
        guard connector

SYNOPSIS
    gcloud alpha scc artifact-guard connectors describe
        (CONNECTOR : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a connector named
    organizations/123/locations/global/connectors/myConnector:

        $ gcloud alpha scc artifact-guard connectors describe \
            organizations/123/locations/global/connectors/myConnector \
            --project=PROJECT_ID

    OR

        $ gcloud alpha scc artifact-guard connectors describe myConnector \
            --location=global --organization=ORGANIZATION_ID \
            --project=PROJECT_ID
```

### gcloud alpha scc artifact-guard connectors list

Adapted (not in the official docs): in this help text, the example starts on its own line instead of after "organizations/123/locations/global:" (Notes); the sentences, `OR` separators and commands are on separate lines; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard connectors list - list artifact guard
        connectors

SYNOPSIS
    gcloud alpha scc artifact-guard connectors list
        (PARENT : --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list connectors for organizations/123/locations/global:

        $ gcloud alpha scc artifact-guard connectors list \
            organizations/123/locations/global

    To list connectors for
    `projects/456/locations/global`:

        $ gcloud alpha scc artifact-guard connectors list \
            projects/456/locations/global
```

### gcloud alpha scc artifact-guard images scan

Adapted (not in the official docs): in this help text, the `scan` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CONNECTOR_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard images scan - scan an image with Artifact
        Guard

SYNOPSIS
    gcloud alpha scc artifact-guard images scan RESOURCE_URI --parent=PARENT
        --scan-type=SCAN_TYPE [--async] [--connector-id=CONNECTOR_ID]
        [--remote]
        [[--cloud-build-id=CLOUD_BUILD_ID
          --cloud-build-project-id=CLOUD_BUILD_PROJECT_ID
          : --cloud-build-trigger-id=CLOUD_BUILD_TRIGGER_ID]
          | [--github-run-id=GITHUB_RUN_ID
          : --github-repository=GITHUB_REPOSITORY
          --github-workflow=GITHUB_WORKFLOW]
          | --jenkins-build-id=JENKINS_BUILD_ID
          --jenkins-build-tag=JENKINS_BUILD_TAG] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To scan an image:

        $ gcloud alpha scc artifact-guard images scan my-image:tag \
            --parent=organizations/123/locations/global \
            --scan-type=pipeline --connector-id=CONNECTOR_ID \
            --jenkins-build-tag=t --jenkins-build-id=i \
            --project=PROJECT_ID
```

### gcloud alpha scc artifact-guard operations describe

Adapted (not in the official docs): in this help text, the example sentences and commands are separated onto their own lines (the alternatives are separated by a line `OR`, and no prose stays on a command line); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard operations describe - describe an artifact
        guard operation

SYNOPSIS
    gcloud alpha scc artifact-guard operations describe
        (OPERATION : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an operation named
    "organizations/123/locations/global/operations/myOperation",

        $ gcloud alpha scc artifact-guard operations describe \
            organizations/123/locations/global/operations/myOperation
```

### gcloud alpha scc artifact-guard policies create

```text
NAME
    gcloud alpha scc artifact-guard policies create - create a new artifact
        guard policy

SYNOPSIS
    gcloud alpha scc artifact-guard policies create
        (POLICY : --location=LOCATION --organization=ORGANIZATION)
        --policy-file-path=PATH_TO_FILE [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha scc artifact-guard policies create POLICY_ID \
    --location=LOCATION \
    --organization=ORGANIZATION \
    --policy-file-path=PATH_TO_FILE \
    --project=PROJECT_ID
```

### gcloud alpha scc artifact-guard policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`); the sentences, `OR` separators and commands are on separate lines; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard policies delete - delete an artifact guard
        policy

SYNOPSIS
    gcloud alpha scc artifact-guard policies delete
        (POLICY : --location=LOCATION --organization=ORGANIZATION)
        [--etag=ETAG] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a policy named
    "organizations/123/locations/global/policies/myPolicy",

        $ gcloud alpha scc artifact-guard policies delete \
            organizations/123/locations/global/policies/myPolicy

    OR

        $ gcloud alpha scc artifact-guard policies delete myPolicy \
            --location=global --organization=ORGANIZATION_ID \
            --project=PROJECT_ID
```

### gcloud alpha scc artifact-guard policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the sentences, `OR` separators and commands are on separate lines; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard policies describe - describe an artifact
        guard policy

SYNOPSIS
    gcloud alpha scc artifact-guard policies describe
        (POLICY : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a policy named
    "organizations/123/locations/global/policies/myPolicy",

        $ gcloud alpha scc artifact-guard policies describe \
            organizations/123/locations/global/policies/myPolicy

    OR

        $ gcloud alpha scc artifact-guard policies describe myPolicy \
            --location=global --organization=ORGANIZATION_ID \
            --project=PROJECT_ID
```

### gcloud alpha scc artifact-guard policies list

Adapted (not in the official docs): in this help text, the example sentences and commands are separated onto their own lines (the alternatives are separated by a line `OR`, and no prose stays on a command line); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard policies list - list artifact guard
        policies

SYNOPSIS
    gcloud alpha scc artifact-guard policies list
        (PARENT : --organization=ORGANIZATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list the policies for "organizations/123/locations/global",

        $ gcloud alpha scc artifact-guard policies list \
            organizations/123/locations/global

    To list policies for
    `projects/456/locations/global`:

        $ gcloud alpha scc artifact-guard policies list \
            projects/456/locations/global
```

### gcloud alpha scc artifact-guard policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`); the sentences, `OR` separators and commands are on separate lines; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha scc artifact-guard policies update - update an existing
        artifact guard policy

SYNOPSIS
    gcloud alpha scc artifact-guard policies update
        (POLICY : --location=LOCATION --organization=ORGANIZATION)
        --policy-file-path=PATH_TO_FILE [--allow-missing]
        [--update-mask=UPDATE_MASK] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a policy named
    "organizations/123/locations/global/policies/myPolicy",

        $ gcloud alpha scc artifact-guard policies update \
            organizations/123/locations/global/policies/myPolicy \
            --policy-file-path=policy.yaml

    OR

        $ gcloud alpha scc artifact-guard policies update myPolicy \
            --location=global --organization=ORGANIZATION_ID \
            --policy-file-path=policy.yaml \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha scc artifact-guard connectors create` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha scc artifact-guard connectors create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard connectors create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard connectors create` | `--pipeline-type=PIPELINE_TYPE` | REQUIRED FLAGS | The type of pipeline to be used for the connector. |
| `gcloud alpha scc artifact-guard connectors create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | The description of the connector. |
| `gcloud alpha scc artifact-guard connectors create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | The display name of the connector. |
| `gcloud alpha scc artifact-guard connectors delete` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha scc artifact-guard connectors delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard connectors delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard connectors describe` | `CONNECTOR` | POSITIONAL ARGUMENTS | ID of the connector or fully qualified identifier for the connector. |
| `gcloud alpha scc artifact-guard connectors describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard connectors describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard connectors list` | `PARENT` | POSITIONAL ARGUMENTS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha scc artifact-guard connectors list` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard connectors list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha scc artifact-guard connectors list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha scc artifact-guard connectors list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha scc artifact-guard connectors list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha scc artifact-guard images scan` | `RESOURCE_URI` | POSITIONAL ARGUMENTS | URI of the image to scan (e.g., my-image:tag or my-image@digest). |
| `gcloud alpha scc artifact-guard images scan` | `--parent=PARENT` | REQUIRED FLAGS | Parent resource for artifact guard, e.g., organizations/123/locations/global. |
| `gcloud alpha scc artifact-guard images scan` | `--scan-type=SCAN_TYPE` | REQUIRED FLAGS | Type of scan to perform. |
| `gcloud alpha scc artifact-guard images scan` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha scc artifact-guard images scan` | `--connector-id=CONNECTOR_ID` | OPTIONAL FLAGS | The ID of the pipeline connector. |
| `gcloud alpha scc artifact-guard images scan` | `--remote` | OPTIONAL FLAGS | If true, treat resource\_uri as a remote image. |
| `gcloud alpha scc artifact-guard images scan` | `--cloud-build-id=CLOUD_BUILD_ID` | OPTIONAL FLAGS | Cloud Build ID. |
| `gcloud alpha scc artifact-guard images scan` | `--cloud-build-project-id=CLOUD_BUILD_PROJECT_ID` | OPTIONAL FLAGS | Cloud Build project ID. |
| `gcloud alpha scc artifact-guard images scan` | `--cloud-build-trigger-id=CLOUD_BUILD_TRIGGER_ID` | OPTIONAL FLAGS | Cloud Build trigger ID. |
| `gcloud alpha scc artifact-guard images scan` | `--github-run-id=GITHUB_RUN_ID` | OPTIONAL FLAGS | GitHub run ID. |
| `gcloud alpha scc artifact-guard images scan` | `--github-repository=GITHUB_REPOSITORY` | OPTIONAL FLAGS | GitHub repository. |
| `gcloud alpha scc artifact-guard images scan` | `--github-workflow=GITHUB_WORKFLOW` | OPTIONAL FLAGS | GitHub workflow. |
| `gcloud alpha scc artifact-guard images scan` | `--jenkins-build-id=JENKINS_BUILD_ID` | OPTIONAL FLAGS | Jenkins build ID. |
| `gcloud alpha scc artifact-guard images scan` | `--jenkins-build-tag=JENKINS_BUILD_TAG` | OPTIONAL FLAGS | Jenkins build tag. |
| `gcloud alpha scc artifact-guard operations describe` | `OPERATION` | POSITIONAL ARGUMENTS | ID of the operation or fully qualified identifier for the operation. |
| `gcloud alpha scc artifact-guard operations describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard operations describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard policies create` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha scc artifact-guard policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard policies create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard policies create` | `--policy-file-path=PATH_TO_FILE` | REQUIRED FLAGS | Path to a YAML file containing the policy definition. |
| `gcloud alpha scc artifact-guard policies delete` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha scc artifact-guard policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard policies delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard policies delete` | `--etag=ETAG` | FLAGS | The etag of the policy to delete. |
| `gcloud alpha scc artifact-guard policies describe` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha scc artifact-guard policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard policies describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard policies list` | `PARENT` | POSITIONAL ARGUMENTS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha scc artifact-guard policies list` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha scc artifact-guard policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha scc artifact-guard policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha scc artifact-guard policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha scc artifact-guard policies update` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha scc artifact-guard policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location where the resource exists (for example, global). |
| `gcloud alpha scc artifact-guard policies update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Organization ID. |
| `gcloud alpha scc artifact-guard policies update` | `--policy-file-path=PATH_TO_FILE` | REQUIRED FLAGS | YAML file containing the body of the policy to be created. |
| `gcloud alpha scc artifact-guard policies update` | `--allow-missing` | OPTIONAL FLAGS | If set, the policy will be created if it does not exist. |
| `gcloud alpha scc artifact-guard policies update` | `--update-mask=UPDATE_MASK` | OPTIONAL FLAGS | The list of fields to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha scc artifact-guard policies create` has no EXAMPLES in any release track on this page; this page adds a minimal example after its help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha scc artifact-guard policies create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `scan` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CONNECTOR_ID`, `ORGANIZATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: the help puts the `gcloud alpha scc artifact-guard connectors create` examples (2 of them) on the same line as the sentence before each ("... organizations/123/locations/global:        $ gcloud alpha scc artifact-guard connectors create ..."); this page starts each example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud alpha scc artifact-guard connectors delete` example on the same line as the sentence before it ("... organizations/123/locations/global/connectors/myConnector:        $ gcloud alpha scc artifact-guard connectors delete ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud alpha scc artifact-guard connectors describe` example on the same line as the sentence before it ("... organizations/123/locations/global/connectors/myConnector:        $ gcloud alpha scc artifact-guard connectors describe ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help puts the `gcloud alpha scc artifact-guard connectors list` example on the same line as the sentence before it ("... organizations/123/locations/global:        $ gcloud alpha scc artifact-guard connectors list ..."); this page starts the example on its own line, so that it is shown and adapted as the other examples are (Adapted).
- Corrected from the official docs: the help of the `gcloud alpha scc artifact-guard` `operations describe`, `policies delete`, `policies describe`, `policies list` and `policies update` commands puts each example command on the same line as the sentence before it, and joins the alternatives with a prose `OR` (or "To list ...") on a command line; this page puts the sentences, the `OR` separators and each command on separate lines, so a copied command does not carry prose as extra arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/scc/artifact-guard (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

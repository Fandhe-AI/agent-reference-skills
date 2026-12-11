---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/policy-bindings
---

# gcloud software-delivery-trust policy-bindings

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha software-delivery-trust policy-bindings create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROJECT_ID`, `REPOSITORY_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policy-bindings create - create a
        Software Delivery Trust policy binding

SYNOPSIS
    gcloud alpha software-delivery-trust policy-bindings create POLICY_BINDING
        --enforcement-mode=ENFORCEMENT_MODE
        --resource-selectors=[matchPattern=MATCHPATTERN],[path=PATH] [--async]
        [--custom-gate=CUSTOM_GATE] [--location=LOCATION] [--policy=POLICY]
        [--policy-revision=POLICY_REVISION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create policy binding 'prod-ar-binding' linking policy
    'require-slsa-build' to an Artifact Registry repository in location
    'us-central1', run:

        $ gcloud alpha software-delivery-trust policy-bindings create \
            prod-ar-binding --location=us-central1 \
            --policy=projects/PROJECT_ID/locations/us-central1/policies/require-slsa-build --enforcement-mode=DENY \
            --resource-selectors="path=//artifactregistry.googleapis.com/projects/PROJECT_ID/locations/us-central1/repositories/REPOSITORY_ID,matchPattern=EXACT" \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust policy-bindings delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policy-bindings delete - delete a
        Software Delivery Trust policy binding

SYNOPSIS
    gcloud alpha software-delivery-trust policy-bindings delete
        (POLICY_BINDING : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete policy binding 'prod-gke-binding' in location 'us-central1', run:

        $ gcloud alpha software-delivery-trust policy-bindings delete \
            prod-gke-binding --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust policy-bindings describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policy-bindings describe - get details
        of a Software Delivery Trust policy binding

SYNOPSIS
    gcloud alpha software-delivery-trust policy-bindings describe
        (POLICY_BINDING : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe policy binding 'prod-gke-binding' in location 'us-central1',
    run:

        $ gcloud alpha software-delivery-trust policy-bindings describe \
            prod-gke-binding --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust policy-bindings list

```text
NAME
    gcloud alpha software-delivery-trust policy-bindings list - list Software
        Delivery Trust policy bindings

SYNOPSIS
    gcloud alpha software-delivery-trust policy-bindings list
        --location=LOCATION [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all policy bindings in location 'us-central1', run:

        $ gcloud alpha software-delivery-trust policy-bindings list \
            --location=us-central1
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha software-delivery-trust policy-bindings create` | `POLICY_BINDING` | POSITIONAL ARGUMENTS | ID of the policyBinding or fully qualified identifier for the policyBinding. |
| `gcloud alpha software-delivery-trust policy-bindings create` | `--enforcement-mode=ENFORCEMENT_MODE` | REQUIRED FLAGS | How the policy is enforced. |
| `gcloud alpha software-delivery-trust policy-bindings create` | `--resource-selectors=[matchPattern=MATCHPATTERN],[path=PATH]` | REQUIRED FLAGS | Required, Target resources this binding applies to. |
| `gcloud alpha software-delivery-trust policy-bindings create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha software-delivery-trust policy-bindings create` | `--custom-gate=CUSTOM_GATE` | OPTIONAL FLAGS | Custom lifecycle gate for which this policy binding applies (e.g., "staging-deploy", "prod-release"). |
| `gcloud alpha software-delivery-trust policy-bindings create` | `--location=LOCATION` | OPTIONAL FLAGS | For resources \[policy, policy-revision, policy\_binding\], provides fallback value for resource location attribute. |
| `gcloud alpha software-delivery-trust policy-bindings create` | `--policy=POLICY` | OPTIONAL FLAGS | For resources \[policy, policy-revision\], provides fallback value for resource policy attribute. |
| `gcloud alpha software-delivery-trust policy-bindings create` | `--policy-revision=POLICY_REVISION` | OPTIONAL FLAGS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud alpha software-delivery-trust policy-bindings delete` | `POLICY_BINDING` | POSITIONAL ARGUMENTS | ID of the policyBinding or fully qualified identifier for the policyBinding. |
| `gcloud alpha software-delivery-trust policy-bindings delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policyBinding resource. |
| `gcloud alpha software-delivery-trust policy-bindings delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha software-delivery-trust policy-bindings describe` | `POLICY_BINDING` | POSITIONAL ARGUMENTS | ID of the policyBinding or fully qualified identifier for the policyBinding. |
| `gcloud alpha software-delivery-trust policy-bindings describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policyBinding resource. |
| `gcloud alpha software-delivery-trust policy-bindings list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha software-delivery-trust policy-bindings list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha software-delivery-trust policy-bindings list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha software-delivery-trust policy-bindings list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha software-delivery-trust policy-bindings list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha software-delivery-trust policy-bindings list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PROJECT_ID`, `REPOSITORY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/policy-bindings (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

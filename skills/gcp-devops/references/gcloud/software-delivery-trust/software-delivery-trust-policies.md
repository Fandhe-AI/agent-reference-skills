---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/policies
---

# gcloud software-delivery-trust policies

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha software-delivery-trust policies create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policies create - create a Software
        Delivery Trust policy

SYNOPSIS
    gcloud alpha software-delivery-trust policies create
        (POLICY : --location=LOCATION) [--async]
        [--cel-expression=CEL_EXPRESSION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a policy 'require-slsa-build' enforcing SLSA provenance in
    location 'us-central1', run:

        $ gcloud alpha software-delivery-trust policies create \
            require-slsa-build --location=us-central1 \
            --cel-expression="attestations.exists(a, a.predicate_type == 'https://slsa.dev/provenance/v1' && a.verified)" \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust policies delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policies delete - delete a Software
        Delivery Trust policy

SYNOPSIS
    gcloud alpha software-delivery-trust policies delete
        (POLICY : --location=LOCATION) [--async] [--force]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete policy 'require-slsa-build' in location 'us-central1', run:

        $ gcloud alpha software-delivery-trust policies delete \
            require-slsa-build --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust policies describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policies describe - get details of a
        Software Delivery Trust policy

SYNOPSIS
    gcloud alpha software-delivery-trust policies describe
        (POLICY : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe policy 'require-slsa-build' in location 'us-central1', run:

        $ gcloud alpha software-delivery-trust policies describe \
            require-slsa-build --location=us-central1 \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust policies list

```text
NAME
    gcloud alpha software-delivery-trust policies list - list Software Delivery
        Trust policies

SYNOPSIS
    gcloud alpha software-delivery-trust policies list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all policies in location 'us-central1', run:

        $ gcloud alpha software-delivery-trust policies list \
            --location=us-central1
```

### gcloud alpha software-delivery-trust policies revisions describe

```text
NAME
    gcloud alpha software-delivery-trust policies revisions describe - get
        details of a specific policy revision

SYNOPSIS
    gcloud alpha software-delivery-trust policies revisions describe
        (REVISION : --location=LOCATION --policy=POLICY) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe revision 'r1' of policy 'require-slsa-build' in location
    'us-central1', run:

        $ gcloud alpha software-delivery-trust policies revisions describe \
            r1 --policy=require-slsa-build --location=us-central1
```

### gcloud alpha software-delivery-trust policies revisions list

```text
NAME
    gcloud alpha software-delivery-trust policies revisions list - list
        revisions of a Software Delivery Trust policy

SYNOPSIS
    gcloud alpha software-delivery-trust policies revisions list
        (--policy=POLICY : --location=LOCATION) [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list revisions for policy 'require-slsa-build' in location
    'us-central1', run:

        $ gcloud alpha software-delivery-trust policies revisions list \
            --policy=require-slsa-build --location=us-central1
```

### gcloud alpha software-delivery-trust policies update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policies update - update a Software
        Delivery Trust policy

SYNOPSIS
    gcloud alpha software-delivery-trust policies update
        (POLICY : --location=LOCATION) [--async]
        [--cel-expression=CEL_EXPRESSION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the CEL expression of policy 'require-slsa-build' in location
    'us-central1', run:

        $ gcloud alpha software-delivery-trust policies update \
            require-slsa-build --location=us-central1 \
            --cel-expression="attestations.exists(a, a.predicate_type == 'https://slsa.dev/provenance/v1' && a.verified)" \
            --project=PROJECT_ID
```

### gcloud alpha software-delivery-trust policies verify

Adapted (not in the official docs): in this help text, the `verify` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROJECT_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha software-delivery-trust policies verify - verify policies
        against a target resource and software artifact

SYNOPSIS
    gcloud alpha software-delivery-trust policies verify --location=LOCATION
        --subject-digest=SUBJECT_DIGEST --subject-url=SUBJECT_URL
        --target-resource=TARGET_RESOURCE [--custom-gate=CUSTOM_GATE]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To verify policies in location 'us-central1' for a container image:

        # gcloud-disable-gdu-domain
        $ gcloud alpha software-delivery-trust policies verify \
            --location=us-central1 \
            --target-resource="//container.googleapis.com/projects/PROJECT_ID/locations/us-central1/clusters/prod-cluster" \
            --subject-url="us-central1-docker.pkg.dev/my-project/my-repo/my-app" --subject-digest="sha256:82a15998df9a8fa9b" \
            --custom-gate="prod-release" \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha software-delivery-trust policies create` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha software-delivery-trust policies create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policy resource. |
| `gcloud alpha software-delivery-trust policies create` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha software-delivery-trust policies create` | `--cel-expression=CEL_EXPRESSION` | FLAGS | The raw CEL expression to be evaluated. |
| `gcloud alpha software-delivery-trust policies delete` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha software-delivery-trust policies delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policy resource. |
| `gcloud alpha software-delivery-trust policies delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha software-delivery-trust policies delete` | `--force` | FLAGS | If set to true, any child revisions or bindings will also be deleted. |
| `gcloud alpha software-delivery-trust policies describe` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha software-delivery-trust policies describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policy resource. |
| `gcloud alpha software-delivery-trust policies list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha software-delivery-trust policies list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha software-delivery-trust policies list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha software-delivery-trust policies list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha software-delivery-trust policies list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha software-delivery-trust policies list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha software-delivery-trust policies revisions describe` | `REVISION` | POSITIONAL ARGUMENTS | ID of the revision or fully qualified identifier for the revision. |
| `gcloud alpha software-delivery-trust policies revisions describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the revision resource. |
| `gcloud alpha software-delivery-trust policies revisions describe` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The policy id of the revision resource. |
| `gcloud alpha software-delivery-trust policies revisions list` | `--policy=POLICY` | REQUIRED FLAGS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha software-delivery-trust policies revisions list` | `--location=LOCATION` | REQUIRED FLAGS | The location id of the policy resource. |
| `gcloud alpha software-delivery-trust policies revisions list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha software-delivery-trust policies revisions list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha software-delivery-trust policies revisions list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha software-delivery-trust policies revisions list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha software-delivery-trust policies revisions list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud alpha software-delivery-trust policies update` | `POLICY` | POSITIONAL ARGUMENTS | ID of the policy or fully qualified identifier for the policy. |
| `gcloud alpha software-delivery-trust policies update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the policy resource. |
| `gcloud alpha software-delivery-trust policies update` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha software-delivery-trust policies update` | `--cel-expression=CEL_EXPRESSION` | FLAGS | The raw CEL expression to be evaluated. |
| `gcloud alpha software-delivery-trust policies verify` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha software-delivery-trust policies verify` | `--subject-digest=SUBJECT_DIGEST` | REQUIRED FLAGS | Immutable cryptographic digest of the software artifact. |
| `gcloud alpha software-delivery-trust policies verify` | `--subject-url=SUBJECT_URL` | REQUIRED FLAGS | The artifact URL. |
| `gcloud alpha software-delivery-trust policies verify` | `--custom-gate=CUSTOM_GATE` | OPTIONAL FLAGS | Optional lifecycle gate identifier for filtering policy bindings (e.g. 'prod-release' or 'staging-deploy'). |
| `gcloud alpha software-delivery-trust policies verify` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` / `verify` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PROJECT_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/software-delivery-trust/policies (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

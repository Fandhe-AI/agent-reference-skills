---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/deployment-manager/type-providers
---

# gcloud deployment-manager type-providers

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta deployment-manager type-providers create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the name of the resource it creates with a placeholder (`PROVIDER_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager type-providers create - create a type
        provider

SYNOPSIS
    gcloud beta deployment-manager type-providers create PROVIDER_NAME
        --descriptor-url=DESCRIPTOR_URL [--api-options-file=API_OPTIONS_FILE]
        [--async] [--custom-certificate-authority-roots=CA_ROOT,[CA_ROOT,...]]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a new type provider, run:

        $ gcloud beta deployment-manager type-providers create \
            PROVIDER_NAME_ID --api-options-file=my-options.yaml \
            --descriptor-url=<descriptor URL> --description="My type." \
            --project=PROJECT_ID
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta deployment-manager type-providers create \
    PROVIDER_NAME_ID --api-options-file=my-options.yaml \
    --descriptor-url=DESCRIPTOR_URL --description="My type." \
    --project=PROJECT_ID
```

### gcloud beta deployment-manager type-providers delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager type-providers delete - delete a type
        provider

SYNOPSIS
    gcloud beta deployment-manager type-providers delete PROVIDER_NAME
        [--async] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a type provider, run:

        $ gcloud beta deployment-manager type-providers delete \
            PROVIDER_NAME_ID \
            --project=PROJECT_ID
```

### gcloud beta deployment-manager type-providers describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager type-providers describe - describe a type
        provider entry in Type Registry

SYNOPSIS
    gcloud beta deployment-manager type-providers describe PROVIDER_NAME
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To display information about a type provider, run:

        $ gcloud beta deployment-manager type-providers describe NAME \
            --project=PROJECT_ID
```

### gcloud beta deployment-manager type-providers list

```text
NAME
    gcloud beta deployment-manager type-providers list - list type providers in
        a project

SYNOPSIS
    gcloud beta deployment-manager type-providers list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To print out a list of all type providers, run:

        $ gcloud beta deployment-manager type-providers list
```

### gcloud beta deployment-manager type-providers update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PROVIDER_NAME_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta deployment-manager type-providers update - update a type
        provider

SYNOPSIS
    gcloud beta deployment-manager type-providers update PROVIDER_NAME
        --descriptor-url=DESCRIPTOR_URL [--api-options-file=API_OPTIONS_FILE]
        [--async] [--custom-certificate-authority-roots=CA_ROOT,[CA_ROOT,...]]
        [--description=DESCRIPTION] [--remove-labels=[KEY,...]]
        [--update-labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a type provider, run:

        $ gcloud beta deployment-manager type-providers update \
            PROVIDER_NAME_ID --api-options-file=my-options.yaml \
            --descriptor-url=<descriptor URL> --description="My type." \
            --project=PROJECT_ID
```

Adapted (not in the official docs): runnable form of the example(s) above: the corrections listed in Notes are applied.

```bash
gcloud beta deployment-manager type-providers update \
    PROVIDER_NAME_ID --api-options-file=my-options.yaml \
    --descriptor-url=DESCRIPTOR_URL --description="My type." \
    --project=PROJECT_ID
```

### gcloud alpha deployment-manager type-providers create

```text
NAME
    gcloud alpha deployment-manager type-providers create - create a type
        provider

SYNOPSIS
    gcloud alpha deployment-manager type-providers create PROVIDER_NAME
        --descriptor-url=DESCRIPTOR_URL [--api-options-file=API_OPTIONS_FILE]
        [--async] [--custom-certificate-authority-roots=CA_ROOT,[CA_ROOT,...]]
        [--description=DESCRIPTION] [--labels=[KEY=VALUE,...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager type-providers delete

```text
NAME
    gcloud alpha deployment-manager type-providers delete - delete a type
        provider

SYNOPSIS
    gcloud alpha deployment-manager type-providers delete PROVIDER_NAME
        [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager type-providers describe

```text
NAME
    gcloud alpha deployment-manager type-providers describe - describe a type
        provider entry in Type Registry

SYNOPSIS
    gcloud alpha deployment-manager type-providers describe PROVIDER_NAME
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager type-providers list

```text
NAME
    gcloud alpha deployment-manager type-providers list - list type providers
        in a project

SYNOPSIS
    gcloud alpha deployment-manager type-providers list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha deployment-manager type-providers update

```text
NAME
    gcloud alpha deployment-manager type-providers update - update a type
        provider

SYNOPSIS
    gcloud alpha deployment-manager type-providers update PROVIDER_NAME
        --descriptor-url=DESCRIPTOR_URL [--api-options-file=API_OPTIONS_FILE]
        [--async] [--custom-certificate-authority-roots=CA_ROOT,[CA_ROOT,...]]
        [--description=DESCRIPTION] [--remove-labels=[KEY,...]]
        [--update-labels=[KEY=VALUE,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta deployment-manager type-providers create` | `PROVIDER_NAME` | POSITIONAL ARGUMENTS | Type provider name or URI. |
| `gcloud beta deployment-manager type-providers create` | `--descriptor-url=DESCRIPTOR_URL` | REQUIRED FLAGS | URL of API of your type. |
| `gcloud beta deployment-manager type-providers create` | `--api-options-file=API_OPTIONS_FILE` | OPTIONAL FLAGS | YAML file with options for the API: e.g. options and collection overrides. |
| `gcloud beta deployment-manager type-providers create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta deployment-manager type-providers create` | `--custom-certificate-authority-roots=CA_ROOT,[CA_ROOT,...]` | OPTIONAL FLAGS | Comma-separated list of CA root certificates to use when connecting to the type's API by HTTPS. |
| `gcloud beta deployment-manager type-providers create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Optional description of the type provider. |
| `gcloud beta deployment-manager type-providers create` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta deployment-manager type-providers delete` | `PROVIDER_NAME` | POSITIONAL ARGUMENTS | Type provider name or URI. |
| `gcloud beta deployment-manager type-providers delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta deployment-manager type-providers describe` | `PROVIDER_NAME` | POSITIONAL ARGUMENTS | Type provider name or URI. |
| `gcloud beta deployment-manager type-providers list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta deployment-manager type-providers list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta deployment-manager type-providers list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta deployment-manager type-providers list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta deployment-manager type-providers list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta deployment-manager type-providers update` | `PROVIDER_NAME` | POSITIONAL ARGUMENTS | Type provider name or URI. |
| `gcloud beta deployment-manager type-providers update` | `--descriptor-url=DESCRIPTOR_URL` | REQUIRED FLAGS | URL of API of your type. |
| `gcloud beta deployment-manager type-providers update` | `--api-options-file=API_OPTIONS_FILE` | OPTIONAL FLAGS | YAML file with options for the API: e.g. options and collection overrides. |
| `gcloud beta deployment-manager type-providers update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta deployment-manager type-providers update` | `--custom-certificate-authority-roots=CA_ROOT,[CA_ROOT,...]` | OPTIONAL FLAGS | Comma-separated list of CA root certificates to use when connecting to the type's API by HTTPS. |
| `gcloud beta deployment-manager type-providers update` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Optional description of the type provider. |
| `gcloud beta deployment-manager type-providers update` | `--remove-labels=[KEY,...]` | OPTIONAL FLAGS | List of label keys to remove. |
| `gcloud beta deployment-manager type-providers update` | `--update-labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to update. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`) are written as placeholders (`PROVIDER_NAME_ID`), also in their descriptions. The name of the resource that the `create` example creates is also written as a placeholder (`PROVIDER_NAME_ID`).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Deprecated: the Deployment Manager documentation says "Support for Google Cloud Deployment Manager was discontinued on April 1, 2026.", "After June 30, 2027, you won't be able to use the Deployment Manager service, and it will be turned down. All related APIs and functions will no longer be supported." and "As of June 30, 2026, new users are blocked from enabling Google Cloud Deployment Manager V2 API or creating their first deployment."; it recommends Infrastructure Manager (https://docs.cloud.google.com/deployment-manager/docs/deprecations, retrieved 2026-11-19).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Corrected from the official docs (runnable form only; the help text above is verbatim): `<descriptor URL>` is a shell redirection when pasted into bash; the runnable form writes it as the upper-case placeholder `DESCRIPTOR_URL` (the `--descriptor-url` value is the URL of the type provider's descriptor document).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/deployment-manager/type-providers (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

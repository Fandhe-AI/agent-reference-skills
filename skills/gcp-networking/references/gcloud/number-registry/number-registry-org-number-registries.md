---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/org-number-registries
---

# gcloud number-registry org-number-registries

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha number-registry org-number-registries create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder, and adds the required `--organization`, `--admin-project` and `--target-scopes` as placeholders; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry org-number-registries create - create an org
        number registry resource

SYNOPSIS
    gcloud alpha number-registry org-number-registries create
        (ORG_NUMBER_REGISTRY : --location=LOCATION --organization=ORGANIZATION)
        --admin-project=ADMIN_PROJECT --target-scopes=[TARGET_SCOPES,...]
        [--async] [--labels=[LABELS,...]] [--request-id=REQUEST_ID]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create an org number registry my-org-number-registry run:

        $ gcloud alpha number-registry org-number-registries create \
            my-org-number-registry --location=global \
            --organization=ORGANIZATION --admin-project=ADMIN_PROJECT \
            --target-scopes=TARGET_SCOPES --project=PROJECT_ID
```

### gcloud alpha number-registry org-number-registries delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORG_NUMBER_REGISTRY_ID`), also in its description, and adds the required `--organization` as a placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry org-number-registries delete - delete a single
        org number registry resource

SYNOPSIS
    gcloud alpha number-registry org-number-registries delete
        (ORG_NUMBER_REGISTRY : --location=LOCATION --organization=ORGANIZATION)
        [--async] [--request-id=REQUEST_ID] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an org number registry ORG_NUMBER_REGISTRY_ID run:

        $ gcloud alpha number-registry org-number-registries delete \
            ORG_NUMBER_REGISTRY_ID --location=global \
            --organization=ORGANIZATION --project=PROJECT_ID
```

### gcloud alpha number-registry org-number-registries describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORG_NUMBER_REGISTRY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes), and adds the required `--organization` as a placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry org-number-registries describe - gets details
        of a single org number registry resource

SYNOPSIS
    gcloud alpha number-registry org-number-registries describe
        (ORG_NUMBER_REGISTRY : --location=LOCATION --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the details of a single org number registry ORG_NUMBER_REGISTRY_ID
    run:

        $ gcloud alpha number-registry org-number-registries describe \
            ORG_NUMBER_REGISTRY_ID --location=global \
            --organization=ORGANIZATION --project=PROJECT_ID
```

### gcloud alpha number-registry org-number-registries list

Adapted (not in the official docs): in the EXAMPLES of this help text, the `list` example adds the required `--organization` as a placeholder (`--organization=ORGANIZATION`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha number-registry org-number-registries list - list org number
        registry resources

SYNOPSIS
    gcloud alpha number-registry org-number-registries list
        (--location=LOCATION : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all org number registries run:

        $ gcloud alpha number-registry org-number-registries list \
            --location=global --organization=ORGANIZATION
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha number-registry org-number-registries create` | `ORG_NUMBER_REGISTRY` | POSITIONAL ARGUMENTS | ID of the orgNumberRegistry or fully qualified identifier for the orgNumberRegistry. |
| `gcloud alpha number-registry org-number-registries create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the orgNumberRegistry resource. |
| `gcloud alpha number-registry org-number-registries create` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the orgNumberRegistry resource. |
| `gcloud alpha number-registry org-number-registries create` | `--admin-project=ADMIN_PROJECT` | REQUIRED FLAGS | The project that will act as the admin project for CNR resources Format: projects/{project\_number} or projects/{project\_id} |
| `gcloud alpha number-registry org-number-registries create` | `--target-scopes=[TARGET_SCOPES,...]` | REQUIRED FLAGS | The scopes within the organization that the project is able to manage. |
| `gcloud alpha number-registry org-number-registries create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry org-number-registries create` | `--labels=[LABELS,...]` | OPTIONAL FLAGS | User-defined labels. |
| `gcloud alpha number-registry org-number-registries create` | `--request-id=REQUEST_ID` | OPTIONAL FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry org-number-registries delete` | `ORG_NUMBER_REGISTRY` | POSITIONAL ARGUMENTS | ID of the orgNumberRegistry or fully qualified identifier for the orgNumberRegistry. |
| `gcloud alpha number-registry org-number-registries delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the orgNumberRegistry resource. |
| `gcloud alpha number-registry org-number-registries delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the orgNumberRegistry resource. |
| `gcloud alpha number-registry org-number-registries delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha number-registry org-number-registries delete` | `--request-id=REQUEST_ID` | FLAGS | An optional request ID to identify requests. |
| `gcloud alpha number-registry org-number-registries describe` | `ORG_NUMBER_REGISTRY` | POSITIONAL ARGUMENTS | ID of the orgNumberRegistry or fully qualified identifier for the orgNumberRegistry. |
| `gcloud alpha number-registry org-number-registries describe` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The location id of the orgNumberRegistry resource. |
| `gcloud alpha number-registry org-number-registries describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | The organization id of the orgNumberRegistry resource. |
| `gcloud alpha number-registry org-number-registries list` | `--location=LOCATION` | REQUIRED FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha number-registry org-number-registries list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | The organization id of the location resource. |
| `gcloud alpha number-registry org-number-registries list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha number-registry org-number-registries list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha number-registry org-number-registries list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha number-registry org-number-registries list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha number-registry org-number-registries list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ORG_NUMBER_REGISTRY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Corrected from the official docs: the `gcloud alpha number-registry org-number-registries list` example in `gcloud help` gives `--location=global` only, without `--organization`, which the SYNOPSIS requires; the example here adds it as the placeholder `--organization=ORGANIZATION`, so replace it with your value.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/number-registry/org-number-registries (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

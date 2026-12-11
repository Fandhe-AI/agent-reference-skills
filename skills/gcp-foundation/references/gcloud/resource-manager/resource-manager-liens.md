---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/resource-manager/liens
---

# gcloud resource-manager liens

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha resource-manager liens config export

Adapted (not in the official docs): in this help text, the `export` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager liens config export - export the
        configuration for a Cloud Resource Manager lien

SYNOPSIS
    gcloud alpha resource-manager liens config export ([LIEN]] --all)
        [--path=PATH; default="-"] [--resource-format=RESOURCE_FORMAT]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a lien, run:

        $ gcloud alpha resource-manager liens config export my-lien \
            --project=PROJECT_ID

    To export the configuration for a lien to a file, run:

        $ gcloud alpha resource-manager liens config export my-lien \
            --path=/path/to/dir/ \
            --project=PROJECT_ID

    To export the configuration for a lien in Terraform HCL format, run:

        $ gcloud alpha resource-manager liens config export my-lien \
            --resource-format=terraform \
            --project=PROJECT_ID

    To export the configurations for all liens within a project, run:

        $ gcloud alpha resource-manager liens config export --all \
            --project=PROJECT_ID
```

### gcloud alpha resource-manager liens create

```text
NAME
    gcloud alpha resource-manager liens create - create a new lien

SYNOPSIS
    gcloud alpha resource-manager liens create --reason=REASON
        --restrictions=RESTRICTIONS [--origin=ORIGIN] [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha resource-manager liens create \
    --reason=REASON \
    --restrictions=RESTRICTIONS
```

### gcloud alpha resource-manager liens delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha resource-manager liens delete - delete a lien

SYNOPSIS
    gcloud alpha resource-manager liens delete LIEN_ID [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes a lien with the ID p8765-kjasdkkhsd:

        $ gcloud alpha resource-manager liens delete p8765-kjasdkkhsd \
            --project=PROJECT_ID
```

### gcloud alpha resource-manager liens list

```text
NAME
    gcloud alpha resource-manager liens list - list liens associated with the
        specified project

SYNOPSIS
    gcloud alpha resource-manager liens list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders.

```bash
gcloud alpha resource-manager liens list
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha resource-manager liens config export` | `LIEN` | POSITIONAL ARGUMENTS | ID of the lien or fully qualified identifier for the lien. |
| `gcloud alpha resource-manager liens config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha resource-manager liens config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha resource-manager liens config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |
| `gcloud alpha resource-manager liens create` | `--reason=REASON` | REQUIRED FLAGS | Human-readable description of why this lien is being applied. |
| `gcloud alpha resource-manager liens create` | `--restrictions=RESTRICTIONS` | REQUIRED FLAGS | Comma separated list of IAM permissions to curtail. |
| `gcloud alpha resource-manager liens create` | `--origin=ORIGIN` | OPTIONAL FLAGS | Origin of this lien. |
| `gcloud alpha resource-manager liens delete` | `LIEN_ID` | POSITIONAL ARGUMENTS | ID for the lien you want to delete. |
| `gcloud alpha resource-manager liens list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha resource-manager liens list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha resource-manager liens list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha resource-manager liens list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha resource-manager liens list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha resource-manager liens create` / `gcloud alpha resource-manager liens list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. Before running `gcloud alpha resource-manager liens create`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/resource-manager/liens (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

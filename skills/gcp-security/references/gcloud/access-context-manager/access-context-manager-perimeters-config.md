---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/access-context-manager/perimeters/config
---

# gcloud access-context-manager perimeters config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha access-context-manager perimeters config export

Adapted (not in the official docs): in this help text, the `export` example does not add `--project`, because the target of an Access Context Manager command is set by the access policy or organization, not by the project; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha access-context-manager perimeters config export - export the
        configuration for a Access Context Manager service perimeter

SYNOPSIS
    gcloud alpha access-context-manager perimeters config export
        ([PERIMETER : --policy=POLICY] --all) [--path=PATH; default="-"]
        [--resource-format=RESOURCE_FORMAT] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To export the configuration for a service perimeter, run:

        $ gcloud alpha access-context-manager perimeters config export \
            my-service-perimeter

    To export the configuration for a service perimeter to a file, run:

        $ gcloud alpha access-context-manager perimeters config export \
            my-service-perimeter --path=/path/to/dir/

    To export the configuration for a service perimeter in Terraform HCL
    format, run:

        $ gcloud alpha access-context-manager perimeters config export \
            my-service-perimeter --resource-format=terraform

    To export the configurations for all service perimeters within a project,
    run:

        $ gcloud alpha access-context-manager perimeters config export --all
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha access-context-manager perimeters config export` | `PERIMETER` | POSITIONAL ARGUMENTS | ID of the perimeter or fully qualified identifier for the perimeter. |
| `gcloud alpha access-context-manager perimeters config export` | `--policy=POLICY` | POSITIONAL ARGUMENTS | The ID of the access policy. |
| `gcloud alpha access-context-manager perimeters config export` | `--all` | POSITIONAL ARGUMENTS | Retrieve all resources within the project. |
| `gcloud alpha access-context-manager perimeters config export` | `--path=PATH` | FLAGS | Path of the directory or file to output configuration(s). Default: "-". |
| `gcloud alpha access-context-manager perimeters config export` | `--resource-format=RESOURCE_FORMAT` | FLAGS | Format of the configuration to export. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `export` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here do not add `--project`: an Access Context Manager resource belongs to an access policy or an organization, so `--project` does not select the target (a short ID resolves through `--policy`, `--organization`, or the `access_context_manager/policy` / `access_context_manager/organization` property, which can name a different organization than the one you mean; pass the policy or organization explicitly, or a full resource name). Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same access policy, organization and ID as the change.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/access-context-manager/perimeters/config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

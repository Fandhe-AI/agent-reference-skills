---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/infer-connections
---

# gcloud design-center spaces infer-connections

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha design-center spaces infer-connections

Adapted (not in the official docs): in this help text, the `infer-connections` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`SPACE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha design-center spaces infer-connections - infer connections for
        a space

SYNOPSIS
    gcloud alpha design-center spaces infer-connections
        (SPACE : --location=LOCATION) [--async]
        [--catalog-template-revision-uris=[CATALOG_TEMPLATE_REVISION_URI,...]]
        [--use-gemini] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To infer connections for a space named SPACE_ID in location us-central1 and
    project PROJECT_ID, run:

        $ gcloud alpha design-center spaces infer-connections SPACE_ID \
            --project=PROJECT_ID --location=us-central1

    To infer connections for a space named my-space in location us-central1 and
    project PROJECT_ID, with specific catalog template revision URIs and using
    Gemini, run:

        $ gcloud alpha design-center spaces infer-connections platform \
            --project=PROJECT_ID --location=us-central1 \
            --catalog-template-revision-uris=projects/PROJECT_ID/locations/us-central1/spaces/security/catalogs/security/templates/certificate-authority/revisions/rev1,projects/PROJECT_ID/locations/us-central1/spaces/security/catalogs/security/templates/certificate-authority/revisions/rev2 --use-gemini

    To infer connections for a space using the full resource name, run:

        $ gcloud alpha design-center spaces infer-connections \
            projects/PROJECT_ID/locations/us-central1/spaces/platform \
            --catalog-template-revision-uris=projects/PROJECT_ID/locations/us-central1/spaces/security/catalogs/security/templates/certificate-authority/revisions/rev1 \
            --use-gemini
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha design-center spaces infer-connections` | `SPACE` | POSITIONAL ARGUMENTS | ID of the space or fully qualified identifier for the space. |
| `gcloud alpha design-center spaces infer-connections` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the space. |
| `gcloud alpha design-center spaces infer-connections` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha design-center spaces infer-connections` | `--catalog-template-revision-uris=[CATALOG_TEMPLATE_REVISION_URI,...]` | FLAGS | A comma-separated list of catalog template revision URIs to infer connections for. |
| `gcloud alpha design-center spaces infer-connections` | `--use-gemini` | FLAGS | Use Gemini to infer connections. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `infer-connections` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`SPACE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/design-center/spaces/infer-connections (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/identity/groups/preview
---

# gcloud identity groups preview

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta identity groups preview

Adapted (not in the official docs): in this help text, the `preview` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta identity groups preview - retrieve a list of users in a
        customer account using CEL query

SYNOPSIS
    gcloud beta identity groups preview --customer=CUSTOMER
        [--custom-field-mask=[custom-mask,...]]
        [--max-results=MAX_RESULTS; default=100] [--page-token=PAGE_TOKEN]
        [--projection=PROJECTION; default="basic"] [--query=QUERY]
        [--view-type=VIEW_TYPE; default="admin-view"] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To retrieve a list of user in a customer and filter it with a query, run:

        $ gcloud beta identity groups preview \
            --query="user.locations.exists(loc, loc.desk_code == 'abc')" \
            --customer=A1234abcd \
            --project=PROJECT_ID

    To retrieve a list of users with only fullName and primaryEMail fields,
    run:

        $ gcloud beta identity groups preview \
            --query="user.locations.exists(loc, loc.desk_code == 'abc')" \
            --customer=A1234abcd \
            --format="flattened(nextPageToken, users[].primaryEmail, users[].name.fullName)" \
            --project=PROJECT_ID
```

### gcloud alpha identity groups preview

```text
NAME
    gcloud alpha identity groups preview - retrieve a list of users in a
        customer account using CEL query

SYNOPSIS
    gcloud alpha identity groups preview --customer=CUSTOMER
        [--custom-field-mask=[custom-mask,...]]
        [--max-results=MAX_RESULTS; default=100] [--page-token=PAGE_TOKEN]
        [--projection=PROJECTION; default="basic"] [--query=QUERY]
        [--view-type=VIEW_TYPE; default="admin-view"] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta identity groups preview` | `--customer=CUSTOMER` | REQUIRED FLAGS | The customer ID for the customer's G Suite account. |
| `gcloud beta identity groups preview` | `--custom-field-mask=[custom-mask,...]` | OPTIONAL FLAGS | A comma-separated list of schema names. |
| `gcloud beta identity groups preview` | `--max-results=MAX_RESULTS` | OPTIONAL FLAGS | Maximum number of results to return. Default: 100. |
| `gcloud beta identity groups preview` | `--page-token=PAGE_TOKEN` | OPTIONAL FLAGS | Token to specify next page in the list. |
| `gcloud beta identity groups preview` | `--projection=PROJECTION` | OPTIONAL FLAGS | Subsets of fields to fetch for this user. Default: "basic". |
| `gcloud beta identity groups preview` | `--query=QUERY` | OPTIONAL FLAGS | Query string using CEL and supported user attributes |
| `gcloud beta identity groups preview` | `--view-type=VIEW_TYPE` | OPTIONAL FLAGS | Whether to fetch the administrator-only or domain-wide public view of the user. Default: "admin-view". |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `preview` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/identity/groups/preview (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

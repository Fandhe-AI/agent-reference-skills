---
source: https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/update
---

# gcloud identity groups update

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud identity groups update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the email addresses and domains on real email domains use the reserved `example.com` domain; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud identity groups update - update a group

SYNOPSIS
    gcloud identity groups update EMAIL
        [--dynamic-user-query=DYNAMIC_USER_QUERY] [--labels=LABELS]
        [--clear-description | --description=DESCRIPTION]
        [--clear-display-name | --display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Update a group.

EXAMPLES
    To update a group:

        $ gcloud identity groups update eng-discuss@example.com \
            --display-name="New Engineer Discuss" \
            --description="Group for engineering discussions" \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     EMAIL
        The email address of the group to be updated.

FLAGS
     --dynamic-user-query=DYNAMIC_USER_QUERY
        Query that determines the memberships of the dynamic group.

        Example of a query:
        --dynamic-user-query="user.organizations.exists(org,org.title=='SWE')"

     --labels=LABELS
        One or more label entries that apply to the group. Currently supported
        labels contain a key with an empty value.

        Google Groups are the default type of group and have a label with a key
        of 'cloudidentity.googleapis.com/groups.discussion_forum' and an empty
        value.

        Existing Google Groups can have an additional label with a key of
        'cloudidentity.googleapis.com/groups.security' and an empty value added
        to them. This is an immutable change and the security label cannot be
        removed once added.

        Dynamic groups have a label with a key of
        'cloudidentity.googleapis.com/groups.dynamic'.

        Identity-mapped groups for Cloud Search have a label with a key of
        'system/groups/external' and an empty value.

        Examples: {"cloudidentity.googleapis.com/groups.discussion_forum": ""}
        or {"system/groups/external": ""}.

     At most one of these can be specified:

       --clear-description
          Clear existing description on group being updated.

       --description=DESCRIPTION
          Replace existing description on group being updated.

     At most one of these can be specified:

       --clear-display-name
          Clear existing display name on group being updated.

       --display-name=DISPLAY_NAME
          Replace existing display name on group being updated.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the cloudidentity/v1 API. The full documentation for this
    API can be found at: https://cloud.google.com/identity/

NOTES
    These variants are also available:

        $ gcloud alpha identity groups update

        $ gcloud beta identity groups update
```

### gcloud beta identity groups update

```text
NAME
    gcloud beta identity groups update - update a group

SYNOPSIS
    gcloud beta identity groups update EMAIL
        [--dynamic-user-query=DYNAMIC_USER_QUERY] [--labels=LABELS]
        [--clear-posix-groups | --remove-posix-groups=[POSIX_GROUP,...]]
        [--clear-description | --description=DESCRIPTION]
        [--clear-display-name | --display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha identity groups update

```text
NAME
    gcloud alpha identity groups update - update a group

SYNOPSIS
    gcloud alpha identity groups update EMAIL
        [--dynamic-user-query=DYNAMIC_USER_QUERY]
        [--clear-posix-groups | --remove-posix-groups=[POSIX_GROUP,...]]
        [--clear-description | --description=DESCRIPTION]
        [--clear-display-name | --display-name=DISPLAY_NAME]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud identity groups update` | `EMAIL` | POSITIONAL ARGUMENTS | The email address of the group to be updated. |
| `gcloud identity groups update` | `--dynamic-user-query=DYNAMIC_USER_QUERY` | FLAGS | Query that determines the memberships of the dynamic group. |
| `gcloud identity groups update` | `--labels=LABELS` | FLAGS | One or more label entries that apply to the group. |
| `gcloud identity groups update` | `--clear-description` | FLAGS | Clear existing description on group being updated. |
| `gcloud identity groups update` | `--description=DESCRIPTION` | FLAGS | Replace existing description on group being updated. |
| `gcloud identity groups update` | `--clear-display-name` | FLAGS | Clear existing display name on group being updated. |
| `gcloud identity groups update` | `--display-name=DISPLAY_NAME` | FLAGS | Replace existing display name on group being updated. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses `eng-discuss@foo.com` (in flag descriptions or examples), on real email domains rather than a reserved example domain; copying one into a command could change access for, or send mail to, a real account, so this page writes `eng-discuss@example.com` for `eng-discuss@foo.com`.
- Text taken verbatim (except the examples and flag descriptions marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/identity/groups/update (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

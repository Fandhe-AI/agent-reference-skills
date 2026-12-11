---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/gemini/cloud-assist
---

# gcloud gemini cloud-assist

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta gemini cloud-assist investigations add-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use placeholders for principals on real email domains, name the target project with `PROJECT_ID` inside the full resource names (`projects/PROJECT_ID/...`) and name the existing resources with placeholders (`INVESTIGATION_ID`, `LOCATION`), also in their descriptions; the investigation names in the examples and their descriptions start with `projects/` instead of `project/` (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations add-iam-policy-binding -
        adds an IAM policy binding for an investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations add-iam-policy-binding
        INVESTIGATION --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To add an IAM policy binding for the role of
    'roles/geminicloudassist.investigationViewer' for the user
    'PRINCIPAL_EMAIL' on the investigation
    'projects/PROJECT_ID/locations/LOCATION/investigations/INVESTIGATION_ID',
    run:

        $ gcloud beta gemini cloud-assist investigations \
            add-iam-policy-binding \
            projects/PROJECT_ID/locations/LOCATION/investigations/INVESTIGATION_ID --member='user:PRINCIPAL_EMAIL' \
            --role='roles/geminicloudassist.investigationViewer'

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.
```

### gcloud beta gemini cloud-assist investigations create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations create - create a new
        investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations create [INVESTIGATION]
        --issue=ISSUE [--end-time=END_TIME] [--resources=[RESOURCE,...]]
        [--start-time=START_TIME] [--title=TITLE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command creates a new investigation with the ID and some
    basic information example-foo-bar-1:

        $ gcloud beta gemini cloud-assist investigations create \
            example-foo-bar-1 --title="Example Investigation" --issue="I
        have a problem" --start-time=2025-07-10 \
            --project=PROJECT_ID
```

### gcloud beta gemini cloud-assist investigations delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations delete - delete an
        Investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations delete
        (INVESTIGATION : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command deletes an Investigation with ID foo-bar-1

        $ gcloud beta gemini cloud-assist investigations delete foo-bar-1 \
            --project=PROJECT_ID
```

### gcloud beta gemini cloud-assist investigations describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder, for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations describe - show metadata for
        an investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations describe INVESTIGATION
        [--detail] [--raw] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command prints metadata for an investigation with the ID
    example-foo-bar-1:

        $ gcloud beta gemini cloud-assist investigations describe \
            example-foo-bar-1 \
            --project=PROJECT_ID
```

### gcloud beta gemini cloud-assist investigations get-iam-policy

Adapted (not in the official docs): in this help text, the `get-iam-policy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`INVESTIGATION_ID`, `LOCATION`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the investigation names in the examples and their descriptions start with `projects/` instead of `project/` (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations get-iam-policy - get IAM
        policy for an investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations get-iam-policy INVESTIGATION
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get the IAM policy a the investigation
    'projects/PROJECT_ID/locations/LOCATION/investigations/INVESTIGATION_ID',
    run:

        $ gcloud beta gemini cloud-assist investigations get-iam-policy \
            projects/PROJECT_ID/locations/LOCATION/investigations/INVESTIGATION_ID
```

### gcloud beta gemini cloud-assist investigations list

```text
NAME
    gcloud beta gemini cloud-assist investigations list - list Gemini Cloud
        Assist Investigations

SYNOPSIS
    gcloud beta gemini cloud-assist investigations list [--location=LOCATION]
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list Gemini Cloud Assist Investigations, run:

        $ gcloud beta gemini cloud-assist investigations list
```

### gcloud beta gemini cloud-assist investigations remove-iam-policy-binding

Adapted (not in the official docs): in this help text, the IAM policy examples use placeholders for principals on real email domains, use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes), name the target project with `PROJECT_ID` inside the full resource names (`projects/PROJECT_ID/...`) and name the existing resources with placeholders (`INVESTIGATION_ID`, `LOCATION`), also in their descriptions; the investigation names in the examples and their descriptions start with `projects/` instead of `project/` (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations remove-iam-policy-binding -
        removes an IAM policy binding from an investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations remove-iam-policy-binding
        INVESTIGATION --member=PRINCIPAL --role=ROLE [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To remove an IAM policy binding for the role of
    'roles/geminicloudassist.investigationUser' for the user
    'PRINCIPAL_EMAIL' from the investigation
    'projects/PROJECT_ID/locations/LOCATION/investigations/INVESTIGATION_ID',
    run:

        $ gcloud beta gemini cloud-assist investigations \
            remove-iam-policy-binding \
            projects/PROJECT_ID/locations/LOCATION/investigations/INVESTIGATION_ID --member='user:PRINCIPAL_EMAIL' \
            --role='ROLE_ID'

    See https://cloud.google.com/iam/docs/managing-policies for details of
    policy role and member types.
```

### gcloud beta gemini cloud-assist investigations set-iam-policy

Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole IAM policy; the investigation names in the examples and their descriptions start with `projects/` instead of `project/` (Notes); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations set-iam-policy - sets IAM
        policy for an investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations set-iam-policy INVESTIGATION
        POLICY_FILE [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): read-only example in place of the removed `set-iam-policy` example; it shows the current IAM policy of the same resource and changes nothing (see Notes).

```bash
gcloud beta gemini cloud-assist investigations get-iam-policy projects/PROJECT_ID/locations/LOCATION/investigations/INVESTIGATION_ID
```

### gcloud beta gemini cloud-assist investigations update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder; the description of the `update` example has the space before the backquoted name that the source drops (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta gemini cloud-assist investigations update - update an existing
        investigation

SYNOPSIS
    gcloud beta gemini cloud-assist investigations update INVESTIGATION
        [--issue=ISSUE] [--end-time=END_TIME | --clear-end-time]
        [--resources=[RESOURCE,...] | --clear-resources]
        [--start-time=START_TIME | --clear-start-time]
        [--title=TITLE | --clear-title] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    The following command updates title, text description, resources, and start
    time of the existing investigation with the name `example-foo-bar-1`:

        $ gcloud beta gemini cloud-assist investigations update \
            example-foo-bar-1 --title="Example Investigation" \
            --issue="I have a problem" --start-time=2025-07-10 \
            --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta gemini cloud-assist investigations add-iam-policy-binding` | `INVESTIGATION` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations add-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud beta gemini cloud-assist investigations add-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud beta gemini cloud-assist investigations create` | `[INVESTIGATION]` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations create` | `--issue=ISSUE` | REQUIRED FLAGS | A description of the issue you are investigating, or an error log. |
| `gcloud beta gemini cloud-assist investigations create` | `--end-time=END_TIME` | OPTIONAL FLAGS | The estimated end time of the issue you are investigating. |
| `gcloud beta gemini cloud-assist investigations create` | `--resources=[RESOURCE,...]` | OPTIONAL FLAGS | A list of resources relevant to the investigation |
| `gcloud beta gemini cloud-assist investigations create` | `--start-time=START_TIME` | OPTIONAL FLAGS | The estimated start time of the issue you are investigating. |
| `gcloud beta gemini cloud-assist investigations create` | `--title=TITLE` | OPTIONAL FLAGS | The desired title of the resulting investigation. |
| `gcloud beta gemini cloud-assist investigations delete` | `INVESTIGATION` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations delete` | `--location=LOCATION` | POSITIONAL ARGUMENTS | ID of the location of the Gemini Cloud Assist resource. |
| `gcloud beta gemini cloud-assist investigations describe` | `INVESTIGATION` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations describe` | `--detail` | FLAGS | Include extra information in the default output. |
| `gcloud beta gemini cloud-assist investigations describe` | `--raw` | FLAGS | Return the full, unaltered API response instead of the version formatted for human consumption. |
| `gcloud beta gemini cloud-assist investigations get-iam-policy` | `INVESTIGATION` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations list` | `--location=LOCATION` | FLAGS | ID of the location or fully qualified identifier for the location. |
| `gcloud beta gemini cloud-assist investigations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta gemini cloud-assist investigations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta gemini cloud-assist investigations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta gemini cloud-assist investigations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta gemini cloud-assist investigations remove-iam-policy-binding` | `INVESTIGATION` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations remove-iam-policy-binding` | `--member=PRINCIPAL` | REQUIRED FLAGS | The principal to add the binding for. |
| `gcloud beta gemini cloud-assist investigations remove-iam-policy-binding` | `--role=ROLE` | REQUIRED FLAGS | Role name to assign to the principal. |
| `gcloud beta gemini cloud-assist investigations set-iam-policy` | `INVESTIGATION` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations set-iam-policy` | `POLICY_FILE` | POSITIONAL ARGUMENTS | Path to a local JSON or YAML formatted file containing a valid policy. |
| `gcloud beta gemini cloud-assist investigations update` | `INVESTIGATION` | POSITIONAL ARGUMENTS | ID of the investigation or fully qualified identifier for the investigation. |
| `gcloud beta gemini cloud-assist investigations update` | `--issue=ISSUE` | FLAGS | A description of the issue you are investigating, or an error log. |
| `gcloud beta gemini cloud-assist investigations update` | `--end-time=END_TIME` | FLAGS | The estimated end time of the issue you are investigating. |
| `gcloud beta gemini cloud-assist investigations update` | `--clear-end-time` | FLAGS | Clear the end time of the investigation. |
| `gcloud beta gemini cloud-assist investigations update` | `--resources=[RESOURCE,...]` | FLAGS | A list of resources relevant to the investigation |
| `gcloud beta gemini cloud-assist investigations update` | `--clear-resources` | FLAGS | Clear the resources of the investigation. |
| `gcloud beta gemini cloud-assist investigations update` | `--start-time=START_TIME` | FLAGS | The estimated start time of the issue you are investigating. |
| `gcloud beta gemini cloud-assist investigations update` | `--clear-start-time` | FLAGS | Clear the start time of the investigation. |
| `gcloud beta gemini cloud-assist investigations update` | `--title=TITLE` | FLAGS | The desired title of the resulting investigation. |
| `gcloud beta gemini cloud-assist investigations update` | `--clear-title` | FLAGS | Clear the title of the investigation. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a local file, so running it with a file that lacks the existing bindings revokes them. To grant or revoke one role, use the `add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`. The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.
- Role ID: `gcloud help` writes `roles/geminicloudassist.investigations.user` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills (generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); replace it with the ID of the role to grant or to remove.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` / `delete` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: the description of the `update` example says ``time of the existing investigation with the name`example-foo-bar-1:`` (`surface/gemini/cloud_assist/investigations/update.py` of Google Cloud CLI 593.0.0 writes ``name`example-foo-bar-1`:`` without the space before the backquote); this page writes ``with the name `example-foo-bar-1`:`` (Adapted).
- Corrected from the official docs (IAM policy examples): the IAM examples in `gcloud help` use `test-user@gmail.com`, an address on a real email domain rather than a reserved example domain, so running them unchanged `add-iam-policy-binding` would grant the role to the account if it exists and `remove-iam-policy-binding` would remove a matching existing binding, revoking the account's access; the examples here use `PRINCIPAL_EMAIL` for `test-user@gmail.com` (replace it with the principal you have approval to change).
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` / `get-iam-policy` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Corrected from the official docs (IAM policy examples): the IAM policy examples that change a policy and name the resource by its full resource name (`projects/my-project/...`) keep the project of the help in that name, which gcloud uses instead of `--project` or the `core/project` property; the examples here write `projects/PROJECT_ID/...` and placeholders for the existing resources in the name and in its description (replace them with your values).
- Corrected from the official docs: the IAM policy examples of `gcloud beta gemini cloud-assist investigations` (`add-iam-policy-binding`, `get-iam-policy`, `remove-iam-policy-binding` and `set-iam-policy`) and their descriptions write the investigation as `project/my-project/locations/my-location/investigations/my-investigation`, with `project/` in the singular. The help gives the argument as "ID of the investigation or fully qualified identifier for the investigation", and the collection `geminicloudassist.projects.locations.investigations` in `generated_clients/apis/geminicloudassist/v1alpha/resources.py` of Google Cloud CLI 593.0.0 has the path `projects/{projectsId}/locations/{locationsId}/investigations/{investigationsId}` (the `getIamPolicy` and `setIamPolicy` methods there use `v1alpha/projects/{projectsId}/locations/{locationsId}/investigations/{investigationsId}:getIamPolicy` / `:setIamPolicy`). Parsed by gcloud 593.0.0 without running the command, the help's value resolves to `projects/my-project/locations/global/investigations/project/my-project/locations/my-location/investigations/my-investigation` (taken as the ID of an investigation in the default location `global`), while `projects/my-project/locations/my-location/investigations/my-investigation` resolves to itself; this page writes `projects/` in the examples and their descriptions (Adapted), and the rules on this page for the target project and existing resources then apply to those names.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected and Removed lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected and Removed lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected and Removed lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/gemini/cloud-assist (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/source-manager/pull-requests/comments
---

# gcloud source-manager pull-requests comments

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta source-manager pull-requests comments batch-create

Adapted (not in the official docs): in this help text, the `batch-create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PULL_REQUEST_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager pull-requests comments batch-create - batch
        create Secure Source Manager pull request comments

SYNOPSIS
    gcloud beta source-manager pull-requests comments batch-create
        --comments-file=COMMENTS_FILE
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To batch create comments in pull request PULL_REQUEST_ID of repository REPOSITORY_ID and
    location us-central1 using comments defined in comments.yaml, run the
    following command:

        $ gcloud beta source-manager pull-requests comments batch-create \
            --pull-request=PULL_REQUEST_ID --repository=REPOSITORY_ID --region=us-central1 \
            --comments-file=comments.yaml \
            --project=PROJECT_ID
```

### gcloud beta source-manager pull-requests comments create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PULL_REQUEST_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager pull-requests comments create - create a Secure
        Source Manager pull request comment

SYNOPSIS
    gcloud beta source-manager pull-requests comments create --body=BODY
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To create a comment in pull request PULL_REQUEST_ID of repository REPOSITORY_ID in location
    us-central1 with body My comment, run the following command:

        $ gcloud beta source-manager pull-requests comments create \
            --pull-request=PULL_REQUEST_ID --repository=REPOSITORY_ID --region=us-central1 \
            --body='My comment' \
            --project=PROJECT_ID
```

### gcloud beta source-manager pull-requests comments delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PULL_REQUEST_COMMENT_ID`, `PULL_REQUEST_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager pull-requests comments delete - delete a Secure
        Source Manager pull request comment

SYNOPSIS
    gcloud beta source-manager pull-requests comments delete
        (PULL_REQUEST_COMMENT : --pull-request=PULL_REQUEST
          --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete a comment PULL_REQUEST_COMMENT_ID on pull request PULL_REQUEST_ID in repository REPOSITORY_ID and
    location us-central1, run the following command:

        $ gcloud beta source-manager pull-requests comments delete PULL_REQUEST_COMMENT_ID \
            --pull-request=PULL_REQUEST_ID --repository=REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta source-manager pull-requests comments describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PULL_REQUEST_COMMENT_ID`, `PULL_REQUEST_ID`, `REPOSITORY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager pull-requests comments describe - describe a
        Secure Source Manager pull request comment

SYNOPSIS
    gcloud beta source-manager pull-requests comments describe
        (PULL_REQUEST_COMMENT : --pull-request=PULL_REQUEST
          --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe a comment PULL_REQUEST_COMMENT_ID in pull request PULL_REQUEST_ID of repository REPOSITORY_ID and
    location us-central1, run the following command:

        $ gcloud beta source-manager pull-requests comments describe PULL_REQUEST_COMMENT_ID \
            --pull-request=PULL_REQUEST_ID --repository=REPOSITORY_ID --region=us-central1 \
            --project=PROJECT_ID
```

### gcloud beta source-manager pull-requests comments list

```text
NAME
    gcloud beta source-manager pull-requests comments list - list Secure Source
        Manager comments under a pull request

SYNOPSIS
    gcloud beta source-manager pull-requests comments list
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list comments in pull request 1 of repository my-repo and location
    us-central1, run the following command:

        $ gcloud beta source-manager pull-requests comments list \
            --pull-request=1 --repository=my-repo --region=us-central1
```

### gcloud beta source-manager pull-requests comments resolve

Adapted (not in the official docs): in this help text, the `resolve` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COMMENT_ID_1`, `COMMENT_ID_2`, `PULL_REQUEST_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager pull-requests comments resolve - resolve Secure
        Source Manager pull request comments

SYNOPSIS
    gcloud beta source-manager pull-requests comments resolve
        --comments=[COMMENTS,...]
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--auto-fill] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To resolve comments COMMENT_ID_1, COMMENT_ID_2 in pull request PULL_REQUEST_ID of repository
    REPOSITORY_ID and location us-central1, run the following command:

        $ gcloud beta source-manager pull-requests comments resolve \
            --pull-request=PULL_REQUEST_ID --repository=REPOSITORY_ID --region=us-central1 \
            --comments=COMMENT_ID_1,COMMENT_ID_2 \
            --project=PROJECT_ID
```

### gcloud beta source-manager pull-requests comments unresolve

Adapted (not in the official docs): in this help text, the `unresolve` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`COMMENT_ID_1`, `COMMENT_ID_2`, `PULL_REQUEST_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager pull-requests comments unresolve - unresolve
        Secure Source Manager pull request comments

SYNOPSIS
    gcloud beta source-manager pull-requests comments unresolve
        --comments=[COMMENTS,...]
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--auto-fill] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To unresolve comments COMMENT_ID_1, COMMENT_ID_2 in pull request PULL_REQUEST_ID of repository
    REPOSITORY_ID and location us-central1, run the following command:

        $ gcloud beta source-manager pull-requests comments unresolve \
            --pull-request=PULL_REQUEST_ID --repository=REPOSITORY_ID --region=us-central1 \
            --comments=COMMENT_ID_1,COMMENT_ID_2 \
            --project=PROJECT_ID
```

### gcloud beta source-manager pull-requests comments update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`PULL_REQUEST_COMMENT_ID`, `PULL_REQUEST_ID`, `REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta source-manager pull-requests comments update - update a Secure
        Source Manager pull request comment

SYNOPSIS
    gcloud beta source-manager pull-requests comments update
        (PULL_REQUEST_COMMENT : --pull-request=PULL_REQUEST
          --region=REGION --repository=REPOSITORY) --body=BODY [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the body of a comment PULL_REQUEST_COMMENT_ID on pull request PULL_REQUEST_ID in repository REPOSITORY_ID
    and location us-central1, run the following command:

        $ gcloud beta source-manager pull-requests comments update PULL_REQUEST_COMMENT_ID \
            --pull-request=PULL_REQUEST_ID --repository=REPOSITORY_ID --region=us-central1 \
            --body='New message' \
            --project=PROJECT_ID
```

### gcloud alpha source-manager pull-requests comments batch-create

```text
NAME
    gcloud alpha source-manager pull-requests comments batch-create - batch
        create Secure Source Manager pull request comments

SYNOPSIS
    gcloud alpha source-manager pull-requests comments batch-create
        --comments-file=COMMENTS_FILE
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests comments create

```text
NAME
    gcloud alpha source-manager pull-requests comments create - create a Secure
        Source Manager pull request comment

SYNOPSIS
    gcloud alpha source-manager pull-requests comments create --body=BODY
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests comments delete

```text
NAME
    gcloud alpha source-manager pull-requests comments delete - delete a Secure
        Source Manager pull request comment

SYNOPSIS
    gcloud alpha source-manager pull-requests comments delete
        (PULL_REQUEST_COMMENT : --pull-request=PULL_REQUEST
          --region=REGION --repository=REPOSITORY) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests comments describe

```text
NAME
    gcloud alpha source-manager pull-requests comments describe - describe a
        Secure Source Manager pull request comment

SYNOPSIS
    gcloud alpha source-manager pull-requests comments describe
        (PULL_REQUEST_COMMENT : --pull-request=PULL_REQUEST
          --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests comments list

```text
NAME
    gcloud alpha source-manager pull-requests comments list - list Secure
        Source Manager comments under a pull request

SYNOPSIS
    gcloud alpha source-manager pull-requests comments list
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [--filter=EXPRESSION] [--limit=LIMIT]
        [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests comments resolve

```text
NAME
    gcloud alpha source-manager pull-requests comments resolve - resolve Secure
        Source Manager pull request comments

SYNOPSIS
    gcloud alpha source-manager pull-requests comments resolve
        --comments=[COMMENTS,...]
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--auto-fill] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests comments unresolve

```text
NAME
    gcloud alpha source-manager pull-requests comments unresolve - unresolve
        Secure Source Manager pull request comments

SYNOPSIS
    gcloud alpha source-manager pull-requests comments unresolve
        --comments=[COMMENTS,...]
        (--pull-request=PULL_REQUEST : --region=REGION --repository=REPOSITORY)
        [--async] [--auto-fill] [--endpoint-mode=ENDPOINT_MODE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests comments update

```text
NAME
    gcloud alpha source-manager pull-requests comments update - update a Secure
        Source Manager pull request comment

SYNOPSIS
    gcloud alpha source-manager pull-requests comments update
        (PULL_REQUEST_COMMENT : --pull-request=PULL_REQUEST
          --region=REGION --repository=REPOSITORY) --body=BODY [--async]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta source-manager pull-requests comments batch-create` | `--comments-file=COMMENTS_FILE` | REQUIRED FLAGS | Path to a YAML or JSON file containing a list of pull request comments to create. |
| `gcloud beta source-manager pull-requests comments batch-create` | `--pull-request=PULL_REQUEST` | REQUIRED FLAGS | ID of the pull\_request or fully qualified identifier for the pull\_request. |
| `gcloud beta source-manager pull-requests comments batch-create` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments batch-create` | `--repository=REPOSITORY` | REQUIRED FLAGS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments batch-create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta source-manager pull-requests comments batch-create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager pull-requests comments create` | `--body=BODY` | REQUIRED FLAGS | The body of the pull request comment. |
| `gcloud beta source-manager pull-requests comments create` | `--pull-request=PULL_REQUEST` | REQUIRED FLAGS | ID of the pull\_request or fully qualified identifier for the pull\_request. |
| `gcloud beta source-manager pull-requests comments create` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments create` | `--repository=REPOSITORY` | REQUIRED FLAGS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta source-manager pull-requests comments create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager pull-requests comments delete` | `PULL_REQUEST_COMMENT` | POSITIONAL ARGUMENTS | ID of the pull\_request\_comment or fully qualified identifier for the pull\_request\_comment. |
| `gcloud beta source-manager pull-requests comments delete` | `--pull-request=PULL_REQUEST` | POSITIONAL ARGUMENTS | Secure Source Manager pull request. |
| `gcloud beta source-manager pull-requests comments delete` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments delete` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments delete` | `--async` | FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta source-manager pull-requests comments delete` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager pull-requests comments describe` | `PULL_REQUEST_COMMENT` | POSITIONAL ARGUMENTS | ID of the pull\_request\_comment or fully qualified identifier for the pull\_request\_comment. |
| `gcloud beta source-manager pull-requests comments describe` | `--pull-request=PULL_REQUEST` | POSITIONAL ARGUMENTS | Secure Source Manager pull request. |
| `gcloud beta source-manager pull-requests comments describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager pull-requests comments list` | `--pull-request=PULL_REQUEST` | REQUIRED FLAGS | ID of the pull\_request or fully qualified identifier for the pull\_request. |
| `gcloud beta source-manager pull-requests comments list` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments list` | `--repository=REPOSITORY` | REQUIRED FLAGS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments list` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager pull-requests comments list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta source-manager pull-requests comments list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta source-manager pull-requests comments list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta source-manager pull-requests comments list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta source-manager pull-requests comments list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta source-manager pull-requests comments resolve` | `--comments=[COMMENTS,...]` | REQUIRED FLAGS | The list of pull request comment IDs to resolve. |
| `gcloud beta source-manager pull-requests comments resolve` | `--pull-request=PULL_REQUEST` | REQUIRED FLAGS | ID of the pull\_request or fully qualified identifier for the pull\_request. |
| `gcloud beta source-manager pull-requests comments resolve` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments resolve` | `--repository=REPOSITORY` | REQUIRED FLAGS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments resolve` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta source-manager pull-requests comments resolve` | `--auto-fill` | OPTIONAL FLAGS | If set, at least one comment in a thread is required, and rest of the comments in the same thread will be automatically updated to resolved. |
| `gcloud beta source-manager pull-requests comments resolve` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager pull-requests comments unresolve` | `--comments=[COMMENTS,...]` | REQUIRED FLAGS | The list of pull request comment IDs to unresolve. |
| `gcloud beta source-manager pull-requests comments unresolve` | `--pull-request=PULL_REQUEST` | REQUIRED FLAGS | ID of the pull\_request or fully qualified identifier for the pull\_request. |
| `gcloud beta source-manager pull-requests comments unresolve` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments unresolve` | `--repository=REPOSITORY` | REQUIRED FLAGS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments unresolve` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta source-manager pull-requests comments unresolve` | `--auto-fill` | OPTIONAL FLAGS | If set, at least one comment in a thread is required, and rest of the comments in the same thread will be automatically updated to unresolved. |
| `gcloud beta source-manager pull-requests comments unresolve` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud beta source-manager pull-requests comments update` | `PULL_REQUEST_COMMENT` | POSITIONAL ARGUMENTS | ID of the pull\_request\_comment or fully qualified identifier for the pull\_request\_comment. |
| `gcloud beta source-manager pull-requests comments update` | `--pull-request=PULL_REQUEST` | POSITIONAL ARGUMENTS | Secure Source Manager pull request. |
| `gcloud beta source-manager pull-requests comments update` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud beta source-manager pull-requests comments update` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud beta source-manager pull-requests comments update` | `--body=BODY` | REQUIRED FLAGS | The new body of the pull request comment. |
| `gcloud beta source-manager pull-requests comments update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud beta source-manager pull-requests comments update` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `batch-create` / `create` / `delete` / `resolve` / `unresolve` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`PULL_REQUEST_COMMENT_ID`, `PULL_REQUEST_ID`, `REPOSITORY_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/source-manager/pull-requests/comments (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

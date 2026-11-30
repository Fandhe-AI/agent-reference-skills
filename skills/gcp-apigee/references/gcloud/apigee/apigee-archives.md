---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/apigee/archives
---

# gcloud apigee archives

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta apigee archives delete

Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENVIRONMENT_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta apigee archives delete - delete an Apigee archive deployment

SYNOPSIS
    gcloud beta apigee archives delete
        (ARCHIVE_DEPLOYMENT
          : --environment=ENVIRONMENT --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To delete an archive deployment with the ID abcdefghijkl123456 in the
    environment called ENVIRONMENT_ID using the active Cloud Platform project, run:

        $ gcloud beta apigee archives delete abcdefghijkl123456 \
          --environment=ENVIRONMENT_ID \
          --project=PROJECT_ID

    To delete an archive deployment with the ID mnopqurstuvw654321, in an
    environment called ENVIRONMENT_ID, in an organization called ORGANIZATION_ID, run:

        $ gcloud beta apigee archives delete mnopqurstuvw654321 \
          --environment=ENVIRONMENT_ID --organization=ORGANIZATION_ID \
          --project=PROJECT_ID
```

### gcloud beta apigee archives deploy

Adapted (not in the official docs): in this help text, the `deploy` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta apigee archives deploy - deploy an Apigee archive deployment to
        an environment

SYNOPSIS
    gcloud beta apigee archives deploy
        (--environment=ENVIRONMENT : --organization=ORGANIZATION) [--async]
        [--labels=[KEY=VALUE,...]]
        [--bundle-file=BUNDLE_FILE | --source=SOURCE] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To deploy the contents of the current working directory as an archive
    deployment to an environment named my-test, given that the Cloud Platform
    project has been set in gcloud settings, run:

        $ gcloud beta apigee archives deploy --environment=my-test \
            --project=PROJECT_ID

    To deploy an archive deployment from a local directory other than the
    current working directory, to an environment named my-demo in an
    organization belonging to a Cloud Platform project other than the one set
    in gcloud settings, named ORGANIZATION_ID, run:

        $ gcloud beta apigee archives deploy --organization=ORGANIZATION_ID \
            --environment=my-demo --source=/apigee/dev \
            --project=PROJECT_ID

    To deploy the contents of the current working directory as an archive
    deployment, with the user-defined labels my-label1=foo and my-label2=bar,
    to an environment named my-test, given that the Cloud Platform project has
    been set in gcloud settings, run:

        $ gcloud beta apigee archives deploy --environment=my-test \
            --labels=my-label1=foo,my-label2=bar \
            --project=PROJECT_ID
```

### gcloud beta apigee archives describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENVIRONMENT_ID`, `ORGANIZATION_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta apigee archives describe - describe an Apigee archive
        deployment

SYNOPSIS
    gcloud beta apigee archives describe
        (ARCHIVE_DEPLOYMENT
          : --environment=ENVIRONMENT --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To describe an archive deployment with the id abcdef1234 in the Apigee
    environment called ENVIRONMENT_ID using the active Cloud Platform project, run:

        $ gcloud beta apigee archives describe abcdef1234 \
          --environment=ENVIRONMENT_ID \
          --project=PROJECT_ID

    To describe an archive deployment with the id 1234abcdef, in the Apigee
    environment called ENVIRONMENT_ID, in an organization called ORGANIZATION_ID, as a JSON
    object, run:

        $ gcloud beta apigee archives describe 1234abcdef \
          --environment=ENVIRONMENT_ID --organization=ORGANIZATION_ID --format=json \
          --project=PROJECT_ID
```

### gcloud beta apigee archives list

```text
NAME
    gcloud beta apigee archives list - list Apigee archive deployments

SYNOPSIS
    gcloud beta apigee archives list
        (--environment=ENVIRONMENT : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To list all archive deployments, in an environment called my-env, for the
    active Cloud Platform project, run:

        $ gcloud beta apigee archives list --environment=my-env

    To list all archive deployments, for an environment named my-env, in an
    organization called my-org, run:

        $ gcloud beta apigee archives list --environment=my-env \
          --organization=my-org

    To list all archive deployments formatted as a JSON array, run:

        $ gcloud beta apigee archives list --environment=my-env --format=json
```

### gcloud beta apigee archives update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ENVIRONMENT_ID`, `ORGANIZATION_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud beta apigee archives update - update an existing Apigee archive
        deployment

SYNOPSIS
    gcloud beta apigee archives update
        (ARCHIVE_DEPLOYMENT
          : --environment=ENVIRONMENT --organization=ORGANIZATION)
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update the tag and rev labels of an archive deployment with the id
    abcdef01234 in the Apigee environment called ENVIRONMENT_ID using the active Cloud
    Platform project, run:

        $ gcloud beta apigee archives update abcdef01234 \
          --environment=ENVIRONMENT_ID --update-labels=tag=my-tag,rev=1234 \
          --project=PROJECT_ID

    To remove the dev label on an archive deployment with the id uvwxyz56789,
    in the Apigee environment called ENVIRONMENT_ID, in an organization called ORGANIZATION_ID,
    run:

        $ gcloud beta apigee archives update uvwxyz56789 \
          --environment=ENVIRONMENT_ID --organization=ORGANIZATION_ID --remove-labels=dev \
          --project=PROJECT_ID

    To clear all labels on an archive deployment with the id mnop4321, in the
    Apigee environment called ENVIRONMENT_ID, in an organization called ORGANIZATION_ID, and
    return the updated archive deployment as a JSON object, run:

        $ gcloud beta apigee archives update mnop4321 --environment=ENVIRONMENT_ID \
          --organization=ORGANIZATION_ID --clear-labels --format=json \
          --project=PROJECT_ID
```

### gcloud alpha apigee archives delete

```text
NAME
    gcloud alpha apigee archives delete - delete an Apigee archive deployment

SYNOPSIS
    gcloud alpha apigee archives delete
        (ARCHIVE_DEPLOYMENT
          : --environment=ENVIRONMENT --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee archives deploy

```text
NAME
    gcloud alpha apigee archives deploy - deploy an Apigee archive deployment
        to an environment

SYNOPSIS
    gcloud alpha apigee archives deploy
        (--environment=ENVIRONMENT : --organization=ORGANIZATION) [--async]
        [--labels=[KEY=VALUE,...]]
        [--bundle-file=BUNDLE_FILE | --source=SOURCE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee archives describe

```text
NAME
    gcloud alpha apigee archives describe - describe an Apigee archive
        deployment

SYNOPSIS
    gcloud alpha apigee archives describe
        (ARCHIVE_DEPLOYMENT
          : --environment=ENVIRONMENT --organization=ORGANIZATION)
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee archives list

```text
NAME
    gcloud alpha apigee archives list - list Apigee archive deployments

SYNOPSIS
    gcloud alpha apigee archives list
        (--environment=ENVIRONMENT : --organization=ORGANIZATION)
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha apigee archives update

```text
NAME
    gcloud alpha apigee archives update - update an existing Apigee archive
        deployment

SYNOPSIS
    gcloud alpha apigee archives update
        (ARCHIVE_DEPLOYMENT
          : --environment=ENVIRONMENT --organization=ORGANIZATION)
        [--update-labels=[KEY=VALUE,...]]
        [--clear-labels | --remove-labels=[KEY,...]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta apigee archives delete` | `ARCHIVE_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the archive deployment or fully qualified identifier for the archive deployment. |
| `gcloud beta apigee archives delete` | `--environment=ENVIRONMENT` | POSITIONAL ARGUMENTS | Deployment environment of the archive deployment. |
| `gcloud beta apigee archives delete` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the archive deployment. |
| `gcloud beta apigee archives deploy` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud beta apigee archives deploy` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Apigee organization containing the environment. |
| `gcloud beta apigee archives deploy` | `--async` | OPTIONAL FLAGS | If set, returns immediately and outputs a description of the long running operation that was launched. |
| `gcloud beta apigee archives deploy` | `--labels=[KEY=VALUE,...]` | OPTIONAL FLAGS | List of label KEY=VALUE pairs to add. |
| `gcloud beta apigee archives deploy` | `--bundle-file=BUNDLE_FILE` | OPTIONAL FLAGS | The zip file containing an archive to upload. |
| `gcloud beta apigee archives deploy` | `--source=SOURCE` | OPTIONAL FLAGS | The source directory of the archive to upload. |
| `gcloud beta apigee archives describe` | `ARCHIVE_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the archive deployment or fully qualified identifier for the archive deployment. |
| `gcloud beta apigee archives describe` | `--environment=ENVIRONMENT` | POSITIONAL ARGUMENTS | Deployment environment of the archive deployment. |
| `gcloud beta apigee archives describe` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the archive deployment. |
| `gcloud beta apigee archives list` | `--environment=ENVIRONMENT` | REQUIRED FLAGS | ID of the environment or fully qualified identifier for the environment. |
| `gcloud beta apigee archives list` | `--organization=ORGANIZATION` | REQUIRED FLAGS | Apigee organization containing the environment. |
| `gcloud beta apigee archives list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud beta apigee archives list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud beta apigee archives list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud beta apigee archives list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud beta apigee archives list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |
| `gcloud beta apigee archives update` | `ARCHIVE_DEPLOYMENT` | POSITIONAL ARGUMENTS | ID of the archive deployment or fully qualified identifier for the archive deployment. |
| `gcloud beta apigee archives update` | `--environment=ENVIRONMENT` | POSITIONAL ARGUMENTS | Deployment environment of the archive deployment. |
| `gcloud beta apigee archives update` | `--organization=ORGANIZATION` | POSITIONAL ARGUMENTS | Apigee organization containing the archive deployment. |
| `gcloud beta apigee archives update` | `--update-labels=[KEY=VALUE,...]` | FLAGS | List of label KEY=VALUE pairs to update. |
| `gcloud beta apigee archives update` | `--clear-labels` | FLAGS | Remove all labels. |
| `gcloud beta apigee archives update` | `--remove-labels=[KEY,...]` | FLAGS | List of label keys to remove. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-30); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-30) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `delete` / `deploy` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`ENVIRONMENT_ID`, `ORGANIZATION_ID`), also in their descriptions.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-30): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/apigee/archives (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

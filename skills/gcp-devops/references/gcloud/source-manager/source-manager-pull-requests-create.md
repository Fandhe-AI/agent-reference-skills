---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/pull-requests/create
---

# gcloud source-manager pull-requests create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source-manager pull-requests create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`REPOSITORY_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager pull-requests create - create a Secure Source Manager
        pull request

SYNOPSIS
    gcloud source-manager pull-requests create --base-branch=BASE_BRANCH
        --head-branch=HEAD_BRANCH --title=TITLE
        (--repository=REPOSITORY : --region=REGION) [--async] [--body=BODY]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create a Secure Source Manager pull request.

EXAMPLES
    To create a pull request in a repository called 'REPOSITORY_ID' in location
    'us-central1', run the following command:

        $ gcloud source-manager pull-requests create --repository=REPOSITORY_ID \
            --region=us-central1 --title="My pull request" \
            --body="My pull request description" --base-branch="main" \
            --head-branch="new-branch" \
            --project=PROJECT_ID

REQUIRED FLAGS
     --base-branch=BASE_BRANCH
        The branch to merge changes in.

     --head-branch=HEAD_BRANCH
        The branch containing the changes to be merged.

     --title=TITLE
        The title of the pull request.

     Repository resource - The Secure Source Manager repository to create pull
     request in. The arguments in this group can be used to specify the
     attributes of this resource. (NOTE) Some attributes are not given
     arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument --repository on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       --repository=REPOSITORY
          ID of the repository or fully qualified identifier for the
          repository.

          To set the repository attribute:
          + provide the argument --repository on the command line.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument --repository on the command line with a
            fully specified name;
          + provide the argument --region on the command line.

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --body=BODY
        The description of the pull request.

     --endpoint-mode=ENDPOINT_MODE
        Specifies endpoint mode for a given command. Regional endpoints provide
        enhanced data residency and reliability by ensuring your request is
        handled entirely within the specified Google Cloud region. This differs
        from global endpoints, which may process parts of the request outside
        the target region. Overrides the default regional/endpoint_mode
        property value for this command invocation. ENDPOINT_MODE must be one
        of:

         global
            (Default) Use global rather than regional endpoints.
         regional
            Only use regional endpoints. An error will be raised if a regional
            endpoint is not available for a given command.
         regional-preferred
            Use regional endpoints when available, otherwise use global
            endpoints. Recommended for most users.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager pull-requests create

        $ gcloud beta source-manager pull-requests create
```

### gcloud beta source-manager pull-requests create

```text
NAME
    gcloud beta source-manager pull-requests create - create a Secure Source
        Manager pull request

SYNOPSIS
    gcloud beta source-manager pull-requests create --base-branch=BASE_BRANCH
        --head-branch=HEAD_BRANCH --title=TITLE
        (--repository=REPOSITORY : --region=REGION) [--async] [--body=BODY]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager pull-requests create

```text
NAME
    gcloud alpha source-manager pull-requests create - create a Secure Source
        Manager pull request

SYNOPSIS
    gcloud alpha source-manager pull-requests create --base-branch=BASE_BRANCH
        --head-branch=HEAD_BRANCH --title=TITLE
        (--repository=REPOSITORY : --region=REGION) [--async] [--body=BODY]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source-manager pull-requests create` | `--base-branch=BASE_BRANCH` | REQUIRED FLAGS | The branch to merge changes in. |
| `gcloud source-manager pull-requests create` | `--head-branch=HEAD_BRANCH` | REQUIRED FLAGS | The branch containing the changes to be merged. |
| `gcloud source-manager pull-requests create` | `--title=TITLE` | REQUIRED FLAGS | The title of the pull request. |
| `gcloud source-manager pull-requests create` | `--repository=REPOSITORY` | REQUIRED FLAGS | ID of the repository or fully qualified identifier for the repository. |
| `gcloud source-manager pull-requests create` | `--region=REGION` | REQUIRED FLAGS | Secure Source Manager location. |
| `gcloud source-manager pull-requests create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud source-manager pull-requests create` | `--body=BODY` | OPTIONAL FLAGS | The description of the pull request. |
| `gcloud source-manager pull-requests create` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`REPOSITORY_ID`), also in their descriptions.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/pull-requests/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

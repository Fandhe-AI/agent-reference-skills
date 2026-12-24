---
source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/issues/describe
---

# gcloud source-manager issues describe

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud source-manager issues describe

Adapted (not in the official docs): in this help text, the `describe` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`ISSUE_ID`, `REPOSITORY_ID`), for checking a resource before a change (give it the same project, location and ID as the change; Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud source-manager issues describe - describe a Secure Source Manager
        issue

SYNOPSIS
    gcloud source-manager issues describe
        (ISSUE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Describe a Secure Source Manager issue.

EXAMPLES
    To describe an issue ISSUE_ID in repository REPOSITORY_ID and location us-central1, run
    the following command:

        $ gcloud source-manager issues describe ISSUE_ID --repository=REPOSITORY_ID \
            --region=us-central1 \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Issue resource - The Secure Source Manager issue to describe. The
     arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument issue on the command line with a fully specified
        name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       ISSUE
          ID of the issue or fully qualified identifier for the issue.

          To set the issue attribute:
          + provide the argument issue on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --region=REGION
          Secure Source Manager location.

          To set the region attribute:
          + provide the argument issue on the command line with a fully
            specified name;
          + provide the argument --region on the command line.

       --repository=REPOSITORY
          Secure Source Manager repository.

          To set the repository attribute:
          + provide the argument issue on the command line with a fully
            specified name;
          + provide the argument --repository on the command line.

FLAGS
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

API REFERENCE
    This command uses the securesourcemanager/v1 API. The full documentation
    for this API can be found at:
    https://cloud.google.com/secure-source-manager

REGIONAL ENDPOINTS
    This command supports regional endpoints. To use regional endpoints for
    this command, use the --endpoint-mode=regional-preferred flag. To use
    regional endpoints by default, run $ gcloud config set
    regional/endpoint_mode regional-preferred.

NOTES
    These variants are also available:

        $ gcloud alpha source-manager issues describe

        $ gcloud beta source-manager issues describe
```

### gcloud beta source-manager issues describe

```text
NAME
    gcloud beta source-manager issues describe - describe a Secure Source
        Manager issue

SYNOPSIS
    gcloud beta source-manager issues describe
        (ISSUE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha source-manager issues describe

```text
NAME
    gcloud alpha source-manager issues describe - describe a Secure Source
        Manager issue

SYNOPSIS
    gcloud alpha source-manager issues describe
        (ISSUE : --region=REGION --repository=REPOSITORY)
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud source-manager issues describe` | `ISSUE` | POSITIONAL ARGUMENTS | ID of the issue or fully qualified identifier for the issue. |
| `gcloud source-manager issues describe` | `--region=REGION` | POSITIONAL ARGUMENTS | Secure Source Manager location. |
| `gcloud source-manager issues describe` | `--repository=REPOSITORY` | POSITIONAL ARGUMENTS | Secure Source Manager repository. |
| `gcloud source-manager issues describe` | `--endpoint-mode=ENDPOINT_MODE` | FLAGS | Specifies endpoint mode for a given command. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the `describe` examples here use `--project=PROJECT_ID` (and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/source-manager/issues/describe (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

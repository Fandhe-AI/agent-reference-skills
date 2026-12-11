---
source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/applications/create
---

# gcloud apphub applications create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud apphub applications create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud apphub applications create - create an Apphub application

SYNOPSIS
    gcloud apphub applications create (APPLICATION : --location=LOCATION)
        --scope-type=SCOPE_TYPE [--async]
        [--business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [--criticality-type=CRITICALITY_TYPE] [--description=DESCRIPTION]
        [--developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [--display-name=DISPLAY_NAME] [--environment-type=ENVIRONMENT_TYPE]
        [--operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an Apphub application.

EXAMPLES
    To create the Application my-app with scope type REGIONAL in location
    us-east1, run:

        $ gcloud apphub applications create my-app --location=us-east1 \
            --scope-type=REGIONAL \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Application resource - The Application ID. The arguments in this group can
     be used to specify the attributes of this resource. (NOTE) Some attributes
     are not given arguments in this group but can be set in other ways.

     To set the project attribute:
      * provide the argument application on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APPLICATION
          ID of the application or fully qualified identifier for the
          application.

          To set the application attribute:
          + provide the argument application on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The Cloud location for the application.

          To set the location attribute:
          + provide the argument application on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     --scope-type=SCOPE_TYPE
        Scope of the Application. SCOPE_TYPE must be one of:

         GLOBAL
            Represents a global application
         MULTI_REGIONAL
            Represents a multi-regional application
         REGIONAL
            Represents a regional application

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

     --business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Business owners of the application

     --criticality-type=CRITICALITY_TYPE
        Criticality Type of the application. CRITICALITY_TYPE must be one of:

         HIGH
            High impact
         LOW
            Low impact
         MEDIUM
            Medium impact
         MISSION_CRITICAL
            Mission critical service, application or workload
         TYPE_UNSPECIFIED
            Unspecified criticality type

     --description=DESCRIPTION
        Description of the Application

     --developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Developer owners of the application

     --display-name=DISPLAY_NAME
        Human-friendly display name

     --environment-type=ENVIRONMENT_TYPE
        Environment Type of the application. ENVIRONMENT_TYPE must be one of:

         DEVELOPMENT
            Development environment
         PRODUCTION
            Production environment
         STAGING
            Staging environment
         TEST
            Test environment
         TYPE_UNSPECIFIED
            Unspecified environment type

     --operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]
        Operator owners of the application

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    This variant is also available:

        $ gcloud alpha apphub applications create
```

### gcloud alpha apphub applications create

```text
NAME
    gcloud alpha apphub applications create - create an Apphub application

SYNOPSIS
    gcloud alpha apphub applications create (APPLICATION : --location=LOCATION)
        --scope-type=SCOPE_TYPE [--async]
        [--business-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]]
        [--criticality-type=CRITICALITY_TYPE] [--description=DESCRIPTION]
        [--developer-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]]
        [--display-name=DISPLAY_NAME] [--environment-type=ENVIRONMENT_TYPE]
        [--operator-owners=[channel-uri=CHANNEL-URI],
          [display-name=DISPLAY-NAME],[email=EMAIL]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud apphub applications create` | `APPLICATION` | POSITIONAL ARGUMENTS | ID of the application or fully qualified identifier for the application. |
| `gcloud apphub applications create` | `--location=LOCATION` | POSITIONAL ARGUMENTS | The Cloud location for the application. |
| `gcloud apphub applications create` | `--scope-type=SCOPE_TYPE` | REQUIRED FLAGS | Scope of the Application. |
| `gcloud apphub applications create` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud apphub applications create` | `--business-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | OPTIONAL FLAGS | Business owners of the application |
| `gcloud apphub applications create` | `--criticality-type=CRITICALITY_TYPE` | OPTIONAL FLAGS | Criticality Type of the application. |
| `gcloud apphub applications create` | `--description=DESCRIPTION` | OPTIONAL FLAGS | Description of the Application |
| `gcloud apphub applications create` | `--developer-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | OPTIONAL FLAGS | Developer owners of the application |
| `gcloud apphub applications create` | `--display-name=DISPLAY_NAME` | OPTIONAL FLAGS | Human-friendly display name |
| `gcloud apphub applications create` | `--environment-type=ENVIRONMENT_TYPE` | OPTIONAL FLAGS | Environment Type of the application. |
| `gcloud apphub applications create` | `--operator-owners=[display-name=DISPLAY-NAME],[email=EMAIL]` | OPTIONAL FLAGS | Operator owners of the application |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/apphub/applications/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

---
source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/create-http-task
---

# gcloud tasks create-http-task

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud tasks create-http-task

Adapted (not in the official docs): in this help text, the `create-http-task` example names the target project with the `PROJECT_ID` placeholder; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud tasks create-http-task - create and add a task that targets a HTTP
        endpoint

SYNOPSIS
    gcloud tasks create-http-task [TASK_ID] --queue=QUEUE --url=URL
        [--header=HEADER_FIELD: HEADER_VALUE] [--location=LOCATION]
        [--method=METHOD] [--schedule-time=SCHEDULE_TIME]
        [--body-content=BODY_CONTENT | --body-file=BODY_FILE]
        [--max-attempts=MAX_ATTEMPTS --max-backoff=MAX_BACKOFF
          --max-doublings=MAX_DOUBLINGS
          --max-retry-duration=MAX_RETRY_DURATION --min-backoff=MIN_BACKOFF]
        [[--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
          : --oauth-token-scope=OAUTH_TOKEN_SCOPE]
          | [--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
          : --oidc-token-audience=OIDC_TOKEN_AUDIENCE]] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create and add a task that targets a HTTP endpoint.

EXAMPLES
    To create a task:

        $ gcloud tasks create-http-task --queue=my-queue \
          --url=http://example.com/handler-path my-task \
          --project=PROJECT_ID

POSITIONAL ARGUMENTS
     [TASK_ID]
        The task to create.

        If not specified then the system will generate a random unique task ID.
        Explicitly specifying a task ID enables task de-duplication. If a
        task's ID is identical to that of an existing task or a task that was
        deleted or completed recently then the call will fail.

        Because there is an extra lookup cost to identify duplicate task names,
        tasks created with IDs have significantly increased latency. Using
        hashed strings for the task ID or for the prefix of the task ID is
        recommended.

REQUIRED FLAGS
     --queue=QUEUE
        The queue the task belongs to.

     --url=URL
        The full URL path that the request will be sent to. This string must
        begin with either "http://" or "https://".

OPTIONAL FLAGS
     --header=HEADER_FIELD: HEADER_VALUE
        An HTTP request header. Header values can contain commas. This flag can
        be repeated. Repeated header fields will have their values overridden.

     --location=LOCATION
        The location where we want to manage the queue or task. If not
        specified, uses the location of the current project's App Engine app if
        there is an associated app.

     --method=METHOD
        The HTTP method to use for the request. If not specified, "POST" will
        be used.

     --schedule-time=SCHEDULE_TIME
        The time when the task is scheduled to be first attempted. Defaults to
        "now" if not specified.

     At most one of these can be specified:

       --body-content=BODY_CONTENT
          HTTP Body data sent to the task worker processing the task.

       --body-file=BODY_FILE
          File containing HTTP body data sent to the task worker processing the
          task.

     Flags for configuring task-level retry behaviors.

     --max-attempts=MAX_ATTEMPTS
        The maximum number of times the system will attempt to run the task.
        Use 1 for no retries, and -1 for unlimited.

     --max-backoff=MAX_BACKOFF
        The maximum time to wait before retrying (e.g. 300s).

     --max-doublings=MAX_DOUBLINGS
        The maximum number of times the backoff period will double.

     --max-retry-duration=MAX_RETRY_DURATION
        The maximum time window allowed for retrying a failed task (e.g.
        3600s).

     --min-backoff=MIN_BACKOFF
        The minimum time to wait before retrying (e.g. 10s).

     How the request sent to the target when executing the task should be
     authenticated.

     At most one of these can be specified:

       OAuth2

       --oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
          The service account email to be used for generating an OAuth2 access
          token to be included in the request sent to the target when executing
          the task. The service account must be within the same project as the
          queue. The caller must have 'iam.serviceAccounts.actAs' permission
          for the service account.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --oauth-token-scope=OAUTH_TOKEN_SCOPE
          The scope to be used when generating an OAuth2 access token to be
          included in the request sent to the target when executing the task.
          If not specified, 'https://www.googleapis.com/auth/cloud-platform'
          will be used.

       OpenId Connect

       --oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
          The service account email to be used for generating an OpenID Connect
          token to be included in the request sent to the target when executing
          the task. The service account must be within the same project as the
          queue. The caller must have 'iam.serviceAccounts.actAs' permission
          for the service account.

          This flag argument must be specified if any of the other arguments in
          this group are specified.

       --oidc-token-audience=OIDC_TOKEN_AUDIENCE
          The audience to be used when generating an OpenID Connect token to be
          included in the request sent to the target when executing the task.
          If not specified, the URI specified in the target will be used.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha tasks create-http-task

        $ gcloud beta tasks create-http-task
```

### gcloud beta tasks create-http-task

```text
NAME
    gcloud beta tasks create-http-task - create and add a task that targets a
        HTTP endpoint

SYNOPSIS
    gcloud beta tasks create-http-task [TASK_ID] --queue=QUEUE --url=URL
        [--header=HEADER_FIELD: HEADER_VALUE] [--location=LOCATION]
        [--method=METHOD] [--schedule-time=SCHEDULE_TIME]
        [--body-content=BODY_CONTENT | --body-file=BODY_FILE]
        [--max-attempts=MAX_ATTEMPTS --max-backoff=MAX_BACKOFF
          --max-doublings=MAX_DOUBLINGS
          --max-retry-duration=MAX_RETRY_DURATION --min-backoff=MIN_BACKOFF]
        [[--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
          : --oauth-token-scope=OAUTH_TOKEN_SCOPE]
          | [--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
          : --oidc-token-audience=OIDC_TOKEN_AUDIENCE]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha tasks create-http-task

```text
NAME
    gcloud alpha tasks create-http-task - create and add a task that targets a
        HTTP endpoint

SYNOPSIS
    gcloud alpha tasks create-http-task [TASK_ID] --queue=QUEUE --url=URL
        [--header=HEADER_FIELD: HEADER_VALUE] [--location=LOCATION]
        [--method=METHOD] [--schedule-time=SCHEDULE_TIME]
        [--body-content=BODY_CONTENT | --body-file=BODY_FILE]
        [--max-attempts=MAX_ATTEMPTS --max-backoff=MAX_BACKOFF
          --max-doublings=MAX_DOUBLINGS
          --max-retry-duration=MAX_RETRY_DURATION --min-backoff=MIN_BACKOFF]
        [[--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL
          : --oauth-token-scope=OAUTH_TOKEN_SCOPE]
          | [--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL
          : --oidc-token-audience=OIDC_TOKEN_AUDIENCE]] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud tasks create-http-task` | `[TASK_ID]` | POSITIONAL ARGUMENTS | The task to create. |
| `gcloud tasks create-http-task` | `--queue=QUEUE` | REQUIRED FLAGS | The queue the task belongs to. |
| `gcloud tasks create-http-task` | `--url=URL` | REQUIRED FLAGS | The full URL path that the request will be sent to. |
| `gcloud tasks create-http-task` | `--header=HEADER_FIELD: HEADER_VALUE` | OPTIONAL FLAGS | An HTTP request header. |
| `gcloud tasks create-http-task` | `--location=LOCATION` | OPTIONAL FLAGS | The location where we want to manage the queue or task. |
| `gcloud tasks create-http-task` | `--method=METHOD` | OPTIONAL FLAGS | The HTTP method to use for the request. |
| `gcloud tasks create-http-task` | `--schedule-time=SCHEDULE_TIME` | OPTIONAL FLAGS | The time when the task is scheduled to be first attempted. |
| `gcloud tasks create-http-task` | `--body-content=BODY_CONTENT` | OPTIONAL FLAGS | HTTP Body data sent to the task worker processing the task. |
| `gcloud tasks create-http-task` | `--body-file=BODY_FILE` | OPTIONAL FLAGS | File containing HTTP body data sent to the task worker processing the task. |
| `gcloud tasks create-http-task` | `--max-attempts=MAX_ATTEMPTS` | OPTIONAL FLAGS | The maximum number of times the system will attempt to run the task. |
| `gcloud tasks create-http-task` | `--max-backoff=MAX_BACKOFF` | OPTIONAL FLAGS | The maximum time to wait before retrying (e.g. 300s). |
| `gcloud tasks create-http-task` | `--max-doublings=MAX_DOUBLINGS` | OPTIONAL FLAGS | The maximum number of times the backoff period will double. |
| `gcloud tasks create-http-task` | `--max-retry-duration=MAX_RETRY_DURATION` | OPTIONAL FLAGS | The maximum time window allowed for retrying a failed task (e.g. 3600s). |
| `gcloud tasks create-http-task` | `--min-backoff=MIN_BACKOFF` | OPTIONAL FLAGS | The minimum time to wait before retrying (e.g. 10s). |
| `gcloud tasks create-http-task` | `--oauth-service-account-email=OAUTH_SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | The service account email to be used for generating an OAuth2 access token to be included in the request sent to the target when executing the task. |
| `gcloud tasks create-http-task` | `--oauth-token-scope=OAUTH_TOKEN_SCOPE` | OPTIONAL FLAGS | The scope to be used when generating an OAuth2 access token to be included in the request sent to the target when executing the task. |
| `gcloud tasks create-http-task` | `--oidc-service-account-email=OIDC_SERVICE_ACCOUNT_EMAIL` | OPTIONAL FLAGS | The service account email to be used for generating an OpenID Connect token to be included in the request sent to the target when executing the task. |
| `gcloud tasks create-http-task` | `--oidc-token-audience=OIDC_TOKEN_AUDIENCE` | OPTIONAL FLAGS | The audience to be used when generating an OpenID Connect token to be included in the request sent to the target when executing the task. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create-http-task` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/create-http-task (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

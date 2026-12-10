---
source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/queues
---

# gcloud tasks queues (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha tasks queues update

```text
NAME
    gcloud alpha tasks queues update - update a Cloud Tasks queue

SYNOPSIS
    gcloud alpha tasks queues update QUEUE [--location=LOCATION]
        [--clear-http-header-override
          | --http-header-override=HEADER_FIELD: HEADER_VALUE]
        [--clear-http-method-override
          | --http-method-override=HTTP_METHOD_OVERRIDE]
        [--clear-http-oauth-service-account-email-override
          | --http-oauth-service-account-email-override=HTTP_OAUTH_SERVICE_ACCOUNT_EMAIL_OVERRIDE]
        [--clear-http-oauth-token-scope-override
          | --http-oauth-token-scope-override=HTTP_OAUTH_TOKEN_SCOPE_OVERRIDE]
        [--clear-http-oidc-service-account-email-override
          | --http-oidc-service-account-email-override=HTTP_OIDC_SERVICE_ACCOUNT_EMAIL_OVERRIDE]
        [--clear-http-oidc-token-audience-override
          | --http-oidc-token-audience-override=HTTP_OIDC_TOKEN_AUDIENCE_OVERRIDE]
        [--clear-http-uri-override
          | --http-uri-override=KEY:VALUE,[KEY:VALUE,...]]
        [--clear-max-attempts | --max-attempts=MAX_ATTEMPTS]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF]
        [--clear-max-concurrent-tasks
          | --max-concurrent-tasks=MAX_CONCURRENT_TASKS]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-max-tasks-dispatched-per-second
          | --max-tasks-dispatched-per-second=MAX_TASKS_DISPATCHED_PER_SECOND]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF]
        [--clear-routing-override | --routing-override=KEY:VALUE,[...]]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--max-attempts=MAX_ATTEMPTS`, an update flag from the SYNOPSIS, as the field to change (`--location` only names where the queue is); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha tasks queues update QUEUE_ID \
    --max-attempts=MAX_ATTEMPTS \
    --project=PROJECT_ID
```

### gcloud alpha tasks queues update-app-engine-queue

Adapted (not in the official docs): in this help text, the `update-app-engine-queue` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`QUEUE_ID`); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha tasks queues update-app-engine-queue - update a Cloud Tasks
        queue

SYNOPSIS
    gcloud alpha tasks queues update-app-engine-queue QUEUE
        [--location=LOCATION]
        [--clear-max-attempts | --max-attempts=MAX_ATTEMPTS]
        [--clear-max-backoff | --max-backoff=MAX_BACKOFF]
        [--clear-max-concurrent-tasks
          | --max-concurrent-tasks=MAX_CONCURRENT_TASKS]
        [--clear-max-doublings | --max-doublings=MAX_DOUBLINGS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [--clear-max-tasks-dispatched-per-second
          | --max-tasks-dispatched-per-second=MAX_TASKS_DISPATCHED_PER_SECOND]
        [--clear-min-backoff | --min-backoff=MIN_BACKOFF]
        [--clear-routing-override | --routing-override=KEY:VALUE,[...]]
        [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To update a Cloud Tasks queue:

        $ gcloud alpha tasks queues update-app-engine-queue QUEUE_ID \
          --clear-max-attempts --clear-max-retry-duration \
          --clear-max-doublings --clear-min-backoff --clear-max-backoff \
          --clear-max-tasks-dispatched-per-second \
          --clear-max-concurrent-tasks --clear-routing-override \
          --project=PROJECT_ID
```

### gcloud alpha tasks queues update-pull-queue

```text
NAME
    gcloud alpha tasks queues update-pull-queue - update a pull queue

SYNOPSIS
    gcloud alpha tasks queues update-pull-queue QUEUE [--location=LOCATION]
        [--clear-max-attempts | --max-attempts=MAX_ATTEMPTS]
        [--clear-max-retry-duration | --max-retry-duration=MAX_RETRY_DURATION]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; it also passes `--max-attempts=MAX_ATTEMPTS`, an update flag from the SYNOPSIS, as the field to change (`--location` only names where the queue is); check the target first with the `describe` command of the same group where it exists (see Notes).

```bash
gcloud alpha tasks queues update-pull-queue QUEUE_ID \
    --max-attempts=MAX_ATTEMPTS \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha tasks queues update-app-engine-queue` | `QUEUE` | POSITIONAL ARGUMENTS | The queue to update. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--location=LOCATION` | FLAGS | The location where we want to manage the queue or task. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-max-attempts` | FLAGS | Clear the field corresponding to --max-attempts. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--max-attempts=MAX_ATTEMPTS` | FLAGS | The maximum number of attempts per task in the queue. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-max-backoff` | FLAGS | Clear the field corresponding to --max-backoff. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--max-backoff=MAX_BACKOFF` | FLAGS | The maximum amount of time to wait before retrying a task after it fails. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-max-concurrent-tasks` | FLAGS | Clear the field corresponding to --max-concurrent-tasks. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--max-concurrent-tasks=MAX_CONCURRENT_TASKS` | FLAGS | The maximum number of concurrent tasks that Cloud Tasks allows to be dispatched for this queue. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-max-doublings` | FLAGS | Clear the field corresponding to --max-doublings. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--max-doublings=MAX_DOUBLINGS` | FLAGS | The time between retries will double maxDoublings times. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-max-retry-duration` | FLAGS | Clear the field corresponding to --max-retry-duration. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--max-retry-duration=MAX_RETRY_DURATION` | FLAGS | The time limit for retrying a failed task, measured from when the task was first run. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-max-tasks-dispatched-per-second` | FLAGS | Clear the field corresponding to --max-tasks-dispatched-per-second. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--max-tasks-dispatched-per-second=MAX_TASKS_DISPATCHED_PER_SECOND` | FLAGS | The maximum rate at which tasks are dispatched from this queue. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-min-backoff` | FLAGS | Clear the field corresponding to --min-backoff. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--min-backoff=MIN_BACKOFF` | FLAGS | The minimum amount of time to wait before retrying a task after it fails. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--clear-routing-override` | FLAGS | Clear the field corresponding to --routing-override. |
| `gcloud alpha tasks queues update-app-engine-queue` | `--routing-override=KEY:VALUE,[...]` | FLAGS | If provided, the specified App Engine route is used for all tasks in the queue, no matter what is set is at the task-level. |
| `gcloud alpha tasks queues update-pull-queue` | `QUEUE` | POSITIONAL ARGUMENTS | The queue to update. |
| `gcloud alpha tasks queues update-pull-queue` | `--location=LOCATION` | FLAGS | The location where we want to manage the queue or task. |
| `gcloud alpha tasks queues update-pull-queue` | `--clear-max-attempts` | FLAGS | Clear the field corresponding to --max-attempts. |
| `gcloud alpha tasks queues update-pull-queue` | `--max-attempts=MAX_ATTEMPTS` | FLAGS | The maximum number of attempts per task in the queue. |
| `gcloud alpha tasks queues update-pull-queue` | `--clear-max-retry-duration` | FLAGS | Clear the field corresponding to --max-retry-duration. |
| `gcloud alpha tasks queues update-pull-queue` | `--max-retry-duration=MAX_RETRY_DURATION` | FLAGS | The time limit for retrying a failed task, measured from when the task was first run. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-01) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha tasks queues update` / `gcloud alpha tasks queues update-pull-queue` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. Before running `gcloud alpha tasks queues update` / `gcloud alpha tasks queues update-pull-queue`, which change resources or send a request, check the target with the `describe` command of the same group where it exists, with the same project, location and ID as the change. The minimal examples of `gcloud alpha tasks queues update` and `gcloud alpha tasks queues update-pull-queue` also pass `--max-attempts=MAX_ATTEMPTS`, an update flag from the SYNOPSIS, as the field to change (`--location` only names where the queue is); use the update flags on this page for other fields.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `update-app-engine-queue` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`QUEUE_ID`), also in their descriptions.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-12-01), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha.
- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page leaves out for alpha and beta commands; quoted verbatim): `gcloud alpha tasks queues update-app-engine-queue`: "This command is deprecated. Use gcloud alpha tasks queues update instead". Do not start new work with them; use the command that the quote names, where it names one.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/tasks/queues (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

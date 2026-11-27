---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/jobs/stream-logs
---

# gcloud ai-platform jobs stream-logs

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai-platform jobs stream-logs

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform jobs stream-logs - show logs from a running AI Platform
        job

SYNOPSIS
    gcloud ai-platform jobs stream-logs JOB [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Show logs from a running AI Platform job.

EXAMPLES
    To show the logs from running the AI Platform job my-job, run:

        $ gcloud ai-platform jobs stream-logs my-job

POSITIONAL ARGUMENTS
     JOB
        Name of the job.

FLAGS
     --allow-multiline-logs
        Output multiline log messages as single records.

     --polling-interval=POLLING_INTERVAL; default=60
        Number of seconds to wait between efforts to fetch the latest log
        messages. Overrides the default ml_engine/polling_interval property
        value for this command invocation.

     --task-name=TASK_NAME
        If set, display only the logs for this particular task.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform jobs stream-logs

        $ gcloud beta ai-platform jobs stream-logs
```

### gcloud beta ai-platform jobs stream-logs

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform jobs stream-logs - show logs from a running AI
        Platform job

SYNOPSIS
    gcloud beta ai-platform jobs stream-logs JOB [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform jobs stream-logs

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform jobs stream-logs - show logs from a running AI
        Platform job

SYNOPSIS
    gcloud alpha ai-platform jobs stream-logs JOB [--allow-multiline-logs]
        [--polling-interval=POLLING_INTERVAL; default=60]
        [--task-name=TASK_NAME] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai-platform jobs stream-logs` | `JOB` | POSITIONAL ARGUMENTS | Name of the job. |
| `gcloud ai-platform jobs stream-logs` | `--allow-multiline-logs` | FLAGS | Output multiline log messages as single records. |
| `gcloud ai-platform jobs stream-logs` | `--polling-interval=POLLING_INTERVAL` | FLAGS | Number of seconds to wait between efforts to fetch the latest log messages. Default: 60. |
| `gcloud ai-platform jobs stream-logs` | `--task-name=TASK_NAME` | FLAGS | If set, display only the logs for this particular task. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of Google Cloud CLI 593.0.0 calls `apis.GetClientInstance('ml', 'v1')`, and the group docstring in `surface/ai_platform/__init__.py` is "Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and `endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/jobs/stream-logs (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

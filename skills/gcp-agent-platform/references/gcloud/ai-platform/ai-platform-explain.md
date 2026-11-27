---
source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai-platform/explain
---

# gcloud ai-platform explain

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud beta ai-platform explain

Adapted (not in the official docs): in this help text, the `explain` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`MODEL`, `VERSION`), also in its description; the example passes the command name once (Notes); the rest of the help text is verbatim (see Notes).

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform explain - run AI Platform explanation

SYNOPSIS
    gcloud beta ai-platform explain --model=MODEL
        (--json-instances=JSON_INSTANCES | --json-request=JSON_REQUEST
          | --text-instances=TEXT_INSTANCES) [--region=REGION]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To get explanations for an AI Platform version model with the version
    'VERSION' and with the name 'MODEL', run:

        $ gcloud beta ai-platform explain --model=MODEL \
            --version=VERSION --json-instances=instances.json \
            --project=PROJECT_ID
```

### gcloud alpha ai-platform explain

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform explain - run AI Platform explanation

SYNOPSIS
    gcloud alpha ai-platform explain --model=MODEL
        (--json-instances=JSON_INSTANCES | --json-request=JSON_REQUEST
          | --text-instances=TEXT_INSTANCES) [--region=REGION]
        [--version=VERSION] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud beta ai-platform explain` | `--model=MODEL` | REQUIRED FLAGS | Name of the model. |
| `gcloud beta ai-platform explain` | `--json-instances=JSON_INSTANCES` | REQUIRED FLAGS | Path to a local file from which instances are read. |
| `gcloud beta ai-platform explain` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of JSON request. |
| `gcloud beta ai-platform explain` | `--text-instances=TEXT_INSTANCES` | REQUIRED FLAGS | Path to a local file from which instances are read. |
| `gcloud beta ai-platform explain` | `--region=REGION` | OPTIONAL FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud beta ai-platform explain` | `--version=VERSION` | OPTIONAL FLAGS | Model version to be used. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `explain` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. On this page the examples are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill). The `explain` examples are included because they send a request (from a local file or the command line) to the model version they name. Existing resources that the examples name with fixed numeric IDs (such as `123`) or generic names (`model-name`, `version`) are written as placeholders (`MODEL`, `VERSION`), also in their descriptions.
- Corrected from the official docs: the example of `gcloud beta ai-platform explain` repeats the command name (`explain explain --model=...`), so `explain` is taken as an extra argument (gcloud 593.0.0: "unrecognized arguments: explain"); this page writes `gcloud beta ai-platform explain --model=model-name ...` (Adapted).
- The `gcloud beta ai-platform explain` example passes no `--region`; for the syntax, the help of `--region` says "Google Cloud region of the regional endpoint to use for this command. For the global endpoint, the region needs to be specified as global." (`gcloud beta ai-platform explain --help`, Google Cloud CLI 593.0.0; the command syntax only, see the About line).
- About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of Google Cloud CLI 593.0.0 calls `apis.GetClientInstance('ml', 'v1')`, and the group docstring in `surface/ai_platform/__init__.py` is "Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and `endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301).
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 593.0.0 (retrieved 2026-11-26), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/beta/ai-platform/explain (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

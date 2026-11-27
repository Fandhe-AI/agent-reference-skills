---
source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ai-platform/locations
---

# gcloud ai-platform locations

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha ai-platform locations describe

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform locations describe - display AI Platform
        capabilities in a location

SYNOPSIS
    gcloud alpha ai-platform locations describe LOCATION [--region=REGION]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud alpha ai-platform locations describe LOCATION_ID \
    --project=PROJECT_ID
```

### gcloud alpha ai-platform locations list

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform locations list - list AI Platform Locations

SYNOPSIS
    gcloud alpha ai-platform locations list [--filter=EXPRESSION]
        [--limit=LIMIT] [--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]] [--uri]
        [GCLOUD_WIDE_FLAG ...]
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders, and `--project=PROJECT_ID`; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud alpha ai-platform locations list \
    --project=PROJECT_ID
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud alpha ai-platform locations describe` | `LOCATION` | POSITIONAL ARGUMENTS | ID of the location or fully qualified identifier for the location. |
| `gcloud alpha ai-platform locations describe` | `--region=REGION` | FLAGS | Google Cloud region of the regional endpoint to use for this command. |
| `gcloud alpha ai-platform locations list` | `--filter=EXPRESSION` | LIST COMMAND FLAGS | Apply a Boolean filter EXPRESSION to each resource item to be listed. |
| `gcloud alpha ai-platform locations list` | `--limit=LIMIT` | LIST COMMAND FLAGS | Maximum number of resources to list. |
| `gcloud alpha ai-platform locations list` | `--page-size=PAGE_SIZE` | LIST COMMAND FLAGS | Some services group resource list output into pages. |
| `gcloud alpha ai-platform locations list` | `--sort-by=[FIELD,...]` | LIST COMMAND FLAGS | Comma-separated list of resource field key names to sort by. |
| `gcloud alpha ai-platform locations list` | `--uri` | LIST COMMAND FLAGS | Print a list of resource URIs instead of the default output, and change the command output to a list of URIs. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud alpha ai-platform locations describe` / `gcloud alpha ai-platform locations list` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values), and `--project=PROJECT_ID`; optional arguments are left out. These examples, like the help text, are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).
- About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of Google Cloud CLI 593.0.0 calls `apis.GetClientInstance('ml', 'v1')`, and the group docstring in `surface/ai_platform/__init__.py` is "Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and `endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/alpha/ai-platform/locations (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

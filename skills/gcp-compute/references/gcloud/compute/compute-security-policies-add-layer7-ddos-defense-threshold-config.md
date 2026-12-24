---
source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/add-layer7-ddos-defense-threshold-config
---

# gcloud compute security-policies add-layer7-ddos-defense-threshold-config

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud compute security-policies add-layer7-ddos-defense-threshold-config

Adapted (not in the official docs): in this help text, the `add-layer7-ddos-defense-threshold-config` example names the target project with the `PROJECT_ID` placeholder; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud compute security-policies add-layer7-ddos-defense-threshold-config -
        add a layer7 ddos defense threshold config to a Compute Engine security
        policy

SYNOPSIS
    gcloud compute security-policies add-layer7-ddos-defense-threshold-config
        NAME --threshold-config-name=THRESHOLD_CONFIG_NAME
        [--auto-deploy-confidence-threshold=AUTO_DEPLOY_CONFIDENCE_THRESHOLD]
        [--auto-deploy-expiration-sec=AUTO_DEPLOY_EXPIRATION_SEC]
        [--auto-deploy-impacted-baseline-threshold=AUTO_DEPLOY_IMPACTED_BASELINE_THRESHOLD]
        [--auto-deploy-load-threshold=AUTO_DEPLOY_LOAD_THRESHOLD]
        [--detection-absolute-qps=DETECTION_ABSOLUTE_QPS]
        [--detection-load-threshold=DETECTION_LOAD_THRESHOLD]
        [--detection-relative-to-baseline-qps=DETECTION_RELATIVE_TO_BASELINE_QPS]
        [--traffic-granularity-configs=[type=TYPE[,value=VALUE][,
          enableEachUniqueValue=ENABLE_EACH_UNIQUE_VALUE];...;...]]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud compute security-policies add-layer7-ddos-defense-threshold-config
    is used to add layer7 ddos defense threshold configs to security policies.

EXAMPLES
    To add a layer7 ddos defense threshold config run the following command:

        $ gcloud compute security-policies \
            add-layer7-ddos-defense-threshold-config NAME \
            --threshold-config-name=my-threshold-config-name \
            --auto-deploy-load-threshold=0.7 \
            --auto-deploy-confidence-threshold=0.8 \
            --auto-deploy-impacted-baseline-threshold=0.1 \
            --auto-deploy-expiration-sec=4800 \
            --detection-load-threshold=0.4 --detection-absolute-qps=1000 \
            --detection-relative-to-baseline-qps=2.0 \
            --traffic-granularity-configs=type=HTTP_HEADER_HOST,value=www.my-test-host.com;type=HTTP_PATH,enableEachUniqueValue=true \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     NAME
        Name of the security policy to update.

REQUIRED FLAGS
     --threshold-config-name=THRESHOLD_CONFIG_NAME
        The name for the threshold config.

OPTIONAL FLAGS
     --auto-deploy-confidence-threshold=AUTO_DEPLOY_CONFIDENCE_THRESHOLD
        The threshold of the confidence of an identified attack, over which
        auto-deploy takes action.

     --auto-deploy-expiration-sec=AUTO_DEPLOY_EXPIRATION_SEC
        The duration of actions, if any, taken by auto-deploy.

     --auto-deploy-impacted-baseline-threshold=AUTO_DEPLOY_IMPACTED_BASELINE_THRESHOLD
        The threshold on the estimated impact to the baseline traffic of a
        suggested mitigation, below which auto-deploy takes action.

     --auto-deploy-load-threshold=AUTO_DEPLOY_LOAD_THRESHOLD
        The threshold on backend's load, over which auto-deploy takes action.

     --detection-absolute-qps=DETECTION_ABSOLUTE_QPS
        The absolute QPS of the incoming traffic, over which adaptive
        protection detects an attack.

     --detection-load-threshold=DETECTION_LOAD_THRESHOLD
        The threshold on backend's load, over which adaptive protection detects
        an attack.

     --detection-relative-to-baseline-qps=DETECTION_RELATIVE_TO_BASELINE_QPS
        The QPS of the incoming traffic relative to the average baseline QPS,
        over which adaptive protection detects an attack.

     --traffic-granularity-configs=[type=TYPE[,value=VALUE][,enableEachUniqueValue=ENABLE_EACH_UNIQUE_VALUE];...;...]
        Up to 2 semicolon-separated configurations for Layer 7 DDoS defense
        thresholds. Each configuration must be specified as key-value pairs
        where the keys must be type (HTTP_HEADER_HOST or HTTP_PATH) and one of
        value or enableEachUniqueValue (mutually exclusive).

        Example:
        type=HTTP_HEADER_HOST,value=www.example.com;type=HTTP_PATH,enableEachUniqueValue=true

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha compute security-policies \
            add-layer7-ddos-defense-threshold-config

        $ gcloud beta compute security-policies \
            add-layer7-ddos-defense-threshold-config
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud compute security-policies add-layer7-ddos-defense-threshold-config NAME \
    --threshold-config-name=my-threshold-config-name \
    --auto-deploy-load-threshold=0.7 \
    --auto-deploy-confidence-threshold=0.8 \
    --auto-deploy-impacted-baseline-threshold=0.1 \
    --auto-deploy-expiration-sec=4800 \
    --detection-load-threshold=0.4 \
    --detection-absolute-qps=1000 \
    --detection-relative-to-baseline-qps=2.0 \
    --traffic-granularity-configs='type=HTTP_HEADER_HOST,value=www.my-test-host.com;type=HTTP_PATH,enableEachUniqueValue=true' \
    --project=PROJECT_ID
```

### gcloud beta compute security-policies add-layer7-ddos-defense-threshold-config

```text
NAME
    gcloud beta compute security-policies
        add-layer7-ddos-defense-threshold-config - add a layer7 ddos defense
        threshold config to a Compute Engine security policy

SYNOPSIS
    gcloud beta compute security-policies
        add-layer7-ddos-defense-threshold-config NAME
        --threshold-config-name=THRESHOLD_CONFIG_NAME
        [--auto-deploy-confidence-threshold=AUTO_DEPLOY_CONFIDENCE_THRESHOLD]
        [--auto-deploy-expiration-sec=AUTO_DEPLOY_EXPIRATION_SEC]
        [--auto-deploy-impacted-baseline-threshold=AUTO_DEPLOY_IMPACTED_BASELINE_THRESHOLD]
        [--auto-deploy-load-threshold=AUTO_DEPLOY_LOAD_THRESHOLD]
        [--detection-absolute-qps=DETECTION_ABSOLUTE_QPS]
        [--detection-load-threshold=DETECTION_LOAD_THRESHOLD]
        [--detection-relative-to-baseline-qps=DETECTION_RELATIVE_TO_BASELINE_QPS]
        [--traffic-granularity-configs=[type=TYPE[,value=VALUE][,
          enableEachUniqueValue=ENABLE_EACH_UNIQUE_VALUE];...;...]]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha compute security-policies add-layer7-ddos-defense-threshold-config

```text
NAME
    gcloud alpha compute security-policies
        add-layer7-ddos-defense-threshold-config - add a layer7 ddos defense
        threshold config to a Compute Engine security policy

SYNOPSIS
    gcloud alpha compute security-policies
        add-layer7-ddos-defense-threshold-config NAME
        --threshold-config-name=THRESHOLD_CONFIG_NAME
        [--auto-deploy-confidence-threshold=AUTO_DEPLOY_CONFIDENCE_THRESHOLD]
        [--auto-deploy-expiration-sec=AUTO_DEPLOY_EXPIRATION_SEC]
        [--auto-deploy-impacted-baseline-threshold=AUTO_DEPLOY_IMPACTED_BASELINE_THRESHOLD]
        [--auto-deploy-load-threshold=AUTO_DEPLOY_LOAD_THRESHOLD]
        [--detection-absolute-qps=DETECTION_ABSOLUTE_QPS]
        [--detection-load-threshold=DETECTION_LOAD_THRESHOLD]
        [--detection-relative-to-baseline-qps=DETECTION_RELATIVE_TO_BASELINE_QPS]
        [--traffic-granularity-configs=[type=TYPE[,value=VALUE][,
          enableEachUniqueValue=ENABLE_EACH_UNIQUE_VALUE];...;...]]
        [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `NAME` | POSITIONAL ARGUMENTS | Name of the security policy to update. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--threshold-config-name=THRESHOLD_CONFIG_NAME` | REQUIRED FLAGS | The name for the threshold config. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--auto-deploy-confidence-threshold=AUTO_DEPLOY_CONFIDENCE_THRESHOLD` | OPTIONAL FLAGS | The threshold of the confidence of an identified attack, over which auto-deploy takes action. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--auto-deploy-expiration-sec=AUTO_DEPLOY_EXPIRATION_SEC` | OPTIONAL FLAGS | The duration of actions, if any, taken by auto-deploy. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--auto-deploy-impacted-baseline-threshold=AUTO_DEPLOY_IMPACTED_BASELINE_THRESHOLD` | OPTIONAL FLAGS | The threshold on the estimated impact to the baseline traffic of a suggested mitigation, below which auto-deploy takes action. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--auto-deploy-load-threshold=AUTO_DEPLOY_LOAD_THRESHOLD` | OPTIONAL FLAGS | The threshold on backend's load, over which auto-deploy takes action. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--detection-absolute-qps=DETECTION_ABSOLUTE_QPS` | OPTIONAL FLAGS | The absolute QPS of the incoming traffic, over which adaptive protection detects an attack. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--detection-load-threshold=DETECTION_LOAD_THRESHOLD` | OPTIONAL FLAGS | The threshold on backend's load, over which adaptive protection detects an attack. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--detection-relative-to-baseline-qps=DETECTION_RELATIVE_TO_BASELINE_QPS` | OPTIONAL FLAGS | The QPS of the incoming traffic relative to the average baseline QPS, over which adaptive protection detects an attack. |
| `gcloud compute security-policies add-layer7-ddos-defense-threshold-config` | `--traffic-granularity-configs=[type=TYPE[,value=VALUE][,enableEachUniqueValue=ENABLE_EACH_UNIQUE_VALUE];...;...]` | OPTIONAL FLAGS | Up to 2 semicolon-separated configurations for Layer 7 DDoS defense thresholds. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `add-layer7-ddos-defense-threshold-config` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the `--traffic-granularity-configs` value contains an unquoted `;`, which the shell treats as a command separator (gcloud would receive only the `HTTP_HEADER_HOST` config); the runnable form quotes the whole value.
- Note on the `--auto-deploy-*` flags (not in the help text): they set thresholds and the expiration only. "To enable automatic deployment, create a placeholder rule" with the match expression `evaluateAdaptiveProtectionAutoDeploy()` (https://docs.cloud.google.com/armor/docs/adaptive-protection-auto-deploy).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/compute/security-policies/add-layer7-ddos-defense-threshold-config (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

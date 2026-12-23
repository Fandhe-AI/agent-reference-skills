---
source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/workflow-templates/add-job
---

# gcloud dataproc workflow-templates add-job (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud alpha dataproc workflow-templates add-job spark

```text
NAME
    gcloud alpha dataproc workflow-templates add-job spark - add a Spark job to
        the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job spark --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--jars=[JAR,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]]
        [--class=MAIN_CLASS --jar=MAIN_JAR] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud alpha dataproc workflow-templates add-job spark-r

```text
NAME
    gcloud alpha dataproc workflow-templates add-job spark-r - add a SparkR job
        to the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job spark-r R_FILE
        --step-id=STEP_ID
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--archives=[ARCHIVE,...]] [--driver-log-levels=[PACKAGE=LEVEL,...]]
        [--files=[FILE,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
        [-- JOB_ARGS ...]
```

### gcloud alpha dataproc workflow-templates add-job spark-sql

```text
NAME
    gcloud alpha dataproc workflow-templates add-job spark-sql - add a SparkSql
        job to the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job spark-sql
        --step-id=STEP_ID (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--jars=[JAR,...]]
        [--labels=[KEY=VALUE,...]] [--params=[PARAM=VALUE,...]]
        [--properties=[PROPERTY=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha dataproc workflow-templates add-job trino

```text
NAME
    gcloud alpha dataproc workflow-templates add-job trino - add a Trino job to
        the workflow template

SYNOPSIS
    gcloud alpha dataproc workflow-templates add-job trino --step-id=STEP_ID
        (--execute=QUERY, -e QUERY | --file=FILE, -f FILE)
        (--workflow-template=WORKFLOW_TEMPLATE : --region=REGION)
        [--client-tags=[CLIENT_TAG,...]] [--continue-on-failure]
        [--driver-log-levels=[PACKAGE=LEVEL,...]] [--labels=[KEY=VALUE,...]]
        [--properties=[PARAM=VALUE,...]] [--properties-file=PROPERTIES_FILE]
        [--query-output-format=QUERY_OUTPUT_FORMAT]
        [--start-after=STEP_ID,[STEP_ID,...]] [GCLOUD_WIDE_FLAG ...]
```

## Notes

- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands (including their runnable forms) are on [dataproc-workflow-templates-add-job-1.md](./dataproc-workflow-templates-add-job-1.md).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-28). Release tracks on this page: alpha.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/dataproc/workflow-templates/add-job (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

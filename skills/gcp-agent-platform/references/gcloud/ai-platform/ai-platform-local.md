---
source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/local
---

# gcloud ai-platform local

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud ai-platform local predict

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform local predict - run prediction locally

SYNOPSIS
    gcloud ai-platform local predict --model-dir=MODEL_DIR
        (--json-instances=JSON_INSTANCES | --json-request=JSON_REQUEST
          | --text-instances=TEXT_INSTANCES) [--framework=FRAMEWORK]
        [--signature-name=SIGNATURE_NAME] [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud ai-platform local predict performs prediction locally with the given
    instances. It requires the TensorFlow SDK
    (https://www.tensorflow.org/install) be installed locally. The output
    format mirrors gcloud ai-platform predict (online prediction).

    You cannot use this command with custom prediction routines.

REQUIRED FLAGS
     --model-dir=MODEL_DIR
        Path to the model.

     Exactly one of these must be specified:

       --json-instances=JSON_INSTANCES
          Path to a local file from which instances are read. Instances are in
          JSON format; newline delimited.

          An example of the JSON instances file:

              {"images": [0.0, ..., 0.1], "key": 3}
              {"images": [0.0, ..., 0.1], "key": 2}
              ...

          This flag accepts "-" for stdin.

       --json-request=JSON_REQUEST
          Path to a local file containing the body of JSON request.

          An example of a JSON request:

              {
                "instances": [
                  {"x": [1, 2], "y": [3, 4]},
                  {"x": [-1, -2], "y": [-3, -4]}
                ]
              }

          This flag accepts "-" for stdin.

       --text-instances=TEXT_INSTANCES
          Path to a local file from which instances are read. Instances are in
          UTF-8 encoded text format; newline delimited.

          An example of the text instances file:

              107,4.9,2.5,4.5,1.7
              100,5.7,2.8,4.1,1.3
              ...

          This flag accepts "-" for stdin.

OPTIONAL FLAGS
     --framework=FRAMEWORK
        ML framework used to train this version of the model. If not specified,
        defaults to 'tensorflow'. FRAMEWORK must be one of: scikit-learn,
        tensorflow, xgboost.

     --signature-name=SIGNATURE_NAME
        Name of the signature defined in the SavedModel to use for this job.
        Defaults to DEFAULT_SERVING_SIGNATURE_DEF_KEY in
        https://www.tensorflow.org/api_docs/python/tf/compat/v1/saved_model/signature_constants,
        which is "serving_default". Only applies to TensorFlow models.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform local predict

        $ gcloud beta ai-platform local predict
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; for each required choice it uses the first alternative (`--json-instances=JSON_INSTANCES`); syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform local predict \
    --model-dir=MODEL_DIR \
    --json-instances=JSON_INSTANCES
```

### gcloud ai-platform local train

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud ai-platform local train - run an AI Platform training job locally

SYNOPSIS
    gcloud ai-platform local train --module-name=MODULE_NAME [--distributed]
        [--evaluator-count=EVALUATOR_COUNT] [--job-dir=JOB_DIR]
        [--package-path=PACKAGE_PATH]
        [--parameter-server-count=PARAMETER_SERVER_COUNT]
        [--start-port=START_PORT; default=27182] [--worker-count=WORKER_COUNT]
        [GCLOUD_WIDE_FLAG ...] [-- USER_ARGS ...]

DESCRIPTION
    This command runs the specified module in an environment similar to that of
    a live AI Platform Training Job.

    This is especially useful in the case of testing distributed models, as it
    allows you to validate that you are properly interacting with the AI
    Platform cluster configuration. If your model expects a specific number of
    parameter servers or workers (i.e. you expect to use the CUSTOM machine
    type), use the --parameter-server-count and --worker-count flags to further
    specify the desired cluster configuration, just as you would in your cloud
    training job configuration:

        $ gcloud ai-platform local train --module-name trainer.task \
                --package-path /path/to/my/code/trainer \
                --distributed \
                --parameter-server-count 4 \
                --worker-count 8

    Unlike submitting a training job, the --package-path parameter can be
    omitted, and will use your current working directory.

    AI Platform Training sets a TF_CONFIG environment variable on each VM in
    your training job. You can use TF_CONFIG to access the cluster description
    and the task description for each VM.

    Learn more about TF_CONFIG:
    https://cloud.google.com/ai-platform/training/docs/distributed-training-details.

POSITIONAL ARGUMENTS
     [-- USER_ARGS ...]
        Additional user arguments to be forwarded to user code. Any relative
        paths will be relative to the parent directory of --package-path.

        The '--' argument must be specified between gcloud specific args on the
        left and USER_ARGS on the right.

REQUIRED FLAGS
     --module-name=MODULE_NAME
        Name of the module to run.

OPTIONAL FLAGS
     --distributed
        Runs the provided code in distributed mode by providing cluster
        configurations as environment variables to subprocesses

     --evaluator-count=EVALUATOR_COUNT
        Number of evaluators with which to run. Ignored if --distributed is not
        specified. Default: 0

     --job-dir=JOB_DIR
        Cloud Storage path or local_directory in which to store training
        outputs and other data needed for training.

        This path will be passed to your TensorFlow program as the --job-dir
        command-line arg. The benefit of specifying this field is that AI
        Platform will validate the path for use in training. However, note that
        your training program will need to parse the provided --job-dir
        argument.

     --package-path=PACKAGE_PATH
        Path to a Python package to build. This should point to a local
        directory containing the Python source for the job. It will be built
        using setuptools (which must be installed) using its parent directory
        as context. If the parent directory contains a setup.py file, the build
        will use that; otherwise, it will use a simple built-in one.

     --parameter-server-count=PARAMETER_SERVER_COUNT
        Number of parameter servers with which to run. Ignored if --distributed
        is not specified. Default: 2

     --start-port=START_PORT; default=27182
        Start of the range of ports reserved by the local cluster. This command
        will use a contiguous block of ports equal to parameter-server-count +
        worker-count + 1.

        If --distributed is not specified, this flag is ignored.

     --worker-count=WORKER_COUNT
        Number of workers with which to run. Ignored if --distributed is not
        specified. Default: 2

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

NOTES
    These variants are also available:

        $ gcloud alpha ai-platform local train

        $ gcloud beta ai-platform local train
```

Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES); it passes only the arguments and flags that the SYNOPSIS requires, with placeholders; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```bash
gcloud ai-platform local train \
    --module-name=MODULE_NAME
```

### gcloud beta ai-platform local predict

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform local predict - run prediction locally

SYNOPSIS
    gcloud beta ai-platform local predict --model-dir=MODEL_DIR
        (--json-instances=JSON_INSTANCES | --json-request=JSON_REQUEST
          | --text-instances=TEXT_INSTANCES) [--framework=FRAMEWORK]
        [--signature-name=SIGNATURE_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta ai-platform local train

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud beta ai-platform local train - run an AI Platform training job
        locally

SYNOPSIS
    gcloud beta ai-platform local train --module-name=MODULE_NAME
        [--distributed] [--evaluator-count=EVALUATOR_COUNT] [--job-dir=JOB_DIR]
        [--package-path=PACKAGE_PATH]
        [--parameter-server-count=PARAMETER_SERVER_COUNT]
        [--start-port=START_PORT; default=27182] [--worker-count=WORKER_COUNT]
        [GCLOUD_WIDE_FLAG ...] [-- USER_ARGS ...]
```

### gcloud alpha ai-platform local predict

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform local predict - run prediction locally

SYNOPSIS
    gcloud alpha ai-platform local predict --model-dir=MODEL_DIR
        (--json-instances=JSON_INSTANCES | --json-request=JSON_REQUEST
          | --text-instances=TEXT_INSTANCES) [--framework=FRAMEWORK]
        [--signature-name=SIGNATURE_NAME] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha ai-platform local train

Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).

```text
NAME
    gcloud alpha ai-platform local train - run an AI Platform training job
        locally

SYNOPSIS
    gcloud alpha ai-platform local train --module-name=MODULE_NAME
        [--distributed] [--evaluator-count=EVALUATOR_COUNT] [--job-dir=JOB_DIR]
        [--package-path=PACKAGE_PATH]
        [--parameter-server-count=PARAMETER_SERVER_COUNT]
        [--start-port=START_PORT; default=27182] [--worker-count=WORKER_COUNT]
        [GCLOUD_WIDE_FLAG ...] [-- USER_ARGS ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud ai-platform local predict` | `--model-dir=MODEL_DIR` | REQUIRED FLAGS | Path to the model. |
| `gcloud ai-platform local predict` | `--json-instances=JSON_INSTANCES` | REQUIRED FLAGS | Path to a local file from which instances are read. |
| `gcloud ai-platform local predict` | `--json-request=JSON_REQUEST` | REQUIRED FLAGS | Path to a local file containing the body of JSON request. |
| `gcloud ai-platform local predict` | `--text-instances=TEXT_INSTANCES` | REQUIRED FLAGS | Path to a local file from which instances are read. |
| `gcloud ai-platform local predict` | `--framework=FRAMEWORK` | OPTIONAL FLAGS | ML framework used to train this version of the model. |
| `gcloud ai-platform local predict` | `--signature-name=SIGNATURE_NAME` | OPTIONAL FLAGS | Name of the signature defined in the SavedModel to use for this job. |
| `gcloud ai-platform local train` | `[-- USER_ARGS ...]` | POSITIONAL ARGUMENTS | Additional user arguments to be forwarded to user code. |
| `gcloud ai-platform local train` | `--module-name=MODULE_NAME` | REQUIRED FLAGS | Name of the module to run. |
| `gcloud ai-platform local train` | `--distributed` | OPTIONAL FLAGS | Runs the provided code in distributed mode by providing cluster configurations as environment variables to subprocesses |
| `gcloud ai-platform local train` | `--evaluator-count=EVALUATOR_COUNT` | OPTIONAL FLAGS | Number of evaluators with which to run. |
| `gcloud ai-platform local train` | `--job-dir=JOB_DIR` | OPTIONAL FLAGS | Cloud Storage path or local\_directory in which to store training outputs and other data needed for training. |
| `gcloud ai-platform local train` | `--package-path=PACKAGE_PATH` | OPTIONAL FLAGS | Path to a Python package to build. |
| `gcloud ai-platform local train` | `--parameter-server-count=PARAMETER_SERVER_COUNT` | OPTIONAL FLAGS | Number of parameter servers with which to run. |
| `gcloud ai-platform local train` | `--start-port=START_PORT` | OPTIONAL FLAGS | Start of the range of ports reserved by the local cluster. Default: 27182. |
| `gcloud ai-platform local train` | `--worker-count=WORKER_COUNT` | OPTIONAL FLAGS | Number of workers with which to run. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 593.0.0 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-11-14); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-11-26) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Adapted from the official docs: the help of `gcloud ai-platform local predict` / `gcloud ai-platform local train` have no EXAMPLES in any release track on this page; this page adds a minimal example after each help text, built from the SYNOPSIS: the required positional arguments and flags only, with placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values); optional arguments are left out. These examples, like the help text, are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of this skill).
- About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of Google Cloud CLI 593.0.0 calls `apis.GetClientInstance('ml', 'v1')`, and the group docstring in `surface/ai_platform/__init__.py` is "Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and `endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301).
- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS. The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/ai-platform/local (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)

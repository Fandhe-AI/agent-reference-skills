---
source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/index.html
---

# aws sagemaker wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### endpoint-deleted

Wait until ValidationException is thrown when polling with `describe-endpoint`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeEndpoint)

#### Synopsis

```
  endpoint-deleted
--endpoint-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### endpoint-in-service

Wait until JMESPath query EndpointStatus returns InService when polling with `describe-endpoint`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeEndpoint)

#### Synopsis

```
  endpoint-in-service
--endpoint-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### image-created

Wait until JMESPath query ImageStatus returns CREATED when polling with `describe-image`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeImage)

#### Synopsis

```
  image-created
--image-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### image-deleted

Wait until ResourceNotFound is thrown when polling with `describe-image`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeImage)

#### Synopsis

```
  image-deleted
--image-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### image-updated

Wait until JMESPath query ImageStatus returns CREATED when polling with `describe-image`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeImage)

#### Synopsis

```
  image-updated
--image-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### image-version-created

Wait until JMESPath query ImageVersionStatus returns CREATED when polling with `describe-image-version`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeImageVersion)

#### Synopsis

```
  image-version-created
--image-name <value>
[--version <value>]
[--alias <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### image-version-deleted

Wait until ResourceNotFound is thrown when polling with `describe-image-version`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeImageVersion)

#### Synopsis

```
  image-version-deleted
--image-name <value>
[--version <value>]
[--alias <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### notebook-instance-deleted

Wait until ValidationException is thrown when polling with `describe-notebook-instance`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeNotebookInstance)

#### Synopsis

```
  notebook-instance-deleted
--notebook-instance-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### notebook-instance-in-service

Wait until JMESPath query NotebookInstanceStatus returns InService when polling with `describe-notebook-instance`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeNotebookInstance)

#### Synopsis

```
  notebook-instance-in-service
--notebook-instance-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### notebook-instance-stopped

Wait until JMESPath query NotebookInstanceStatus returns Stopped when polling with `describe-notebook-instance`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeNotebookInstance)

#### Synopsis

```
  notebook-instance-stopped
--notebook-instance-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### processing-job-completed-or-stopped

Wait until JMESPath query ProcessingJobStatus returns Completed when polling with `describe-processing-job`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeProcessingJob)

#### Synopsis

```
  processing-job-completed-or-stopped
--processing-job-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### training-job-completed-or-stopped

Wait until JMESPath query TrainingJobStatus returns Completed when polling with `describe-training-job`. It will poll every 120 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeTrainingJob)

#### Synopsis

```
  training-job-completed-or-stopped
--training-job-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### transform-job-completed-or-stopped

Wait until JMESPath query TransformJobStatus returns Completed when polling with `describe-transform-job`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sagemaker-2017-07-24/DescribeTransformJob)

#### Synopsis

```
  transform-job-completed-or-stopped
--transform-job-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

## Options / Props

### endpoint-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--endpoint-name` | string | yes | The name of the endpoint.<br>Constraints:<br>- min: `0`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}` |

### endpoint-in-service

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--endpoint-name` | string | yes | The name of the endpoint.<br>Constraints:<br>- min: `0`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}` |

### image-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--image-name` | string | yes | The name of the image to describe.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}` |

### image-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--image-name` | string | yes | The name of the image to describe.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}` |

### image-updated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--image-name` | string | yes | The name of the image to describe.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}` |

### image-version-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--image-name` | string | yes | The name of the image.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}` |
| `--version` | integer | no | The version of the image. If not specified, the latest version is described.<br>Constraints:<br>- min: `0` |
| `--alias` | string | no | The alias of the image version.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `(?!^[.-])^([a-zA-Z0-9-_.]+)` |

### image-version-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--image-name` | string | yes | The name of the image.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}` |
| `--version` | integer | no | The version of the image. If not specified, the latest version is described.<br>Constraints:<br>- min: `0` |
| `--alias` | string | no | The alias of the image version.<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `(?!^[.-])^([a-zA-Z0-9-_.]+)` |

### notebook-instance-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--notebook-instance-name` | string | yes | The name of the notebook instance that you want information about.<br>Constraints:<br>- min: `0`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9])*` |

### notebook-instance-in-service

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--notebook-instance-name` | string | yes | The name of the notebook instance that you want information about.<br>Constraints:<br>- min: `0`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9])*` |

### notebook-instance-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--notebook-instance-name` | string | yes | The name of the notebook instance that you want information about.<br>Constraints:<br>- min: `0`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9])*` |

### processing-job-completed-or-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--processing-job-name` | string | yes | The name of the processing job. The name must be unique within an Amazon Web Services Region in the Amazon Web Services account.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}` |

### training-job-completed-or-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--training-job-name` | string | yes | The name of the training job.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}` |

### transform-job-completed-or-stopped

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--transform-job-name` | string | yes | The name of the transform job that you want to view details of.<br>Constraints:<br>- min: `1`<br>- max: `63`<br>- pattern: `[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/endpoint-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/endpoint-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/endpoint-in-service.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/endpoint-in-service.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-updated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-updated.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-version-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-version-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-version-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/image-version-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/notebook-instance-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/notebook-instance-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/notebook-instance-in-service.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/notebook-instance-in-service.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/notebook-instance-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/notebook-instance-stopped.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/processing-job-completed-or-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/processing-job-completed-or-stopped.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/training-job-completed-or-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/training-job-completed-or-stopped.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/transform-job-completed-or-stopped.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sagemaker/wait/transform-job-completed-or-stopped.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/sagemaker/2017-07-24/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

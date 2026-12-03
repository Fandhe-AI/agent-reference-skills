---
source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/index.html
---

# aws transcribe wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### call-analytics-job-completed

Wait until JMESPath query CallAnalyticsJob.CallAnalyticsJobStatus returns COMPLETED when polling with `get-call-analytics-job`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transcribe-2017-10-26/GetCallAnalyticsJob)

#### Synopsis

```
  call-analytics-job-completed
--call-analytics-job-name <value>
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

### language-model-completed

Wait until JMESPath query LanguageModel.ModelStatus returns COMPLETED when polling with `describe-language-model`. It will poll every 120 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transcribe-2017-10-26/DescribeLanguageModel)

#### Synopsis

```
  language-model-completed
--model-name <value>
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

### medical-scribe-job-completed

Wait until JMESPath query MedicalScribeJob.MedicalScribeJobStatus returns COMPLETED when polling with `get-medical-scribe-job`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transcribe-2017-10-26/GetMedicalScribeJob)

#### Synopsis

```
  medical-scribe-job-completed
--medical-scribe-job-name <value>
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

### medical-transcription-job-completed

Wait until JMESPath query MedicalTranscriptionJob.TranscriptionJobStatus returns COMPLETED when polling with `get-medical-transcription-job`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transcribe-2017-10-26/GetMedicalTranscriptionJob)

#### Synopsis

```
  medical-transcription-job-completed
--medical-transcription-job-name <value>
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

### medical-vocabulary-ready

Wait until JMESPath query VocabularyState returns READY when polling with `get-medical-vocabulary`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transcribe-2017-10-26/GetMedicalVocabulary)

#### Synopsis

```
  medical-vocabulary-ready
--vocabulary-name <value>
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

### transcription-job-completed

Wait until JMESPath query TranscriptionJob.TranscriptionJobStatus returns COMPLETED when polling with `get-transcription-job`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transcribe-2017-10-26/GetTranscriptionJob)

#### Synopsis

```
  transcription-job-completed
--transcription-job-name <value>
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

### vocabulary-ready

Wait until JMESPath query VocabularyState returns READY when polling with `get-vocabulary`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/transcribe-2017-10-26/GetVocabulary)

#### Synopsis

```
  vocabulary-ready
--vocabulary-name <value>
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

### call-analytics-job-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--call-analytics-job-name` | string | yes | The name of the Call Analytics job you want information about. Job names are case sensitive.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `^[0-9a-zA-Z._-]+` |

### language-model-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--model-name` | string | yes | The name of the custom language model you want information about. Model names are case sensitive.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `^[0-9a-zA-Z._-]+` |

### medical-scribe-job-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--medical-scribe-job-name` | string | yes | The name of the Medical Scribe job you want information about. Job names are case sensitive.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `^[0-9a-zA-Z._-]+` |

### medical-transcription-job-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--medical-transcription-job-name` | string | yes | The name of the medical transcription job you want information about. Job names are case sensitive.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `^[0-9a-zA-Z._-]+` |

### medical-vocabulary-ready

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--vocabulary-name` | string | yes | The name of the custom medical vocabulary you want information about. Custom medical vocabulary names are case sensitive.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `^[0-9a-zA-Z._-]+` |

### transcription-job-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--transcription-job-name` | string | yes | The name of the transcription job you want information about. Job names are case sensitive.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `^[0-9a-zA-Z._-]+` |

### vocabulary-ready

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--vocabulary-name` | string | yes | The name of the custom vocabulary you want information about. Custom vocabulary names are case sensitive.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `^[0-9a-zA-Z._-]+` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/call-analytics-job-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/call-analytics-job-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/language-model-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/language-model-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/medical-scribe-job-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/medical-scribe-job-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/medical-transcription-job-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/medical-transcription-job-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/medical-vocabulary-ready.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/medical-vocabulary-ready.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/transcription-job-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/transcription-job-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/vocabulary-ready.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/transcribe/wait/vocabulary-ready.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/transcribe/2017-10-26/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

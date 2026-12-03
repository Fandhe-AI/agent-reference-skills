---
source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/index.html
---

# aws lexv2-models wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### bot-alias-available

Wait until a bot alias is available It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeBotAlias)

#### Synopsis

```
  bot-alias-available
--bot-alias-id <value>
--bot-id <value>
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

### bot-available

Wait until a bot is available It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeBot)

#### Synopsis

```
  bot-available
--bot-id <value>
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

### bot-export-completed

Wait until a bot has been exported It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeExport)

#### Synopsis

```
  bot-export-completed
--export-id <value>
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

### bot-import-completed

Wait until a bot has been imported It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeImport)

#### Synopsis

```
  bot-import-completed
--import-id <value>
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

### bot-locale-built

Wait until a bot locale is built It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeBotLocale)

#### Synopsis

```
  bot-locale-built
--bot-id <value>
--bot-version <value>
--locale-id <value>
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

### bot-locale-created

Wait unit a bot locale is created It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeBotLocale)

#### Synopsis

```
  bot-locale-created
--bot-id <value>
--bot-version <value>
--locale-id <value>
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

### bot-locale-express-testing-available

Wait until a bot locale build is ready for express testing It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeBotLocale)

#### Synopsis

```
  bot-locale-express-testing-available
--bot-id <value>
--bot-version <value>
--locale-id <value>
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

### bot-version-available

Wait until a bot version is available It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 35 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/models.lex.v2-2020-08-07/DescribeBotVersion)

#### Synopsis

```
  bot-version-available
--bot-id <value>
--bot-version <value>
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

### bot-alias-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bot-alias-id` | string | yes | The identifier of the bot alias to describe.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^(\bTSTALIASID\b\|[0-9a-zA-Z]+)$` |
| `--bot-id` | string | yes | The identifier of the bot associated with the bot alias to describe.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |

### bot-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bot-id` | string | yes | The unique identifier of the bot to describe.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |

### bot-export-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--export-id` | string | yes | The unique identifier of the export to describe.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |

### bot-import-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--import-id` | string | yes | The unique identifier of the import to describe.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |

### bot-locale-built

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bot-id` | string | yes | The identifier of the bot associated with the locale.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |
| `--bot-version` | string | yes | The version of the bot associated with the locale.<br>Constraints:<br>- min: `1`<br>- max: `5`<br>- pattern: `^(DRAFT\|[0-9]+)$` |
| `--locale-id` | string | yes | The unique identifier of the locale to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) . |

### bot-locale-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bot-id` | string | yes | The identifier of the bot associated with the locale.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |
| `--bot-version` | string | yes | The version of the bot associated with the locale.<br>Constraints:<br>- min: `1`<br>- max: `5`<br>- pattern: `^(DRAFT\|[0-9]+)$` |
| `--locale-id` | string | yes | The unique identifier of the locale to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) . |

### bot-locale-express-testing-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bot-id` | string | yes | The identifier of the bot associated with the locale.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |
| `--bot-version` | string | yes | The version of the bot associated with the locale.<br>Constraints:<br>- min: `1`<br>- max: `5`<br>- pattern: `^(DRAFT\|[0-9]+)$` |
| `--locale-id` | string | yes | The unique identifier of the locale to describe. The string must match one of the supported locales. For more information, see [Supported languages](https://docs.aws.amazon.com/lexv2/latest/dg/how-languages.html) . |

### bot-version-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--bot-id` | string | yes | The identifier of the bot containing the version to return metadata for.<br>Constraints:<br>- min: `10`<br>- max: `10`<br>- pattern: `^[0-9a-zA-Z]+$` |
| `--bot-version` | string | yes | The version of the bot to return metadata for.<br>Constraints:<br>- min: `1`<br>- max: `5`<br>- pattern: `^[0-9]+$` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-alias-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-alias-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-export-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-export-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-import-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-import-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-locale-built.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-locale-built.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-locale-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-locale-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-locale-express-testing-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-locale-express-testing-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-version-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/lexv2-models/wait/bot-version-available.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/lexv2-models/2020-08-07/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

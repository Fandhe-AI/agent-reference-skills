---
source: https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/index.html
---

# aws inspector2 wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### connector-connected

Wait until a connector reaches the CONNECTED health status, typically after CreateConnector or UpdateConnector + ConnectorEnabled. Caller MUST filter ListConnectors by the specific connector ARN so the matchers apply only to the target connector. Success when all returned items have health.connectorStatus == CONNECTED. Failure when any item is in health.connectorStatus == FAILED_TO_CONNECT or enablementStatus == FAILED_TO_ENABLE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/inspector2-2020-06-08/ListConnectors)

`connector-connected` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `items`

#### Synopsis

```
  connector-connected
[--filter-criteria <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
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

### connector-deleted

Wait until a connector is no longer returned by ListConnectors. Caller MUST filter ListConnectors by the specific connector ARN; success is reached when the filtered result returns zero items. Failure when the deletion terminally fails (FAILED_TO_DELETE). It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/inspector2-2020-06-08/ListConnectors)

`connector-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `items`

#### Synopsis

```
  connector-deleted
[--filter-criteria <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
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

### connector-enabled

Wait until a connector reaches the ENABLED state, whether after CreateConnector or UpdateConnector. Caller MUST filter ListConnectors by the specific connector ARN so the matchers apply only to the target connector. Success when all returned items have enablementStatus == ENABLED. Failure when any item is in FAILED_TO_ENABLE or FAILED_TO_UPDATE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/inspector2-2020-06-08/ListConnectors)

`connector-enabled` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `items`

#### Synopsis

```
  connector-enabled
[--filter-criteria <value>]
[--starting-token <value>]
[--page-size <value>]
[--max-items <value>]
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

### connector-connected

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filter-criteria` | structure | no | The filter criteria to apply to the list of connectors.<br>connectorArns -> (list)<br>&nbsp;&nbsp;Filter by connector ARNs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `25`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by connector ARN.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the connector ARN filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The connector ARN value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `256`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- pattern: `arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)`<br>accounts -> (list)<br>&nbsp;&nbsp;Filter by Amazon Web Services account IDs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;- max: `10`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;An object that describes the details of a string filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The operator to use when comparing values in the filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `PREFIX`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `NOT_EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The value to filter on.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `1024`<br>awsConfigConnectorArns -> (list)<br>&nbsp;&nbsp;Filter by Amazon Web Services Config connector ARNs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by the ARN of the associated Amazon Web Services Config connector.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the Amazon Web Services Config connector ARN filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The Amazon Web Services Config connector ARN value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `512`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- pattern: `arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)`<br>connectorType -> (list)<br>&nbsp;&nbsp;Filter by connector type.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by connector type.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the connector type filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The connector type value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `CUSTOMER_MANAGED`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `SERVICE_LINKED`<br>provider -> (list)<br>&nbsp;&nbsp;Filter by cloud provider.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by cloud provider.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the provider filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The cloud provider value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `AZURE`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `GCP`<br>Shorthand Syntax:<br>`connectorArns=[{comparison=string,value=string},{comparison=string,value=string}],accounts=[{comparison=string,value=string},{comparison=string,value=string}],awsConfigConnectorArns=[{comparison=string,value=string},{comparison=string,value=string}],connectorType=[{comparison=string,value=string},{comparison=string,value=string}],provider=[{comparison=string,value=string},{comparison=string,value=string}]`<br>JSON Syntax:<br>`{ "connectorArns": [ { "comparison": "EQUALS", "value": "string" } ... ], "accounts": [ { "comparison": "EQUALS"\|"PREFIX"\|"NOT_EQUALS", "value": "string" } ... ], "awsConfigConnectorArns": [ { "comparison": "EQUALS", "value": "string" } ... ], "connectorType": [ { "comparison": "EQUALS", "value": "CUSTOMER_MANAGED"\|"SERVICE_LINKED" } ... ], "provider": [ { "comparison": "EQUALS", "value": "AZURE"\|"GCP" } ... ] }` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### connector-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filter-criteria` | structure | no | The filter criteria to apply to the list of connectors.<br>connectorArns -> (list)<br>&nbsp;&nbsp;Filter by connector ARNs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `25`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by connector ARN.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the connector ARN filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The connector ARN value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `256`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- pattern: `arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)`<br>accounts -> (list)<br>&nbsp;&nbsp;Filter by Amazon Web Services account IDs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;- max: `10`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;An object that describes the details of a string filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The operator to use when comparing values in the filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `PREFIX`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `NOT_EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The value to filter on.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `1024`<br>awsConfigConnectorArns -> (list)<br>&nbsp;&nbsp;Filter by Amazon Web Services Config connector ARNs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by the ARN of the associated Amazon Web Services Config connector.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the Amazon Web Services Config connector ARN filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The Amazon Web Services Config connector ARN value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `512`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- pattern: `arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)`<br>connectorType -> (list)<br>&nbsp;&nbsp;Filter by connector type.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by connector type.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the connector type filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The connector type value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `CUSTOMER_MANAGED`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `SERVICE_LINKED`<br>provider -> (list)<br>&nbsp;&nbsp;Filter by cloud provider.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by cloud provider.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the provider filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The cloud provider value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `AZURE`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `GCP`<br>Shorthand Syntax:<br>`connectorArns=[{comparison=string,value=string},{comparison=string,value=string}],accounts=[{comparison=string,value=string},{comparison=string,value=string}],awsConfigConnectorArns=[{comparison=string,value=string},{comparison=string,value=string}],connectorType=[{comparison=string,value=string},{comparison=string,value=string}],provider=[{comparison=string,value=string},{comparison=string,value=string}]`<br>JSON Syntax:<br>`{ "connectorArns": [ { "comparison": "EQUALS", "value": "string" } ... ], "accounts": [ { "comparison": "EQUALS"\|"PREFIX"\|"NOT_EQUALS", "value": "string" } ... ], "awsConfigConnectorArns": [ { "comparison": "EQUALS", "value": "string" } ... ], "connectorType": [ { "comparison": "EQUALS", "value": "CUSTOMER_MANAGED"\|"SERVICE_LINKED" } ... ], "provider": [ { "comparison": "EQUALS", "value": "AZURE"\|"GCP" } ... ] }` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### connector-enabled

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filter-criteria` | structure | no | The filter criteria to apply to the list of connectors.<br>connectorArns -> (list)<br>&nbsp;&nbsp;Filter by connector ARNs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `25`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by connector ARN.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the connector ARN filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The connector ARN value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `256`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- pattern: `arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)`<br>accounts -> (list)<br>&nbsp;&nbsp;Filter by Amazon Web Services account IDs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;- max: `10`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;An object that describes the details of a string filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The operator to use when comparing values in the filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `PREFIX`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `NOT_EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The value to filter on.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `1024`<br>awsConfigConnectorArns -> (list)<br>&nbsp;&nbsp;Filter by Amazon Web Services Config connector ARNs.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by the ARN of the associated Amazon Web Services Config connector.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the Amazon Web Services Config connector ARN filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The Amazon Web Services Config connector ARN value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- max: `512`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- pattern: `arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)`<br>connectorType -> (list)<br>&nbsp;&nbsp;Filter by connector type.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by connector type.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the connector type filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The connector type value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `CUSTOMER_MANAGED`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `SERVICE_LINKED`<br>provider -> (list)<br>&nbsp;&nbsp;Filter by cloud provider.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `0`<br>&nbsp;&nbsp;- max: `1`<br>&nbsp;&nbsp;(structure)<br>&nbsp;&nbsp;&nbsp;&nbsp;A filter that matches connectors by cloud provider.<br>&nbsp;&nbsp;&nbsp;&nbsp;comparison -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The comparison operator for the provider filter.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `EQUALS`<br>&nbsp;&nbsp;&nbsp;&nbsp;value -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;The cloud provider value to filter by.<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `AZURE`<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;- `GCP`<br>Shorthand Syntax:<br>`connectorArns=[{comparison=string,value=string},{comparison=string,value=string}],accounts=[{comparison=string,value=string},{comparison=string,value=string}],awsConfigConnectorArns=[{comparison=string,value=string},{comparison=string,value=string}],connectorType=[{comparison=string,value=string},{comparison=string,value=string}],provider=[{comparison=string,value=string},{comparison=string,value=string}]`<br>JSON Syntax:<br>`{ "connectorArns": [ { "comparison": "EQUALS", "value": "string" } ... ], "accounts": [ { "comparison": "EQUALS"\|"PREFIX"\|"NOT_EQUALS", "value": "string" } ... ], "awsConfigConnectorArns": [ { "comparison": "EQUALS", "value": "string" } ... ], "connectorType": [ { "comparison": "EQUALS", "value": "CUSTOMER_MANAGED"\|"SERVICE_LINKED" } ... ], "provider": [ { "comparison": "EQUALS", "value": "AZURE"\|"GCP" } ... ] }` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/connector-connected.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/connector-connected.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/connector-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/connector-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/connector-enabled.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/inspector2/wait/connector-enabled.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/inspector2/2020-06-08/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

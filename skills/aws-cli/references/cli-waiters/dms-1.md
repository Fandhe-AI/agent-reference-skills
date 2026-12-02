---
source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/index.html
---

# aws dms wait (part 1 of 2)

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### endpoint-deleted

Wait until testing endpoint is deleted. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeEndpoints)

`endpoint-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Endpoints`

#### Synopsis

```
  endpoint-deleted
[--filters <value>]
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

### extension-pack-associated

Wait until DMS extension pack is associated. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeExtensionPackAssociations)

#### Synopsis

```
  extension-pack-associated
--migration-project-identifier <value>
[--filters <value>]
[--marker <value>]
[--max-records <value>]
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

### metadata-model-assessed

Wait until DMS metadata model is assessed. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 360 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelAssessments)

#### Synopsis

```
  metadata-model-assessed
--migration-project-identifier <value>
[--filters <value>]
[--marker <value>]
[--max-records <value>]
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

### metadata-model-conversion-cancelled

Wait until DMS metadata model conversion is cancelled. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelConversions)

#### Synopsis

```
  metadata-model-conversion-cancelled
--migration-project-identifier <value>
[--filters <value>]
[--marker <value>]
[--max-records <value>]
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

### metadata-model-converted

Wait until DMS metadata model is converted. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 240 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelConversions)

#### Synopsis

```
  metadata-model-converted
--migration-project-identifier <value>
[--filters <value>]
[--marker <value>]
[--max-records <value>]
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

### metadata-model-created

Wait until DMS metadata model is created. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelCreations)

`metadata-model-created` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Requests`

#### Synopsis

```
  metadata-model-created
[--filters <value>]
--migration-project-identifier <value>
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

### metadata-model-creation-cancelled

Wait until DMS metadata model creation is cancelled. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 180 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelCreations)

`metadata-model-creation-cancelled` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Requests`

#### Synopsis

```
  metadata-model-creation-cancelled
[--filters <value>]
--migration-project-identifier <value>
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

### metadata-model-exported-as-script

Wait until DMS metadata model is exported as script. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 90 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelExportsAsScript)

#### Synopsis

```
  metadata-model-exported-as-script
--migration-project-identifier <value>
[--filters <value>]
[--marker <value>]
[--max-records <value>]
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

### metadata-model-exported-to-target

Wait until DMS metadata model is exported to target. It will poll every 20 seconds until a successful state has been reached. This will exit with a return code of 255 after 90 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelExportsToTarget)

#### Synopsis

```
  metadata-model-exported-to-target
--migration-project-identifier <value>
[--filters <value>]
[--marker <value>]
[--max-records <value>]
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

### metadata-model-imported

Wait until DMS metadata model is imported. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeMetadataModelImports)

#### Synopsis

```
  metadata-model-imported
--migration-project-identifier <value>
[--filters <value>]
[--marker <value>]
[--max-records <value>]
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

### replication-instance-available

Wait until DMS replication instance is available. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeReplicationInstances)

`replication-instance-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `ReplicationInstances`

#### Synopsis

```
  replication-instance-available
[--filters <value>]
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

### replication-instance-deleted

Wait until DMS replication instance is deleted. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeReplicationInstances)

`replication-instance-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `ReplicationInstances`

#### Synopsis

```
  replication-instance-deleted
[--filters <value>]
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

### replication-task-deleted

Wait until DMS replication task is deleted. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/dms-2016-01-01/DescribeReplicationTasks)

`replication-task-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `ReplicationTasks`

#### Synopsis

```
  replication-task-deleted
[--filters <value>]
[--without-settings | --no-without-settings]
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

### endpoint-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | Filters applied to the endpoints.<br>Valid filter names: endpoint-arn \| endpoint-type \| endpoint-id \| engine-name<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### extension-pack-associated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--filters` | list | no | The filters to apply to the extension pack installation requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--marker` | string | no | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` .<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `--max-records` | integer | no | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

### metadata-model-assessed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--filters` | list | no | The filters to apply to the metadata model assessment requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--marker` | string | no | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` .<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `--max-records` | integer | no | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

### metadata-model-conversion-cancelled

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--filters` | list | no | The filters to apply to the metadata model conversion requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` , `CANCELING` , `CANCELED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--marker` | string | no | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` .<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `--max-records` | integer | no | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

### metadata-model-converted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--filters` | list | no | The filters to apply to the metadata model conversion requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` , `CANCELING` , `CANCELED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--marker` | string | no | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` .<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `--max-records` | integer | no | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

### metadata-model-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | The filters to apply to the metadata model creation requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` , `CANCELING` , `CANCELED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### metadata-model-creation-cancelled

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | The filters to apply to the metadata model creation requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` , `CANCELING` , `CANCELED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### metadata-model-exported-as-script

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--filters` | list | no | The filters to apply to the metadata model export requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--marker` | string | no | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` .<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `--max-records` | integer | no | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

### metadata-model-exported-to-target

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--filters` | list | no | The filters to apply to the metadata model export requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--marker` | string | no | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` .<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `--max-records` | integer | no | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

### metadata-model-imported

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--migration-project-identifier` | string | yes | The migration project name or Amazon Resource Name (ARN).<br>Constraints:<br>- max: `255` |
| `--filters` | list | no | The filters to apply to the metadata model import requests.<br>The following filter names are supported:<br>- `request-id` – The request identifier.<br>- `status` – The request status. Valid values: `RECEIVED` , `IN_PROGRESS` , `SUCCESS` , `FAILED` .<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--marker` | string | no | Specifies the unique pagination token that makes it possible to display the next page of results. If this parameter is specified, the response includes only records beyond the marker, up to the value specified by `MaxRecords` .<br>If `Marker` is returned by a previous response, there are more results available. The value of `Marker` is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token and keeping all other arguments unchanged. |
| `--max-records` | integer | no | The maximum number of records to include in the response. If more records exist than the specified `MaxRecords` value, DMS includes a pagination token in the response so that you can retrieve the remaining results. |

### replication-instance-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | Filters applied to replication instances.<br>Valid filter names: replication-instance-arn \| replication-instance-id \| replication-instance-class \| engine-version<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### replication-instance-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | Filters applied to replication instances.<br>Valid filter names: replication-instance-arn \| replication-instance-id \| replication-instance-class \| engine-version<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### replication-task-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--filters` | list | no | Filters applied to replication tasks.<br>Valid filter names: replication-task-arn \| replication-task-id \| migration-type \| endpoint-arn \| replication-instance-arn<br>(structure)<br>&nbsp;&nbsp;Identifies the name and value of a filter object. This filter is used to limit the number and type of DMS objects that are returned for a particular `Describe*` call or similar operation. Filters are used as an optional parameter for certain API operations.<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter as specified for a `Describe*` or similar operation.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The filter value, which can specify one or more values used to narrow the returned results.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--without-settings` \| `--no-without-settings` | boolean | no | An option to set to avoid returning information about settings. Use this to reduce overhead when setting information is too large. To use this option, choose `true` ; otherwise, choose `false` (the default). |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/endpoint-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/endpoint-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/extension-pack-associated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/extension-pack-associated.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-assessed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-assessed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-conversion-cancelled.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-conversion-cancelled.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-converted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-converted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-creation-cancelled.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-creation-cancelled.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-exported-as-script.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-exported-as-script.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-exported-to-target.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-exported-to-target.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-imported.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/metadata-model-imported.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-instance-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-instance-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-instance-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-instance-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/dms/wait/replication-task-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/dms/2016-01-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

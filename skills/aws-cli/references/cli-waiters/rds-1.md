---
source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/index.html
---

# aws rds wait (part 1 of 2)

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### db-cluster-available

Wait until JMESPath query DBClusters[].Status returns available for all elements when polling with `describe-db-clusters`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBClusters)

`db-cluster-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBClusters`

#### Synopsis

```
  db-cluster-available
[--db-cluster-identifier <value>]
[--filters <value>]
[--include-shared | --no-include-shared]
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

### db-cluster-deleted

Wait until JMESPath query length(DBClusters) == 0 returns True when polling with `describe-db-clusters`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBClusters)

`db-cluster-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBClusters`

#### Synopsis

```
  db-cluster-deleted
[--db-cluster-identifier <value>]
[--filters <value>]
[--include-shared | --no-include-shared]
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

### db-cluster-snapshot-available

Wait until JMESPath query DBClusterSnapshots[].Status returns available for all elements when polling with `describe-db-cluster-snapshots`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBClusterSnapshots)

`db-cluster-snapshot-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBClusterSnapshots`

#### Synopsis

```
  db-cluster-snapshot-available
[--db-cluster-identifier <value>]
[--db-cluster-snapshot-identifier <value>]
[--snapshot-type <value>]
[--filters <value>]
[--include-shared | --no-include-shared]
[--include-public | --no-include-public]
[--db-cluster-resource-id <value>]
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

### db-cluster-snapshot-deleted

Wait until JMESPath query length(DBClusterSnapshots) == 0 returns True when polling with `describe-db-cluster-snapshots`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBClusterSnapshots)

`db-cluster-snapshot-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBClusterSnapshots`

#### Synopsis

```
  db-cluster-snapshot-deleted
[--db-cluster-identifier <value>]
[--db-cluster-snapshot-identifier <value>]
[--snapshot-type <value>]
[--filters <value>]
[--include-shared | --no-include-shared]
[--include-public | --no-include-public]
[--db-cluster-resource-id <value>]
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

### db-instance-available

Wait until JMESPath query DBInstances[].DBInstanceStatus returns available for all elements when polling with `describe-db-instances`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBInstances)

`db-instance-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBInstances`

#### Synopsis

```
  db-instance-available
[--db-instance-identifier <value>]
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

### db-instance-deleted

Wait until JMESPath query length(DBInstances) == 0 returns True when polling with `describe-db-instances`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBInstances)

`db-instance-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBInstances`

#### Synopsis

```
  db-instance-deleted
[--db-instance-identifier <value>]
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

### db-snapshot-available

Wait until JMESPath query DBSnapshots[].Status returns available for all elements when polling with `describe-db-snapshots`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBSnapshots)

`db-snapshot-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBSnapshots`

#### Synopsis

```
  db-snapshot-available
[--db-instance-identifier <value>]
[--db-snapshot-identifier <value>]
[--snapshot-type <value>]
[--filters <value>]
[--include-shared | --no-include-shared]
[--include-public | --no-include-public]
[--dbi-resource-id <value>]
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

### db-snapshot-completed

Wait until DBSnapshotNotFound is thrown when polling with `describe-db-snapshots`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBSnapshots)

`db-snapshot-completed` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBSnapshots`

#### Synopsis

```
  db-snapshot-completed
[--db-instance-identifier <value>]
[--db-snapshot-identifier <value>]
[--snapshot-type <value>]
[--filters <value>]
[--include-shared | --no-include-shared]
[--include-public | --no-include-public]
[--dbi-resource-id <value>]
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

### db-snapshot-deleted

Wait until JMESPath query length(DBSnapshots) == 0 returns True when polling with `describe-db-snapshots`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDBSnapshots)

`db-snapshot-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DBSnapshots`

#### Synopsis

```
  db-snapshot-deleted
[--db-instance-identifier <value>]
[--db-snapshot-identifier <value>]
[--snapshot-type <value>]
[--filters <value>]
[--include-shared | --no-include-shared]
[--include-public | --no-include-public]
[--dbi-resource-id <value>]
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

### db-cluster-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-cluster-identifier` | string | no | The user-supplied DB cluster identifier or the Amazon Resource Name (ARN) of the DB cluster. If this parameter is specified, information for only the specific DB cluster is returned. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match an existing DB cluster identifier. |
| `--filters` | list | no | A filter that specifies one or more DB clusters to describe.<br>Supported Filters:<br>- `clone-group-id` - Accepts clone group identifiers. The results list only includes information about the DB clusters associated with these clone groups.<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the DB clusters identified by these ARNs.<br>- `db-cluster-resource-id` - Accepts DB cluster resource identifiers. The results list will only include information about the DB clusters identified by these DB cluster resource identifiers.<br>- `domain` - Accepts Active Directory directory IDs. The results list only includes information about the DB clusters associated with these domains.<br>- `engine` - Accepts engine names. The results list only includes information about the DB clusters for these engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--include-shared` \| `--no-include-shared` | boolean | no | Specifies whether the output includes information about clusters shared from other Amazon Web Services accounts. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-cluster-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-cluster-identifier` | string | no | The user-supplied DB cluster identifier or the Amazon Resource Name (ARN) of the DB cluster. If this parameter is specified, information for only the specific DB cluster is returned. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match an existing DB cluster identifier. |
| `--filters` | list | no | A filter that specifies one or more DB clusters to describe.<br>Supported Filters:<br>- `clone-group-id` - Accepts clone group identifiers. The results list only includes information about the DB clusters associated with these clone groups.<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the DB clusters identified by these ARNs.<br>- `db-cluster-resource-id` - Accepts DB cluster resource identifiers. The results list will only include information about the DB clusters identified by these DB cluster resource identifiers.<br>- `domain` - Accepts Active Directory directory IDs. The results list only includes information about the DB clusters associated with these domains.<br>- `engine` - Accepts engine names. The results list only includes information about the DB clusters for these engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--include-shared` \| `--no-include-shared` | boolean | no | Specifies whether the output includes information about clusters shared from other Amazon Web Services accounts. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-cluster-snapshot-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-cluster-identifier` | string | no | The ID of the DB cluster to retrieve the list of DB cluster snapshots for. This parameter can’t be used in conjunction with the `DBClusterSnapshotIdentifier` parameter. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBCluster. |
| `--db-cluster-snapshot-identifier` | string | no | A specific DB cluster snapshot identifier to describe. This parameter can’t be used in conjunction with the `DBClusterIdentifier` parameter. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBClusterSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `--snapshot-type` | string | no | The type of DB cluster snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB cluster snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` - Return all DB cluster snapshots that have been taken by my Amazon Web Services account.<br>- `shared` - Return all manual DB cluster snapshots that have been shared to my Amazon Web Services account.<br>- `public` - Return all DB cluster snapshots that have been marked as public.<br>If you don’t specify a `SnapshotType` value, then both automated and manual DB cluster snapshots are returned. You can include shared DB cluster snapshots with these results by enabling the `IncludeShared` parameter. You can include public DB cluster snapshots with these results by enabling the `IncludePublic` parameter.<br>The `IncludeShared` and `IncludePublic` parameters don’t apply for `SnapshotType` values of `manual` or `automated` . The `IncludePublic` parameter doesn’t apply when `SnapshotType` is set to `shared` . The `IncludeShared` parameter doesn’t apply when `SnapshotType` is set to `public` . |
| `--filters` | list | no | A filter that specifies one or more DB cluster snapshots to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs).<br>- `db-cluster-snapshot-id` - Accepts DB cluster snapshot identifiers.<br>- `snapshot-type` - Accepts types of DB cluster snapshots.<br>- `engine` - Accepts names of database engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--include-shared` \| `--no-include-shared` | boolean | no | Specifies whether to include shared manual DB cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore. By default, these snapshots are not included.<br>You can give an Amazon Web Services account permission to restore a manual DB cluster snapshot from another Amazon Web Services account by the `ModifyDBClusterSnapshotAttribute` API action. |
| `--include-public` \| `--no-include-public` | boolean | no | Specifies whether to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon Web Services account. By default, the public snapshots are not included.<br>You can share a manual DB cluster snapshot as public by using the  ModifyDBClusterSnapshotAttribute API action. |
| `--db-cluster-resource-id` | string | no | A specific DB cluster resource ID to describe. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-cluster-snapshot-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-cluster-identifier` | string | no | The ID of the DB cluster to retrieve the list of DB cluster snapshots for. This parameter can’t be used in conjunction with the `DBClusterSnapshotIdentifier` parameter. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBCluster. |
| `--db-cluster-snapshot-identifier` | string | no | A specific DB cluster snapshot identifier to describe. This parameter can’t be used in conjunction with the `DBClusterIdentifier` parameter. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBClusterSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `--snapshot-type` | string | no | The type of DB cluster snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB cluster snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` - Return all DB cluster snapshots that have been taken by my Amazon Web Services account.<br>- `shared` - Return all manual DB cluster snapshots that have been shared to my Amazon Web Services account.<br>- `public` - Return all DB cluster snapshots that have been marked as public.<br>If you don’t specify a `SnapshotType` value, then both automated and manual DB cluster snapshots are returned. You can include shared DB cluster snapshots with these results by enabling the `IncludeShared` parameter. You can include public DB cluster snapshots with these results by enabling the `IncludePublic` parameter.<br>The `IncludeShared` and `IncludePublic` parameters don’t apply for `SnapshotType` values of `manual` or `automated` . The `IncludePublic` parameter doesn’t apply when `SnapshotType` is set to `shared` . The `IncludeShared` parameter doesn’t apply when `SnapshotType` is set to `public` . |
| `--filters` | list | no | A filter that specifies one or more DB cluster snapshots to describe.<br>Supported filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs).<br>- `db-cluster-snapshot-id` - Accepts DB cluster snapshot identifiers.<br>- `snapshot-type` - Accepts types of DB cluster snapshots.<br>- `engine` - Accepts names of database engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--include-shared` \| `--no-include-shared` | boolean | no | Specifies whether to include shared manual DB cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore. By default, these snapshots are not included.<br>You can give an Amazon Web Services account permission to restore a manual DB cluster snapshot from another Amazon Web Services account by the `ModifyDBClusterSnapshotAttribute` API action. |
| `--include-public` \| `--no-include-public` | boolean | no | Specifies whether to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon Web Services account. By default, the public snapshots are not included.<br>You can share a manual DB cluster snapshot as public by using the  ModifyDBClusterSnapshotAttribute API action. |
| `--db-cluster-resource-id` | string | no | A specific DB cluster resource ID to describe. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-instance-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The user-supplied instance identifier or the Amazon Resource Name (ARN) of the DB instance. If this parameter is specified, information from only the specific DB instance is returned. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DB instance. |
| `--filters` | list | no | A filter that specifies one or more DB instances to describe.<br>Supported Filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the DB instances associated with the DB clusters identified by these ARNs.<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs). The results list only includes information about the DB instances identified by these ARNs.<br>- `dbi-resource-id` - Accepts DB instance resource identifiers. The results list only includes information about the DB instances identified by these DB instance resource identifiers.<br>- `domain` - Accepts Active Directory directory IDs. The results list only includes information about the DB instances associated with these domains.<br>- `engine` - Accepts engine names. The results list only includes information about the DB instances for these engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-instance-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The user-supplied instance identifier or the Amazon Resource Name (ARN) of the DB instance. If this parameter is specified, information from only the specific DB instance is returned. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DB instance. |
| `--filters` | list | no | A filter that specifies one or more DB instances to describe.<br>Supported Filters:<br>- `db-cluster-id` - Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the DB instances associated with the DB clusters identified by these ARNs.<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs). The results list only includes information about the DB instances identified by these ARNs.<br>- `dbi-resource-id` - Accepts DB instance resource identifiers. The results list only includes information about the DB instances identified by these DB instance resource identifiers.<br>- `domain` - Accepts Active Directory directory IDs. The results list only includes information about the DB instances associated with these domains.<br>- `engine` - Accepts engine names. The results list only includes information about the DB instances for these engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-snapshot-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The ID of the DB instance to retrieve the list of DB snapshots for. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBInstance. |
| `--db-snapshot-identifier` | string | no | A specific DB snapshot identifier to describe. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `--snapshot-type` | string | no | The type of snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` - Return all DB snapshots that have been taken by my Amazon Web Services account.<br>- `shared` - Return all manual DB snapshots that have been shared to my Amazon Web Services account.<br>- `public` - Return all DB snapshots that have been marked as public.<br>- `awsbackup` - Return the DB snapshots managed by the Amazon Web Services Backup service. For information about Amazon Web Services Backup, see the [*Amazon Web Services Backup Developer Guide.*](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html)   The `awsbackup` type does not apply to Aurora.<br>If you don’t specify a `SnapshotType` value, then both automated and manual snapshots are returned. Shared and public DB snapshots are not included in the returned results by default. You can include shared snapshots with these results by enabling the `IncludeShared` parameter. You can include public snapshots with these results by enabling the `IncludePublic` parameter.<br>The `IncludeShared` and `IncludePublic` parameters don’t apply for `SnapshotType` values of `manual` or `automated` . The `IncludePublic` parameter doesn’t apply when `SnapshotType` is set to `shared` . The `IncludeShared` parameter doesn’t apply when `SnapshotType` is set to `public` . |
| `--filters` | list | no | A filter that specifies one or more DB snapshots to describe.<br>Supported filters:<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs).<br>- `db-snapshot-id` - Accepts DB snapshot identifiers.<br>- `dbi-resource-id` - Accepts identifiers of source DB instances.<br>- `snapshot-type` - Accepts types of DB snapshots.<br>- `engine` - Accepts names of database engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--include-shared` \| `--no-include-shared` | boolean | no | Specifies whether to include shared manual DB cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore. By default, these snapshots are not included.<br>You can give an Amazon Web Services account permission to restore a manual DB snapshot from another Amazon Web Services account by using the `ModifyDBSnapshotAttribute` API action.<br>This setting doesn’t apply to RDS Custom. |
| `--include-public` \| `--no-include-public` | boolean | no | Specifies whether to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon Web Services account. By default, the public snapshots are not included.<br>You can share a manual DB snapshot as public by using the  ModifyDBSnapshotAttribute API.<br>This setting doesn’t apply to RDS Custom. |
| `--dbi-resource-id` | string | no | A specific DB resource ID to describe. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-snapshot-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The ID of the DB instance to retrieve the list of DB snapshots for. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBInstance. |
| `--db-snapshot-identifier` | string | no | A specific DB snapshot identifier to describe. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `--snapshot-type` | string | no | The type of snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` - Return all DB snapshots that have been taken by my Amazon Web Services account.<br>- `shared` - Return all manual DB snapshots that have been shared to my Amazon Web Services account.<br>- `public` - Return all DB snapshots that have been marked as public.<br>- `awsbackup` - Return the DB snapshots managed by the Amazon Web Services Backup service. For information about Amazon Web Services Backup, see the [*Amazon Web Services Backup Developer Guide.*](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html)   The `awsbackup` type does not apply to Aurora.<br>If you don’t specify a `SnapshotType` value, then both automated and manual snapshots are returned. Shared and public DB snapshots are not included in the returned results by default. You can include shared snapshots with these results by enabling the `IncludeShared` parameter. You can include public snapshots with these results by enabling the `IncludePublic` parameter.<br>The `IncludeShared` and `IncludePublic` parameters don’t apply for `SnapshotType` values of `manual` or `automated` . The `IncludePublic` parameter doesn’t apply when `SnapshotType` is set to `shared` . The `IncludeShared` parameter doesn’t apply when `SnapshotType` is set to `public` . |
| `--filters` | list | no | A filter that specifies one or more DB snapshots to describe.<br>Supported filters:<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs).<br>- `db-snapshot-id` - Accepts DB snapshot identifiers.<br>- `dbi-resource-id` - Accepts identifiers of source DB instances.<br>- `snapshot-type` - Accepts types of DB snapshots.<br>- `engine` - Accepts names of database engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--include-shared` \| `--no-include-shared` | boolean | no | Specifies whether to include shared manual DB cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore. By default, these snapshots are not included.<br>You can give an Amazon Web Services account permission to restore a manual DB snapshot from another Amazon Web Services account by using the `ModifyDBSnapshotAttribute` API action.<br>This setting doesn’t apply to RDS Custom. |
| `--include-public` \| `--no-include-public` | boolean | no | Specifies whether to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon Web Services account. By default, the public snapshots are not included.<br>You can share a manual DB snapshot as public by using the  ModifyDBSnapshotAttribute API.<br>This setting doesn’t apply to RDS Custom. |
| `--dbi-resource-id` | string | no | A specific DB resource ID to describe. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### db-snapshot-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The ID of the DB instance to retrieve the list of DB snapshots for. This parameter isn’t case-sensitive.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBInstance. |
| `--db-snapshot-identifier` | string | no | A specific DB snapshot identifier to describe. This value is stored as a lowercase string.<br>Constraints:<br>- If supplied, must match the identifier of an existing DBSnapshot.<br>- If this identifier is for an automated snapshot, the `SnapshotType` parameter must also be specified. |
| `--snapshot-type` | string | no | The type of snapshots to be returned. You can specify one of the following values:<br>- `automated` - Return all DB snapshots that have been automatically taken by Amazon RDS for my Amazon Web Services account.<br>- `manual` - Return all DB snapshots that have been taken by my Amazon Web Services account.<br>- `shared` - Return all manual DB snapshots that have been shared to my Amazon Web Services account.<br>- `public` - Return all DB snapshots that have been marked as public.<br>- `awsbackup` - Return the DB snapshots managed by the Amazon Web Services Backup service. For information about Amazon Web Services Backup, see the [*Amazon Web Services Backup Developer Guide.*](https://docs.aws.amazon.com/aws-backup/latest/devguide/whatisbackup.html)   The `awsbackup` type does not apply to Aurora.<br>If you don’t specify a `SnapshotType` value, then both automated and manual snapshots are returned. Shared and public DB snapshots are not included in the returned results by default. You can include shared snapshots with these results by enabling the `IncludeShared` parameter. You can include public snapshots with these results by enabling the `IncludePublic` parameter.<br>The `IncludeShared` and `IncludePublic` parameters don’t apply for `SnapshotType` values of `manual` or `automated` . The `IncludePublic` parameter doesn’t apply when `SnapshotType` is set to `shared` . The `IncludeShared` parameter doesn’t apply when `SnapshotType` is set to `public` . |
| `--filters` | list | no | A filter that specifies one or more DB snapshots to describe.<br>Supported filters:<br>- `db-instance-id` - Accepts DB instance identifiers and DB instance Amazon Resource Names (ARNs).<br>- `db-snapshot-id` - Accepts DB snapshot identifiers.<br>- `dbi-resource-id` - Accepts identifiers of source DB instances.<br>- `snapshot-type` - Accepts types of DB snapshots.<br>- `engine` - Accepts names of database engines.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--include-shared` \| `--no-include-shared` | boolean | no | Specifies whether to include shared manual DB cluster snapshots from other Amazon Web Services accounts that this Amazon Web Services account has been given permission to copy or restore. By default, these snapshots are not included.<br>You can give an Amazon Web Services account permission to restore a manual DB snapshot from another Amazon Web Services account by using the `ModifyDBSnapshotAttribute` API action.<br>This setting doesn’t apply to RDS Custom. |
| `--include-public` \| `--no-include-public` | boolean | no | Specifies whether to include manual DB cluster snapshots that are public and can be copied or restored by any Amazon Web Services account. By default, the public snapshots are not included.<br>You can share a manual DB snapshot as public by using the  ModifyDBSnapshotAttribute API.<br>This setting doesn’t apply to RDS Custom. |
| `--dbi-resource-id` | string | no | A specific DB resource ID to describe. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-snapshot-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-snapshot-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-snapshot-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-cluster-snapshot-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-instance-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-instance-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-instance-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-instance-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-snapshot-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-snapshot-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-snapshot-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-snapshot-completed.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-snapshot-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/db-snapshot-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/rds/2014-10-31/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.
- Corrected from the official docs: 3 reStructuredText link(s) that the Markdown twin renders with the `.html` extension outside the link target are written as Markdown links to the `.html` page.

## Related

- [cli-waiters](./README.md)

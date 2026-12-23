---
source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/index.html
---

# aws rds wait (part 2 of 2)

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### branch-available

Wait until JMESPath query Branches[].Status returns available for all elements when polling with `describe-branches`. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeBranches)

`branch-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Branches`

#### Synopsis

```
  branch-available
[--branch-name <value>]
[--db-cluster-identifier <value>]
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

### branch-deleted

Wait until JMESPath query length(Branches) == 0 returns True when polling with `describe-branches`. It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeBranches)

`branch-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Branches`

#### Synopsis

```
  branch-deleted
[--branch-name <value>]
[--db-cluster-identifier <value>]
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

### data-group-active

Wait until JMESPath query DataGroups[].Status returns active for all elements when polling with `describe-data-groups`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDataGroups)

`data-group-active` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DataGroups`

#### Synopsis

```
  data-group-active
[--data-group-identifier <value>]
[--db-cluster-identifier <value>]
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

### data-group-deleted

Wait until JMESPath query length(DataGroups) == 0 returns True when polling with `describe-data-groups`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeDataGroups)

`data-group-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DataGroups`

#### Synopsis

```
  data-group-deleted
[--data-group-identifier <value>]
[--db-cluster-identifier <value>]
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

### tenant-database-available

Wait until JMESPath query TenantDatabases[].Status returns available for all elements when polling with `describe-tenant-databases`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeTenantDatabases)

`tenant-database-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `TenantDatabases`

#### Synopsis

```
  tenant-database-available
[--db-instance-identifier <value>]
[--tenant-db-name <value>]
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

### tenant-database-deleted

Wait until JMESPath query length(TenantDatabases) == 0 returns True when polling with `describe-tenant-databases`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/DescribeTenantDatabases)

`tenant-database-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `TenantDatabases`

#### Synopsis

```
  tenant-database-deleted
[--db-instance-identifier <value>]
[--tenant-db-name <value>]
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

## Options / Props

### branch-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--branch-name` | string | no | The branch to describe. If you specify it, the response includes only that branch.<br>Specify either the Amazon Resource Name (ARN) of the branch, or the name of the branch together with `DBClusterIdentifier` .<br>The following constraints apply to this parameter:<br>- A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.<br>- A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--db-cluster-identifier` | string | no | The name or Amazon Resource Name (ARN) of a root DB cluster. If you specify it, the response includes only branches of that DB cluster.<br>Constraints: A DB cluster ARN must be the ARN of a DB cluster in your Amazon Web Services account and Amazon Web Services Region.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--filters` | list | no | A filter that specifies one or more branches to describe.<br>Supported Filters:<br>- `root-db-cluster-identifier` – Accepts DB cluster names and DB cluster Amazon Resource Names (ARNs). The results list only includes branches of these DB clusters.<br>- `source-branch` – Accepts branch names and branch ARNs. The results list only includes branches created from these branches.<br>- `status` – Accepts branch statuses. The results list only includes branches with these statuses. For the valid values, see `Status` in `Branch` .<br>Each filter accepts up to 100 values.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `20`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### branch-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--branch-name` | string | no | The branch to describe. If you specify it, the response includes only that branch.<br>Specify either the Amazon Resource Name (ARN) of the branch, or the name of the branch together with `DBClusterIdentifier` .<br>The following constraints apply to this parameter:<br>- A branch name must contain from 1 to 63 alphanumeric characters or hyphens, and start with a letter.<br>- A branch ARN must be the ARN of a branch in your Amazon Web Services account and Amazon Web Services Region.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--db-cluster-identifier` | string | no | The name or Amazon Resource Name (ARN) of a root DB cluster. If you specify it, the response includes only branches of that DB cluster.<br>Constraints: A DB cluster ARN must be the ARN of a DB cluster in your Amazon Web Services account and Amazon Web Services Region.<br>Constraints:<br>- min: `1`<br>- max: `255` |
| `--filters` | list | no | A filter that specifies one or more branches to describe.<br>Supported Filters:<br>- `root-db-cluster-identifier` – Accepts DB cluster names and DB cluster Amazon Resource Names (ARNs). The results list only includes branches of these DB clusters.<br>- `source-branch` – Accepts branch names and branch ARNs. The results list only includes branches created from these branches.<br>- `status` – Accepts branch statuses. The results list only includes branches with these statuses. For the valid values, see `Status` in `Branch` .<br>Each filter accepts up to 100 values.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `20`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### data-group-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--data-group-identifier` | string | no | The data group to describe. If you specify this parameter, Amazon RDS returns only information about that data group. You can specify:<br>- The data group identifier.<br>- The data group ARN.<br>Constraints:<br>- min: `1`<br>- max: `255`<br>- pattern: `(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}` |
| `--db-cluster-identifier` | string | no | The identifier of a DB cluster. If you specify this parameter, Amazon RDS returns only the data groups in that DB cluster.<br>Constraints:<br>- min: `1`<br>- max: `255`<br>- pattern: `[A-Za-z][0-9A-Za-z-:._]*` |
| `--filters` | list | no | A filter that specifies one or more data groups to describe.<br>Supported Filters:<br>- `datagroup-id` – Accepts data group identifiers. The results list only includes information about the data groups identified by these identifiers.<br>- `datagroup-name` – Accepts data group names. The results list only includes information about the data groups with these names.<br>- `db-cluster-id` – Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the data groups in the DB clusters identified by these ARNs or identifiers.<br>- `target-db-cluster-id` – Accepts DB cluster identifiers and DB cluster ARNs. The results list only includes information about the data groups that are being moved to the DB clusters identified by these ARNs or identifiers.<br>- `datagroup-status` – Accepts data group statuses. The results list only includes information about the data groups with these statuses.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### data-group-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--data-group-identifier` | string | no | The data group to describe. If you specify this parameter, Amazon RDS returns only information about that data group. You can specify:<br>- The data group identifier.<br>- The data group ARN.<br>Constraints:<br>- min: `1`<br>- max: `255`<br>- pattern: `(arn:aws[a-z\-]*:rds(-[a-z]*)?:[a-z0-9\-]*:[0-9]*:data-group:)?dg-[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}` |
| `--db-cluster-identifier` | string | no | The identifier of a DB cluster. If you specify this parameter, Amazon RDS returns only the data groups in that DB cluster.<br>Constraints:<br>- min: `1`<br>- max: `255`<br>- pattern: `[A-Za-z][0-9A-Za-z-:._]*` |
| `--filters` | list | no | A filter that specifies one or more data groups to describe.<br>Supported Filters:<br>- `datagroup-id` – Accepts data group identifiers. The results list only includes information about the data groups identified by these identifiers.<br>- `datagroup-name` – Accepts data group names. The results list only includes information about the data groups with these names.<br>- `db-cluster-id` – Accepts DB cluster identifiers and DB cluster Amazon Resource Names (ARNs). The results list only includes information about the data groups in the DB clusters identified by these ARNs or identifiers.<br>- `target-db-cluster-id` – Accepts DB cluster identifiers and DB cluster ARNs. The results list only includes information about the data groups that are being moved to the DB clusters identified by these ARNs or identifiers.<br>- `datagroup-status` – Accepts data group statuses. The results list only includes information about the data groups with these statuses.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### tenant-database-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The user-supplied DB instance identifier, which must match the identifier of an existing instance owned by the Amazon Web Services account. This parameter isn’t case-sensitive. |
| `--tenant-db-name` | string | no | The user-supplied tenant database name, which must match the name of an existing tenant database on the specified DB instance owned by your Amazon Web Services account. This parameter isn’t case-sensitive. |
| `--filters` | list | no | A filter that specifies one or more database tenants to describe.<br>Supported filters:<br>- `tenant-db-name` - Tenant database names. The results list only includes information about the tenant databases that match these tenant DB names.<br>- `tenant-database-resource-id` - Tenant database resource identifiers.<br>- `dbi-resource-id` - DB instance resource identifiers. The results list only includes information about the tenants contained within the DB instances identified by these resource identifiers.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### tenant-database-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--db-instance-identifier` | string | no | The user-supplied DB instance identifier, which must match the identifier of an existing instance owned by the Amazon Web Services account. This parameter isn’t case-sensitive. |
| `--tenant-db-name` | string | no | The user-supplied tenant database name, which must match the name of an existing tenant database on the specified DB instance owned by your Amazon Web Services account. This parameter isn’t case-sensitive. |
| `--filters` | list | no | A filter that specifies one or more database tenants to describe.<br>Supported filters:<br>- `tenant-db-name` - Tenant database names. The results list only includes information about the tenant databases that match these tenant DB names.<br>- `tenant-database-resource-id` - Tenant database resource identifiers.<br>- `dbi-resource-id` - DB instance resource identifiers. The results list only includes information about the tenants contained within the DB instances identified by these resource identifiers.<br>(structure)<br>&nbsp;&nbsp;A filter name and value pair that is used to return a more specific list of results from a describe operation. Filters can be used to match a set of resources by specific criteria, such as IDs. The filters supported by a describe operation are documented with the describe operation.<br>&nbsp;&nbsp;NOTE<br>&nbsp;&nbsp;Currently, wildcards are not supported in filters.<br>&nbsp;&nbsp;The following actions can be filtered:<br>&nbsp;&nbsp;- `DescribeDBCapacityReservations`<br>&nbsp;&nbsp;- `DescribeDBClusterBacktracks`<br>&nbsp;&nbsp;- `DescribeDBClusterEndpoints`<br>&nbsp;&nbsp;- `DescribeDBClusters`<br>&nbsp;&nbsp;- `DescribeDBInstances`<br>&nbsp;&nbsp;- `DescribeDBRecommendations`<br>&nbsp;&nbsp;- `DescribeDBShardGroups`<br>&nbsp;&nbsp;- `DescribePendingMaintenanceActions`<br>&nbsp;&nbsp;Name -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The name of the filter. Filter names are case-sensitive.<br>&nbsp;&nbsp;Values -> (list) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;One or more filter values. Filter values are case-sensitive.<br>&nbsp;&nbsp;&nbsp;&nbsp;(string)<br>Shorthand Syntax:<br>`Name=string,Values=string,string ...`<br>JSON Syntax:<br>`[ { "Name": "string", "Values": ["string", ...] } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/branch-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/branch-available.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/branch-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/branch-deleted.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/data-group-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/data-group-active.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/data-group-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/data-group-deleted.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/tenant-database-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/tenant-database-available.md; retrieved 2026-12-23)
- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/wait/tenant-database-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/wait/tenant-database-deleted.md; retrieved 2026-12-23)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.45.7 (`botocore/data/rds/2014-10-31/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

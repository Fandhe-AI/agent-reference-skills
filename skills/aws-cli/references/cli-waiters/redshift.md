---
source: https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/index.html
---

# aws redshift wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### cluster-available

Wait until JMESPath query Clusters[].ClusterStatus returns available for all elements when polling with `describe-clusters`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/redshift-2012-12-01/DescribeClusters)

`cluster-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Clusters`

#### Synopsis

```
  cluster-available
[--cluster-identifier <value>]
[--tag-keys <value>]
[--tag-values <value>]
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

#### Examples

**To wait for cluster to become available**

The following `wait cluster-available` example pauses and continues only after it can confirm that the specified cluster is available.

```bash
aws redshift wait cluster-available \
    --cluster-identifier mycluster
```

This command produces no output.

For more information, see [Amazon Redshift provisioned clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the *Amazon Redshift Cluster Management Guide*.

#### Output

None

### cluster-deleted

Wait until ClusterNotFound is thrown when polling with `describe-clusters`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/redshift-2012-12-01/DescribeClusters)

`cluster-deleted` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Clusters`

#### Synopsis

```
  cluster-deleted
[--cluster-identifier <value>]
[--tag-keys <value>]
[--tag-values <value>]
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

#### Examples

**To wait for cluster to be deleted**

The following `wait cluster-deleted` example pauses and continues only after it can confirm that the specified cluster is deleted.

```bash
aws redshift wait cluster-deleted \
    --cluster-identifier mycluster
```

This command produces no output.

For more information, see [Amazon Redshift provisioned clusters](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-clusters.html) in the *Amazon Redshift Cluster Management Guide*.

#### Output

None

### cluster-restored

Wait until JMESPath query Clusters[].RestoreStatus.Status returns completed for all elements when polling with `describe-clusters`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/redshift-2012-12-01/DescribeClusters)

`cluster-restored` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Clusters`

#### Synopsis

```
  cluster-restored
[--cluster-identifier <value>]
[--tag-keys <value>]
[--tag-values <value>]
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

#### Examples

**To wait for cluster to be restored**

The following `wait cluster-restored` example pauses and resumes only after the CLI can confirm that the specified cluster is restored.

```bash
aws redshift wait cluster-restored \
    --cluster-identifier mycluster
```

This command produces no output.

For more information, see [Amazon Redshift snapshots and backups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the *Amazon Redshift Cluster Management Guide*.

#### Output

None

### snapshot-available

Wait until JMESPath query Snapshots[].Status returns available for all elements when polling with `describe-cluster-snapshots`. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/redshift-2012-12-01/DescribeClusterSnapshots)

`snapshot-available` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Snapshots`

#### Synopsis

```
  snapshot-available
[--cluster-identifier <value>]
[--snapshot-identifier <value>]
[--snapshot-arn <value>]
[--snapshot-type <value>]
[--start-time <value>]
[--end-time <value>]
[--owner-account <value>]
[--tag-keys <value>]
[--tag-values <value>]
[--cluster-exists | --no-cluster-exists]
[--sorting-entities <value>]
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

#### Examples

**To wait for snapshot to become available**

The following `wait snapshot-available` example pauses and continues only after it can confirm that the specified snapshot is available.

```bash
aws redshift wait snapshot-available \
    --snapshot-identifier mycluster-2019-11-06-16-31
```

This command produces no output.

For more information, see [Amazon Redshift snapshots and backups](https://docs.aws.amazon.com/redshift/latest/mgmt/working-with-snapshots.html) in the *Amazon Redshift Cluster Management Guide*.

#### Output

None

## Options / Props

### cluster-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-identifier` | string | no | The unique identifier of a cluster whose properties you are requesting. This parameter is case sensitive.<br>The default is that all clusters defined for an account are returned.<br>Constraints:<br>- max: `2147483647` |
| `--tag-keys` | list | no | A tag key or keys for which you want to return all matching clusters that are associated with the specified key or keys. For example, suppose that you have clusters that are tagged with keys called `owner` and `environment` . If you specify both of these tag keys in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag keys associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--tag-values` | list | no | A tag value or values for which you want to return all matching clusters that are associated with the specified tag value or values. For example, suppose that you have clusters that are tagged with values called `admin` and `test` . If you specify both of these tag values in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag values associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### cluster-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-identifier` | string | no | The unique identifier of a cluster whose properties you are requesting. This parameter is case sensitive.<br>The default is that all clusters defined for an account are returned.<br>Constraints:<br>- max: `2147483647` |
| `--tag-keys` | list | no | A tag key or keys for which you want to return all matching clusters that are associated with the specified key or keys. For example, suppose that you have clusters that are tagged with keys called `owner` and `environment` . If you specify both of these tag keys in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag keys associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--tag-values` | list | no | A tag value or values for which you want to return all matching clusters that are associated with the specified tag value or values. For example, suppose that you have clusters that are tagged with values called `admin` and `test` . If you specify both of these tag values in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag values associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### cluster-restored

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-identifier` | string | no | The unique identifier of a cluster whose properties you are requesting. This parameter is case sensitive.<br>The default is that all clusters defined for an account are returned.<br>Constraints:<br>- max: `2147483647` |
| `--tag-keys` | list | no | A tag key or keys for which you want to return all matching clusters that are associated with the specified key or keys. For example, suppose that you have clusters that are tagged with keys called `owner` and `environment` . If you specify both of these tag keys in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag keys associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--tag-values` | list | no | A tag value or values for which you want to return all matching clusters that are associated with the specified tag value or values. For example, suppose that you have clusters that are tagged with values called `admin` and `test` . If you specify both of these tag values in the request, Amazon Redshift returns a response with the clusters that have either or both of these tag values associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### snapshot-available

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-identifier` | string | no | The identifier of the cluster which generated the requested snapshots.<br>Constraints:<br>- max: `2147483647` |
| `--snapshot-identifier` | string | no | The snapshot identifier of the snapshot about which to return information.<br>Constraints:<br>- max: `2147483647` |
| `--snapshot-arn` | string | no | The Amazon Resource Name (ARN) of the snapshot associated with the message to describe cluster snapshots.<br>Constraints:<br>- max: `2147483647` |
| `--snapshot-type` | string | no | The type of snapshots for which you are requesting information. By default, snapshots of all types are returned.<br>Valid Values: `automated` \| `manual`<br>Constraints:<br>- max: `2147483647` |
| `--start-time` | timestamp | no | A value that requests only snapshots created at or after the specified time. The time value is specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: `2012-07-16T18:00:00Z` |
| `--end-time` | timestamp | no | A time value that requests only snapshots created at or before the specified time. The time value is specified in ISO 8601 format. For more information about ISO 8601, go to the [ISO8601 Wikipedia page.](http://en.wikipedia.org/wiki/ISO_8601)<br>Example: `2012-07-16T18:00:00Z` |
| `--owner-account` | string | no | The Amazon Web Services account used to create or copy the snapshot. Use this field to filter the results to snapshots owned by a particular account. To describe snapshots you own, either specify your Amazon Web Services account, or do not specify the parameter.<br>Constraints:<br>- max: `2147483647` |
| `--tag-keys` | list | no | A tag key or keys for which you want to return all matching cluster snapshots that are associated with the specified key or keys. For example, suppose that you have snapshots that are tagged with keys called `owner` and `environment` . If you specify both of these tag keys in the request, Amazon Redshift returns a response with the snapshots that have either or both of these tag keys associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--tag-values` | list | no | A tag value or values for which you want to return all matching cluster snapshots that are associated with the specified tag value or values. For example, suppose that you have snapshots that are tagged with values called `admin` and `test` . If you specify both of these tag values in the request, Amazon Redshift returns a response with the snapshots that have either or both of these tag values associated with them.<br>(string)<br>Constraints:<br>- max: `2147483647`<br>Syntax:<br>`"string" "string" ...` |
| `--cluster-exists` \| `--no-cluster-exists` | boolean | no | A value that indicates whether to return snapshots only for an existing cluster. You can perform table-level restore only by using a snapshot of an existing cluster, that is, a cluster that has not been deleted. Values for this parameter work as follows:<br>- If `ClusterExists` is set to `true` , `ClusterIdentifier` is required.<br>- If `ClusterExists` is set to `false` and `ClusterIdentifier` isn’t specified, all snapshots associated with deleted clusters (orphaned snapshots) are returned.<br>- If `ClusterExists` is set to `false` and `ClusterIdentifier` is specified for a deleted cluster, snapshots associated with that cluster are returned.<br>- If `ClusterExists` is set to `false` and `ClusterIdentifier` is specified for an existing cluster, no snapshots are returned. |
| `--sorting-entities` | list | no | (structure)<br>&nbsp;&nbsp;Describes a sorting entity<br>&nbsp;&nbsp;Attribute -> (string) [required]<br>&nbsp;&nbsp;&nbsp;&nbsp;The category for sorting the snapshots.<br>&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;- `SOURCE_TYPE`<br>&nbsp;&nbsp;&nbsp;&nbsp;- `TOTAL_SIZE`<br>&nbsp;&nbsp;&nbsp;&nbsp;- `CREATE_TIME`<br>&nbsp;&nbsp;SortOrder -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The order for listing the attributes.<br>&nbsp;&nbsp;&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;&nbsp;&nbsp;- `ASC`<br>&nbsp;&nbsp;&nbsp;&nbsp;- `DESC`<br>Shorthand Syntax:<br>`Attribute=string,SortOrder=string ...`<br>JSON Syntax:<br>`[ { "Attribute": "SOURCE_TYPE"\|"TOTAL_SIZE"\|"CREATE_TIME", "SortOrder": "ASC"\|"DESC" } ... ]` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/cluster-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/cluster-available.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/cluster-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/cluster-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/cluster-restored.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/cluster-restored.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/snapshot-available.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/redshift/wait/snapshot-available.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/redshift/2012-12-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

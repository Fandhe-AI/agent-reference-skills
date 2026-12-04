---
source: https://docs.aws.amazon.com/cli/latest/reference/importexport/list-jobs.html
---


# list-jobs

## Signature / Usage

### Description

This operation returns the jobs associated with the requester. AWS Import/Export lists the jobs in reverse chronological order based on the date of creation. For example if Job Test1 was created 2009Dec30 and Test2 was created 2010Feb05, the ListJobs operation would return Test2 followed by Test1.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/importexport-2010-06-01/ListJobs)

`list-jobs` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Jobs`

### Synopsis

```
  list-jobs
[--api-version <value>]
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

### Examples

**To list your jobs**

The following `list-jobs` example lists the jobs you’ve created.

```bash
aws importexport list-jobs
```

Output:

```json
{
    "Jobs": [
        {
            "JobId": "EX1ID",
            "CreationDate": "2015-05-27T18:58:21Z",
            "IsCanceled": false,
            "JobType": "Import"
        }
    ],
    "IsTruncated": false
}
```

You can only list jobs created by users under the AWS account you are currently using. Listing jobs returns useful information, like job IDs, which are necessary for other AWS Import/Export commands.

### Output

Jobs -> (list)

> A list container for Jobs returned by the ListJobs operation.

> (structure)

> > Representation of a job returned by the ListJobs operation.

> > JobId -> (string)

> > > A unique identifier which refers to a particular job.

> > CreationDate -> (timestamp)

> > > Timestamp of the CreateJob request in ISO8601 date format. For example “2010-03-28T20:27:35Z”.

> > IsCanceled -> (boolean)

> > > Indicates whether the job was canceled.

> > JobType -> (string)

> > > Specifies whether the job to initiate is an import or export job.

> > > Possible values:

> > > - `Import`
> > > - `Export`

IsTruncated -> (boolean)

> Indicates whether the list of jobs was truncated. If true, then call ListJobs again using the last JobId element as the marker.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--api-version` | string | no | Specifies the version of the client tool. |
| `--starting-token` | string | no | See below. |
| `--page-size` | integer | no | See below. |
| `--max-items` | integer | no | See below. |
| `--cli-input-json` \| `--cli-input-yaml` | string | no | See below. |
| `--generate-cli-skeleton` | string | no | Prints a JSON skeleton to standard output without sending an API request. If provided with no value or the value `input`, prints a sample input JSON that can be used as an argument for `--cli-input-json`. Similarly, if provided `yaml-input` it will print a sample input YAML that can be used with `--cli-input-yaml`. If provided with the value `output`, it validates the command inputs and returns a sample output JSON for that command. The generated JSON skeleton is not stable between versions of the AWS CLI and there are no backwards compatibility guarantees in the JSON skeleton generated. |

### `--starting-token`

> A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

### `--page-size`

> The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

### `--max-items`

> The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

### `--cli-input-json` / `--cli-input-yaml`

Reads arguments from the JSON string provided. The JSON string follows the format provided by `--generate-cli-skeleton`. If other arguments are provided on the command line, those values will override the JSON-provided values. It is not possible to pass arbitrary binary values using a JSON-provided value as the string will be taken literally. This may not be specified along with `--cli-input-yaml`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/importexport/list-jobs.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/importexport/list-jobs.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [importexport-cancel-job](./importexport-cancel-job.md)
- [importexport-create-job](./importexport-create-job.md)
- [importexport-get-shipping-label](./importexport-get-shipping-label.md)
- [importexport-get-status](./importexport-get-status.md)
- [importexport-update-job](./importexport-update-job.md)

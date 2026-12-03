---
source: https://docs.aws.amazon.com/cli/latest/reference/datapipeline/list-runs.html
---

# list-runs

## Signature / Usage

### Description

Lists the times the specified pipeline has run. You can optionally filter the complete list of results to include only the runs you are interested in.

### Synopsis

```
  list-runs
--pipeline-id <value>
[--status <value>]
[--start-interval <value>]
[--schedule-interval <value>]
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

**Example 1: To list your pipeline runs**

The following `list-runs` example lists the runs for the specified pipeline.

```bash
aws datapipeline list-runs \
    --pipeline-id df-00627471SOVYZEXAMPLE
```

Output:

```
    Name                       Scheduled Start        Status                     ID                                              Started                Ended
    -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
1.  EC2ResourceObj             2015-04-12T17:33:02    CREATING                   @EC2ResourceObj_2015-04-12T17:33:02             2015-04-12T17:33:10
2.  S3InputLocation            2015-04-12T17:33:02    FINISHED                   @S3InputLocation_2015-04-12T17:33:02            2015-04-12T17:33:09    2015-04-12T17:33:09
3.  S3OutputLocation           2015-04-12T17:33:02    WAITING_ON_DEPENDENCIES    @S3OutputLocation_2015-04-12T17:33:02           2015-04-12T17:33:09
4.  ShellCommandActivityObj    2015-04-12T17:33:02    WAITING_FOR_RUNNER         @ShellCommandActivityObj_2015-04-12T17:33:02    2015-04-12T17:33:09
```

For more information, see [Interpreting Pipeline Status Details](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-pipeline-status.html) in the *AWS Data Pipeline Developer Guide*.

**Example 2: To list the pipeline runs between the specified dates**

The following `list-runs` example uses the `--start-interval` to specify the dates to include in the output.

```bash
aws datapipeline list-runs \
    --pipeline-id df-01434553B58A2SHZUKO5 \
    --start-interval 2017-10-07T00:00:00,2017-10-08T00:00:00
```

Output:

```
        Name                                                Scheduled Start      Status
        ID                                                  Started              Ended
----------------------------------------------------------------------------------------------------
    1.  EC2ResourceObj                                      2017-10-07T09:00:00  FINISHED
        @EC2ResourceObj_2017-10-07T09:00:00                 2017-10-07T09:00:05  2017-10-07T09:12:45

    2.  S3InputLocation                                     2017-10-07T09:00:00  FINISHED
        @S3InputLocation_2017-10-07T09:00:00                2017-10-07T09:01:10  2017-10-07T09:01:10

    3.  S3OutputLocation                                    2017-10-07T09:00:00  FINISHED
        @S3OutputLocation_2017-10-07T09:00:00               2017-10-07T09:01:10  2017-10-07T09:10:52

    4.  ShellCommandActivityObj                             2017-10-07T09:00:00  FINISHED
        @ShellCommandActivityObj_2017-10-07T09:00:00        2017-10-07T09:01:10  2017-10-07T09:10:52
```

For more information, see [Viewing Pipeline Instance Details](https://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-manage-pipeline-details-console.html) in the *AWS Data Pipeline Developer Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--pipeline-id` | string | yes | The identifier of the pipeline. |
| `--status` | string | no | Filters the list to include only runs in the specified statuses. The valid statuses are as follows: waiting, pending, cancelled, running, finished, failed, waiting_for_runner, and waiting_on_dependencies. |
| `--start-interval` | string | no | Filters the list to include only runs that started within the specified interval. |
| `--schedule-interval` | string | no | Filters the list to include only runs that are scheduled to start within the specified interval. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/datapipeline/list-runs.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/datapipeline/list-runs.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.

## Related

- [cli-service-customizations](./README.md)

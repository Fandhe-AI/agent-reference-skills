---
source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.html
---

# Using the pagination options in the AWS CLI

## Signature / Usage

This topic describes the different ways to paginate output from the AWS Command Line Interface (AWS CLI). 

There are primarily two ways to control pagination from the AWS CLI.

- [Using server-side pagination parameters.](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.html#cli-usage-pagination-serverside)
- [Using your default output client-side paging program](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.html#cli-usage-pagination-clientside).

Server-side pagination parameters process first and any output is sent to client-side pagination.

### Server-side pagination

For most commands that return a large list of items, the AWS CLI has multiple server-side options to control the number of items included in the output when the AWS CLI calls a service's API to populate the list. Server-side pagination in the AWS CLI is enabled by the AWS service API, therefore these options only work if the service API enables them.

By default, the AWS CLI uses a page size determined by the individual service and retrieves all available items. For example, Amazon S3 has a default page size of 1000. If you run `aws s3api list-objects` on an Amazon S3 bucket that contains 3,500 objects, the AWS CLI automatically makes four calls to Amazon S3, handling the service-specific pagination logic for you in the background and returning all 3,500 objects in the final output.

For information about whether a specific command has server-side pagination, see the [AWS CLI version 2 reference guide](https://docs.aws.amazon.com/cli/latest/reference/index.html).

#### How to use the --no-paginate parameter

The `--no-paginate` option disables following pagination tokens on the client side. When using a command, by default the AWS CLI automatically makes multiple calls to return all possible results to create pagination. One call for each page. Disabling pagination has the AWS CLI only call once for the first page of command results. 

For example, if you run `aws s3api list-objects` on an Amazon S3 bucket that contains 3,500 objects, the AWS CLI only makes the first call to Amazon S3, returning only the first 1,000 objects in the final output.

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    {{--no-paginate}}
{
    "Contents": [
...
```

#### How to use the --page-size parameter

If you see issues when running list commands on a large number of resources, the default page size might be too high. This can cause calls to AWS services to exceed the maximum allowed time and generate a "timed out" error. You can use the `--page-size` option to specify that the AWS CLI request a smaller number of items from each call to the AWS service. The AWS CLI still retrieves the full list, but performs a larger number of service API calls in the background and retrieves a smaller number of items with each call. This gives the individual calls a better chance of succeeding without a timeout. Changing the page size doesn't affect the output; it affects only the number of API calls that need to be made to generate the output.

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    {{--page-size 100}}
{
    "Contents": [
...
```

#### How to use the --max-items parameter

To include fewer items at a time in the AWS CLI output, use the `--max-items` option. The AWS CLI still handles pagination with the service as described previously, but prints out only the number of items at a time that you specify.

Adapted (not in the official docs): the `NextToken` value is the token that `--max-items 100` returns (`boto_truncate_amount` 100); the official token (`boto_truncate_amount` 1) resumes after the first item.

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    --max-items 100
{
    "NextToken": "eyJNYXJrZXIiOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxMDB9",
    "Contents": [
...
```

#### How to use the --starting-token parameter

If the number of items output (`--max-items`) is fewer than the total number of items returned by the underlying API calls, the output includes a `NextToken` that you can pass to a subsequent command to retrieve the next set of items. The following example shows how to use the `NextToken` value returned by the previous example, and enables you to retrieve the second 100 items.

> [!NOTE]
> The parameter `--starting-token` cannot be null or empty. If the previous command does not return a `NextToken` value, there are no more items to return and you do not need to call the command again.

Adapted (not in the official docs): the `--starting-token` value is the `NextToken` of the previous example (`boto_truncate_amount` 100); the official token (`boto_truncate_amount` 1) resumes after the first item.

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    --max-items 100 \
    {{--starting-token eyJNYXJrZXIiOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxMDB9}}
{
    "Contents": [
...
```

The specified AWS service might not return items in the same order each time you call. If you specify different values for `--page-size` and `--max-items`, you can get unexpected results with missing or duplicated items. To prevent this, use the same number for `--page-size` and `--max-items` to sync the AWS CLI pagination with the pagination of the underlying service. You can also retrieve the whole list and perform any necessary paging operations locally.

### Client-side pager

AWS CLI version 2 provides the use of a client-side pager program for output. By default, this feature returns all output through your operating system’s default pager program. 

In order of precedence, you can specify the output pager in the following ways:

- Using the `AWS_PAGER` environment variable.
- Using the `cli_pager` setting in the `config` file in the `default` or named profile.
- Using the `PAGER` environment variable.

In order of precedence, you can disable all use of an external paging program in the following ways:

- Use the `--no-cli-pager` command line option to disable the pager for a single command use. 
- Set the `cli_pager` setting or `AWS_PAGER` variable to an empty string.

#### How to use the cli\_pager setting

You can save your frequently used configuration settings and credentials in files that are maintained by the AWS CLI. Settings in a name profile take precedence over settings in the `default` profile. For more information on configuration settings, see [Configuration and credential file settings in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.html).

The following example sets the default output pager to the `less` program.

```
[default]
cli_pager=less
```

The following example sets the default to disable the use of a pager.

```
[default]
cli_pager=
```

#### How to set the AWS\_PAGER environment variable

The following example sets the default output pager to the `less` program. For more information on environment variables, see [Configuring environment variables for the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-envvars.html).

##### Linux and macOS

```
$ export AWS_PAGER="less"
```

##### Windows

```
C:\> setx AWS_PAGER "less"
```

#### How to use the --no-cli-pager option

To disable the use of a pager on a single command, use the `--no-cli-pager` option. For more information on command line options, see [Command line options in the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-options.html).

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    {{--no-cli-pager}}
{
    "Contents": [
...
```

#### How to use pager flags

You can specify flags to use automatically with your paging program. Flags are dependent on the paging program you use. The below examples are for the typical defaults of `less` and `more`.

##### Linux and macOS

If you do not specify otherwise, the pager AWS CLI version 2 uses by default is `less`. If you don't have the `LESS` environment variable set, the AWS CLI version 2 uses the `FRX` flags. You can combine flags by specifying them when setting the AWS CLI pager.

The following example uses the `S` flag. This flag then combines with the default `FRX` flags to create a final `FRXS` flag.

```
$ export AWS_PAGER="less -S"
```

If you don't want any of the `FRX` flags, you can negate them. The following example negates the `F` flag to create a final `RX` flag.

```
$ export AWS_PAGER="less -+F"
```

For more information on `less` flags see [less](http://manpages.org/less/1#options) on *manpages.org*. 

##### Windows

If you do not specify otherwise, the pager AWS CLI version 2 uses by default is `more` with no additional flags.

The following example uses the `/c` parameter.

```
C:\> setx AWS_PAGER "more /c"
```

For more information on `more` flags, see [`more`](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/more) on *Microsoft Docs*.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.html (Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.md; retrieved 2026-12-02; guide Document history latest entry 2025-03-20)
- Mechanical change: the page-internal links are written as absolute URLs of this page, list markers and heading levels are normalized to satisfy markdownlint, the tabbed sections are written as sub-headings or labels, the Topics list is omitted; the text is unchanged.
- Mechanical change: the source's bold callout labels (Note, Tip, Important, Warning) are written as GitHub alerts (`> [!NOTE]` etc.); the text is unchanged.
- Corrected from the official docs: this page lists `cli_pager` above `AWS_PAGER`, but the environment-variables page states that `AWS_PAGER` overrides the `cli_pager` profile setting, so the order here is `AWS_PAGER`, `cli_pager`, `PAGER` (see `configure-the-aws-cli/cli-configure-envvars.md`).
- Adapted (not in the official docs): the official `NextToken` / `--starting-token` value decodes to `{"Marker": null, "boto_truncate_amount": 1}`, which resumes after the first item, not after the 100 items of `--max-items 100`. The AWS CLI v2 paginator (https://github.com/aws/aws-cli/blob/2.43.2/awscli/botocore/paginate.py, tag 2.43.2, retrieved 2026-12-03) sets `boto_truncate_amount` to the number of items kept, so both examples use `eyJNYXJrZXIiOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxMDB9` (`{"Marker": null, "boto_truncate_amount": 100}`), the token that a first service page of more than 100 objects gives; running the botocore 1.44.18 `PageIterator` on a stubbed `ListObjects` response returned this token and resumed at the 101st item. Use the `NextToken` that your own command returns.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [control-command-output](./README.md)

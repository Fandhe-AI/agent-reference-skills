---
source: https://docs.aws.amazon.com/cli/latest/reference/ecr-public/wait/index.html
---

# aws ecr-public wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### image-scan-complete

Wait until an image scan is complete and findings can be accessed It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 30 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecr-public-2020-10-30/DescribeImageScanFindings)

`image-scan-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `imageScanFindings.findings`

#### Synopsis

```
  image-scan-complete
[--registry-id <value>]
--repository-name <value>
[--repository-type <value>]
--image-id <value>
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

### image-scan-complete

`--registry-id` (string)

> The Amazon Web Services account ID that’s associated with the public registry that contains the repository where the image is. If you do not specify a registry, the default public registry is assumed. You can specify only your own account ID. Cross-account access through a repository policy isn’t supported for this operation.

> Constraints:

> - pattern: `[0-9]{12}`

`--repository-name` (string) [required]

> The repository that contains the image to describe scan findings for.

> Constraints:

> - min: `2`
> - max: `205`
> - pattern: `[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.|_|__|-+)[a-z0-9]+)*)*`

`--repository-type` (string)

> The type of the repository. Currently, image scanning is supported only for premium repositories, so you must specify `PREMIUM` . If you don’t specify a type, Amazon ECR uses `FREE` , and the request fails with `ValidationException` .

> Possible values:

> - `FREE`
> - `PREMIUM`

`--image-id` (structure) [required]

> The image ID of the image to describe scan findings for.

> imageDigest -> (string)

> > The `sha256` digest of the image manifest.

> imageTag -> (string)

> > The tag that’s used for the image.

> > Constraints:

> > - min: `1`
> > - max: `300`

Shorthand Syntax:

```
imageDigest=string,imageTag=string
```

JSON Syntax:

```json
{
  "imageDigest": "string",
  "imageTag": "string"
}
```

`--starting-token` (string)

> A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

`--page-size` (integer)

> The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

> Constraints:

> - min: `1`
> - max: `100`

`--max-items` (integer)

> The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr-public/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecr-public/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr-public/wait/image-scan-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecr-public/wait/image-scan-complete.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/ecr-public/2020-10-30/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

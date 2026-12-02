---
source: https://docs.aws.amazon.com/cli/latest/reference/ecr/wait/index.html
---

# aws ecr wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### image-scan-complete

Wait until an image scan is complete and findings can be accessed It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecr-2015-09-21/DescribeImageScanFindings)

`image-scan-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `imageScanFindings.findings`, `imageScanFindings.enhancedFindings`

#### Synopsis

```
  image-scan-complete
[--registry-id <value>]
--repository-name <value>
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

### lifecycle-policy-preview-complete

Wait until a lifecycle policy preview request is complete and results can be accessed It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/ecr-2015-09-21/GetLifecyclePolicyPreview)

`lifecycle-policy-preview-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `previewResults`

#### Synopsis

```
  lifecycle-policy-preview-complete
[--registry-id <value>]
--repository-name <value>
[--image-ids <value>]
[--filter <value>]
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

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--registry-id` | string | no | The Amazon Web Services account ID associated with the registry that contains the repository in which to describe the image scan findings for. If you do not specify a registry, the default registry is assumed.<br>Constraints:<br>- pattern: `[0-9]{12}` |
| `--repository-name` | string | yes | The repository for the image for which to describe the scan findings.<br>Constraints:<br>- min: `2`<br>- max: `256`<br>- pattern: `[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*` |
| `--image-id` | structure | yes | An object with identifying information for an image in an Amazon ECR repository.<br>imageDigest -> (string)<br>&nbsp;&nbsp;The `sha256` digest of the image manifest.<br>imageTag -> (string)<br>&nbsp;&nbsp;The tag used for the image.<br>&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;- max: `300`<br>Shorthand Syntax:<br>`imageDigest=string,imageTag=string`<br>JSON Syntax:<br>`{ "imageDigest": "string", "imageTag": "string" }` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `1000` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### lifecycle-policy-preview-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--registry-id` | string | no | The Amazon Web Services account ID associated with the registry that contains the repository. If you do not specify a registry, the default registry is assumed.<br>Constraints:<br>- pattern: `[0-9]{12}` |
| `--repository-name` | string | yes | The name of the repository.<br>Constraints:<br>- min: `2`<br>- max: `256`<br>- pattern: `[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*(\/[a-z0-9]+((\.\|_\|__\|-+)[a-z0-9]+)*)*` |
| `--image-ids` | list | no | The list of imageIDs to be included.<br>Constraints:<br>- min: `1`<br>- max: `100`<br>(structure)<br>&nbsp;&nbsp;An object with identifying information for an image in an Amazon ECR repository.<br>&nbsp;&nbsp;imageDigest -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The `sha256` digest of the image manifest.<br>&nbsp;&nbsp;imageTag -> (string)<br>&nbsp;&nbsp;&nbsp;&nbsp;The tag used for the image.<br>&nbsp;&nbsp;&nbsp;&nbsp;Constraints:<br>&nbsp;&nbsp;&nbsp;&nbsp;- min: `1`<br>&nbsp;&nbsp;&nbsp;&nbsp;- max: `300`<br>Shorthand Syntax:<br>`imageDigest=string,imageTag=string ...`<br>JSON Syntax:<br>`[ { "imageDigest": "string", "imageTag": "string" } ... ]` |
| `--filter` | structure | no | An optional parameter that filters results based on image tag status and all tags, if tagged.<br>tagStatus -> (string)<br>&nbsp;&nbsp;The tag status of the image.<br>&nbsp;&nbsp;Possible values:<br>&nbsp;&nbsp;- `TAGGED`<br>&nbsp;&nbsp;- `UNTAGGED`<br>&nbsp;&nbsp;- `ANY`<br>Shorthand Syntax:<br>`tagStatus=string`<br>JSON Syntax:<br>`{ "tagStatus": "TAGGED"\|"UNTAGGED"\|"ANY" }` |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--page-size` | integer | no | The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .<br>Constraints:<br>- min: `1`<br>- max: `100` |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecr/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr/wait/image-scan-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecr/wait/image-scan-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr/wait/lifecycle-policy-preview-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/ecr/wait/lifecycle-policy-preview-complete.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/ecr/2015-09-21/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json
---

# AWS CodeBuild operations (codebuild) (part 2/2)

## Signature / Usage

Operations of `codebuild` (sdkId `CodeBuild`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateProjectVisibility`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CodeBuild_20161006.UpdateProjectVisibility
```

## Options / Props

### `UpdateProjectVisibility`

- Changes the public visibility for a project. The project's build results, logs, and artifacts are available to the general public. For more information, see [Public build projects](https://docs.aws.amazon.com/codebuild/latest/userguide/public-builds.html) in the CodeBuild User Guide.<br>Important:<br>The following should be kept in mind when making your projects public:<br>- All of a project's build results, logs, and artifacts, including builds that were run when the project was private, are available to the general public.<br>- All build logs and artifacts are available to the public. Environment variables, source code, and other sensitive information may have been output to the build logs and artifacts. You must be careful about what information is output to the build logs. Some best practice are:<br>- Do not store sensitive values in environment variables. We recommend that you use an Amazon EC2 Systems Manager Parameter Store or Secrets Manager to store sensitive values.<br>- Follow [Best practices for using webhooks](https://docs.aws.amazon.com/codebuild/latest/userguide/webhooks.html#webhook-best-practices) in the CodeBuild User Guide to limit which entities can trigger a build, and do not store the buildspec in the project itself, to ensure that your webhooks are as secure as possible.<br>- A malicious user can use public builds to distribute malicious artifacts. We recommend that you review all pull requests to verify that the pull request is a legitimate change. We also recommend that you validate any artifacts with their checksums to make sure that the correct artifacts are being downloaded.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.UpdateProjectVisibility`
- CLI: `aws codebuild update-project-visibility`
- boto3: `update_project_visibility` (client `codebuild`)
- IAM actions: `codebuild:UpdateProjectVisibility`, `iam:PassRole`

Request (`UpdateProjectVisibilityInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 1.. | The Amazon Resource Name (ARN) of the build project. |
| `projectVisibility` | [ProjectVisibilityType](shapes-1.md#projectvisibilitytype) | yes |  |  |
| `resourceAccessRole` | string | no | length 1.. | The ARN of the IAM role that enables CodeBuild to access the CloudWatch Logs and Amazon S3 artifacts for the project's builds. |

Response (`UpdateProjectVisibilityOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `projectArn` | string | length 1.. | The Amazon Resource Name (ARN) of the build project. |
| `publicProjectAlias` | string | length 1.. | Contains the project identifier used with the public build APIs. |
| `projectVisibility` | [ProjectVisibilityType](shapes-1.md#projectvisibilitytype) |  |  |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateReportGroup`

- Updates a report group.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.UpdateReportGroup`
- CLI: `aws codebuild update-report-group`
- boto3: `update_report_group` (client `codebuild`)
- IAM actions: `codebuild:UpdateReportGroup`

Request (`UpdateReportGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1.. | The ARN of the report group to update. |
| `exportConfig` | [ReportExportConfig](shapes-1.md#reportexportconfig) | no |  | Used to specify an updated export type. Valid values are:<br>- `S3`: The report results are exported to an S3 bucket.<br>- `NO_EXPORT`: The report results are not exported. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..50 | An updated list of tag key and value pairs associated with this report group.<br>These tags are available for use by Amazon Web Services services that support CodeBuild report group tags. |

Response (`UpdateReportGroupOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reportGroup` | [ReportGroup](shapes-1.md#reportgroup) |  | Information about the updated report group. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateWebhook`

- Updates the webhook associated with an CodeBuild build project.<br>Note:<br>If you use Bitbucket for your repository, `rotateSecret` is ignored.
- HTTP: `POST /` with `X-Amz-Target: CodeBuild_20161006.UpdateWebhook`
- CLI: `aws codebuild update-webhook`
- boto3: `update_webhook` (client `codebuild`)
- IAM actions: `codebuild:UpdateWebhook`

Request (`UpdateWebhookInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 2..150; pattern `^[A-Za-z0-9][A-Za-z0-9\-_]{1,149}$` | The name of the CodeBuild project. |
| `branchFilter` | string | no |  | A regular expression used to determine which repository branches are built when a webhook is triggered. If the name of a branch matches the regular expression, then it is built. If `branchFilter` is empty, then all branches are built.<br>Note:<br>It is recommended that you use `filterGroups` instead of `branchFilter`. |
| `rotateSecret` | boolean | no | model default `false` | A boolean value that specifies whether the associated GitHub repository's secret token should be updated. If you use Bitbucket for your repository, `rotateSecret` is ignored. |
| `filterGroups` | list<list<[WebhookFilter](shapes-2.md#webhookfilter)>> | no |  | An array of arrays of `WebhookFilter` objects used to determine if a webhook event can trigger a build. A filter group must contain at least one `EVENT` `WebhookFilter`. |
| `buildType` | [WebhookBuildType](shapes-2.md#webhookbuildtype) | no |  | Specifies the type of build this webhook will trigger.<br>Note:<br>`RUNNER_BUILDKITE_BUILD` is only available for `NO_SOURCE` source type projects configured for Buildkite runner builds. For more information about CodeBuild-hosted Buildkite runner builds, see [Tutorial: Configure a CodeBuild-hosted Buildkite runner](https://docs.aws.amazon.com/codebuild/latest/userguide/sample-runner-buildkite.html) in the CodeBuild user guide. |
| `pullRequestBuildPolicy` | [PullRequestBuildPolicy](shapes-1.md#pullrequestbuildpolicy) | no |  | A PullRequestBuildPolicy object that defines comment-based approval requirements for triggering builds on pull requests. This policy helps control when automated builds are executed based on contributor permissions and approval workflows. |

Response (`UpdateWebhookOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `webhook` | [Webhook](shapes-2.md#webhook) |  | Information about a repository's webhook that is associated with a project in CodeBuild. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OAuthProviderException`](shapes-1.md#oauthproviderexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codebuild/service/2016-10-06/codebuild-2016-10-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codebuild.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codebuild/2016-10-06/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codebuild/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json
---

# Amazon CloudWatch operations (cloudwatch) (part 2/2)

## Signature / Usage

Operations of `cloudwatch` (sdkId `CloudWatch`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `UpdateResourceMetricsConfiguration`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: GraniteServiceVersion20100801.UpdateResourceMetricsConfiguration
```

## Options / Props

### `UpdateResourceMetricsConfiguration`

- Updates the resource metrics configuration for an Amazon Web Services resource. The `MetricSelections` value that you provide replaces any existing metric selections for the resource; it is not merged with them.<br>If you omit `MetricSelections`, Amazon CloudWatch removes any existing metric selection filter and collects all available detailed metrics for the resource.<br>This operation returns a `ResourceNotFoundException` if no resource metrics configuration exists for the specified resource ARN. To create a configuration, use [CreateResourceMetricsConfiguration](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/API_CreateResourceMetricsConfiguration.html).<br>To update a resource metrics configuration, you must have the `cloudwatch:UpdateResourceMetricsConfiguration` permission. For information about scoping this permission to specific resources, see [Condition keys for resource metrics configuration access](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/iam-cw-condition-keys-resource-arn.html) in the Amazon CloudWatch User Guide.
- HTTP: `POST /` with `X-Amz-Target: GraniteServiceVersion20100801.UpdateResourceMetricsConfiguration`
- CLI: `aws cloudwatch update-resource-metrics-configuration`
- boto3: `update_resource_metrics_configuration` (client `cloudwatch`)
- IAM actions: `cloudwatch:UpdateResourceMetricsConfiguration`

Request (`UpdateResourceMetricsConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 20..2048; pattern `^arn:[a-zA-Z0-9-]+:[a-zA-Z0-9-]+:[a-zA-Z0-9-]*:\d{12}:.+$` | The Amazon Resource Name (ARN) of the Amazon Web Services resource to update the resource metrics configuration for. |
| `MetricSelections` | list<[ResourceMetricSelection](shapes-1.md#resourcemetricselection)> | no | length 1..1 | Specifies which metrics Amazon CloudWatch collects for the resource. The selections that you provide completely replace any existing metric selections.<br>If you omit this parameter, Amazon CloudWatch removes any existing metric selection filter and collects all available detailed metrics for the resource. |

Response (`UpdateResourceMetricsConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceMetricsConfiguration` | [ResourceMetricsConfiguration](shapes-1.md#resourcemetricsconfiguration) |  | The resource metrics configuration after the update was applied. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudwatch/2010-08-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

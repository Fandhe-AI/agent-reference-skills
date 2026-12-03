---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC-lambda-function.html
---

# How to resolve issues with write-only properties in AWS::Lambda::Function resources

## Signature / Usage

This topic explains how to resolve issues with write-only properties in [AWS::Lambda::Function](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-function.html) resources when using the IaC generator.

### Issue

The `AWS::Lambda::Function` resource has three mutually exclusive sets of properties for specifying the Lambda code:
- `Code/S3Bucket` and `Code/S3Key` properties, and optionally the `Code/S3ObjectVersion` property
- `Code/ImageUri` property
- `Code/ZipFile` property

Only one of these sets can be used for a given `AWS::Lambda::Function` resource.

The IaC generator can't determine which set of exclusive write-only properties was used to create or update the resource. As a result, it includes only the first set of properties in the generated template. The `Code/ImageUri` and `Code/ZipFile` properties are omitted.

Additionally, the IaC generator issues the following warnings:
- **`MUTUALLY_EXCLUSIVE_PROPERTIES`** – Warns that `Code/S3Bucket` and `Code/S3Key` are identified as mutually exclusive properties.
- **`UNSUPPORTED_PROPERTIES`** – Warns that the `Code/S3ObjectVersion` property is unsupported.

To include `AWS::Lambda::Function` resources in a generated template, you must download and update the template with the correct code properties.

### Resolution

**If you store your Lambda code in an Amazon S3 bucket and do not use the `S3ObjectVersion` property**, you can import the generated template without any modifications. The IaC generator will ask you for the Amazon S3 bucket and key as template parameters during the import operation.

****If you store your Lambda code as an Amazon ECR repository**, you can update your template using the following instructions:**

1. Download the generated template.

1. Remove the properties and corresponding parameters for the `Code/S3Bucket` and `Code/S3Key` properties from the generated template.

1. Replace the removed properties in the generated template with the `Code/ImageUri` property, specifying the URL for the Amazon ECR repository.

1. Open the generated template in the IaC generator console and choose the **Import edited template** button.

****If you store your Lambda code as a zip file**, you can update your template using the following instructions:**

1. Download the generated template.

1. Remove the properties and corresponding parameters for the `Code/S3Bucket` and `Code/S3Key` properties from the generated template.

1. Replace the removed properties in the generated template with the `Code/S3Bucket` and `Code/S3Key` properties of the uploaded zip package (`Code/ZipFile` is only for inline source code, not for a zip package).

1. Open the generated template in the IaC generator console and choose the **Import edited template** button.

****If you don’t have a copy of your Lambda code**, you can update your template using the following instructions:**

1. Use the AWS Lambda [`GetFunction`](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html) API action (for example, by using the [`aws lambda get-function`](https://docs.aws.amazon.com/cli/latest/reference/lambda/get-function.html) AWS CLI command.

1. In the response, check the `Code/RepositoryType` value. It is `S3` if the code is a zip package, or `ECR` if the code is a container image in an Amazon ECR repository.

1. If `RepositoryType` is `S3`: the `Code/Location` value contains a pre-signed URL that you can use to download the deployment package for 10 minutes. Download the code, upload it to an Amazon S3 bucket, then run an import operation with the generated template and provide the bucket name and key as parameter values.

1. If `RepositoryType` is `ECR`: there is no `Code/Location` download URL for a zip package. Use the `Code/ImageUri` (or `Code/ResolvedImageUri`) value from the response, set it as the `Code/ImageUri` property in the generated template in place of `Code/S3Bucket` and `Code/S3Key`, and run the import operation.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.html

```
aws cloudformation create-generated-template --region {{us-east-1}} \
 --generated-template-name {{MyTemplate}} \
  --resources {{file://resources.json}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC-lambda-function.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC-lambda-function.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the zip-file steps use `Code/S3Bucket` and `Code/S3Key` instead of `Code/ZipFile` (which is for inline source code only), and the no-copy steps branch on `RepositoryType` because ECR image functions have no zip download `Location`.
- Scope: the Lambda function itself (code, runtimes, deployment) is not covered here; for serverless runtimes on other platforms see the `cloudflare-workers`, `vercel` and `gcp-run` skills.
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/iac-generator-create-template-from-scanned-resources.html (retrieved 2026-12-02): the command that generates the template whose Lambda function warnings this page resolves. The source page has no code of its own.

## Related

- [iac-generator](./README.md)
- [How to resolve issues with write-only properties in AWS::ApiGateway::RestAPI resources](./generate-iac-apigateway-restapi.md)

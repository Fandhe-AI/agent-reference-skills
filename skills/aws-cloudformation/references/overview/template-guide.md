---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.html
---

# Working with CloudFormation templates

## Signature / Usage

An AWS CloudFormation template defines the AWS resources you want to create, update, or delete as part of a stack. It consists of several sections, but the only required section is the [Resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html) section, which must declare at least one resource. 

You can create templates using the following methods:
- **Template studio** – Edit templates and view their resources in a visual diagram.
- **Text Editor** – Write templates directly in JSON or YAML syntax.
- **IaC generator** – Generate templates from resources provisioned in your account that are not currently managed by CloudFormation. The IaC generator works with a wide range of resource types that are supported by the Cloud Control API in your Region.

This section provides a comprehensive guide on how to use the different sections of a CloudFormation template and how to start creating stack templates. It covers the following topics:

### Where templates get stored

**Amazon S3 bucket**  
You can store CloudFormation templates in an Amazon S3 bucket. When creating or updating a stack, you can specify the S3 URL of the template instead of uploading it directly.

If you upload templates directly through the AWS Management Console or AWS CLI, an S3 bucket is automatically created for you. For more information, see [Create a stack from the CloudFormation console](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-console-create-stack.html).

**Git repository**  
With [Git sync](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/git-sync.html), you can store templates in a Git repository. When creating or updating a stack, you can specify the Git repository location and branch containing the template instead of uploading it directly or referencing an S3 URL. CloudFormation automatically monitors the specified repository and branch for template changes. For more information, see [Create a stack from repository source code with Git sync](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/git-sync-create-stack-from-repository-source-code.html).

### Validating templates

Validate your templates before deployment so that you can find and fix problems earlier. The CloudFormation service and the tools in this section check different parts of a template. You can use them together.

You can check whether a template uses valid JSON or YAML with the [validate-template](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/service_code_examples.html#validate-template-sdk) CLI command or by specifying your template in the AWS Management Console. The console performs this check automatically. These service-side checks don't run the additional property, security, or best-practice checks provided by the following tools:
- [CloudFormation Language Server](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/ide-extension.html) – Get suggestions, documentation, and validation feedback while you write templates in an editor.
- [CloudFormation Linter](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-lint.html) – Check resource properties, allowed values, and common problems from the command line, an editor, or an automated build.
- [CloudFormation Validate](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-validate.html) – Run local, offline checks from the command line or a library, and add custom rules in Common Expression Language (CEL), Rego, or Guard. AWS CDK uses this validator automatically after it synthesizes your templates.
- [CloudFormation Guard](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-guard.html) – Write policy rules and check templates against your organization's security, compliance, and governance requirements.

#### Use with AI coding agents

AI coding agents can help you author, validate, and troubleshoot CloudFormation templates using the `aws-cloudformation` skill from the [Agent Toolkit for AWS](https://github.com/aws/agent-toolkit-for-aws) on GitHub. For installation instructions, see [Agent setup guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/agent-setup-guide.html).

#### Understand validation scope

Local tools check the template and the rules that you give them. They can't guarantee that deployment will succeed with the current resources, permissions, and quotas in an AWS account and AWS Region. Before deployment, review a change set and fix any problems reported by the CloudFormation service.

### Getting started with templates

To get started with creating a CloudFormation template, follow these steps:

1. **Choose resources** – Identify the AWS resources you want to include in your stack, such as EC2 instances, VPCs, security groups, and more.

1. **Write the template** – Write the template in JSON or YAML format, defining the resources and their properties.

1. **Save the template** – Save the template locally with a file extension like: `.json`, `.yaml`, or `.txt`.

1. **Validate the template** – Validate the template using the methods described in the [Validating templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.html#template-validation) section.

1. **Create a stack** – Create a stack using the validated template. 

#### Plan to use the CloudFormation template reference

As you write your templates, you can find documentation for the detailed syntax for different resource types in the [AWS resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-template-resource-type-ref.html).

Often, your stack templates will require intrinsic functions to assign property values that are not available until runtime and special attributes to control the behavior of resources. As you write your template, refer to the following resources for guidance:
- [Intrinsic function reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference.html) – Some commonly used intrinsic functions include:
  - `Ref` – Retrieves the value of a parameter or the physical ID of a resource.
  - `Sub` – Substitutes placeholders in strings with actual values.
  - `GetAtt` – Returns the value of an attribute from a resource in the template.
  - `Join` – Joins a set of values into a single string.
- [Resource attribute reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-product-attribute-reference.html) – Some commonly used special attributes include:
  - `DependsOn` – Use this attribute to specify that one resource must be created after another.
  - `DeletionPolicy` – Use this attribute to specify how CloudFormation should handle the deletion of a resource.

### Sample templates

CloudFormation provides open-source stack templates that you can use to get started. For more information, see [CloudFormation Sample Templates](https://github.com/aws-cloudformation/aws-cloudformation-templates) on GitHub.

Keep in mind that these templates are not meant to be production-ready. You should take the time to learn how they work, adapt them to your needs, and make sure that they meet your company's compliance standards.

Each template in this repository passes [CloudFormation Linter](https://github.com/aws-cloudformation/cfn-lint) (cfn-lint) checks, and also a basic set of AWS CloudFormation Guard rules based on the Center for Internet Security (CIS) Top 20, with exceptions for some rules where it made sense to keep the sample focused on a single use case.

### The CloudFormation Template Reference Guide

Detailed information about the resources and components available for creating CloudFormation templates can now be found in the [CloudFormation Template Reference Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/introduction.html). This guide serves as a technical reference for templates and complements the getting started content in the CloudFormation User Guide. 

The *CloudFormation Template Reference Guide* provides details about:
- Resource types and their properties
- `DeletionPolicy` and other resource-level attributes
- Intrinsic functions, such as `Ref` and `Sub`
- Transforms (CloudFormation macros)
- Helper scripts for EC2 instance configuration
- Machine-readable resource type definitions

This guide is regularly updated to reflect:
- New resource types
- Property changes
- New return values
- Documentation updates

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-formats.html

```yaml
---
AWSTemplateFormatVersion: {{version date}}

Description:
  {{String}}

Metadata:
  {{template metadata}}

Parameters:
  {{set of parameters}}

Rules:
  {{set of rules}}

Mappings:
  {{set of mappings}}

Conditions:
  {{set of conditions}}

Transform:
  {{set of transforms}}

Resources:
  {{set of resources}}

Outputs:
  {{set of outputs}}
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-guide.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/link-to-reference-guide.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/link-to-reference-guide.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "The CloudFormation Template Reference Guide" (decision 2026-12-02).
- Omitted: the Topics link list (page navigation and thumbnails).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-formats.html (retrieved 2026-12-02): the source page has no code, so the YAML template skeleton from the same unit is borrowed because this page introduces working with templates.
- CloudFormation is AWS infrastructure as code. For Google Cloud infrastructure as code see the gcp-iac skill; for defining CloudFormation templates through programming-language constructs see the aws-cdk skill. CDK for Terraform is out of scope.
- Caution: the source says an S3 bucket is automatically created when templates are uploaded through the AWS Management Console or AWS CLI. This applies to the console upload. The AWS CLI `create-stack` / `update-stack` with `--template-body file://...` sends the template body to the API and does not store it in S3; to use S3, upload the template yourself and pass `--template-url`.

## Related

- [overview](./README.md)
- [Template formats](../getting-started/template-formats.md)

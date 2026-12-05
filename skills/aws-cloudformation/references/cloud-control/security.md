---
source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/security.html
---

# Security in AWS Cloud Control API

## Signature / Usage

Cloud security at AWS is the highest priority. As an AWS customer, you benefit from a data center and network architecture that's built to meet the requirements of the most security-sensitive organizations.

Security is a shared responsibility between AWS and you. The [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) describes this as security *of* the cloud and security *in* the cloud:
- **Security of the cloud** – AWS is responsible for protecting the infrastructure that runs AWS services in the AWS Cloud. AWS also provides you with services that you can use securely. Third-party auditors regularly test and verify the effectiveness of our security as part of the [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/). To learn about the compliance programs that apply to Cloud Control API, see [AWS Services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/).
- **Security in the cloud** – Your responsibility is determined by the AWS service that you use. You are also responsible for other factors including the sensitivity of your data, your company’s requirements, and applicable laws and regulations.

Cloud Control API inherits its security architecture from CloudFormation and operates within the AWS shared responsibility model. To meet your security and compliance objectives when using Cloud Control API, you must configure CloudFormation security controls. For guidance on applying the shared responsibility model with CloudFormation, see the [Security](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security.html) section in the *AWS CloudFormation User Guide*. You can also learn how to use other AWS services that help you to monitor and secure your CloudFormation and Cloud Control API resources.

### IAM policy actions for Cloud Control API

You must create and assign AWS Identity and Access Management (IAM) policies that give an IAM identity (such as a user or role) permission to call the Cloud Control API API actions they need.

In the `Action` element of your IAM policy statement, you can specify any API action that Cloud Control API offers. You must prefix the action name with the lowercase string `cloudformation:`, as shown in the following example.

```json
"Action": "cloudformation:CreateResource"
```

To see a list of Cloud Control API actions, see [Actions, resources, and condition keys for AWS Cloud Control API](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awscloudcontrolapi.html) in the *Service Authorization Reference*.

**Example policy to manage Cloud Control API resources**  
The following shows an example of a policy that grants create, read, update, and list (but not delete) resource actions.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement":[{
        "Effect":"Allow",
        "Action":[
            "cloudformation:CreateResource",
            "cloudformation:GetResource",
            "cloudformation:UpdateResource",
            "cloudformation:ListResources"
        ],
        "Resource":"*"
    }]
}
```

### Cloud Control API differences

Cloud Control API and CloudFormation have several important differences: 

For IAM:
- Cloud Control API doesn't currently support resource-level permissions, which is the ability to use ARNs to specify individual resources in IAM policies.
- Cloud Control API doesn't currently support the use of service-specific condition keys in the IAM policies that control access to Cloud Control API resources.

For more information, see [Actions, resources, and condition keys for AWS Cloud Control API](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awscloudcontrolapi.html) in the *Service Authorization Reference*.

Additional differences:
- Cloud Control API doesn't currently support custom resources. For information about CloudFormation custom resources, see [Create custom provisioning logic with custom resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-custom-resources.html) in the *AWS CloudFormation User Guide*.
- When activity occurs in Cloud Control API and is recorded in AWS CloudTrail, the event source is listed as `cloudcontrolapi.amazonaws.com`. For information about CloudTrail logging for Cloud Control API operations, see [Logging AWS CloudFormation API calls with AWS CloudTrail](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-api-logging-cloudtrail.html) in the *AWS CloudFormation User Guide*.

### Account scope limitation

Cloud Control API provides a set of APIs for performing CRUDL (Create, Read, Update, Delete, List) operations on AWS resources. When using the Cloud Control API, you can only perform CRUDL operations on AWS resources within your own AWS account. You cannot perform these operations on AWS resources that belong to other AWS accounts.

### CloudFormation Hooks

AWS CloudFormation Hooks is a feature that you can use to ensure that your AWS Cloud Control API resources are compliant with your organization's security, operational, and cost optimization best practices. With Hooks, you can provide code that proactively inspects the configuration of your resources before provisioning. If non-compliant resources are found, Cloud Control API either fails the operation and prevents the resources from being provisioned, or emits a warning and allows the provisioning operation to continue. You can use Hooks to evaluate your Cloud Control API resource configurations prior to create and update operations.

#### Creating a Hook to validate Cloud Control API resource configurations

You can create a Hook to validate your Cloud Control API resource configuration using either the CloudFormation console, the AWS Command Line Interface (AWS CLI), or CloudFormation. For more information, see [Creating and managing AWS CloudFormation Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/creating-and-managing-hooks.html).

#### Targeting Cloud Control API for validation

You can configure your CloudFormation Hooks to target `CLOUD_CONTROL` operations in your Hook’s `TargetOperations` configuration.

For more information on using `TargetOperations` with Guard Hooks, see [Write Guard rules to evaluate resources for Guard Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/guard-hooks-write-rules.html).

For more information on using `TargetOperations` with Lambda Hooks, see [Create Lambda functions to evaluate resources for Lambda Hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/hooks-userguide/lambda-hooks-create-lambda-function.html).

#### Reviewing Hook invocation results

You can view the results of your invocation by calling `GetResourceRequestStatus` using the `RequestToken`.

## Notes

- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/security.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/security.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16)
- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/security-hooks.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/security-hooks.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16): merged as "CloudFormation Hooks" (decision 2026-12-02).
- Omitted: the tab markers (`------`, `[ JSON ]`, `****`) of the source's policy example; the JSON policy is kept under the "JSON" subsection.
- Safety: the example policy `Allow`s the listed actions on `"Resource": "*"` and is intentionally broad; narrow the actions to what the identity needs before real use. The same page states that Cloud Control API does not currently support resource-level permissions.

## Related

- [cloud-control](./README.md)
- [Cloud Control API and interface VPC endpoints (AWS PrivateLink)](./vpc-interface-endpoints.md)
- [Cloud Control API resource operations](./resource-operations.md)
- [What is AWS Cloud Control API?](./what-is-cloudcontrolapi.md)

---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-best-practices.html
---

# Security best practices for CloudFormation

## Signature / Usage

CloudFormation provides a number of security features to consider as you develop and implement your own security policies. The following best practices are general guidelines and don’t represent a complete security solution. Because these best practices might not be appropriate or sufficient for your environment, treat them as helpful considerations rather than prescriptions.

### Use IAM to control access

IAM is an AWS service that you can use to manage users and their permissions in AWS. You can use IAM with CloudFormation to specify what CloudFormation actions users can perform, such as viewing stack templates, creating stacks, or deleting stacks. Furthermore, anyone managing CloudFormation stacks will require permissions to resources within those stacks. For example, if users want to use CloudFormation to launch, update, or terminate Amazon EC2 instances, they must have permission to call the relevant Amazon EC2 actions.

In most cases, users require full access to manage all of the resources in a template. CloudFormation makes calls to create, modify, and delete those resources on their behalf. To separate permissions between a user and the CloudFormation service, use a service role. CloudFormation uses the service role's policy to make calls instead of the user's policy. For more information, see [CloudFormation service role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html).

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html

```json
"Action": "cloudformation:Get*"
```

### Do not embed credentials in your templates

Rather than embedding sensitive information in your CloudFormation templates, we recommend you use *dynamic references* in your stack template.

Dynamic references provide a compact, powerful way for you to reference external values that are stored and managed in other services, such as the AWS Systems Manager Parameter Store or AWS Secrets Manager. When you use a dynamic reference, CloudFormation retrieves the value of the specified reference when necessary during stack and change set operations, and passes the value to the appropriate resource. However, CloudFormation never stores the actual reference value. For more information, see [Get values stored in other services using dynamic references](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/dynamic-references.html).

[AWS Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/intro.html) helps you to securely encrypt, store, and retrieve credentials for your databases and other services. The [AWS Systems Manager Parameter Store](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-parameter-store.html) provides secure, hierarchical storage for configuration data management. 

For more information on defining template parameters, see [CloudFormation template Parameters syntax](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/parameters-section-structure.html).

### Use AWS CloudTrail to log CloudFormation calls

AWS CloudTrail tracks anyone making CloudFormation API calls in your AWS account. API calls are logged whenever anyone uses the CloudFormation API, the CloudFormation console, a back-end console, or CloudFormation AWS CLI commands. Enable logging and specify an Amazon S3 bucket to store the logs. That way, if you ever need to, you can audit who made what CloudFormation call in your account. For more information, see [Logging CloudFormation API calls with AWS CloudTrail](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-api-logging-cloudtrail.html).

### Resilience in CloudFormation

The AWS global infrastructure is built around AWS Regions and Availability Zones. AWS Regions provide multiple physically separated and isolated Availability Zones, which are connected with low-latency, high-throughput, and highly redundant networking. With Availability Zones, you can design and operate applications and databases that automatically fail over between zones without interruption. Availability Zones are more highly available, fault tolerant, and scalable than traditional single or multiple data center infrastructures. 

For more information about AWS Regions and Availability Zones, see [AWS Global Infrastructure](https://aws.amazon.com/about-aws/global-infrastructure/).

### Compliance validation for CloudFormation

Our new AWS sign-up experience is not designed for regulated workloads. If you're using our new AWS sign-up experience, but you want to use AWS for regulated workloads, you can [sign up for AWS (advanced)](https://docs.aws.amazon.com/accounts/latest/reference/getting-started.html) or [activate advanced features](https://docs.aws.amazon.com/accounts/latest/reference/activate-advanced-features.html) for your AWS environment.

To learn whether an AWS service is within the scope of specific compliance programs, see [AWS services in Scope by Compliance Program](https://aws.amazon.com/compliance/services-in-scope/) and choose the compliance program that you are interested in. For general information, see [AWS Compliance Programs](https://aws.amazon.com/compliance/programs/).

You can download third-party audit reports using AWS Artifact. For more information, see [Downloading Reports in AWS Artifact](https://docs.aws.amazon.com/artifact/latest/ug/downloading-documents.html).

Your compliance responsibility when using AWS services is determined by the sensitivity of your data, your company's compliance objectives, and applicable laws and regulations. For more information about your compliance responsibility when using AWS services, see [AWS Security Documentation](https://docs.aws.amazon.com/security/).

### Configuration and vulnerability analysis in CloudFormation

Configuration and IT controls are a shared responsibility between AWS and you, our customer. For more information, see the AWS [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/).

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-best-practices.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-best-practices.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/disaster-recovery-resiliency.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/disaster-recovery-resiliency.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Resilience in CloudFormation" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-compliance.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cloudformation-compliance.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Compliance validation for CloudFormation" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/vulnerability-analysis-and-management.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/vulnerability-analysis-and-management.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Configuration and vulnerability analysis in CloudFormation" (decision 2026-12-02).
- Omitted: the Topics link list (page navigation).
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html (retrieved 2026-12-02): the section "Use IAM to control access" recommends IAM to control CloudFormation access, and this page shows IAM policy examples for it.

## Related

- [security](./README.md)
- [Protect CloudFormation stacks from being deleted](./using-cfn-protect-stacks.md)
- [Prevent updates to stack resources](./protect-stack-resources.md)
- [Data protection in CloudFormation](./security-data-protection.md)
- [Control CloudFormation access with AWS Identity and Access Management](./control-access-with-iam.md)
- [Example IAM identity-based policies for CloudFormation](./security-iam-id-based-policy-examples.md)
- [AWS managed policies for AWS CloudFormation](./security-iam-awsmanpol.md)
- [Cross-service confused deputy prevention](./cross-service-confused-deputy-prevention.md)
- [Forward access sessions (FAS) requests and permission evaluation](./fas-requests-and-permission-evaluation.md)
- [Logging CloudFormation API calls with AWS CloudTrail](./cfn-api-logging-cloudtrail.md)
- [Access CloudFormation using an interface endpoint (AWS PrivateLink)](./vpc-interface-endpoints.md)

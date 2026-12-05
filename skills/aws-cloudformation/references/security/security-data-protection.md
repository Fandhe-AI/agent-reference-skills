---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-data-protection.html
---

# Data protection in CloudFormation

## Signature / Usage

The AWS [shared responsibility model](https://aws.amazon.com/compliance/shared-responsibility-model/) applies to data protection in AWS CloudFormation. As described in this model, AWS is responsible for protecting the global infrastructure that runs all of the AWS Cloud. You are responsible for maintaining control over your content that is hosted on this infrastructure. You are also responsible for the security configuration and management tasks for the AWS services that you use. For more information about data privacy, see [Data Privacy FAQ](https://aws.amazon.com/compliance/data-privacy-faq/).  For information about data protection in Europe, see the [General Data Protection Regulation (GDPR) Center](https://aws.amazon.com/compliance/gdpr-center/). 

For data protection purposes, we recommend that you protect AWS account credentials and set up individual users with AWS IAM Identity Center or AWS Identity and Access Management (IAM). That way, each user is given only the permissions necessary to fulfill their job duties. We also recommend that you secure your data in the following ways:
- Use multi-factor authentication (MFA) with each account.
- Use SSL/TLS to communicate with AWS resources. We require TLS 1.2 and recommend TLS 1.3.
- Set up API and user activity logging with AWS CloudTrail. For information about using CloudTrail trails to capture AWS activities, see [Working with CloudTrail trails](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-trails.html) in the *AWS CloudTrail User Guide*.
- Use AWS encryption solutions, along with all default security controls within AWS services.
- Use advanced managed security services such as Amazon Macie, which assists in discovering and securing sensitive data that is stored in Amazon S3.
- If you require FIPS 140-3 validated cryptographic modules when accessing AWS through a command line interface or an API, use a FIPS endpoint. For more information about the available FIPS endpoints, see [Federal Information Processing Standard (FIPS) 140-3](https://aws.amazon.com/compliance/fips/).

We strongly recommend that you never put confidential or sensitive information, such as your customers' email addresses, into tags or free-form text fields such as a **Name** field. This includes when you work with CloudFormation or other AWS services using the console, API, AWS CLI, or AWS SDKs. Any data that you enter into tags or free-form text fields used for names may be used for billing or diagnostic logs. If you provide a URL to an external server, we strongly recommend that you do not include credentials information in the URL to validate your request to that server.

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-api-logging-cloudtrail.html

```json
{
  "eventVersion": "1.01",
  "userIdentity": {
    "type": "IAMUser",
    "principalId": "AIDAABCDEFGHIJKLNMOPQ",
    "arn": "arn:aws:iam::012345678910:user/Alice",
    "accountId": "012345678910",
    "accessKeyId": "AKIDEXAMPLE",
    "userName": "Alice"
  },
  "eventTime": "2014-03-24T21:02:43Z",
  "eventSource": "cloudformation.amazonaws.com",
  "eventName": "CreateStack",
  "awsRegion": "us-east-1",
  "sourceIPAddress": "127.0.0.1",
  "userAgent": "aws-cli/1.2.11 Python/2.7.4 Linux/2.6.18-164.el5",
  "requestParameters": {
    "templateURL": "{{templateURL}}",
    "tags": [
      {
        "key": "test",
        "value": "tag"
      }
    ],
    "stackName": "my-test-stack",
    "disableRollback": true,
    "parameters": [
      {
        "parameterKey": "password"
      },
      {
        "parameterKey": "securitygroup"
      }
    ]
  },
  "responseElements": {
    "stackId": "arn:aws:cloudformation:us-east-1:012345678910:stack/my-test-stack/a38e6a60-b397-11e3-b0fc-08002755629e"
  },
  "requestID": "9f960720-b397-11e3-bb75-a5b75389b02d",
  "eventID": "9bf6cfb8-83e1-4589-9a70-b971e727099b"
}
```

### Encryption at rest

Following the AWS shared responsibility model, CloudFormation stores your data encrypted at rest. Customers are responsible for setting encryption and storage policies for data stored in their accounts. For example, we recommend enabling at-rest encryption for templates and other data stored in S3 buckets or SNS topics. Customers similarly define encryption settings for any data storage systems provisioned by CloudFormation.

### Encryption in transit

CloudFormation uses encrypted channels for service communications under the shared responsibility model.

### Internetwork traffic privacy

CloudFormation service communications are securely encrypted by default between Regions or Availability Zones.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-data-protection.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-data-protection.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/cfn-api-logging-cloudtrail.html (retrieved 2026-12-02): the page recommends logging API and user activity with CloudTrail, and this page shows what a CloudFormation CloudTrail log entry looks like.
- Distance: this page covers IAM and IAM Identity Center for CloudFormation access only; for GitHub Actions OIDC federation see `github-docs`, and for organization administration of other vendors see `anthropic-admin-platform` and `openai-platform-ops`.

## Related

- [security](./README.md)
- [Protect CloudFormation stacks from being deleted](./using-cfn-protect-stacks.md)
- [Prevent updates to stack resources](./protect-stack-resources.md)
- [Control CloudFormation access with AWS Identity and Access Management](./control-access-with-iam.md)
- [Example IAM identity-based policies for CloudFormation](./security-iam-id-based-policy-examples.md)
- [AWS managed policies for AWS CloudFormation](./security-iam-awsmanpol.md)
- [Cross-service confused deputy prevention](./cross-service-confused-deputy-prevention.md)
- [Forward access sessions (FAS) requests and permission evaluation](./fas-requests-and-permission-evaluation.md)
- [Logging CloudFormation API calls with AWS CloudTrail](./cfn-api-logging-cloudtrail.md)
- [Security best practices for CloudFormation](./security-best-practices.md)
- [Access CloudFormation using an interface endpoint (AWS PrivateLink)](./vpc-interface-endpoints.md)

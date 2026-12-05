---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-using-cloudtrail.html
---

# Logging IAM Identity Center API calls with AWS CloudTrail

## Signature / Usage

AWS IAM Identity Center is integrated with AWS CloudTrail, a service that provides a record of actions taken by a user, role, or an AWS service in IAM Identity Center. CloudTrail captures API calls for IAM Identity Center as events. The calls captured include calls from the IAM Identity Center console and code calls to the IAM Identity Center API operations. If you create a [trail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-concepts.html#cloudtrail-concepts-trails), you can enable continuous delivery of CloudTrail events to an Amazon S3 bucket, including events for IAM Identity Center. If you do not configure a trail, you can still view the most recent events in the CloudTrail console in **Event history**. Using the information collected by CloudTrail, you can determine the request that was made to IAM Identity Center, the IP address from which the request was made, who made the request, when it was made, and additional details.

To learn more about CloudTrail, see the [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-user-guide.html).

The following table summarizes the CloudTrail events of IAM Identity Center, their CloudTrail event sources, and matching APIs. Refer to the [IAM Identity Center API references](https://docs.aws.amazon.com/singlesignon/) to learn more about the APIs.

> [!NOTE]
> There is an additional group of CloudTrail events, referred to as Sign-in, which AWS emits for signing in to AWS as an IAM Identity Center user. These events have no matching public APIs, and therefore aren't listed in the API references.

| CloudTrail events | Public APIs | Description | CloudTrail event sources |
| --- | --- | --- | --- |
| [IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/sso-info-in-cloudtrail.html#cloudtrail-events-iam-identity-center-operations) | [IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/APIReference/welcome.html) | The IAM Identity Center APIs enable the management of permission sets, applications, trusted token issuers, account and application assignments, IAM Identity Center instances, and tags. | sso.amazonaws.com |
| [Identity Store](https://docs.aws.amazon.com/singlesignon/latest/userguide/sso-info-in-cloudtrail.html#cloudtrail-events-identity-store-operations) | [Identity Store](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/welcome.html) | The Identity Store APIs enable the management of the life cycle of your workforce's users and groups, and the users' group memberships. Also, they support the management of users' MFA devices. |  sso-directory.amazonaws.com, identitystore.amazonaws.com  |
| [OIDC](https://docs.aws.amazon.com/singlesignon/latest/userguide/sso-info-in-cloudtrail.html#cloudtrail-events-oidc-operations) | [OIDC](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/Welcome.html) | The OIDC APIs support trusted identity propagation, and sign-in to AWS CLI and IDE toolkits as an already authenticated IAM Identity Center user. |  sso.amazonaws.com, sso-oauth.amazonaws.com  |
| [AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/sso-info-in-cloudtrail.html#cloudtrail-events-access-portal-operations) | [AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/PortalAPIReference/Welcome.html) | The AWS access portal APIs support the operations of the AWS access portal and users getting account credentials through the AWS CLI. | sso.amazonaws.com |
| [SCIM](https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-using-cloudtrail.html) | [SCIM](https://docs.aws.amazon.com/singlesignon/latest/developerguide/what-is-scim.html) | The SCIM APIs support the provisioning of users, groups, and group memberships through the SCIM protocol. See [Logging IAM Identity Center SCIM API calls with AWS CloudTrail](https://docs.aws.amazon.com/singlesignon/latest/userguide/scim-logging-using-cloudtrail.html) for more information. | identitystore-scim.amazonaws.com |
| [AWS Sign-In](https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sign-in-events.html) | No public API | AWS emits Sign-in CloudTrail events for user authentication and federation flows into IAM Identity Center. | signin.amazonaws.com |

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sso-entries.html

```
{
   "Records":[
      {
         "eventVersion":"1.05",
         "userIdentity":{
            "type":"IAMUser",
            "principalId":"AIDAJAIENLMexample",
            "arn":"arn:aws:iam::08966example:user/samadams",
            "accountId":"111122223333",
            "accessKeyId":"AKIAIIJM2K4example",
            "userName":"samadams"
         },
         "eventTime":"2017-11-29T22:39:43Z",
         "eventSource":"sso.amazonaws.com",
         "eventName":"DescribePermissionsPolicies",
         "awsRegion":"us-east-1",
         "sourceIPAddress":"203.0.113.0",
         "userAgent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_11_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/62.0.3202.94 Safari/537.36",
         "requestParameters":{
            "permissionSetId":"ps-79a0dde74b95ed05"
         },
         "responseElements":null,
         "requestID":"319ac6a1-d556-11e7-a34f-69a333106015",
         "eventID":"a93a952b-13dd-4ae5-a156-d3ad6220b071",
         "readOnly":true,
         "resources":[

         ],
         "eventType":"AwsApiCall",
         "recipientAccountId":"111122223333"
      }
   ]
}
```

### Connect application components with Amazon EventBridge

 You can integrate IAM Identity Center with [Amazon EventBridge](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-what-is.html) to raise events that initiate administrative notifications or invoke automated workflows in response to specific IAM Identity Center actions recorded in CloudTrail events.

 For example, you might configure [EventBridge rules](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rules.html) to detect when a user deletes an application or when IAM Identity Center creates a new group. Depending on your use case, you can route these events to an Amazon SNS topic to notify administrators or invoke additional automation using AWS Lambda, [Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/connect-eventbridge.html), or other [EventBridge-supported services](https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-create-rule.html#eb-create-rule-target).

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-using-cloudtrail.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-using-cloudtrail.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sso-entries.html (retrieved 2026-12-02): the page covers the CloudTrail logging of IAM Identity Center API calls, and the borrowed block is an example CloudTrail log entry for IAM Identity Center.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/eventbridge-integration.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/eventbridge-integration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Connect application components with Amazon EventBridge" (decision 2026-12-02).
- Corrected from the official docs: the source table lists the AWS Sign-In `eventSource` as `signin.amazon.com`; the sign-in event examples in this guide (`sign-in-events-examples.md`) show `signin.amazonaws.com`, which is used here.

## Related

- [identity-center-security](./README.md)
- [EventBridge event message structure](./eventbridge-event-message-structure.md)
- [CloudTrail use cases for IAM Identity Center](./sso-cloudtrail-use-cases.md)

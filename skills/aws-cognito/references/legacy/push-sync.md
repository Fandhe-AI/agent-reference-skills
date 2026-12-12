---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/push-sync.html
---

# Implementing push synchronization

## Signature / Usage

> [!NOTE]
> If you're new to Amazon Cognito Sync, use [AWS AppSync](https://aws.amazon.com/appsync/). Like Amazon Cognito Sync, AWS AppSync is a service for synchronizing application data across devices.
> It enables user data like app preferences or game state to be synchronized. It also extends these capabilities by allowing multiple users to synchronize and collaborate in real time on shared data.

Amazon Cognito automatically tracks the association between identity and devices. Using the push synchronization, or push sync, feature, you can ensure that every instance of a given identity is notified when identity data changes. Push sync ensures that, whenever the sync store data changes for a particular identity, all devices associated with that identity receive a silent push notification informing them of the change.

> [!NOTE]
> Push sync is not supported for JavaScript, Unity, or Xamarin.

Before you can use push sync, you must first set up your account for push sync and enable push sync in the Amazon Cognito console.

### Create an Amazon Simple Notification Service (Amazon SNS) app

Create and configure an Amazon SNS app for your supported platforms, as described in the [SNS Developer Guide](https://docs.aws.amazon.com/sns/latest/dg/SNSMobilePush.html).

### Enable push sync in the Amazon Cognito console

You can enable push sync via the Amazon Cognito console. From the [console home page](https://console.aws.amazon.com/cognito/home):

1. Click the name of the identity pool for which you want to enable push sync. The **Dashboard** page for your identity pool appears.

1. In the top-right corner of the **Dashboard** page, click **Manage Identity Pools**. The **Federated Identities** page appears.

1. Scroll down and click **Push synchronization** to expand it.

1. In the **Service role** dropdown menu, select the IAM role that grants Cognito permission to send an SNS notification. Click **Create role** to create or modify the roles associated with your identity pool in the [AWS IAM Console](https://console.aws.amazon.com/iam/home).

1. Select a platform application, and then click **Save Changes**.

1. Grant SNS Access to Your Application

The following example role trust policy grants Amazon Cognito Sync a limited ability to assume an IAM role. Amazon Cognito Sync can only assume the role when it does so on behalf of both the identity pool in the `aws:SourceArn` condition and the account in the `aws:SourceAccount` condition.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "cognito-sync.amazonaws.com"
            },
            "Action": "sts:AssumeRole",
            "Condition": {
                "StringEquals": {
                    "AWS:SourceAccount": "{{123456789012}}"
                },
                "ArnLike": {
                    "AWS:SourceArn": "arn:aws:cognito-identity:{{us-east-1}}:{{123456789012}}:identitypool/{{us-east-1}}:{{177a950c-2c08-43f0-9983-28727EXAMPLE}}"
                }
            }
        }
    ]
}
```

To learn more about IAM roles, see [Roles (Delegation and Federation)](https://docs.aws.amazon.com/IAM/latest/UserGuide/WorkingWithRoles.html).

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/push-sync.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/push-sync.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Dropped languages: Android, iOS - Objective-C, iOS - Swift (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only). The three sections "Use push sync in your app" of these platforms are the only app-side code of the source page, so none remains.
- Source inconsistency: the source describes the console steps "Click the name of the identity pool ... **Manage Identity Pools** ... **Push synchronization**", while the current console steps (https://docs.aws.amazon.com/cognito/latest/developerguide/identity-pools-sync.html, retrieved 2026-12-11) are "Choose the **Identity pool properties** tab. In **Push synchronization**, select **Edit**". Both texts are kept as in their sources; see [Using Amazon Cognito Sync with identity pools](./identity-pools-sync.md).
- Omitted: the instruction to configure the IAM role with full Amazon SNS access (or create a role with full Amazon SNS access), because it grants broader permissions than publishing to the platform application needs; the trust policy below only limits who can assume the role, not what the role can do.
- Deprecated: https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-sync-availability-change.html (retrieved 2026-12-11) states "Amazon Cognito Sync is no longer open to new customers."
- The source marks user input placeholders with `{{...}}`; they are kept verbatim.
- Distinction: the role trust policy and the Amazon SNS access above are IAM concepts of this feature. For IAM roles, policies and AWS STS see the `aws-iam` skill.
- Mechanical change: heading levels are shifted under the template sections; the tab group of the policy is written as a heading; the Note call-outs are written as GitHub alerts; the wording is unchanged.

## Related

- [README](./README.md)
- [Amazon Cognito Sync](./cognito-sync.md)
- [Using Amazon Cognito Sync with identity pools](./identity-pools-sync.md)
- [Synchronizing data across clients](./synchronizing-data.md)

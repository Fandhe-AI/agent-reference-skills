---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_chatbot-readme.html
---

# AWS::Chatbot Construct Library

## Signature / Usage

AWS Chatbot is an AWS service that enables DevOps and software development teams to use Slack chat rooms to monitor and respond to operational events in their AWS Cloud. AWS Chatbot processes AWS service notifications from Amazon Simple Notification Service (Amazon SNS), and forwards them to Slack chat rooms so teams can analyze and act on them immediately, regardless of location.

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

```ts
import * as chatbot from 'aws-cdk-lib/aws-chatbot';
import * as sns from 'aws-cdk-lib/aws-sns';
import * as iam from 'aws-cdk-lib/aws-iam';

const slackChannel = new chatbot.SlackChannelConfiguration(this, 'MySlackChannel', {
  slackChannelConfigurationName: 'YOUR_CHANNEL_NAME',
  slackWorkspaceId: 'YOUR_SLACK_WORKSPACE_ID',
  slackChannelId: 'YOUR_SLACK_CHANNEL_ID',
});

slackChannel.addToRolePolicy(new iam.PolicyStatement({
  effect: iam.Effect.ALLOW,
  actions: [
    's3:GetObject',
  ],
  resources: ['arn:aws:s3:::abc/xyz/123.txt'],
}));

slackChannel.addNotificationTopic(new sns.Topic(this, 'MyTopic'));
```

### Log Group

Slack channel configuration automatically create a log group with the name `/aws/chatbot/<configuration-name>` in `us-east-1` upon first execution with
log data set to never expire.

The `logRetention` property can be used to set a different expiration period. A log group will be created if not already exists.
If the log group already exists, its expiration will be configured to the value specified in this construct (never expire, by default).

By default, CDK uses the AWS SDK retry options when interacting with the log group. The `logRetentionRetryOptions` property
allows you to customize the maximum number of retries and base backoff duration.

*Note* that, if `logRetention` is set, a [CloudFormation custom
resource](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-cfn-customresource.html) is added
to the stack that pre-creates the log group as part of the stack deployment, if it already doesn't exist, and sets the
correct log retention period (never expire, by default).

### Guardrails

By default slack channel will use `AdministratorAccess` managed policy as guardrail policy.
The `guardrailPolicies` property can be used to set a different set of managed policies.

### User Role Requirement

Administrators can [require user roles](https://docs.aws.amazon.com/chatbot/latest/adminguide/understanding-permissions.html#user-role-requirement) for all current channel members and channels and all channels created in the future by enabling a user role requirement.

You can configure this feature by setting the `userRoleRequired` property.

```ts
import * as chatbot from 'aws-cdk-lib/aws-chatbot';

const slackChannel = new chatbot.SlackChannelConfiguration(this, 'MySlackChannel', {
  slackChannelConfigurationName: 'YOUR_CHANNEL_NAME',
  slackWorkspaceId: 'YOUR_SLACK_WORKSPACE_ID',
  slackChannelId: 'YOUR_SLACK_CHANNEL_ID',
  userRoleRequired: true,
});
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_chatbot-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012); the wording is unchanged.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnCustomAction ↔ AWS::Chatbot::CustomAction, CfnMicrosoftTeamsChannelConfiguration ↔ AWS::Chatbot::MicrosoftTeamsChannelConfiguration, CfnSlackChannelConfiguration ↔ AWS::Chatbot::SlackChannelConfiguration
- Caution: per the "Guardrails" section, a Slack channel configuration uses the `AdministratorAccess` managed policy as its guardrail policy by default; set `guardrailPolicies` to a narrower set of managed policies for real use.
- Distance: AWS Chatbot forwards AWS notifications from Amazon SNS to Slack chat rooms. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

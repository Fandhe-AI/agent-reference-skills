---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_codestarnotifications-readme.html
---

# AWS CodeStarNotifications Construct Library

## Signature / Usage

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

### NotificationRule

The `NotificationRule` construct defines an AWS CodeStarNotifications rule.
The rule specifies the events you want notifications about and the targets
(such as Amazon SNS topics or AWS Chatbot clients configured for Slack)
where you want to receive them.
Notification targets are objects that implement the `INotificationRuleTarget`
interface and notification source is object that implement the `INotificationRuleSource` interface.

### Notification Targets

This module includes classes that implement the `INotificationRuleTarget` interface for SNS and slack in AWS Chatbot.

The following targets are supported:

- `SNS`: specify event and notify to SNS topic.
- `AWS Chatbot`: specify event and notify to slack channel and only support `SlackChannelConfiguration`.

### Examples

```ts
import * as notifications from 'aws-cdk-lib/aws-codestarnotifications';
import * as codebuild from 'aws-cdk-lib/aws-codebuild';
import * as sns from 'aws-cdk-lib/aws-sns';
import * as chatbot from 'aws-cdk-lib/aws-chatbot';

const project = new codebuild.PipelineProject(this, 'MyProject');

const topic = new sns.Topic(this, 'MyTopic1');

const slack = new chatbot.SlackChannelConfiguration(this, 'MySlackChannel', {
  slackChannelConfigurationName: 'YOUR_CHANNEL_NAME',
  slackWorkspaceId: 'YOUR_SLACK_WORKSPACE_ID',
  slackChannelId: 'YOUR_SLACK_CHANNEL_ID',
});

const rule = new notifications.NotificationRule(this, 'NotificationRule', {
  source: project,
  events: [
    'codebuild-project-build-state-succeeded',
    'codebuild-project-build-state-failed',
  ],
  targets: [topic],
  notificationRuleName: 'MyNotificationRuleName',
  enabled: true, // The default is true
  detailType: notifications.DetailType.FULL, // The default is FULL
  createdBy: 'Jone Doe',
});
rule.addTarget(slack);
```

### Notification Source

This module includes classes that implement the `INotificationRuleSource` interface for AWS CodeBuild,
AWS CodePipeline and will support AWS CodeCommit, AWS CodeDeploy in future.

The following sources are supported:

- `AWS CodeBuild`: support codebuild project to trigger notification when event specified.
- `AWS CodePipeline`: support codepipeline to trigger notification when event specified.

### Events

For the complete list of supported event types for CodeBuild and CodePipeline, see:

- [Events for notification rules on build projects](https://docs.aws.amazon.com/dtconsole/latest/userguide/concepts.html#events-ref-buildproject).
- [Events for notification rules on pipelines](https://docs.aws.amazon.com/dtconsole/latest/userguide/concepts.html#events-ref-pipeline).

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_codestarnotifications-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Mechanical change: heading levels are shifted under the template sections; `*` list markers are written as `-` (MD004); consecutive blank lines outside code blocks are collapsed to one (MD012); the wording is unchanged.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnNotificationRule ↔ AWS::CodeStarNotifications::NotificationRule
- Distance: AWS CodeStarNotifications sends events of AWS developer tools (CodeCommit, CodeBuild, CodePipeline) to SNS topics and AWS Chatbot; chat notifications from GitHub correspond to the github-docs skill. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.
- Source inconsistency: the "Notification Source" text says AWS CodeCommit and AWS CodeDeploy will be supported "in future". In the same module version, AWS CodeCommit already supports notification rules (`Repository.notifyOnPullRequestCreated` and the other `notifyOnXxx()` methods, see the aws-codecommit page); the module README for CodeCommit shows them. Treat the sentence as outdated for CodeCommit.

## Related

- [construct-library](./README.md)
- [AWS CodeCommit Construct Library](./aws-codecommit.md)
- [AWS CodePipeline Construct Library](./aws-codepipeline.md)
- [AWS CodeBuild Construct Library](./aws-codebuild.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

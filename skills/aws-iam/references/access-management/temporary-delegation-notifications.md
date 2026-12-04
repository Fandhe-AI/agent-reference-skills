---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-notifications.html
---

# Notifications

## Signature / Usage

IAM temporary delegation integrates with AWS User Notifications to help you stay informed about delegation request state changes. Notifications are particularly useful for administrators who need to review and approve delegation requests.

With AWS User Notifications, you can configure alerts to be delivered through multiple channels, including email, Amazon Simple Notification Service (SNS), AWS Chatbot for Slack or Microsoft Teams, and AWS Console Mobile Application. This ensures that the right people are notified at the right time, enabling faster response to pending approvals or awareness of access changes. You can also customize which events trigger notifications based on your organization's needs and security requirements.

### Available Notification Events

You can subscribe to receive notifications for the following IAM temporary delegation events:

- IAM Temporary Delegation Request Created
- IAM Temporary Delegation Request Assigned
- IAM Temporary Delegation Request Pending Approval
- IAM Temporary Delegation Request Rejected
- IAM Temporary Delegation Request Accepted
- IAM Temporary Delegation Request Finalized
- IAM Temporary Delegation Request Expired

### Configuring Notifications

To configure notifications for IAM temporary delegation events:

1. Open the AWS User Notifications console

1. Create or update a notification configuration

1. Select AWS IAM as the service

1. Choose which delegation request events you want to be notified about

1. Configure your delivery channels (email, AWS Chatbot, etc.)

For detailed instructions on configuring AWS User Notifications, including setting up delivery channels and managing notification rules, see the AWS User Notifications documentation.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-building-integration.html

The following message is not a notification that you receive through AWS User Notifications. It is the StateChange message that AWS publishes to the Amazon SNS topic a partner specifies in `CreateDelegationRequest`, shown here only to illustrate a delegation request state change event.

```json
{
  "Type": "Notification",
  "MessageId": "61ee8ad4-6eec-56b5-8f3d-eba57556aa13",
  "TopicArn": "arn:aws:sns:us-east-1:123456789012:partner-notifications",
  "Message": "{\"RequestorWorkflowId\":\"workflow-12345\",\"Type\":\"StateChange\",\"RequestId\":\"dr-abc123\",\"State\":\"ACCEPTED\",\"OwnerAccountId\":\"111122223333\",\"UpdatedAt\":\"2025-01-15T10:30:00.123Z\"}",
  "Timestamp": "2025-01-15T10:30:00.456Z",
  "SignatureVersion": "1",
  "Signature": "...",
  "SigningCertURL": "...",
  "UnsubscribeURL": "..."
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-notifications.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-notifications.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/temporary-delegation-building-integration.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes notifications about delegation requests, and the borrowed example is the partner-side StateChange message published to the SNS topic specified in `CreateDelegationRequest`, a separate path from the AWS User Notifications subscriptions described on this page.

## Related

- [access-management](./README.md)
- [Revoke Temporary delegation access](./temporary-delegation-revoke-access.md)
- [CloudTrail](./temporary-delegation-cloudtrail.md)
- [IAM temporary delegation](./access-policies-temporary-delegation.md)

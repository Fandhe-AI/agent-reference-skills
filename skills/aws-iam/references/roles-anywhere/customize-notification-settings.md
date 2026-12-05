---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html
---

# Customize notification settings in IAM Roles Anywhere

## Signature / Usage

 You can customize notification settings based on your [public key infrastructure](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/public-key-infrastructure.html). These settings are attached to your trust anchor and allow you to define custom thresholds for a notification event. IAM Roles Anywhere will consume these settings while evaluating for a notification event to send metrics/events/notifications through their respective notification channels. 

**Topics**
- [Notification events](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-setting-event)
- [Notification channels](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-setting-channel)
- [IAM Roles Anywhere default notification settings](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-settings-default)
- [Notification evaluation criteria](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-evaluation)
- [Configuring custom notification threshold (console)](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/how-to-configure-custom-notification-settings.html)
- [Disabling a notification setting (console)](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/how-to-disable-notification-for-end-entity-certificate-expiry.html)

### Notification events
- **CA certificate expiry**: IAM Roles Anywhere sends notification when a certificate authority (CA) in your trust anchor is approaching expiry.
- **End-entity certificate expiry**: IAM Roles Anywhere sends notification when your end-entity certificate used to vend temporary security credentials is expiring soon.

### Notification channels

> [!NOTE]
> Notification channel with a value of `ALL` will apply the custom settings to all the channels listed below.
> - [Amazon CloudWatch metrics](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-cloudwatch.html)
> - [Amazon EventBridge events](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-events.html)
> - [AWS Health notifications](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-events.html)

### IAM Roles Anywhere default notification settings

 Following are the default notification settings IAM Roles Anywhere has defined. These values are applied in the absence of custom notification settings. 

| Event | Channel | Threshold | Enabled | 
| --- | --- | --- | --- | 
| CA certificate expiry | CloudWatch, EventBridge and AWS Health | 45 days before expiry | True | 
| End entity certificate expiry | EventBridge and AWS Health | 45 days before expiry | True | 

### Notification evaluation criteria

Following are the evaluation criteria used to send notification events.

These criteria do not apply if your notification setting is in a `disabled` state.

| Event | Channel | Starts when | Ends at | 
| --- | --- | --- | --- | 
| CA certificate expiry | CloudWatch | Number of days until certificate expiry ≤ threshold | Day of certificate expiry | 
| CA certificate expiry | EventBridge and AWS Health | Number of days until certificate expiry ≤ threshold | 14 days after certificate expires | 
| End-entity certificate expiry | EventBridge and AWS Health | Number of days until certificate expiry ≤ threshold | Day of certificate expiry | 

### AWS services for monitoring IAM Roles Anywhere

Monitoring is an important part of maintaining the reliability, availability, and performance of AWS Identity and Access Management Roles Anywhere and your other AWS solutions. AWS provides the following monitoring tools to watch IAM Roles Anywhere, report when something is wrong, and take automatic actions when appropriate:
- *Amazon CloudWatch* monitors your AWS resources and the applications you run on AWS in real time. You can collect and track metrics, create customized dashboards, and set alarms that notify you or take actions when a specified metric reaches a threshold that you specify. For example, you can have CloudWatch track CPU usage or other metrics of your Amazon EC2 instances and automatically launch new instances when needed. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/).
- *Amazon EventBridge* can be used to automate your AWS services and respond automatically to system events, such as application availability issues or resource changes. Events from AWS services are delivered to EventBridge in near real time. You can write simple rules to indicate which events are of interest to you and which automated actions to take when an event matches a rule. For more information, see [Amazon EventBridge User Guide](https://docs.aws.amazon.com/eventbridge/latest/userguide/).
- *Amazon EventBridge* is a serverless event bus service that makes it easy to connect your applications with data from a variety of sources. EventBridge delivers a stream of real-time data from your own applications, Software-as-a-Service (SaaS) applications, and AWS services and routes that data to targets such as Lambda. This enables you to monitor events that happen in services, and build event-driven architectures. For more information, see the [Amazon EventBridge User Guide](https://docs.aws.amazon.com/eventbridge/latest/userguide/).
- *AWS CloudTrail* captures API calls and related events made by or on behalf of your AWS account and delivers the log files to an Amazon S3 bucket that you specify. You can identify which users and accounts called AWS, the source IP address from which the calls were made, and when the calls occurred. For more information, see the [AWS CloudTrail User Guide](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/).

### Configuring custom notification threshold (console)

1. Sign in to [IAM Roles Anywhere console](https://console.aws.amazon.com/rolesanywhere/home).

1. Scroll to find trust anchor table and **choose the trust anchor** to apply custom notification settings.

1. Within trust anchor detail page scroll towards **Notification settings** section and choose **Manage settings**.

1.  **Customize threshold** for the [notification event](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-setting-event). IAM Roles Anywhere will start sending metrics/events/notifications when number of days until your X.509 certificate expires is less than or equal this threshold. See [IAM Roles Anywhere notification evaluation criteria](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-evaluation). 

1. Choose **Save changes** to apply custom notification threshold.

Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-events.html

```json
{
  "version": "0",
  "id": "9c95e8e4-96a4-ef3f-b739-b6aa5b193afb",
  "detail-type": "Roles Anywhere Certificate Expiration State Change",
  "source": "aws.rolesanywhere",
  "account": "123456789012",
  "time": "2022-06-10T06:51:08Z",
  "region": "us-west-1",
  "resources": [
    "arn:aws:rolesanywhere:us-west-1:123456789012:trust-anchor/61f50cd4-45b9-4259-b049-d0a53682fa4b"
  ],
  "detail": {
    "certificate-serial-number": "00936EACBE07F201DF",
    "days-to-expiry": 3,
    "issuer": "L=Seattle,CN=CA Root v1,ST=Washington,C=US"
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-overview.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-overview.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04): merged as "AWS services for monitoring IAM Roles Anywhere" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/how-to-configure-custom-notification-settings.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/how-to-configure-custom-notification-settings.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04): merged as "Configuring custom notification threshold (console)" (decision 2026-12-02).
- Corrected from the official docs: the source says "https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-setting-event). IAM Roles Anywhere will start sending metrics/events/notifications when number of days until your X.509 certificate expires is less than or equal this threshold. See [IAM Roles Anywhere notification evaluation criteria]()."; the empty link target (MD042) is replaced by the URL of the "Notification evaluation criteria" section of this page; the rest of the sentence is unchanged.
- Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-events.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes the notification events that are sent through EventBridge, and the borrowed snippet is an EventBridge event.

<!-- markdownlint-disable-file MD030 MD042 -->

## Related

- [roles-anywhere](./README.md)
- [The IAM Roles Anywhere trust model](./trust-model.md)
- [What is AWS Identity and Access Management Roles Anywhere?](./introduction.md)

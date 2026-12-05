---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-cloudwatch.html
---

# Monitoring IAM Roles Anywhere with Amazon CloudWatch

## Signature / Usage

You can monitor AWS Identity and Access Management Roles Anywhere using CloudWatch, which collects raw data and processes it into readable, near real-time metrics. These statistics are kept for 15 months, so that you can access historical information and gain a better perspective on how your web application or service is performing. You can also set alarms that watch for certain thresholds, and send notifications or take actions when those thresholds are met. For more information, see the [Amazon CloudWatch User Guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/).

For IAM Roles Anywhere, you might want to watch for trust anchor and end-entity certificates expiration dates and renew your certificates when your certificates are nearing expiration.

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

## Options / Props

### Monitoring IAM Roles Anywhere with Amazon CloudWatch

The IAM Roles Anywhere service reports the following metrics in the `AWS/RolesAnywhere` namespace.

| Metric | Description | 
| --- | --- | 
| `Success` | Gets published every time `CreateSession` succeeds in returning credentials to the user.<br />Valid Dimensions: Operation, TrustAnchorArn<br />Valid Statistic: Sum<br />Units: Count | 
| `Failure` | Gets published every time `CreateSession` fails to return credentials to the user.<br />Valid Dimensions: Operation, ErrorType<br />Valid Statistic: Sum<br />Units: Count | 
| `DaysToExpiry` | Gets published every time trust anchor certificates satisfies [notification evaluation criteria](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-evaluation). This metric will be published at most once a day.<br />Valid Dimensions: TrustAnchorArn<br />Units: Integer | 

The following dimensions are supported for the IAM Roles Anywhere metrics.

|  Dimension  |  Description  | 
| --- | --- | 
|  Operation  | The operation for which the metric applies to. This can only take on the value, CreateSession. | 
|  TrustAnchorArn  | The ARN of the trust anchor that is relevant for this metric. | 
|  ErrorType  | The type of error that `CreateSession` errors out with. | 

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-cloudwatch.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-cloudwatch.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Snippet taken from https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-events.html (retrieved 2026-12-02): the source page has no code; the borrowed snippet is the trust anchor certificate expiration event, which reports the same expiry as the DaysToExpiry metric.

## Related

- [roles-anywhere](./README.md)
- [Customize notification settings in IAM Roles Anywhere](./customize-notification-settings.md)
- [Monitoring IAM Roles Anywhere events in Amazon EventBridge](./monitoring-events.md)
- [Monitoring IAM Roles Anywhere notifications with AWS Health](./monitoring-health.md)

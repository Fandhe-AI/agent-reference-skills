---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-health.html
---

# Monitoring IAM Roles Anywhere notifications with AWS Health

## Signature / Usage

You can monitor IAM Roles Anywhere health notifications in [AWS Health](https://docs.aws.amazon.com/health/latest/ug/). Notifications from IAM Roles Anywhere are delivered to AWS Health when certificates (both CA certificates in trust anchors and end-entity certificates) that are configured with IAM Roles Anywhere are nearing expiry. You can use these AWS Health notifications to take renewal actions on your certificates. For more information see [Monitoring AWS Health events with Amazon EventBridge](https://docs.aws.amazon.com/health/latest/ug/cloudwatch-events-health.html)

### Affected resources for trust anchor expiry notifications

IAM Roles Anywhere sends daily expiry notifications for each trust anchor that satisfies the [notification evaluation criteria](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-evaluation). For these notifications, the "Affected Resources" will each be trust anchors. If you have multiple certificates within a single trust anchor, it's possible that multiple are nearing expiry. IAM Roles Anywhere will determine whether a notification should be sent for a given trust anchor based on the certificate in the trust anchor that is expiring the soonest. Thus, you'll have to check each certificate in the trust anchor and take the necessary actions so as to not cause impact to your workloads that rely on IAM Roles Anywhere for temporary security credentials.

### Affected resources for end-entity certificate expiry notifications

IAM Roles Anywhere also sends daily expiry notifications for each end-entity certificate that was used to authenticate over the last day and satisfies the [notification evaluation criteria](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/customize-notification-settings.html#notification-evaluation). For these notifications, the "Affected Resources" will each be end-entity certificates. Each of these end-entity certificates will have a composite "Resource ID/ARN", of the form given below.

```text
serialNumber={{SerialNumber}};certificateId={{CertificateId}}
```

The `serialNumber` in the above resource identifier will contain the value of the serial number of the end-entity certificate that was used for authentication and will be expiring soon. And the `certificateId` in the above resource identifier will contain the value of the certificate ID for that certificate. The certificate ID is defined as `Hex(SHA256({{ASN.1 DER Certificate Bytes}}))`, where the result is a lowercase hex-encoded string. If you have a PEM file that contains your certificate data, you can use OpenSSL to convert your certificate into its DER representation and then take the SHA256 hash of the resulting value.

```bash
openssl x509 -in {{end-entity-certificate.pem}} -inform PEM -outform DER | sha256sum
```

### Disabling a notification setting (console)

1. Sign in to [IAM Roles Anywhere console](https://console.aws.amazon.com/rolesanywhere/home).

1. Scroll to find trust anchor table and **choose the trust anchor** to apply custom notification settings.

1. Within trust anchor detail page scroll towards **Notification settings** section and choose **Manage settings**.

1. **Choose the table cell** from `Status` column for notification event name **End entity certificate expiry**.

1. From the options displayed in the selection pane choose the **Disable** option.

1. Choose **Save changes** to apply to disable notification settings for end-entity certificate expiry event.

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-health.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/monitoring-health.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/how-to-disable-notification-for-end-entity-certificate-expiry.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/how-to-disable-notification-for-end-entity-certificate-expiry.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04): merged as "Disabling a notification setting (console)" (decision 2026-12-02).
- Caution: the page does not state the operating system or shell for the openssl / sha256sum command; `{{...}}` are placeholders to be replaced.

## Related

- [roles-anywhere](./README.md)
- [Customize notification settings in IAM Roles Anywhere](./customize-notification-settings.md)
- [Monitoring IAM Roles Anywhere events in Amazon EventBridge](./monitoring-events.md)
- [Monitoring IAM Roles Anywhere with Amazon CloudWatch](./monitoring-cloudwatch.md)

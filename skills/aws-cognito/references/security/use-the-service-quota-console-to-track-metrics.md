---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/use-the-service-quota-console-to-track-metrics.html
---

# Metrics in Service Quotas

## Signature / Usage

You can view and manage your Amazon Cognito user pools and identity pools quotas from a central location with Service Quotas. You can use the Service Quotas console to view details about a specific quota, monitor quota utilization, and request a quota increase. For some quota types, you can create a CloudWatch alarm to track your quota utilization. To learn more about what Amazon Cognito metrics you can track, see [Track quota usage](https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html#track-quota-usage).

**To view Amazon Cognito user pools and identity pools service quotas utilization, complete the following steps.**

1. Open the [Service Quotas console](https://console.aws.amazon.com/servicequotas/).

1. In the navigation pane, choose **AWS services**.

1. From the **AWS services** list, search and choose **Amazon Cognito user pools** or **Amazon Cognito Federated Identities**. The service quota page appears. 

1. Select a quota that supports CloudWatch monitoring. For example, choose `Rate of UserAuthentication requests` in Amazon Cognito user pools.

1. Scroll down to **Monitoring**. This section appears only for quotas that support CloudWatch monitoring.

1. In **Monitoring** you can view current service quota utilization in the graph.

1. In **Monitoring** select either one hour, three hours, twelve hours, one day, three days, or one week.

1. Select any area inside of the graph to view the service quota utilization percentage. From here, you can add the graph to your dashboard or use the action menu to select **View in metrics**, which takes you to the related metrics in the CloudWatch console.

### Tracking quotas and usage in CloudWatch and Service Quotas

You can monitor Amazon Cognito user pools using Amazon CloudWatch or using Service Quotas. You can also monitor identity pools usage in Service Quotas. CloudWatch collects raw data and processes it into readable, near real-time metrics. In CloudWatch, you can set alarms that watch for certain thresholds and send notifications or take actions when those thresholds are met. To create a CloudWatch alarm for a service quota, see [Create a CloudWatch alarm](https://docs.aws.amazon.com/cognito/latest/developerguide/metrics-for-cognito-user-pools.html#create-a-cloud-watch-alarm). Amazon Cognito metrics are available at five minute intervals. For more information about retention periods in CloudWatch, visit the [Amazon CloudWatch FAQ page.](https://aws.amazon.com/cloudwatch/faqs) 

 You can use Service Quotas to view and manage your Amazon Cognito user pools and identity pools quota usage. The Service Quotas console has three features: view service quotas, request a service quota increase, and view current utilization. You can use the first feature to view quotas and see whether the quota is adjustable. You can use the second feature to request a Service Quotas increase. You can use the last feature to view quota utilization. This feature is only available after your account has been active for a while. For more information on viewing quotas in the Service Quotas console, see [Viewing Service Quotas](https://docs.aws.amazon.com/servicequotas/latest/userguide/gs-request-quota.html). 

> [!NOTE]
> Amazon Cognito metrics are available at 5 minute intervals. For more information about retention periods in CloudWatch, visit the [Amazon CloudWatch FAQ page](https://aws.amazon.com/cloudwatch/faqs/).

If you are signed in to an AWS account that is set up as a monitoring account in CloudWatch cross-account observability, you can use that monitoring account to visualize service quotas and set alarms for metrics in the source accounts that are linked to that monitoring account. For more information, see [CloudWatch cross-account observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account.html).

Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html

```json
{
    "LimitDefinition": {
        "LimitClass": "API_CATEGORY",
        "Attributes": {"Category": "UserAuthentication"}
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/use-the-service-quota-console-to-track-metrics.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/use-the-service-quota-console-to-track-metrics.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/tracking-quotas-and-usage-in-cloud-watch-and-service-quotas.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/tracking-quotas-and-usage-in-cloud-watch-and-service-quotas.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10): merged as "Tracking quotas and usage in CloudWatch and Service Quotas" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/cognito/latest/developerguide/quotas.html (retrieved 2026-12-11): the source page has no code, so the `GetProvisionedLimit` request for the `UserAuthentication` API category, the quota that this page uses as its example (**Rate of UserAuthentication requests**), is borrowed.
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists at the start of pages and sections are omitted; callouts are written as GitHub alerts; list markers `+` are written as `-`; the wording is unchanged.

## Related

- [README](./README.md)
- [User pool metrics in CloudWatch](./metrics-for-cognito-user-pools.md)
- [Monitoring Amazon Cognito costs](./tracking-cost.md)

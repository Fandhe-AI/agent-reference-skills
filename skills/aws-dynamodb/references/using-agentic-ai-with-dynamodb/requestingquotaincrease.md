---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RequestingQuotaIncrease.html
---

# Requesting a quota increase in DynamoDB

## Signature / Usage

You can request a quota increase for each Region using the Service Quotas console, AWS CLI or a support case. If an adjustable quota isn't available in the Service Quotas console, use the AWS Support Center Console to create a [service quota increase case](https://support.console.aws.amazon.com/support/home#/case/create%3FissueType=service-limit-increase).

Support could approve, deny, or partially approve your quota increase requests. Increases aren't granted immediately, and can take a few days to take effect.

**To request an increase using the Service Quotas console**

1. Open the Service Quotas console at https://console.aws.amazon.com/servicequotas/home/services/dynamodb/quotas/

1. From the navigation bar, at the top of the screen, select a Region.

1. Filter the list by resource name. For example, enter **On-Demand** to locate the quotas for On-Demand Instances.

1. If the quota is adjustable, choose the quota and then choose **Request quota increase**.

1. For **Change quota value**, enter the new quota value.

1. Choose **Request**.

1. To view any pending or recently resolved requests in the console, choose **Dashboard** from the navigation pane. For pending requests, choose the status of the request to open the request receipt. The initial status of a request is **Pending**. After the status changes to **Quota requested**, you'll see the case number with Support. Choose the case number to open the ticket for your request.

For more information, including how to use the AWS CLI or SDKs to request a quota increase, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotasRevised.html

```
$ aws service-quotas list-aws-default-service-quotas \
        --service-code dynamodb

 {
    "Quotas": [
        {
            "ServiceCode": "dynamodb",
            "ServiceName": "Amazon DynamoDB",
            "QuotaArn": "arn:aws:servicequotas:us-east-1::dynamodb/L-F7858A77",
            "QuotaCode": "L-F7858A77",
            "QuotaName": "Global Secondary Indexes per table",
            "Value": 20.0,
            "Unit": "None",
            "Adjustable": true,
            "GlobalQuota": false
        },
        {
            "ServiceCode": "dynamodb",
            "ServiceName": "Amazon DynamoDB",
            "QuotaArn": "arn:aws:servicequotas:us-east-1::dynamodb/L-AB614373",
            "QuotaCode": "L-AB614373",
            "QuotaName": "Table-level write throughput limit",
            "Value": 40000.0,
            "Unit": "None",
            "Adjustable": true,
            "GlobalQuota": false
        }......
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RequestingQuotaIncrease.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/RequestingQuotaIncrease.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotasRevised.html (retrieved 2026-12-02): the source page has no code; the `list-aws-default-service-quotas` command is the AWS CLI way of viewing the DynamoDB quotas that this page explains how to increase.
- Caution: the sample output of the borrowed command is truncated in the source (it ends with `}......`) and is not valid JSON.

## Related

- [using-agentic-ai-with-dynamodb](./README.md)
- [servicequotas](./servicequotas.md)
- [constraints](./constraints.md)
- [servicequotasrevised](../overview/servicequotasrevised.md)

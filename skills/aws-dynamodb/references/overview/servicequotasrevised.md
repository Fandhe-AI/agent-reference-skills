---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotasRevised.html
---

# Quotas and constraints for Amazon DynamoDB

## Signature / Usage

This topic describes current quotas, formerly referred to as limits, within Amazon DynamoDB. This topic also describes how you can perform the quota management tasks, for example, viewing your current quotas and requesting a quota increase.

### Performing quota management tasks in DynamoDB

Amazon DynamoDB has several service components, such as tables, streams, indexes, and more. When you create your AWS account, there are default *quotas* (formerly referred to as limits) set on these components. Unless otherwise noted, each quota is Region-specific. You can request increases for some of the quotas. After a quota for a resource has been reached, additional requests to create that resource fail with an exception.

#### Accessing DynamoDB quotas

You can work with DynamoDB Service Quotas in the following ways:
- AWS Management Console

  The [Service Quotas console](http://console.aws.amazon.com/servicequotas/home/services/dynamodb/quotas) is a browser-based interface that you can use to view and manage your Service Quotas. You can access Service Quotas from any AWS Management Console page by choosing it on the top navigation bar, or by searching for Service Quotas in the AWS Management Console.
- AWS Command Line Interface tools

  When using AWS Command Line Interface tools, you can issue commands at your system's command line to perform Service Quotas tasks. The command line tools are useful if you want to build scripts that perform AWS tasks.
- AWS SDKs

  You can use the AWS SDKs for various programming languages and platforms (for example, Java, Python, Ruby, .NET, iOS and Android, and others) to perform Service Quotas tasks.

If an adjustable quota isn't available in the Service Quotas console, use the AWS Support Center Console to create a [Service Quotas increase case](https://support.console.aws.amazon.com/support/home#/case/create%3FissueType=service-limit-increase).

#### Viewing current quotas in the console

**To view your current DynamoDB quotas using the Service Quotas console**

1. Open the Service Quotas console at [https://console.aws.amazon.com/servicequotas/home/services/dynamodb/quotas/](https://console.aws.amazon.com/servicequotas/home/services/dynamodb/quotas/)

1. From the navigation bar, at the top of the screen, select a Region.

1. The console displays details about the DynamoDB **Quota name**, **Applied account-level quota value**, **AWS default quota value**, **Utilization**, and the **Adjustability** of the quota at the account-level or resource-level.

   If the applied quota value or utilization is not available, the console displays **Not available**. You can request your applied quota value through the Support Center Console.

1. Choose a specific **Quota name** to view the **Details** page, which displays that quota's **Description**, **Quota code**, **Quota ARN**, **Utilization**, **Applied account-level quota value**, **Adjustability**, and **AWS default quota value**.

   If applicable, the **Details** page also displays any **Monitoring** options, **Alarms**,**request history**, and any of the quota's **Tags**.

#### Viewing current quotas using the AWS CLI

**To view the default values for DynamoDB quotas:**
- Call the `ListDefaultServiceQuotas` operation with the DynamoDB service code (dynamodb) to retrieve default values for Amazon DynamoDB Service quotas.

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

**To view the applied quota values:**
- Call the [`ListServiceQuotas`](https://docs.aws.amazon.com/servicequotas/2019-06-24/apireference/API_ListServiceQuotas.html) operation with the DynamoDB service code (dynamodb) to retrieve all applied quota values either at the account-level, resource-level, or all levels by passing `ACCOUNT`, `RESOURCE`, or `ALL` respectively as the value for the parameter `QuotaAppliedAtLevel`. The following CLI example retrieves quota values applied at the account-level.

  Adapted (not in the official docs): the account ID is the placeholder 111122223333 (the source uses 303935678045).

  ```
  $ aws service-quotas list-service-quotas \
          --service-code dynamodb \
          --quota-applied-at-level ACCOUNT

  {
      "Quotas": [
          {
              "ServiceCode": "dynamodb",
              "ServiceName": "Amazon DynamoDB",
              "QuotaArn": "arn:aws:servicequotas:us-east-1:111122223333:dynamodb/L-F7858A77",
              "QuotaCode": "L-F7858A77",
              "QuotaName": "Global Secondary Indexes per table",
              "Value": 20.0,
  {
      "Quotas": [
          {
              "ServiceCode": "dynamodb",
              "ServiceName": "Amazon DynamoDB",
              "QuotaArn": "arn:aws:servicequotas:us-east-1:111122223333:dynamodb/L
  -F7858A77",
              "QuotaCode": "L-F7858A77",
              "QuotaName": "Global Secondary Indexes per table",
              "Value": 20.0,
              "Unit": "None",
              "Adjustable": true,
              "GlobalQuota": false,
              "QuotaAppliedAtLevel": "ACCOUNT"
          }.....

          }
      ]
  }
  ```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotasRevised.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ServiceQuotasRevised.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: the sample output of the second command in the source is truncated and repeats a fragment (it is not valid JSON), and the `QuotaArn` value is broken across two lines; it is kept as written because the correct form cannot be confirmed from a primary source. Use the Service Quotas `ListServiceQuotas` response for the real structure.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says ",** Applied account-level quota value**"; the space just inside the emphasis marker was moved outside it (MD037).
- Corrected from the official docs: the source says "Monitoring ** options"; the space just inside the emphasis marker was removed (MD037).
- Adapted (not in the official docs): the second command's sample output uses the placeholder account ID `111122223333` instead of the account ID in the source, which looks like a real account.
- Omitted from the source: the Topics link list is omitted.

## Related

- [overview](./README.md)
- [introduction](./introduction.md)
- [migration-guide](./migration-guide.md)
- [gettingstarteddynamodb](./gettingstarteddynamodb.md)
- [capacity-mode](./capacity-mode.md)
- [dax](./dax.md)

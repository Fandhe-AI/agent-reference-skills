---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-monitoring-automated-manual.html
---

# Monitoring tools for DynamoDB Accelerator

## Signature / Usage

AWS provides tools that you can use to monitor Amazon DynamoDB Accelerator (DAX). You can configure some of these tools to do the monitoring for you, and some require manual intervention. We recommend that you automate monitoring tasks as much as possible.

### Automated monitoring tools

You can use the following automated monitoring tools to watch DAX and report when something is wrong:
- **Amazon CloudWatch Alarms** – Watch a single metric over a time period that you specify, and perform one or more actions based on the value of the metric relative to a given threshold over a number of time periods. The action is a notification sent to an Amazon Simple Notification Service (Amazon SNS) topic or Amazon EC2 Auto Scaling policy. CloudWatch alarms do not invoke actions simply because they are in a particular state; the state must have changed and been maintained for a specified number of periods. For more information, see [Monitoring metrics in DynamoDB with Amazon CloudWatch](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Monitoring-metrics-with-Amazon-CloudWatch.html).
- **Amazon CloudWatch Logs** – Monitor, store, and access your log files from AWS CloudTrail or other sources. For more information, see [Monitoring Log Files](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/WhatIsCloudWatchLogs.html) in the *Amazon CloudWatch User Guide*.
- **Amazon CloudWatch Events** – Match events and route them to one or more target functions or streams to make changes, capture state information, and take corrective action. For more information, see [What is Amazon CloudWatch Events](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/WhatIsCloudWatchEvents.html) in the *Amazon CloudWatch User Guide*.
- **AWS CloudTrail Log Monitoring** – Share log files between accounts, monitor CloudTrail log files in real time by sending them to CloudWatch Logs, write log processing applications in Java, and validate that your log files have not changed after delivery by CloudTrail. For more information, see [Working with CloudTrail Log Files](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-working-with-log-files.html) in the *AWS CloudTrail User Guide*.

### Manual monitoring tools

Another important part of monitoring DAX involves manually monitoring those items that the CloudWatch alarms don't cover. The DAX, CloudWatch, Trusted Advisor, and other AWS Management Console dashboards provide an at-a-glance view of the state of your AWS environment. We recommend that you also check the log files on DAX.
- The DAX dashboard shows the following:
  - Service health
- The CloudWatch home page shows the following:
  - Current alarms and status
  - Graphs of alarms and resources
  - Service health status

  In addition, you can use CloudWatch to do the following:
  - Create [customized dashboards](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/CloudWatch_Dashboards.html) to monitor the services that you care about.
  - Graph metric data to troubleshoot issues and discover trends.
  - Search and browse all of your AWS resource metrics.
  - Create and edit alarms to be notified of problems.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-creating-alarms.html

Adapted (not in the official docs): the dimension name is `ClusterId` (the source example writes `ClusterID`).

```
aws cloudwatch put-metric-alarm \
    --alarm-name FaultRequestCountAlarm \
    --alarm-description "Alarm when a request causes an internal error" \
    --namespace AWS/DAX \
    --metric-name FaultRequestCount \
    --dimensions Name=ClusterId,Value=myCluster \
    --statistic Sum \
    --threshold 0 \
    --comparison-operator GreaterThanThreshold \
    --period 60 \
    --unit Count \
    --evaluation-periods 1 \
    --alarm-actions arn:aws:sns:us-east-1:123456789012:notify-on-system-errors
```

### Monitoring DynamoDB Accelerator

Monitoring is an important part of maintaining the reliability, availability, and performance of Amazon DynamoDB Accelerator (DAX) and your AWS solutions. You should collect monitoring data from all parts of your AWS solution so that you can more easily debug a multi-point failure, if one occurs.

Before you start monitoring DAX, you should create a monitoring plan that includes answers to the following questions:
- What are your monitoring goals?
- What resources will you monitor?
- How often will you monitor these resources?
- What monitoring tools will you use?
- Who will perform the monitoring tasks?
- Who should be notified when something goes wrong?

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-monitoring-automated-manual.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-monitoring-automated-manual.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the borrowed alarm example uses `--dimensions Name=ClusterID`; the DAX dimensions table of the same guide (https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-metrics-dimensions-dax.html, retrieved 2026-12-02; dax-metrics-dimensions-dax.md) names the dimension `ClusterId`, so the example uses `ClusterId`.
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.Monitoring.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.Monitoring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Monitoring DynamoDB Accelerator" (decision 2026-12-02).
- Mechanical change (MD039): spaces inside link text such as `[ text]` were removed; the wording is unchanged.
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-creating-alarms.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the borrowed `put-metric-alarm` command creates the CloudWatch alarm on the DAX `FaultRequestCount` metric, which is one of the automated monitoring tools that this page lists.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-cluster-management](./dax-cluster-management.md)
- [dax-metrics-dimensions-dax](./dax-metrics-dimensions-dax.md)

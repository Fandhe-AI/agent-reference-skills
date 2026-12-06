---
source: https://docs.aws.amazon.com/lambda/latest/dg/applications-console-monitoring.html
---

# Monitoring Lambda applications

## Signature / Usage

The **Applications** section of the Lambda console includes a **Monitoring** tab where you can review an Amazon CloudWatch dashboard with aggregate metrics for the resources in your application.

**To monitor a Lambda application**

1. Open the Lambda console [Applications page](https://console.aws.amazon.com/lambda/home#/applications).

1. Choose **Monitoring**.

1. To see more details about the metrics in any graph, choose **View in metrics** from the drop-down menu.  

   The graph appears in a new tab, with the relevant metrics listed below the graph. You can customize your view of this graph, changing the metrics and resources shown, the statistic, the period, and other factors to get a better understanding of the current situation.

By default, the Lambda console shows a basic dashboard. You can customize this page by adding one or more Amazon CloudWatch dashboards to your application template with the [AWS::CloudWatch::Dashboard](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-cw-dashboard.html) resource type. When your template includes one or more dashboards, the page shows your dashboards instead of the default dashboard. You can switch between dashboards with the drop-down menu on the top right of the page. The following example creates a dashboard with a single widget that graphs the number of invocations of an Event Function named `my-function`.

**Example Event Function dashboard template**  

```yaml
Resources:
  MyDashboard:
    Type: AWS::CloudWatch::Dashboard
    Properties:
      DashboardName: my-dashboard
      DashboardBody: |
        {
            "widgets": [
                {
                    "type": "metric",
                    "width": 12,
                    "height": 6,
                    "properties": {
                        "metrics": [
                            [
                                "AWS/Lambda",
                                "Invocations",
                                "FunctionName",
                                "my-function",
                                {
                                    "stat": "Sum",
                                    "label": "MyFunction"
                                }
                            ],
                            [
                                {
                                    "expression": "SUM(METRICS())",
                                    "label": "Total Invocations"
                                }
                            ]
                        ],
                        "region": "us-east-1",
                        "title": "Invocations",
                        "view": "timeSeries",
                        "stacked": false
                    }
                }
            ]
        }
```

For more information about authoring CloudWatch dashboards and widgets, see [Dashboard body structure and syntax](https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/CloudWatch-Dashboard-Body-Structure.html) in the *Amazon CloudWatch API Reference*.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/applications-console-monitoring.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/applications-console-monitoring.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Omitted: 1 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- Distance: the dashboard example is an AWS CloudFormation template (`AWS::CloudWatch::Dashboard`); CloudFormation itself is covered by the aws-cloudformation skill, and infrastructure as code on Google Cloud by gcp-iac.

## Related

- [monitoring-and-debugging](./README.md)
- [monitoring-metrics-types](./monitoring-metrics-types.md)
- [lambda-monitoring](./lambda-monitoring.md)

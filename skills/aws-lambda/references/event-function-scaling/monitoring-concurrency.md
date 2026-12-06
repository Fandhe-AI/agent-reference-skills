---
source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html
---

# Monitoring concurrency

## Signature / Usage

Lambda emits Amazon CloudWatch metrics to help you monitor concurrency for your Lambda Event Functions. This topic explains these metrics and how to interpret them.

**Topics**
- [General concurrency metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html#general-concurrency-metrics)
- [Provisioned concurrency metrics](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html#provisioned-concurrency-metrics)
- [Working with the `ClaimedAccountConcurrency` metric](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html#claimed-account-concurrency)

### General concurrency metrics

Use the following metrics to monitor concurrency for your Lambda Event Functions. The granularity for each metric is 1 minute.
- `ConcurrentExecutions` – The number of active concurrent invocations at a given point in time. Lambda emits this metric for all Event Functions, versions, and aliases. For any Event Function in the Lambda console, Lambda displays the graph for `ConcurrentExecutions` natively in the **Monitoring** tab, under **Metrics**. View this metric using **MAX**.
- `UnreservedConcurrentExecutions` – The number of active concurrent invocations that are using unreserved concurrency. Lambda emits this metric across all Event Functions in a region. View this metric using **MAX**.
- `ClaimedAccountConcurrency` – The amount of concurrency that is unavailable for on-demand invocations. `ClaimedAccountConcurrency` is equal to `UnreservedConcurrentExecutions` plus the amount of allocated concurrency (i.e. the total reserved concurrency plus the provisioned concurrency of Event Functions that have no reserved concurrency). If `ClaimedAccountConcurrency` exceeds your account concurrency limit, you can [request a higher account concurrency limit](https://aws.amazon.com/premiumsupport/knowledge-center/lambda-concurrency-limit-increase/).

  View this metric using **MAX**. For more information, see [Working with the `ClaimedAccountConcurrency` metric](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html#claimed-account-concurrency).

### Provisioned concurrency metrics

Use the following metrics to monitor Lambda Event Functions using provisioned concurrency. The granularity for each metric is 1 minute.
- `ProvisionedConcurrentExecutions` – The number of execution environment instances that are actively processing an invocation on provisioned concurrency. Lambda emits this metric for each Event Function version and alias with provisioned concurrency configured. View this metric using **MAX**.

`ProvisionedConcurrentExecutions` is not the same as the total number of provisioned concurrency that you allocate. For example, suppose you allocate 100 units of provisioned concurrency to an Event Function version. During any given minute, if at most 50 out of those 100 execution environments were handling invocations simultaneously, then the value of **MAX**(`ProvisionedConcurrentExecutions`) is 50.
- `ProvisionedConcurrencyInvocations` – The number of times Lambda invokes your Event Function code using provisioned concurrency. Lambda emits this metric for each Event Function version and alias with provisioned concurrency configured. View this metric using **SUM**.

`ProvisionedConcurrencyInvocations` differs from `ProvisionedConcurrentExecutions` in that `ProvisionedConcurrencyInvocations` counts total number of invocations, while `ProvisionedConcurrentExecutions` counts number of active environments. To understand this distinction, consider the following scenario:

![Comparison of ProvisionedConcurrencyInvocations and ProvisionedConcurrentExecutions.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-metrics-pc-executions-vs-invocations.png)

In this example, suppose that you receive 1 invocation per minute, and each invocation takes 2 minutes to complete. Each orange horizontal bar represents a single request. Suppose that you allocate 10 units of provisioned concurrency to this Event Function, such that each request runs on provisioned concurrency.

In between minutes 0 and 1, `Request 1` comes in. **At minute 1**, the value for **MAX**(`ProvisionedConcurrentExecutions`) is 1, since at most 1 execution environment was active during the past minute. The value for **SUM**(`ProvisionedConcurrencyInvocations`) is also 1, since 1 new request came in during the past minute.

In between minutes 1 and 2, `Request 2` comes in, and `Request 1` continues to run. **At minute 2**, the value for **MAX**(`ProvisionedConcurrentExecutions`) is 2, since at most 2 execution environments were active during the past minute. However, the value for **SUM**(`ProvisionedConcurrencyInvocations`) is 1, since only 1 new request came in during the past minute. This metric behavior continues until the end of the example.
- `ProvisionedConcurrencySpilloverInvocations` – The number of times Lambda invokes your Event Function on standard (reserved or unreserved) concurrency when all provisioned concurrency is in use. Lambda emits this metric for each Event Function version and alias with provisioned concurrency configured. View this metric using **SUM**. The value of `ProvisionedConcurrencyInvocations` \+ `ProvisionedConcurrencySpilloverInvocations` should be equal to the total number of Event Function invocations (i.e. the `Invocations` metric).

  `ProvisionedConcurrencyUtilization` – The percentage of provisioned concurrency in use (i.e. the value of `ProvisionedConcurrentExecutions` divided by the total amount of provisioned concurrency allocated). Lambda emits this metric for each Event Function version and alias with provisioned concurrency configured. View this metric using **MAX**.

For example, suppose you provision 100 units of provisioned concurrency to an Event Function version. During any given minute, if at most 60 out of those 100 execution environments were handling invocations simultaneously, then the value of **MAX**(`ProvisionedConcurrentExecutions`) is 60, and the value of **MAX**(`ProvisionedConcurrencyUtilization`) is 0.6.

A high value for `ProvisionedConcurrencySpilloverInvocations` might indicate that you need to allocate additional provisioned concurrency for your Event Function. Alternatively, you can [configure Application Auto Scaling to handle automatic scaling of provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#managing-provisioned-concurency) based on pre-defined thresholds.

Conversely, consistently low values for `ProvisionedConcurrencyUtilization` might indicate that you over-allocated provisioned concurrency for your Event Function.

### Working with the `ClaimedAccountConcurrency` metric

Lambda uses the `ClaimedAccountConcurrency` metric to determine how much concurrency your account is available for on-demand invocations. Lambda calculates `ClaimedAccountConcurrency` using the following formula:

```
ClaimedAccountConcurrency = UnreservedConcurrentExecutions + (allocated concurrency)
```

`UnreservedConcurrentExecutions` is the number of active concurrent invocations that are using unreserved concurrency. Allocated concurrency is the sum of the following two parts (substituting `RC` as "reserved concurrency" and `PC` as "provisioned concurrency"):
- The total `RC` across all Event Functions in a Region.
- The total `PC` across all Event Functions in a Region that use `PC`, excluding Event Functions that use `RC`.

> [!NOTE]
> You can't allocate more `PC` than `RC` for an Event Function. Thus, an Event Function's `RC` is always greater than or equal to its `PC`. To calculate the contribution to allocated concurrency for such Event Functions with both `PC` and `RC`, Lambda considers only `RC`, which is the maximum of the two.

Lambda uses the `ClaimedAccountConcurrency` metric, rather than `ConcurrentExecutions`, to determine how much concurrency is available for on-demand invocations. While the `ConcurrentExecutions` metric is useful for tracking the number of active concurrent invocations, it doesn't always reflect your true concurrency availability. This is because Lambda also considers reserved concurrency and provisioned concurrency to determine availability.

To illustrate `ClaimedAccountConcurrency`, consider a scenario where you configure a lot of reserved concurrency and provisioned concurrency across your Event Functions that go largely unused. In the following example, assume that your account concurrency limit is 1,000, and you have two main Event Functions in your account: `function-orange` and `function-blue`. You allocate 600 units of reserved concurrency for `function-orange`. You allocate 200 units of provisioned concurrency for `function-blue`. Suppose that over time, you deploy additional Event Functions and observe the following traffic pattern:

![A graph showing how Lambda determines ClaimedAccountConcurrency.](https://docs.aws.amazon.com/lambda/latest/dg/images/claimed-account-concurrency.png)

In the previous diagram, the black lines indicate the actual concurrency use over time, and the red line indicates the value of `ClaimedAccountConcurrency` over time. Throughout this scenario, `ClaimedAccountConcurrency` is 800 at minimum, despite low actual concurrency utilization across your Event Functions. This is because you allocated 800 total units of concurrency for `function-orange` and `function-blue`. From Lambda's perspective, you have "claimed" this concurrency for use, so you effectively have only 200 units of concurrency remaining for other Event Functions.

For this scenario, allocated concurrency is 800 in the `ClaimedAccountConcurrency` formula. We can then derive the value of `ClaimedAccountConcurrency` at various points in the diagram:
- At `t1`, `ClaimedAccountConcurrency` is 800 (800 \+ 0 `UnreservedConcurrentExecutions`).
- At `t2`, `ClaimedAccountConcurrency` is 900 (800 \+ 100 `UnreservedConcurrentExecutions`).
- At `t3`, `ClaimedAccountConcurrency` is again 900 (800 \+ 100 `UnreservedConcurrentExecutions`).

#### Setting up the `ClaimedAccountConcurrency` metric in CloudWatch

Lambda emits the `ClaimedAccountConcurrency` metric in CloudWatch. Use this metric along with the value of `SERVICE_QUOTA(ConcurrentExecutions)` to get the percent utilization of concurrency in your account, as shown in the following formula:

```
Utilization = (ClaimedAccountConcurrency/SERVICE_QUOTA(ConcurrentExecutions)) * 100%
```

The following screenshot illustrates how you can graph this formula in CloudWatch. The green `claim_utilization` line represents the concurrency utilization in this account, which is at around 40%:

![Using the ClaimedAccountConcurrency metric in CloudWatch.](https://docs.aws.amazon.com/lambda/latest/dg/images/claimed-account-concurrency-cloudwatch-graph.png)

The previous screenshot also includes a CloudWatch alarm that goes into `ALARM` state when the concurrency utilization exceeds 70%. You can use the `ClaimedAccountConcurrency` metric along with similar alarms to proactively determine when you might need to request a higher account concurrency limit.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Mechanical change (MD051): the in-page fragment links (`#claimed-account-concurrency`, `#general-concurrency-metrics`, `#provisioned-concurrency-metrics`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html#<fragment>); the wording is unchanged.
- Corrected from the official docs: the source says "the total reserved concurrency plus total provisioned concurrency"; adding every provisioned concurrency would count twice the units that an Event Function with both reserved and provisioned concurrency already contributes through its reserved concurrency, and the "Working with the `ClaimedAccountConcurrency` metric" section of this page (https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html, retrieved 2026-12-06) defines allocated concurrency as the total `RC` plus the total `PC` of Event Functions that use `PC`, excluding those that use `RC`.

## Related

- [event-function-scaling](./README.md)
- [provisioned-concurrency](./provisioned-concurrency.md)

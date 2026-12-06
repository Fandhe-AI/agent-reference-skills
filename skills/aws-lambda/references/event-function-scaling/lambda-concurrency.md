---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html
---

# Understanding Lambda Event Function scaling

## Signature / Usage

**Concurrency** is the number of in-flight requests that your AWS Lambda Event Function is handling at the same time. For each concurrent request, Lambda provisions a separate instance of your execution environment. As your Event Functions receive more requests, Lambda automatically handles scaling the number of execution environments until you reach your account's concurrency limit. By default, Lambda provides your account with a total concurrency limit of 1,000 concurrent executions across all Event Functions in an AWS Region. To support your specific account needs, you can [request a quota increase](https://aws.amazon.com/premiumsupport/knowledge-center/lambda-concurrency-limit-increase/) and configure function-level concurrency controls so that your critical Event Functions don't experience throttling.

This topic explains concurrency concepts and Event Function scaling in Lambda. By the end of this topic, you'll be able to understand how to calculate concurrency, visualize the two main concurrency control options (reserved and provisioned), estimate appropriate concurrency control settings, and view metrics for further optimization.

**Topics**
- [Understanding and visualizing concurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#understanding-concurrency)
- [Calculating concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#calculating-concurrency)
- [Understanding reserved concurrency and provisioned concurrency](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#reserved-and-provisioned)
- [Understanding concurrency and requests per second](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#concurrency-vs-requests-per-second)
- [Concurrency quotas](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#concurrency-quotas)
- [Configuring reserved concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html)
- [Configuring provisioned concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html)
- [Event Function scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html)
- [Monitoring concurrency](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-concurrency.html)

### Understanding and visualizing concurrency

Lambda invokes your Event Function in a secure and isolated [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html). To handle a request, Lambda must first initialize an execution environment (the [Init phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-ib)), before using it to invoke your Event Function (the [Invoke phase](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-invoke)):

![Typical lifecycle of an execution environment, showing Init and Invoke phases.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-1-environment.png)

> [!NOTE]
> Actual Init and Invoke durations can vary depending on many factors, such as the runtime you choose and the Lambda Event Function code. The previous diagram isn't meant to represent the exact proportions of Init and Invoke phase durations.

The previous diagram uses a rectangle to represent a single execution environment. When your Event Function receives its very first request (represented by the yellow circle with label `1`), Lambda creates a new execution environment and runs the code outside your main handler during the Init phase. Then, Lambda runs your Event Function's main handler code during the Invoke phase. During this entire process, this execution environment is busy and cannot process other requests.

When Lambda finishes processing the first request, this execution environment can then process additional requests for the same Event Function. For subsequent requests, Lambda doesn't need to re-initialize the environment.

![An execution environment handling two requests in succession.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-2-two-requests.png)

In the previous diagram, Lambda reuses the execution environment to handle the second request (represented by the yellow circle with label `2`).

So far, we've focused on just a single instance of your execution environment (that is, a concurrency of 1). In practice, Lambda might need to provision multiple execution environment instances in parallel to handle all incoming requests. When your Event Function receives a new request, one of two things can happen:
- If a pre-initialized execution environment instance is available, Lambda uses it to process the request.
- Otherwise, Lambda creates a new execution environment instance to process the request.

For example, let's explore what happens when your Event Function receives 10 requests:

![A Lambda Event Function provisioning multiple environments to handle 10 requests.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-3-ten-requests.png)

In the previous diagram, each horizontal plane represents a single execution environment instance (labeled from `A` through `F`). Here's how Lambda handles each request:

| Request | Lambda behavior | Reasoning |
| --- | --- | --- |
| 1 | Provisions new environment **A** | This is the first request; no execution environment instances are available. |
| 2 | Provisions new environment **B** | Existing execution environment instance **A** is busy. |
| 3 | Provisions new environment **C** | Existing execution environment instances **A** and **B** are both busy. |
| 4 | Provisions new environment **D** | Existing execution environment instances **A**, **B**, and **C** are all busy. |
| 5 | Provisions new environment **E** | Existing execution environment instances **A**, **B**, **C**, and **D** are all busy. |
| 6 | Reuses environment **A** | Execution environment instance **A** has finished processing request **1** and is now available. |
| 7 | Reuses environment **B** | Execution environment instance **B** has finished processing request **2** and is now available. |
| 8 | Reuses environment **C** | Execution environment instance **C** has finished processing request **3** and is now available. |
| 9 | Provisions new environment **F** | Existing execution environment instances **A**, **B**, **C**, **D**, and **E** are all busy. |
| 10 | Reuses environment **D** | Execution environment instance **D** has finished processing request **4** and is now available. |

As your Event Function receives more concurrent requests, Lambda scales up the number of execution environment instances in response. The following animation tracks the number of concurrent requests over time:

![An animation illustrating concurrent requests over time.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-4-animation.gif)

By freezing the previous animation at six distinct points in time, we get the following diagram:

![Event Function concurrency at six distinct points in time.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-5-animation-summary.png)

In the previous diagram, we can draw a vertical line at any point in time and count the number of environments that intersect this line. This gives us the number of concurrent requests at that point in time. For example, at time `t1`, there are three active environments serving three concurrent requests. The maximum number of concurrent requests in this simulation occurs at time `t4`, when there are six active environments serving six concurrent requests.

To summarize, your Event Function's concurrency is the number of concurrent requests that it's handling at the same time. In response to an increase in your Event Function's concurrency, Lambda provisions more execution environment instances to meet request demand.

### Calculating concurrency for an Event Function

In general, concurrency of a system is the ability to process more than one task simultaneously. In Lambda, concurrency is the number of in-flight requests that your Event Function is handling at the same time. A quick and practical way of measuring concurrency of a Lambda Event Function is to use the following formula:

```
Concurrency = (average requests per second) * (average request duration in seconds)
```

**Concurrency differs from requests per second.** For example, suppose your Event Function receives 100 requests per second on average. If the average request duration is one second, then it's true that the concurrency is also 100:

```
Concurrency = (100 requests/second) * (1 second/request) = 100
```

However, if the average request duration is 500 ms, then the concurrency is 50:

```
Concurrency = (100 requests/second) * (0.5 second/request) = 50
```

What does a concurrency of 50 mean in practice? If the average request duration is 500 ms, then you can think of an instance of your function as being able to handle two requests per second. Then, it takes 50 instances of your function to handle a load of 100 requests per second. A concurrency of 50 means that Lambda must provision 50 execution environment instances to efficiently handle this workload without any throttling. Here's how to express this in equation form:

```
Concurrency = (100 requests/second) / (2 requests/second) = 50
```

If your Event Function receives double the number of requests (200 requests per second), but only requires half the time to process each request (250 ms), then the concurrency is still 50:

```
Concurrency = (200 requests/second) * (0.25 second/request) = 50
```

#### Test your understanding of concurrency

Suppose you have an Event Function that takes, on average, 200 ms to run. During peak load, you observe 5,000 requests per second. What is the concurrency of your Event Function during peak load?

##### Answer

The average Event Function duration is 200 ms, or 0.2 seconds. Using the concurrency formula, you can plug in the numbers to get a concurrency of 1,000:

```
Concurrency = (5,000 requests/second) * (0.2 seconds/request) = 1,000
```

Alternatively, an average Event Function duration of 200 ms means that your Event Function can process 5 requests per second. To handle the 5,000 request per second workload, you need 1,000 execution environment instances. Thus, the concurrency is 1,000:

```
Concurrency = (5,000 requests/second) / (5 requests/second) = 1,000
```

### Understanding reserved concurrency and provisioned concurrency

By default, your account has a concurrency limit of 1,000 concurrent executions across all Event Functions in a Region. Your Event Functions share this pool of 1,000 concurrency on an on-demand basis. Your Event Functions experience throttling (that is, they start to drop requests) if you run out of available concurrency.

Some of your Event Functions might be more critical than others. As a result, you might want to configure concurrency settings to ensure that critical Event Functions get the concurrency that they need. There are two types of concurrency controls available: reserved concurrency and provisioned concurrency.
- Use **reserved concurrency** to set both the maximum and minimum number of concurrent instances to reserve a portion of your account's concurrency for an Event Function. This is useful if you don't want other Event Functions taking up all the available unreserved concurrency. When an Event Function has reserved concurrency, no other Event Function can use that concurrency.
- Use **provisioned concurrency** to pre-initialize a number of environment instances for an Event Function. This is useful for reducing cold start latencies.

#### Reserved concurrency

If you want to guarantee that a certain amount of concurrency is available for your Event Function at any time, use reserved concurrency.

Reserved concurrency sets the maximum and minimum number of concurrent instances that you want to allocate to your Event Function. When you dedicate reserved concurrency to an Event Function, no other Event Function can use that concurrency. In other words, setting reserved concurrency can impact the concurrency pool that's available to other Event Functions. Event Functions that don't have reserved concurrency share the remaining pool of unreserved concurrency.

Configuring reserved concurrency counts towards your overall account concurrency limit. There is no charge for configuring reserved concurrency for an Event Function.

To better understand reserved concurrency, consider the following diagram:

![Event Function scaling behavior when you configure reserved concurrency on critical Event Functions.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-6-reserved-concurrency.png)

In this diagram, your account concurrency limit for all the Event Functions in this Region is at the default limit of 1,000. Suppose you have two critical Event Functions, `function-blue` and `function-orange`, that routinely expect to get high invocation volumes. You decide to give 400 units of reserved concurrency to `function-blue`, and 400 units of reserved concurrency to `function-orange`. In this example, all other Event Functions in your account must share the remaining 200 units of unreserved concurrency.

The diagram has five points of interest:
- At `t1`, both `function-orange` and `function-blue` begin receiving requests. Each Event Function begins to use up its allocated portion of reserved concurrency units.
- At `t2`, `function-orange` and `function-blue` steadily receive more requests. At the same time, you deploy some other Lambda Event Functions, which begin receiving requests. You don't allocate reserved concurrency to these other Event Functions. They begin using the remaining 200 units of unreserved concurrency.
- At `t3`, `function-orange` hits the max concurrency of 400. Although there is unused concurrency elsewhere in your account, `function-orange` cannot access it. The red line indicates that `function-orange` is experiencing throttling, and Lambda might drop requests.
- At `t4`, `function-orange` starts to receive fewer requests and is no longer throttling. However, your other Event Functions experience a spike in traffic and begin throttling. Although there is unused concurrency elsewhere in your account, these other Event Functions cannot access it. The red line indicates that your other Event Functions are experiencing throttling.
- At `t5`, other Event Functions start to receive fewer requests and are no longer throttling.

From this example, notice that reserving concurrency has the following effects:
- **Your Event Function can scale independently of other Event Functions in your account.** All of your account's Event Functions in the same Region that don't have reserved concurrency share the pool of unreserved concurrency. Without reserved concurrency, other Event Functions can potentially use up all of your available concurrency. This prevents critical Event Functions from scaling up if needed.
- **Your Event Function can't scale out of control.** Reserved concurrency caps your Event Function's maximum and minimum concurrency. This means that your Event Function can't use concurrency reserved for other Event Functions, or concurrency from the unreserved pool. Additionally, reserved concurrency acts as both a lower and upper bound - it reserves the specified capacity exclusively for your Event Function while also preventing it from scaling beyond that limit. You can reserve concurrency to prevent your Event Function from using all the available concurrency in your account, or from overloading downstream resources.
- **You might not be able to use all of your account's available concurrency.** Reserving concurrency counts towards your account concurrency limit, but this also means that other Event Functions cannot use that chunk of reserved concurrency. If your Event Function doesn't use up all of the concurrency that you reserve for it, you're effectively wasting that concurrency. This isn't an issue unless other Event Functions in your account could benefit from the wasted concurrency.

To learn how to manage reserved concurrency settings for your Event Functions, see [Configuring reserved concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html).

#### Provisioned concurrency

You use reserved concurrency to define the maximum number of execution environments reserved for a Lambda Event Function. However, none of these environments come pre-initialized. As a result, your Event Function invocations might take longer because Lambda must first initialize the new environment before being able to use it to invoke your Event Function. When Lambda has to initialize a new environment to carry out an invocation, this is known as a [cold start](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#cold-start-latency). To mitigate cold starts, you can use provisioned concurrency.

Provisioned concurrency is the number of pre-initialized execution environments that you want to allocate to your Event Function. If you set provisioned concurrency on an Event Function, Lambda initializes that number of execution environments so that they are prepared to respond immediately to Event Function requests.

> [!NOTE]
> Using provisioned concurrency incurs additional charges to your account. If you're working with the Java 11 or Java 17 runtimes, you can also use Lambda SnapStart to mitigate cold start issues at no additional cost. SnapStart uses cached snapshots of your execution environment to significantly improve startup performance. You cannot use both SnapStart and provisioned concurrency on the same Event Function version. For more information about SnapStart features, limitations, and supported Regions, see [Improving startup performance with Lambda SnapStart](https://docs.aws.amazon.com/lambda/latest/dg/snapstart.html).

When using provisioned concurrency, Lambda still recycles execution environments in the background. For example, this can occur [after an invocation failure](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html#runtimes-lifecycle-invoke-with-errors). However, at any given time, Lambda always ensures that the number of pre-initialized environments is equal to the value of your Event Function's provisioned concurrency setting. Importantly, even if you're using provisioned concurrency, you can still experience a cold start delay if Lambda has to reset the execution environment.

In contrast, when using reserved concurrency, Lambda might completely terminate an environment after a period of inactivity. The following diagram illustrates this by comparing the lifecycle of a single execution environment when you configure your Event Function using reserved concurrency compared to provisioned concurrency.

![Comparison of reserved concurrency and provisioned concurrency behavior.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-7-reserved-vs-provisioned.png)

The diagram has four points of interest:

| Time | Reserved concurrency | Provisioned concurrency |
| --- | --- | --- |
| t1 | Nothing happens. | Lambda pre-initializes an execution environment instance. |
| t2 | Request 1 comes in. Lambda must initialize a new execution environment instance. | Request 1 comes in. Lambda uses the pre-initialized environment instance. |
| t3 | After some inactivity, Lambda terminates the active environment instance. | Nothing happens. |
| t4 | Request 2 comes in. Lambda must initialize a new execution environment instance. | Request 2 comes in. Lambda uses the pre-initialized environment instance. |

To better understand provisioned concurrency, consider the following diagram:

![Event Function scaling behavior when you configure provisioned concurrency on a critical Event Function.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-8-provisioned-concurrency.png)

In this diagram, you have an account concurrency limit of 1,000. You decide to give 400 units of provisioned concurrency to `function-orange`. All Event Functions in your account, *including* `function-orange`, can use the remaining 600 units of unreserved concurrency.

The diagram has five points of interest:
- At `t1`, `function-orange` begins receiving requests. Since Lambda has pre-initialized 400 execution environment instances, `function-orange` is ready for immediate invocation.
- At `t2`, `function-orange` reaches 400 concurrent requests. As a result, `function-orange` runs out of provisioned concurrency. However, since there's still unreserved concurrency available, Lambda can use this to handle additional requests to `function-orange` (there's no throttling). Lambda must create new instances to serve these requests, and your Event Function might experience cold start latencies.
- At `t3`, `function-orange` returns to 400 concurrent requests after a brief spike in traffic. Lambda is again able to handle all requests without cold start latencies.
- At `t4`, Event Functions in your account experience a burst in traffic. This burst can come from `function-orange` or any other Event Function in your account. Lambda uses unreserved concurrency to handle these requests.
- At `t5`, Event Functions in your account reach the maximum concurrency limit of 1,000, and experience throttling.

The previous example considered only provisioned concurrency. In practice, you can set both provisioned concurrency and reserved concurrency on an Event Function. You might do this if you had an Event Function that handles a consistent load of invocations on weekdays, but routinely sees spikes of traffic on weekends. In this case, you could use provisioned concurrency to set a baseline amount of environments to handle request during weekdays, and use reserved concurrency to handle the weekend spikes. Consider the following diagram:

![Event Function scaling behavior when you use both reserved and provisioned concurrency.](https://docs.aws.amazon.com/lambda/latest/dg/images/concurrency-9-reserved-and-provisioned.png)

In this diagram, suppose that you configure 200 units of provisioned concurrency and 400 units of reserved concurrency for `function-orange`. Because you configured reserved concurrency, `function-orange` cannot use any of the 600 units of unreserved concurrency.

This diagram has five points of interest:
- At `t1`, `function-orange` begins receiving requests. Since Lambda has pre-initialized 200 execution environment instances, `function-orange` is ready for immediate invocation.
- At `t2`, `function-orange` uses up all its provisioned concurrency. `function-orange` can continue serving requests using reserved concurrency, but these requests might experience cold start latencies.
- At `t3`, `function-orange` reaches 400 concurrent requests. As a result, `function-orange` uses up all its reserved concurrency. Since `function-orange` cannot use unreserved concurrency, requests begin to throttle.
- At `t4`, `function-orange` starts to receive fewer requests, and no longer throttles.
- At `t5`, `function-orange` drops down to 200 concurrent requests, so all requests are again able to use provisioned concurrency (that is, no cold start latencies).

Both reserved concurrency and provisioned concurrency count towards your account concurrency limit and [Regional quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html). In other words, allocating reserved and provisioned concurrency can impact the concurrency pool that's available to other Event Functions. Configuring provisioned concurrency incurs charges to your AWS account.

> [!NOTE]
> If the amount of provisioned concurrency on an Event Function's versions and aliases adds up to the Event Function's reserved concurrency, then all invocations run on provisioned concurrency. This configuration also has the effect of throttling the unpublished version of the Event Function (`$LATEST`), which prevents it from executing. You can't allocate more provisioned concurrency than reserved concurrency for an Event Function.

To manage provisioned concurrency settings for your Event Functions, see [Configuring provisioned concurrency for an Event Function](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html). To automate provisioned concurrency scaling based on a schedule or application utilization, see [Using Application Auto Scaling to automate provisioned concurrency management](https://docs.aws.amazon.com/lambda/latest/dg/provisioned-concurrency.html#managing-provisioned-concurency).

#### How Lambda allocates provisioned concurrency

Provisioned concurrency doesn't come online immediately after you configure it. Lambda starts allocating provisioned concurrency after a minute or two of preparation. For each Event Function, Lambda can provision up to 6,000 execution environments every minute, regardless of AWS Region. This is exactly the same as the [concurrency scaling rate](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html#scaling-rate) for Event Functions.

When you submit a request to allocate provisioned concurrency, you can't access any of those environments until Lambda completely finishes allocating them. For example, if you request 5,000 provisioned concurrency, none of your requests can use provisioned concurrency until Lambda completely finishes allocating the 5,000 execution environments.

#### Comparing reserved concurrency and provisioned concurrency

The following table summarizes and compares reserved and provisioned concurrency.

| Topic | Reserved concurrency | Provisioned concurrency |
| --- | --- | --- |
| Definition | Maximum number of execution environment instances for your Event Function. | Set number of pre-provisioned execution environment instances for your Event Function. |
| Provisioning behavior | Lambda provisions new instances on an on-demand basis. | Lambda pre-provisions instances (that is, before your Event Function starts receiving requests). |
| Cold start behavior | Cold start latency possible, since Lambda must create new instances on-demand. | Pre-initialized environments reduce cold starts for requests within the configured amount. Cold start latency can still occur if Lambda resets an execution environment or if requests exceed the provisioned concurrency. |
| Throttling behavior | Event Function throttled when reserved concurrency limit reached. | If reserved concurrency not set: Event Function uses unreserved concurrency when provisioned concurrency limit reached.<br />If reserved concurrency set: Event Function throttled when reserved concurrency limit reached. |
| Default behavior if not set | Event Function uses unreserved concurrency available in your account. | Lambda doesn't pre-provision any instances. Instead, if reserved concurrency not set: Event Function uses unreserved concurrency available in your account.<br />If reserved concurrency set: Event Function uses reserved concurrency. |
| Pricing | No additional charge. | Incurs additional charges. |

### Understanding concurrency and requests per second

As mentioned in the previous section, concurrency differs from requests per second. This is an especially important distinction to make when working with Event Functions that have an average request duration of less than 100 ms.

Across all Event Functions in your account, Lambda enforces a requests per second limit that's equal to 10 times your account concurrency. For example, since the default account concurrency limit is 1,000, Event Functions in your account can handle a maximum of 10,000 requests per second.

For example, consider an Event Function with an average request duration of 50 ms. At 20,000 requests per second, here's the concurrency of this Event Function:

```
Concurrency = (20,000 requests/second) * (0.05 second/request) = 1,000
```

Based on this result, you might expect that the account concurrency limit of 1,000 is sufficient to handle this load. However, because of the 10,000 requests per second limit, your Event Function can only handle 10,000 requests per second out of the 20,000 total requests. This Event Function experiences throttling.

The lesson is that you must consider both concurrency and requests per second when configuring concurrency settings for your Event Functions. In this case, you need to request an account concurrency limit increase to 2,000, since this would increase your total requests per second limit to 20,000.

> [!NOTE]
> Based on this request per second limit, it's incorrect to say that each Lambda execution environment can handle only a maximum of 10 requests per second. Instead of observing the load on any individual execution environment, Lambda only considers overall concurrency and overall requests per second when calculating your quotas.

#### Test your understanding of concurrency (sub-100 ms Event Functions)

Suppose that you have an Event Function that takes, on average, 20 ms to run. During peak load, you observe 30,000 requests per second. What is the concurrency of your Event Function during peak load?

##### Answer

The average Event Function duration is 20 ms, or 0.02 seconds. Using the concurrency formula, you can plug in the numbers to get a concurrency of 600:

```
Concurrency = (30,000 requests/second) * (0.02 seconds/request) = 600
```

By default, the account concurrency limit of 1,000 seems sufficient to handle this load. However, the requests per second limit of 10,000 isn't enough to handle the incoming 30,000 requests per second. To fully accommodate the 30,000 requests, you need to request an account concurrency limit increase to 3,000 or higher.

The requests per second limit applies to all quotas in Lambda that involve concurrency. In other words, it applies to synchronous on-demand Event Functions, Event Functions that use provisioned concurrency, and [concurrency scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html). For example, here are a few scenarios where you must carefully consider both your concurrency and request per second limits:
- An Event Function using on-demand concurrency can experience a burst increase of 1,000 concurrency every 10 seconds, or by 10,000 requests per second every 10 seconds, whichever happens first.
- Suppose you have an Event Function that has a provisioned concurrency allocation of 10. This Event Function spills over into on-demand concurrency after 10 concurrency or 100 requests per second, whichever happens first.

### Concurrency quotas

Lambda sets quotas for the total amount of concurrency that you can use across all Event Functions in a Region. These quotas exist on two levels:
- **At the account level**, your Event Functions can have up to 1,000 units of concurrency by default. To increase this limit, see [Requesting a quota increase](https://docs.aws.amazon.com/servicequotas/latest/userguide/request-quota-increase.html) in the *Service Quotas User Guide*.
- **At the function level**, you can reserve up to 900 units of concurrency across all your Event Functions by default. Regardless of your total account concurrency limit, Lambda always reserves 100 units of concurrency for your Event Functions that don't explicitly reserve concurrency. For example, if you increased your account concurrency limit to 2,000, then you can reserve up to 1,900 units of concurrency at the function level.
- At both the account level and the function level, Lambda also enforces a requests per second limit of equal to 10 times the corresponding concurrency quota. For instance, this applies to account-level concurrency, Event Functions using on-demand concurrency, Event Functions using provisoned concurrency, and [concurrency scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html). For more information, see [Understanding concurrency and requests per second](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#concurrency-vs-requests-per-second).

To check your current account level concurrency quota, use the AWS Command Line Interface (AWS CLI) to run the following command:

```
aws lambda get-account-settings
```

You should see output that looks like the following:

```
{
    "AccountLimit": {
        "TotalCodeSize": 80530636800,
        "CodeSizeUnzipped": 262144000,
        "CodeSizeZipped": 52428800,
        "ConcurrentExecutions": 1000,
        "UnreservedConcurrentExecutions": 900
    },
    "AccountUsage": {
        "TotalCodeSize": 410759889,
        "FunctionCount": 8
    }
}
```

`ConcurrentExecutions` is your total account-level concurrency quota. `UnreservedConcurrentExecutions` is the number of concurrent executions available to Event Functions that do not have concurrency limits set.

As your Event Function receives more requests, Lambda automatically scales up the number of execution environments to handle these requests until your account reaches its concurrency quota. However, to protect against over-scaling in response to sudden bursts of traffic, Lambda limits how fast your functions can scale. This **concurrency scaling rate** is the maximum rate at which Event Functions in your account can scale in response to increased requests. (That is, how quickly Lambda can create new execution environments.) The concurrency scaling rate differs from the account-level concurrency limit, which is the total amount of concurrency available to your Event Functions.

**In each AWS Region, and for each Event Function, your concurrency scaling rate is 1,000 execution environment instances every 10 seconds (or 10,000 requests per second every 10 seconds).** In other words, every 10 seconds, Lambda can allocate at most 1,000 additional execution environment instances, or accommodate 10,000 additional requests per second, to each of your functions.

Usually, you don't need to worry about this limitation. Lambda's scaling rate is sufficient for most use cases.

Importantly, the concurrency scaling rate is a function-level limit. This means that each Event Function in your account can scale independently of other Event Functions.

For more information about scaling behavior, see [Event Function scaling behavior](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html).

### Event Function scaling behavior

As your Event Function receives more requests, Lambda automatically scales up the number of execution environments to handle these requests until your account reaches its concurrency quota. However, to protect against over-scaling in response to sudden bursts of traffic, Lambda limits how fast your functions can scale. This **concurrency scaling rate** is the maximum rate at which Event Functions in your account can scale in response to increased requests. (That is, how quickly Lambda can create new execution environments.) The concurrency scaling rate differs from the account-level concurrency limit, which is the total amount of concurrency available to your Event Functions.

#### Concurrency scaling rate

**In each AWS Region, and for each Event Function, your concurrency scaling rate is 1,000 execution environment instances every 10 seconds (or 10,000 requests per second every 10 seconds).** In other words, every 10 seconds, Lambda can allocate at most 1,000 additional execution environment instances, or accommodate 10,000 additional requests per second, to each of your functions.

Usually, you don't need to worry about this limitation. Lambda's scaling rate is sufficient for most use cases.

Importantly, the concurrency scaling rate is a function-level limit. This means that each Event Function in your account can scale independently of other Event Functions.

> [!NOTE]
> In practice, Lambda makes a best attempt to refill your concurrency scaling rate continuously over time, rather than in one single refill of 1,000 units every 10 seconds.

Lambda doesn't accrue unused portions of your concurrency scaling rate. This means that at any instant in time, your scaling rate is always 1,000 concurrency units at maximum. For example, if you don't use any of your available 1,000 concurrency units in a 10-second interval, you won't accrue 1,000 additional units in the next 10-second interval. Your concurrency scaling rate is still 1,000 in the next 10-second interval.

As long as your Event Function continues to receive increasing numbers of requests, then Lambda scales at the fastest rate available to you, up to your account's concurrency limit. You can limit the amount of concurrency that individual Event Functions can use by [configuring reserved concurrency](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html). If requests come in faster than your Event Function can scale, or if your Event Function is at maximum concurrency, then additional requests fail with a throttling error (429 status code).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Event Function scaling behavior" (decision 2026-12-02).
- Mechanical change (MD051): the in-page fragment links (`#calculating-concurrency`, `#concurrency-quotas`, `#concurrency-vs-requests-per-second`, `#reserved-and-provisioned`, `#understanding-concurrency`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html#<fragment>); the wording is unchanged.
<!-- markdownlint-disable MD037 MD039 -->
- Corrected from the official docs: the source says "** concurrency scaling rate**"; the space just inside the emphasis marker was removed (MD037).
<!-- markdownlint-enable MD037 MD039 -->
- Corrected from the official docs: the source says "a burst increase of 500 concurrency every 10 seconds, or by 5,000 requests per second every 10 seconds" in the requests-per-second example, which contradicts the concurrency scaling rate stated later on the same page and in `gettingstarted-limits` (overview category): 1,000 execution environment instances every 10 seconds, or 10,000 requests per second every 10 seconds. The example was changed to 1,000 and 10,000.
- Corrected from the official docs: the source says "Cold start latency not possible" for provisioned concurrency in the comparison table; the same page states that cold starts can still occur when Lambda resets an execution environment and when requests spill over the provisioned amount, so the cell was reworded.
- Corrected from the official docs: the source says "`UnreservedConcurrentExecutions` is the amount of reserved concurrency that you can still allocate to your Event Functions"; the AccountLimit API reference (https://docs.aws.amazon.com/lambda/latest/api/API_AccountLimit.html, retrieved 2026-12-06) defines `UnreservedConcurrentExecutions` as the number of concurrent executions available to functions that do not have concurrency limits set. It is not the amount that can still be reserved: you can reserve at most this value minus 100 (see the reserved concurrency page of this skill), so with the value 900 in the example output at most 800 units can be reserved.

## Related

- [event-function-scaling](./README.md)
- [configuration-concurrency](./configuration-concurrency.md)

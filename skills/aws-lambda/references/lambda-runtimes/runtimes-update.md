---
source: https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html
---

# Understanding how Lambda manages runtime updates

## Signature / Usage

Lambda keeps each managed runtime up to date with security updates, bug fixes, new features, performance enhancements, and support for minor version releases. These runtime updates are published as *runtime versions*. Lambda applies runtime updates to Lambda Event Functions by migrating the function from an earlier runtime version to a new runtime version.

By default, for functions that use Lambda-managed runtimes, Lambda applies runtime updates automatically. With automatic runtime updates, Lambda takes on the operational burden of patching the runtime versions. For most customers, automatic updates are the right choice. You can change this default behavior by [configuring runtime management settings](https://docs.aws.amazon.com/lambda/latest/dg/runtime-management-configure-settings.html).

If your function uses a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html), the runtime publisher creates the runtime versions and decides when to roll them out by updating runtime aliases. The runtime update modes on this page also apply to functions that use customer-managed runtimes. For more information, see [Controlling runtime updates](https://docs.aws.amazon.com/lambda/latest/dg/cmr-using.html#cmr-using-controls).

Lambda also publishes each new runtime version as a container image. To update runtime versions for container-based functions, you must [create a new container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) from the updated base image and redeploy your function.

Each runtime version is associated with a version number and an ARN (Amazon Resource Name). Runtime version numbers use a numbering scheme that Lambda defines, independent of the version numbers that the programming language uses. Runtime version numbers are not always sequential. For example, version 42 might be followed by version 45. The runtime version ARN is a unique identifier for each runtime version. You can view the ARN of your function's current runtime version in the Lambda console, or the [`INIT_START` line of your function logs](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-identify). For information about managing runtime updates in health-critical applications, see [Controlling Lambda runtime update permissions for high-compliance applications](https://docs.aws.amazon.com/lambda/latest/dg/runtime-management-configure-settings.html#runtime-management-hc-applications).

Runtime versions should not be confused with runtime identifiers. Each runtime has a unique **runtime identifier**, such as `python3.14` or `nodejs24.x`. These correspond to each major programming language release. Runtime versions describe the patch version of an individual runtime.

> [!NOTE]
> The ARN for the same runtime version number can vary between AWS Regions and CPU architectures.

### Backward compatibility

Lambda strives to provide runtime updates that are backward compatible with existing functions. However, as with software patching, there are rare cases in which a runtime update can negatively impact an existing function. For example, security patches can expose an underlying issue with an existing function that depends on the previous, insecure behavior.

When building and deploying your function, it is important to understand how to manage your dependencies to avoid potential incompatibilities with a future runtime update. For example, suppose your function has a dependency on package A, which in turn depends on package B. Both packages are included in the Lambda runtime (for example, they could be parts of the SDK or its dependencies, or parts of the runtime system libraries).

Consider the following scenarios:

**Runtime update compatibility by dependency deployment**  

| Deployment | Patching compatible | Reason | 
| --- | --- | --- | 
|  +  **Package A:** Use from runtime <br />+  **Package B:** Use from runtime   | Yes | Future runtime updates to packages A and B are backward compatible. | 
|  +  **Package A:** In deployment package <br />+  **Package B:** In deployment package   | Yes | Your deployment takes precedence, so future runtime updates to packages A and B have no effect. | 
|  +  **Package A:** In deployment package <br />+  **Package B:** Use from runtime   | Yes\* | Future runtime updates to package B are backward compatible.<br />\*If A and B are tightly coupled, compatibility issues can occur. For example, the `boto3` and `botocore` packages in the AWS SDK for Python should be deployed together. | 
|  +  **Package A:** Use from runtime <br />+  **Package B:** In deployment package   | No | Future runtime updates to package A might require an updated version of package B. However, the deployed version of package B takes precedence, and might not be forward compatible with the updated version of package A. | 

To maintain compatibility with future runtime updates, follow these best practices:
- **When possible, package all dependencies:** Include all required libraries, including the AWS SDK and its dependencies, in your deployment package. This ensures a stable, compatible set of components.
- **Use runtime-provided SDKs sparingly:** Only rely on the runtime-provided SDK when you can't include additional packages (for example, when using the Lambda console code editor or inline code in an AWS CloudFormation template).
- **Avoid overriding system libraries:** Don't deploy custom operating system libraries that might conflict with future runtime updates.

If you publish a customer-managed runtime, you're responsible for keeping your runtime updates backward compatible with the functions that use it. For more information, see [Compatibility constraints on updates](https://docs.aws.amazon.com/lambda/latest/dg/cmr-deploy-updates.html#cmr-deploy-updates-compatibility).

### Runtime update modes

Lambda strives to provide runtime updates that are backward compatible with existing functions. However, as with software patching, there are rare cases in which a runtime update can negatively impact an existing function. For example, security patches can expose an underlying issue with an existing function that depends on the previous, insecure behavior. Lambda runtime management controls help reduce the risk of impact to your workloads in the rare event of a runtime version incompatibility. For each [function version](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) (`$LATEST` or published version), you can choose one of the following runtime update modes:
- **Auto (default)** – Automatically update to the most recent and secure runtime version using [Two-phase runtime version rollout](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-two-phase). We recommend this mode for most customers so that you always benefit from runtime updates.
- **Function update** – Update to the most recent and secure runtime version when you update your function. When you update your function, Lambda updates the runtime of your function to the most recent and secure runtime version. This approach synchronizes runtime updates with function deployments, giving you control over when Lambda applies runtime updates. With this mode, you can detect and mitigate rare runtime update incompatibilities early. When using this mode, you must regularly update your functions to keep their runtime up to date.
- **Manual** – Manually update your runtime version. You specify a runtime version in your function configuration. The function uses this runtime version indefinitely. In the rare case in which a new runtime version is incompatible with an existing function, you can use this mode to roll back your function to an earlier runtime version. To achieve runtime consistency across deployments, we recommend that you use [container images](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html) rather than **Manual** mode. To find the runtime version ARN to specify, see [View runtime version history](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-identify-history). For more information, see [Rolling back a Lambda runtime version](https://docs.aws.amazon.com/lambda/latest/dg/runtime-management-configure-settings.html#runtime-management-rollback).

Responsibility for applying runtime updates to your functions varies according to which runtime update mode you choose. For more information, see [Understanding the shared responsibility model for Lambda runtime management](https://docs.aws.amazon.com/lambda/latest/dg/runtime-management-configure-settings.html#runtime-management-shared).

> [!NOTE]
> When you publish a function version with SnapStart turned on, the version uses the runtime update mode and runtime version of `$LATEST` at that time, including **Manual** mode and its runtime version. After you publish the version, you can't change its runtime update mode or runtime version, for example to turn on **Manual** mode or to use a different runtime version. To change the runtime update mode or runtime version of a SnapStart function version, change `$LATEST`, publish a new function version from `$LATEST`, and then shift traffic to the new version. To publish a new function version, you must change the function's code or configuration (such as an environment variable). A runtime-only change, such as changing the runtime update mode or runtime version, isn't enough. `$LATEST` isn't affected by SnapStart and supports all runtime update modes.

### Two-phase runtime version rollout

For Lambda-managed runtimes, Lambda introduces new runtime versions in the following order:

1. In the first phase, Lambda applies the new runtime version whenever you create or update a function. A function gets updated when you call the [UpdateFunctionCode](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionCode.html) or [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html) API operations.

1. In the second phase, Lambda updates any function that uses the **Auto** runtime update mode and that hasn't already been updated to the new runtime version. 

The overall duration of the rollout process varies according to multiple factors, including the severity of any security patches included in the runtime update.

If you're actively developing and deploying your functions, you most likely pick up new runtime versions during the first phase. This synchronizes runtime updates with function updates. In the rare event that the latest runtime version negatively impacts your application, this approach gives you the opportunity to take prompt corrective action. Functions that aren't in active development still receive the operational benefit of automatic runtime updates during the second phase.

This approach doesn't affect functions set to **Function update** or **Manual** mode. Functions using **Function update** mode receive the latest runtime updates only when you create or update them. Functions using **Manual** mode don't receive runtime updates.

> [!NOTE]
> For published SnapStart versions in **Auto** mode, a new runtime version can take additional time to reach the function version, typically up to 14 days after the second phase of the rollout completes in your Region. To use the new runtime version sooner, wait until the second phase completes, publish a new function version from `$LATEST`, and then shift traffic to the new version. To publish a new function version, you must change the function's code or configuration (such as an environment variable). A runtime-only change, such as changing the runtime update mode or runtime version, isn't enough.

The two-phase rollout applies only to Lambda-managed runtimes. For customer-managed runtimes, the runtime publisher controls the rollout by updating runtime aliases. For example, the publisher can update a `dev` alias first and a `prod` alias later, Region by Region. Functions in **Auto** mode pick up the new runtime version at their next cold start. For more information, see [Runtime aliases](https://docs.aws.amazon.com/lambda/latest/dg/cmr-aliases.html) and [Deploying runtime updates](https://docs.aws.amazon.com/lambda/latest/dg/cmr-deploy-updates.html).

Lambda publishes new runtime versions in a gradual, rolling fashion across AWS Regions. If your functions are set to **Auto** or **Function update** modes, it's possible that functions deployed at the same time to different Regions, or at different times in the same Region, pick up different runtime versions. If you require guaranteed runtime version consistency across your environments, consider the following options:
- **Use a customer-managed runtime** – With a [customer-managed runtime](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-customer-managed.html), you or your organization's runtime publisher controls which runtime versions exist and when runtime aliases move. Your functions get new runtime versions on your schedule.
- **Use container images** – [Deploy your functions as container images](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html). You choose when to rebuild your image from an updated base image and redeploy your function.

The **Manual** mode is designed as a temporary mitigation to enable runtime version rollback in the rare event that a runtime version is incompatible with your function.

### Identifying Lambda runtime version changes

Lambda logs the runtime version that each execution environment uses. Use these logs to find the runtime version and its ARN. You can also view the history of runtime versions that your function used, and chart transitions between versions.

#### The INIT\_START log line

The `INIT_START` log line contains the [runtime version number](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html) and ARN. Lambda sends this line to CloudWatch Logs each time that it creates a new [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/concepts-basics.html#gettingstarted-concepts-runtime). An execution environment uses the same runtime version for all of its invocations, so Lambda emits the line only during the init phase, not for each invocation. You can see the line in CloudWatch Logs, but it doesn't appear on the **Test** tab of the Lambda console.

> [!NOTE]
> Runtime version numbers are not always sequential. For example, version 42 might be followed by version 45.

Lambda emits the `INIT_START` log line for both Lambda-managed and customer-managed runtimes. The log line format is the same for both, but the runtime version and ARN formats are slightly different.
- **Lambda-managed runtimes** – The runtime version has a format such as `nodejs:24.mainline.v145`. The runtime version ARN has the format `arn:aws:lambda:{{region}}::runtime:{{hash}}`, with no account ID.
- **Customer-managed runtimes** – The runtime version has the format `{{runtime-name}}:{{version-name}}`, such as `companyphp8:v8.3.2`. The runtime version ARN has the format `arn:aws:lambda:{{region}}:{{account-id}}:runtime/{{runtime-name}}/version/{{version-name}}`. For more information, see [Check which runtime version your function uses](https://docs.aws.amazon.com/lambda/latest/dg/cmr-using.html#cmr-using-check-version).

**Example INIT\_START log line (Lambda-managed runtime)**  

```
INIT_START Runtime Version: nodejs:24.mainline.v145    Runtime Version ARN: arn:aws:lambda:eu-west-1::runtime:360fff3a41c7a023c94e0e73e5de980e9ac6b911448b77b7651bd148e471998d
```

**Example INIT\_START log line (customer-managed runtime)**  

```
INIT_START Runtime Version: companyphp8:v8.3.2    Runtime Version ARN: arn:aws:lambda:us-east-1:123456789012:runtime/companyphp8/version/v8.3.2
```

If your function uses the JSON log format, Lambda emits a `platform.initStart` event instead of the `INIT_START` text line. The event's `runtimeVersion` and `runtimeVersionArn` fields hold the runtime version and its ARN.

**Example platform.initStart event in JSON format (Lambda-managed runtime)**  

```
{
    "time": "2026-12-15T10:53:54.913Z",
    "type": "platform.initStart",
    "record": {
        "initializationType": "on-demand",
        "phase": "init",
        "runtimeVersion": "python:3.13.mainlinev2.v86",
        "runtimeVersionArn": "arn:aws:lambda:eu-west-1::runtime:41f88f18c15dcc5ab2dff3d50fd78f22bfe112ea0192d989c2dc0088af6a699d",
        "functionName": "my-function",
        "functionVersion": "$LATEST",
        "instanceId": "2026/12/15/[$LATEST]d072637e0a1d47a2ac73f5326eb7c595",
        "instanceMaxMemory": 268435456
    }
}
```

**Example platform.initStart event in JSON format (customer-managed runtime)**  

```
{
    "time": "2026-12-15T10:53:54.913Z",
    "type": "platform.initStart",
    "record": {
        "initializationType": "on-demand",
        "phase": "init",
        "runtimeVersion": "companyphp8:v8.3.2",
        "runtimeVersionArn": "arn:aws:lambda:us-east-1:123456789012:runtime/companyphp8/version/v8.3.2",
        "functionName": "my-function",
        "functionVersion": "$LATEST",
        "instanceId": "2026/12/15/[$LATEST]5b1e9c2f7a4d4e8b9c3f6a1d2e7b8c90",
        "instanceMaxMemory": 268435456
    }
}
```

#### View runtime version history

To view the history of runtime versions that your function used, run the following CloudWatch Logs Insights query. For each runtime version, the query lists its ARN and the date and time that your function first used it. Replace {{my-function}} with the name of your function.

(Not in the official docs: the queries on this page match JSON log events without a space after the colon, such as `"type":"platform.initStart"`. If the events in your log group have a space there, as in the indented examples above, adjust the patterns.)

```text
fields "{{my-function}}" as targetFunction
| filter @message like /^INIT_START/ or @message like /"type":"platform.initStart"/
| parse @message /^INIT_START Runtime Version: (?<textVersion>\S+)\s+Runtime Version ARN: (?<textArn>\S+)/
| parse @message /"runtimeVersion":"(?<jsonVersion>[^"]+)"/
| parse @message /"runtimeVersionArn":"(?<jsonArn>[^"]+)"/
| parse @message /"functionName":"(?<jsonFn>[^"]+)"/
| parse @logStream /^\d{4}\/\d{2}\/\d{2}\/(?<streamFn>[^\[]+)\[/
| parse @log /\/aws\/lambda\/(?<groupFn>[^:*\s]+)/
| fields coalesce(jsonFn, streamFn, groupFn) as functionName,
         coalesce(jsonVersion, textVersion) as runtimeVersion,
         coalesce(jsonArn, textArn) as runtimeVersionArn
| filter functionName = targetFunction
| stats min(@timestamp) as firstSeenTs by runtimeVersion, runtimeVersionArn
| sort firstSeenTs asc
| display formatDate(firstSeenTs, "%Y-%m-%d %H:%M:%S %Z", "UTC") as firstSeen, runtimeVersion, runtimeVersionArn
```

The query works for both Lambda-managed and customer-managed runtimes. It works with the JSON log format, the text log format, or a log history that has both. It also works whether your function has its own log group or shares one with other functions.

Use the query to see when a runtime version changed. You can also use it to get the ARN to use for **Manual** mode. For more information, see [Roll back a runtime version using Manual runtime update mode](https://docs.aws.amazon.com/lambda/latest/dg/runtime-management-configure-settings.html#runtime-management-rollback-manual).

> [!IMPORTANT]
> Runtime version ARNs differ between the x86\_64 and arm64 architectures. The runtime version history doesn't show the architecture. Before you use an ARN from the history with **Manual** mode, make sure that your function's architecture hasn't changed since it used that version.

If your function has its own log group, you can remove the lines that filter by function name. The following simpler query returns the same results for a dedicated log group.

```text
filter @message like /^INIT_START/ or @message like /"type":"platform.initStart"/
| parse @message /^INIT_START Runtime Version: (?<textVersion>\S+)\s+Runtime Version ARN: (?<textArn>\S+)/
| parse @message /"runtimeVersion":"(?<jsonVersion>[^"]+)"/
| parse @message /"runtimeVersionArn":"(?<jsonArn>[^"]+)"/
| fields coalesce(jsonVersion, textVersion) as runtimeVersion,
         coalesce(jsonArn, textArn) as runtimeVersionArn
| stats min(@timestamp) as firstSeenTs by runtimeVersion, runtimeVersionArn
| sort firstSeenTs asc
| display formatDate(firstSeenTs, "%Y-%m-%d %H:%M:%S %Z", "UTC") as firstSeen, runtimeVersion, runtimeVersionArn
```

To run the query, use CloudWatch Logs Insights. Choose a time range that covers the history you want, for example, the last 90 days. For more information, see [Analyzing log data with CloudWatch Logs Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html) in the *Amazon CloudWatch Logs User Guide*.

The following example output shows the runtime version history for a Node.js 24 function that uses the x86\_64 architecture in the Europe (Ireland) Region.

```
firstSeen                runtimeVersion            runtimeVersionArn
2026-09-16 13:43:55 UTC  nodejs:24.mainline.v62    arn:aws:lambda:eu-west-1::runtime:b4034471676cabadeaaeee03f72c70e7e9a9914ab759044dc004efc746ce9a96
2026-10-29 16:02:38 UTC  nodejs:24.mainline.v114   arn:aws:lambda:eu-west-1::runtime:2810f32b3d68c5c2f8ddf47c28f8a7f2655c51ab3a3dbbce37a7dacd8d9e299c
2026-10-31 00:12:02 UTC  nodejs:24.mainline.v115   arn:aws:lambda:eu-west-1::runtime:7f5762a310d5d036f3e404886dda25ff46a91a996f097d2568d514f304024b3a
2026-11-11 21:28:52 UTC  nodejs:24.mainline.v120   arn:aws:lambda:eu-west-1::runtime:0b838743e273014328936dd3fbc15f7c9978d711cf9655fab1181c5343336a35
2026-11-16 13:16:39 UTC  nodejs:24.mainline.v133   arn:aws:lambda:eu-west-1::runtime:e2a10cf4a19b479b41df57bd581034ae0e89a78d399639a11cf95e6e63c9b669
2026-12-08 13:42:32 UTC  nodejs:24.mainline.v139   arn:aws:lambda:eu-west-1::runtime:9f771a436d05e1a6d41125f3a9951c8b19533b7d8343b1d76663c0cc833c6a7a
2026-12-14 17:47:23 UTC  nodejs:24.mainline.v145   arn:aws:lambda:eu-west-1::runtime:360fff3a41c7a023c94e0e73e5de980e9ac6b911448b77b7651bd148e471998d
```

#### Chart runtime version transitions

To see when your function's execution environments moved from one runtime version to another, chart the transitions. The following CloudWatch Logs Insights query counts how many execution environments start with each runtime version, per hour. It works with both the JSON and text log formats.

```text
filter @message like /^INIT_START/ or @message like /"type":"platform.initStart"/
| parse @message /^INIT_START Runtime Version: (?<textVersion>\S+)\s+Runtime Version ARN: (?<textArn>\S+)/
| parse @message /"runtimeVersion":"(?<jsonVersion>[^"]+)"/
| fields coalesce(jsonVersion, textVersion) as runtimeVersion
| stats count(*) as inits by bin(1h), runtimeVersion
```

If your function shares its log group with other functions, add the lines that filter by function name from the query in [View runtime version history](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html#runtime-management-identify-history).

To chart the transitions, run the query in CloudWatch Logs Insights and display the results as a line chart. For more information, see [Visualize log data in graphs](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/CWL_Insights-Visualizing-Log-Data.html) in the *Amazon CloudWatch Logs User Guide*. To monitor future transitions, you can add the chart to a CloudWatch dashboard.

The line chart shows one line for each runtime version. The following chart shows a Node.js 24 function over two weeks (November 6–21, 2026), with 1-hour bins. It shows lines for **nodejs:24.mainline.v115**, **nodejs:24.mainline.v120**, and **nodejs:24.mainline.v133**, with transitions on November 11 and November 16. When you hover over a point, the chart shows the time and the number of initializations.

For continuous monitoring and alarms, you can also use [Amazon CloudWatch Contributor Insights](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ContributorInsights-CreateRule.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/runtimes-update.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- Omitted: 1 image(s) (figures and screenshots); sentences that refer to them are kept, and the figures are not reproduced.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- The CloudWatch Logs Insights queries are as written on the source page: their patterns expect no space after the colon (for example `"type":"platform.initStart"`), while the `platform.initStart` event examples on the page are shown as indented JSON. The queries were not run. If the log events in your log group have a space after the colon, the patterns need to allow it.

## Related

- [lambda-runtimes](./README.md)
- [lambda-runtimes](./lambda-runtimes.md)
- [runtime-management-configure-settings](./runtime-management-configure-settings.md)
- [runtime-support-policy](./runtime-support-policy.md)
- [runtimes-modify](./runtimes-modify.md)
- [runtimes-open-source](./runtimes-open-source.md)

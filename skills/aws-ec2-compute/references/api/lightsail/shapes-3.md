---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json
---

# Amazon Lightsail data types (lightsail) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `lightsail`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json#L25696-L25709 (shape `WafBotControlConfig`, lines 25696-25709 of the model file, verbatim):

```json
    "com.amazonaws.lightsail#WafBotControlConfig": {
      "type": "structure",
      "members": {
        "inspectionLevel": {
          "target": "com.amazonaws.lightsail#WafInspectionLevelEnum",
          "traits": {
            "smithy.api#documentation": "<p>The inspection level of the bot control rule group.</p>\n         <p>The following inspection levels are possible:</p>\n         <ul>\n            <li>\n               <p>\n                  <code>COMMON</code> \u2013 Detects a variety of bots that identify themselves, such as\n          web scraping frameworks, search engines, and automated browsers.</p>\n            </li>\n            <li>\n               <p>\n                  <code>TARGETED</code> \u2013 Includes the <code>COMMON</code> protections, and adds\n          detection for sophisticated bots that don't identify themselves. This level uses rate\n          limiting, CAPTCHA, and background browser challenges.</p>\n            </li>\n         </ul>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Describes the configuration of the bot control Web Application Firewall (WAF) rule\n      group.</p>"
      }
    },
```

## Options / Props

### Alarm

- Kind: structure
- Describes an alarm.<br>An alarm is a way to monitor your Lightsail resource metrics. For more information, see [Alarms in Amazon Lightsail](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-alarms).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the alarm. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the alarm. |
| `createdAt` | timestamp | no |  | The timestamp when the alarm was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | An object that lists information about the location of the alarm. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type of the alarm. |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about your Lightsail alarm. This code enables our support team to look up your Lightsail information more easily. |
| `monitoredResourceInfo` | [MonitoredResourceInfo](shapes-2.md#monitoredresourceinfo) | no |  | An object that lists information about the resource monitored by the alarm. |
| `comparisonOperator` | [ComparisonOperator](shapes-1.md#comparisonoperator) | no |  | The arithmetic operation used when comparing the specified statistic and threshold. |
| `evaluationPeriods` | integer | no |  | The number of periods over which data is compared to the specified threshold. |
| `period` | integer | no | range 60..86400 | The period, in seconds, over which the statistic is applied. |
| `threshold` | double | no |  | The value against which the specified statistic is compared. |
| `datapointsToAlarm` | integer | no |  | The number of data points that must not within the specified threshold to trigger the alarm. |
| `treatMissingData` | [TreatMissingData](shapes-3.md#treatmissingdata) | no |  | Specifies how the alarm handles missing data points.<br>An alarm can treat missing data in the following ways:<br>- `breaching` - Assume the missing data is not within the threshold. Missing data counts towards the number of times the metric is not within the threshold.<br>- `notBreaching` - Assume the missing data is within the threshold. Missing data does not count towards the number of times the metric is not within the threshold.<br>- `ignore` - Ignore the missing data. Maintains the current alarm state.<br>- `missing` - Missing data is treated as missing. |
| `statistic` | [MetricStatistic](shapes-1.md#metricstatistic) | no |  | The statistic for the metric associated with the alarm.<br>The following statistics are available:<br>- `Minimum` - The lowest value observed during the specified period. Use this value to determine low volumes of activity for your application.<br>- `Maximum` - The highest value observed during the specified period. Use this value to determine high volumes of activity for your application.<br>- `Sum` - All values submitted for the matching metric added together. You can use this statistic to determine the total volume of a metric.<br>- `Average` - The value of Sum / SampleCount during the specified period. By comparing this statistic with the Minimum and Maximum values, you can determine the full scope of a metric and how close the average use is to the Minimum and Maximum values. This comparison helps you to know when to increase or decrease your resources.<br>- `SampleCount` - The count, or number, of data points used for the statistical calculation. |
| `metricName` | [MetricName](shapes-1.md#metricname) | no |  | The name of the metric associated with the alarm. |
| `state` | [AlarmState](shapes-1.md#alarmstate) | no |  | The current state of the alarm.<br>An alarm has the following possible states:<br>- `ALARM` - The metric is outside of the defined threshold.<br>- `INSUFFICIENT_DATA` - The alarm has just started, the metric is not available, or not enough data is available for the metric to determine the alarm state.<br>- `OK` - The metric is within the defined threshold. |
| `unit` | [MetricUnit](shapes-2.md#metricunit) | no |  | The unit of the metric associated with the alarm. |
| `contactProtocols` | list<[ContactProtocol](shapes-1.md#contactprotocol)> | no |  | The contact protocols for the alarm, such as `Email`, `SMS` (text messaging), or both. |
| `notificationTriggers` | list<[AlarmState](shapes-1.md#alarmstate)> | no |  | The alarm states that trigger a notification. |
| `notificationEnabled` | boolean | no |  | Indicates whether the alarm is enabled. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |

### CostEstimate

- Kind: structure
- Describes the estimated cost for resources in your Lightsail for Research account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageType` | string | no | pattern `\S` | The types of usage that are included in the estimate, such as costs, usage, or data transfer. |
| `resultsByTime` | list<[EstimateByTime](shapes-3.md#estimatebytime)> | no |  | The cost estimate result that's associated with a time period. |

### EstimateByTime

- Kind: structure
- An estimate that's associated with a time period.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `usageCost` | double | no |  | The amount of cost or usage that's measured for the cost estimate. |
| `pricingUnit` | [PricingUnit](shapes-2.md#pricingunit) | no |  | The unit of measurement that's used for the cost estimate. |
| `unit` | double | no |  | The number of pricing units used to calculate the total number of hours. For example, 1 unit equals 1 hour. |
| `currency` | [Currency](shapes-1.md#currency) | no |  | The currency of the estimate in USD. |
| `timePeriod` | [TimePeriod](shapes-3.md#timeperiod) | no |  | The period of time, in days, that an estimate covers. The period has a start date and an end date. The start date must come before the end date. |

### LightsailDistribution

- Kind: structure
- Describes an Amazon Lightsail content delivery network (CDN) distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the distribution. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the distribution. |
| `supportCode` | string | no |  | The support code. Include this code in your email to support when you have questions about your Lightsail distribution. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The timestamp when the distribution was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | An object that describes the location of the distribution, such as the Amazon Web Services Region and Availability Zone.<br>Note:<br>Lightsail distributions are global resources that can reference an origin in any Amazon Web Services Region, and distribute its content globally. However, all distributions are located in the `us-east-1` Region. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type (`Distribution`). |
| `alternativeDomainNames` | list<string> | no |  | The alternate domain names of the distribution. |
| `status` | string | no |  | The status of the distribution. |
| `isEnabled` | boolean | no |  | Indicates whether the distribution is enabled. |
| `domainName` | string | no |  | The domain name of the distribution. |
| `bundleId` | string | no |  | The ID of the bundle currently applied to the distribution. |
| `certificateName` | string | no | pattern `^\w[\w\-]*\w$` | The name of the SSL/TLS certificate attached to the distribution, if any. |
| `origin` | [Origin](shapes-2.md#origin) | no |  | An object that describes the origin resource of the distribution, such as a Lightsail instance, bucket, or load balancer.<br>The distribution pulls, caches, and serves content from the origin. |
| `originPublicDNS` | string | no |  | The public DNS of the origin. |
| `defaultCacheBehavior` | [CacheBehavior](shapes-1.md#cachebehavior) | no |  | An object that describes the default cache behavior of the distribution. |
| `cacheBehaviorSettings` | [CacheSettings](shapes-2.md#cachesettings) | no |  | An object that describes the cache behavior settings of the distribution. |
| `cacheBehaviors` | list<[CacheBehaviorPerPath](shapes-1.md#cachebehaviorperpath)> | no |  | An array of objects that describe the per-path cache behavior of the distribution. |
| `ableToUpdateBundle` | boolean | no |  | Indicates whether the bundle that is currently applied to your distribution, specified using the `distributionName` parameter, can be changed to another bundle.<br>Use the `UpdateDistributionBundle` action to change your distribution's bundle. |
| `ipAddressType` | [IpAddressType](shapes-1.md#ipaddresstype) | no |  | The IP address type of the distribution.<br>The possible values are `ipv4` for IPv4 only, and `dualstack` for IPv4 and IPv6. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `viewerMinimumTlsProtocolVersion` | string | no |  | The minimum TLS protocol version that the distribution can use to communicate with viewers. |
| `defaultRootObject` | string | no |  | The object (for example, `index.html`) that the distribution returns when a viewer requests the root URL of the distribution (`/`) instead of a specific object.<br>This value is returned only when you specify `distributionName` in your `GetDistributions` request. It isn't included in the response when you list all of your distributions. |
| `customErrorResponses` | list<[DistributionCustomErrorResponse](shapes-1.md#distributioncustomerrorresponse)> | no |  | An array of objects that describe the custom error responses configured for the distribution.<br>This value is returned only when you specify `distributionName` in your `GetDistributions` request. It isn't included in the response when you list all of your distributions. |
| `waf` | [WafConfig](shapes-3.md#wafconfig) | no |  | An object that describes the Web Application Firewall (WAF) configuration of the distribution. |
| `subdomain` | [LightsailDistributionSubdomain](shapes-1.md#lightsaildistributionsubdomain) | no |  | An object that describes the Lightsail subdomain that's associated with the distribution, or is being associated with it. |

### PartnerInfo

- Kind: structure
- An object that contains information about the Lightsail partner program membership of an Amazon Lightsail account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `enrolledAt` | timestamp | yes |  | The timestamp when the account was enrolled in the Lightsail partner program. |
| `tierName` | [TierName](shapes-3.md#tiername) | no |  | The tier of the partner membership. |
| `status` | [PartnerStatus](shapes-2.md#partnerstatus) | yes |  | The status of the partner membership.<br>The following statuses are possible:<br>- `Active` – The membership is active, and the benefits of the current tier are available to the account.<br>- `Suspended` – The membership is suspended, and the benefits of the tier are not available to the account. |

### RelationalDatabaseSnapshot

- Kind: structure
- Describes a database snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | pattern `^\w[\w\-]*\w$` | The name of the database snapshot. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the database snapshot. |
| `supportCode` | string | no |  | The support code for the database snapshot. Include this code in your email to support when you have questions about a database snapshot in Lightsail. This code enables our support team to look up your Lightsail information more easily. |
| `createdAt` | timestamp | no |  | The timestamp when the database snapshot was created. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | The Region name and Availability Zone where the database snapshot is located. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The Lightsail resource type. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the resource. For more information about tags in Lightsail, see the [Amazon Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags). |
| `engine` | string | no | pattern `\S` | The software of the database snapshot (for example, `MySQL`) |
| `engineVersion` | string | no | pattern `\S` | The database engine version for the database snapshot (for example, `5.7.23`). |
| `sizeInGb` | integer | no |  | The size of the disk in GB (for example, `32`) for the database snapshot. |
| `state` | string | no | pattern `\S` | The state of the database snapshot. |
| `fromRelationalDatabaseName` | string | no | pattern `\S` | The name of the source database from which the database snapshot was created. |
| `fromRelationalDatabaseArn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the database from which the database snapshot was created. |
| `fromRelationalDatabaseBundleId` | string | no |  | The bundle ID of the database from which the database snapshot was created. |
| `fromRelationalDatabaseBlueprintId` | string | no |  | The blueprint ID of the database from which the database snapshot was created. A blueprint describes the major engine version of a database. |

### ResourceBudgetEstimate

- Kind: structure
- Describes the estimated cost or usage that a budget tracks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceName` | string | no | pattern `^\w[\w\-]*\w$` | The resource name. |
| `resourceType` | [ResourceType](shapes-2.md#resourcetype) | no |  | The type of resource the budget will track. |
| `costEstimates` | list<[CostEstimate](shapes-3.md#costestimate)> | no |  | The cost estimate for the specified budget. |
| `startTime` | timestamp | no |  | The estimate start time. |
| `endTime` | timestamp | no |  | The estimate end time. |

### Subdomain

- Kind: structure
- Describes a Lightsail subdomain. A subdomain is the name that you choose, such as `mysite` or `blog.mysite`. Its web address is the subdomain followed by `amazonlightsail.com`, such as `blog.mysite.amazonlightsail.com`. You can associate a subdomain with a Lightsail resource to make the resource reachable at the web address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subdomainName` | string | no |  | The subdomain (for example, `mysite` or `blog.mysite`). To get the web address, use the `fqdn` parameter. |
| `arn` | string | no | pattern `\S` | The Amazon Resource Name (ARN) of the subdomain.<br>If you create a subdomain with a depth of 2, such as `blog.mysite`, without first creating the subdomain with a depth of 1 (`mysite`), Lightsail holds `mysite` for your account in the `IMPLICIT` state. It doesn't have an ARN until you create a subdomain with that name. |
| `fqdn` | string | no |  | The web address of the subdomain, which is the subdomain followed by `amazonlightsail.com` (for example, `blog.mysite.amazonlightsail.com`). |
| `depth` | integer | no |  | The number of labels in the subdomain. A top-level subdomain, such as `mysite`, has a depth of `1`. A nested subdomain, such as `blog.mysite`, has a depth of `2`. |
| `state` | [SubdomainState](shapes-2.md#subdomainstate) | no |  | The state of the subdomain.<br>The following states are possible:<br>- `CREATING` – The subdomain is being created.<br>- `CREATE_FAILED` – The subdomain couldn't be created. Delete the subdomain, and then create it again if the name is still available.<br>- `UNATTACHED` – The subdomain is ready, and isn't associated with a resource.<br>- `ATTACHING` – The subdomain is being associated with a resource.<br>- `ATTACHED` – The subdomain is associated with a resource, and routes traffic to it.<br>- `DETACHING` – The subdomain is being disassociated from a resource.<br>- `TRANSFERRING` – The subdomain is being moved from one resource to another resource.<br>- `IMPLICIT` – The subdomain is the parent of one or more nested subdomains that you created, but you didn't create the parent subdomain itself. You can't associate or delete a subdomain in this state. To use it, create it with the `CreateSubdomain` action. |
| `attachedResource` | [SubdomainAttachableResource](shapes-2.md#subdomainattachableresource) | no |  | An object that describes the resource that the subdomain is associated with.<br>When the subdomain is in the `TRANSFERRING` state, this is the resource that the subdomain is being moved from. |
| `attachingResource` | [SubdomainAttachableResource](shapes-2.md#subdomainattachableresource) | no |  | An object that describes the resource that the subdomain is being associated with.<br>This parameter is returned only when the subdomain is in the `ATTACHING` or `TRANSFERRING` state. |
| `location` | [ResourceLocation](shapes-2.md#resourcelocation) | no |  | An object that describes the location of the subdomain, such as the AWS Region. |
| `createdAt` | timestamp | no |  | The timestamp when the subdomain was created. |
| `parentFqdn` | string | no |  | The web address of the parent subdomain (for example, `mysite.amazonlightsail.com` for `blog.mysite`).<br>This parameter isn't returned for a subdomain with a depth of 1. |
| `children` | list<[Subdomain](shapes-3.md#subdomain)> | no |  | An array of objects that describe the nested subdomains of the subdomain.<br>This parameter is returned only by the `GetSubdomains` action when you don't specify a subdomain. |
| `tags` | list<[Tag](shapes-2.md#tag)> | no |  | The tag keys and optional values for the subdomain. For more information about tags in Lightsail, see the [Lightsail Developer Guide](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-tags).<br>This parameter is returned only by the `GetSubdomains` action when you specify a subdomain. |

### TierName

- Kind: enum

| Value | Description |
|---|---|
| `Essential` |  |
| `Growth` |  |
| `Accelerate` |  |
| `Premier` |  |

### TimePeriod

- Kind: structure
- Sets the start date and end date for retrieving a cost estimate. The start date is inclusive, but the end date is exclusive. For example, if `start` is `2017-01-01` and `end` is `2017-05-01`, then the cost and usage data is retrieved from `2017-01-01` up to and including `2017-04-30` but not including `2017-05-01`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `start` | timestamp | no |  | The beginning of the time period. The start date is inclusive. For example, if `start` is `2017-01-01`, Lightsail for Research retrieves cost and usage data starting at `2017-01-01` up to the end date. The start date must be equal to or no later than the current date to avoid a validation error. |
| `end` | timestamp | no |  | The end of the time period. The end date is exclusive. For example, if `end` is `2017-05-01`, Lightsail for Research retrieves cost and usage data from the start date up to, but not including, `2017-05-01`. |

### TreatMissingData

- Kind: enum

| Value | Description |
|---|---|
| `breaching` |  |
| `notBreaching` |  |
| `ignore` |  |
| `missing` |  |

### UnauthenticatedException

- Kind: structure (error, client, HTTP 401)
- Lightsail throws this exception when the user has not been authenticated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | no |  |  |
| `docs` | string | no |  |  |
| `message` | string | no |  |  |
| `tip` | string | no |  |  |

### ViewerMinimumTlsProtocolVersionEnum

- Kind: enum

| Value | Description |
|---|---|
| `TLSv1.1_2016` |  |
| `TLSv1.2_2018` |  |
| `TLSv1.2_2019` |  |
| `TLSv1.2_2021` |  |

### WafAcfpConfig

- Kind: structure
- Describes the configuration of the account creation fraud prevention Web Application Firewall (WAF) rule group. The rule group inspects account creation requests to your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `payloadType` | [WafPayloadTypeEnum](shapes-3.md#wafpayloadtypeenum) | no |  | The content type of the request body of account creation requests.<br>The following content types are possible:<br>- `JSON` – The request body is in JSON format.<br>- `FORM_ENCODED` – The request body is form encoded. |
| `creationPath` | string | no |  | The path of the endpoint that accepts completed account creation forms (for example, `/signup/submit`). This endpoint must accept `POST` requests.<br>Constraints:<br>- Must start with a forward slash (`/`).<br>- Must contain from 1 to 256 characters. |
| `registrationPagePath` | string | no |  | The path of the page that displays the account creation form (for example, `/signup`).<br>Constraints:<br>- Must start with a forward slash (`/`).<br>- Must contain from 1 to 256 characters. |
| `responseInspection` | [WafResponseInspection](shapes-3.md#wafresponseinspection) | no |  | An object that describes the HTTP status codes that your application returns for successful and failed account creation attempts. |

### WafAtpConfig

- Kind: structure
- Describes the configuration of the account takeover prevention Web Application Firewall (WAF) rule group. The rule group inspects login requests to the login path of your application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `loginPath` | string | no |  | The path of the login endpoint of your application (for example, `/login`). Login paths that start with the path that you specify are a match.<br>Constraints:<br>- Must start with a forward slash (`/`).<br>- Must contain from 1 to 256 characters. |
| `payloadType` | [WafPayloadTypeEnum](shapes-3.md#wafpayloadtypeenum) | no |  | The content type of the request body of login requests.<br>The following content types are possible:<br>- `JSON` – The request body is in JSON format.<br>- `FORM_ENCODED` – The request body is form encoded. |
| `usernameField` | string | no |  | The name of the field in the request body that contains the username (for example, `/username` for `JSON` or `username` for `FORM_ENCODED`).<br>Constraints:<br>- For a `JSON` payload, must be a JSON pointer that starts with a forward slash (`/`).<br>- Must contain from 1 to 512 characters. |
| `passwordField` | string | no |  | The name of the field in the request body that contains the password (for example, `/password` for `JSON` or `password` for `FORM_ENCODED`).<br>Constraints:<br>- For a `JSON` payload, must be a JSON pointer that starts with a forward slash (`/`).<br>- Must contain from 1 to 512 characters. |
| `responseInspection` | [WafResponseInspection](shapes-3.md#wafresponseinspection) | no |  | An object that describes the HTTP status codes that your application returns for successful and failed login attempts. |

### WafBotControlConfig

- Kind: structure
- Describes the configuration of the bot control Web Application Firewall (WAF) rule group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inspectionLevel` | [WafInspectionLevelEnum](shapes-3.md#wafinspectionlevelenum) | no |  | The inspection level of the bot control rule group.<br>The following inspection levels are possible:<br>- `COMMON` – Detects a variety of bots that identify themselves, such as web scraping frameworks, search engines, and automated browsers.<br>- `TARGETED` – Includes the `COMMON` protections, and adds detection for sophisticated bots that don't identify themselves. This level uses rate limiting, CAPTCHA, and background browser challenges. |

### WafConfig

- Kind: structure
- Describes the Web Application Firewall (WAF) configuration of a Lightsail distribution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isWafEnabled` | boolean | no |  | Specifies whether WAF is enabled for the distribution. |
| `wafRules` | list<[WafRule](shapes-3.md#wafrule)> | no |  | An array of objects that describe the WAF rule groups enabled for the distribution. |

### WafInspectionLevelEnum

- Kind: enum

| Value | Description |
|---|---|
| `COMMON` |  |
| `TARGETED` |  |

### WafPayloadTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `FORM_ENCODED` |  |

### WafResponseInspection

- Kind: structure
- Describes the HTTP status codes that your application returns to indicate successful and failed attempts. The Web Application Firewall (WAF) rule group uses these status codes to track successful and failed attempts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `successCodes` | list<integer> | no |  | The HTTP status codes that indicate a successful attempt (for example, `200`).<br>Constraints:<br>- Must contain from 1 to 10 status codes.<br>- Each status code must be from `0` to `999`.<br>- Can't contain a status code that is also in `failureCodes`. |
| `failureCodes` | list<integer> | no |  | The HTTP status codes that indicate a failed attempt (for example, `401`).<br>Constraints:<br>- Must contain from 1 to 10 status codes.<br>- Each status code must be from `0` to `999`.<br>- Can't contain a status code that is also in `successCodes`. |

### WafRule

- Kind: structure
- Describes a Web Application Firewall (WAF) rule group for a Lightsail distribution. A WAF rule group is a set of rules managed by AWS. The rules inspect viewer requests and block requests that match them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the WAF rule group (for example, `AWSManagedRulesCommonRuleSet`).<br>For the WAF rule groups that you can specify for each bundle, see the `wafRules` parameter of the `CreateDistribution` action. |
| `atpConfig` | [WafAtpConfig](shapes-3.md#wafatpconfig) | no |  | An object that describes the configuration of the account takeover prevention rule group.<br>Constraints:<br>- Define this parameter only when the `name` is `AWSManagedRulesATPRuleSet`.<br>- This parameter is required when the `name` is `AWSManagedRulesATPRuleSet`. |
| `acfpConfig` | [WafAcfpConfig](shapes-3.md#wafacfpconfig) | no |  | An object that describes the configuration of the account creation fraud prevention rule group.<br>Constraints:<br>- Define this parameter only when the `name` is `AWSManagedRulesACFPRuleSet`.<br>- This parameter is required when the `name` is `AWSManagedRulesACFPRuleSet`. |
| `botControlConfig` | [WafBotControlConfig](shapes-3.md#wafbotcontrolconfig) | no |  | An object that describes the configuration of the bot control rule group.<br>Constraints:<br>- Define this parameter only when the `name` is `AWSManagedRulesBotControlRuleSet`.<br>- This parameter is required when the `name` is `AWSManagedRulesBotControlRuleSet`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/lightsail/service/2016-11-28/lightsail-2016-11-28.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json
---

# Amazon Route 53 data types (route-53) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `route-53`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json#L9864-L9874 (shape `HostedZoneType`, lines 9864-9874 of the model file, verbatim):

```json
    "com.amazonaws.route53#HostedZoneType": {
      "type": "enum",
      "members": {
        "PRIVATE_HOSTED_ZONE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "PrivateHostedZone"
          }
        }
      }
    },
```

## Options / Props

### AZAffinity

- Kind: structure
- Specifies the location that an AZ-affinity resource record set answers DNS queries from. For the location types, from most to least specific, see `LocationType`. A query matches a location when Route 53 VPC Resolver reports that the query came from an Availability Zone (AZ) in that location. If Route 53 doesn't know which AZ a query came from, the query matches only the record for the `Global` location type. AZ-affinity routing chooses which record to return. It doesn't restrict which clients can get a record. You must specify both `LocationType` and `LocationId`.<br>To have Route 53 fall back to a less specific location when a resource is unhealthy, associate a health check with each record, or set `EvaluateTargetHealth` to `true` for alias records. If every record that matches a query is unhealthy, Route 53 responds with the most specific one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationType` | [AZAffinityLocationType](shapes-1.md#azaffinitylocationtype) | no |  | The level of the location that `LocationId` identifies. Valid values, from most to least specific:<br>- `AvailabilityZone`: A single Availability Zone.<br>- `AvailabilityZoneGroup`: A Zone Group, which is a group of Availability Zones in an Amazon Web Services Region.<br>- `Region`: An entire Amazon Web Services Region.<br>- `Partition`: An entire Amazon Web Services partition.<br>- `Global`: All locations.<br>We recommend that you create a record for the `Global` location type so that every query gets an answer. Route 53 responds with it when a query matches no more specific record, or when it's the only healthy record that matches. Without a `Global` record, Route 53 returns a "no answer" response to queries that don't match any other record. |
| `LocationId` | string | no | length 1..64 | The ID of the location. You can specify only generally available Availability Zones and Zone Groups. Zone Group, Region, and partition IDs must belong to a partition that you can use. Specify the ID in lowercase, in the format that corresponds to `LocationType`:<br>- For `AvailabilityZone`, the Availability Zone ID (not the Availability Zone name or a Local Zone ID), such as `use1-az1`.<br>- For `AvailabilityZoneGroup`, the Zone Group that an Availability Zone belongs to (not a Local Zone group), such as `us-east-1-zg-1`.<br>- For `Region`, the Region code, such as `us-east-1`.<br>- For `Partition`, the partition name, such as `aws`.<br>- For `Global`, the value `global`. |

### AZAffinityLocationType

- Kind: enum

| Value | Description |
|---|---|
| `AvailabilityZone` |  |
| `AvailabilityZoneGroup` |  |
| `Region` |  |
| `Partition` |  |
| `Global` |  |

### AcceleratedRecoveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLE_FAILED` |  |
| `ENABLING_HOSTED_ZONE_LOCKED` |  |
| `ENABLED` |  |
| `DISABLING` |  |
| `DISABLE_FAILED` |  |
| `DISABLED` |  |
| `DISABLING_HOSTED_ZONE_LOCKED` |  |

### AccountLimit

- Kind: structure
- A complex type that contains the type of limit that you specified in the request and the current value for that limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [AccountLimitType](shapes-1.md#accountlimittype) | yes |  | The limit that you requested. Valid values include the following:<br>- MAX_HEALTH_CHECKS_BY_OWNER: The maximum number of health checks that you can create using the current account.<br>- MAX_HEALTH_CHECK_SOURCES_BY_OWNER: The maximum number of health check sources that you can create using the current account.<br>- MAX_HOSTED_ZONES_BY_OWNER: The maximum number of hosted zones that you can create using the current account.<br>- MAX_REUSABLE_DELEGATION_SETS_BY_OWNER: The maximum number of reusable delegation sets that you can create using the current account.<br>- MAX_TRAFFIC_POLICIES_BY_OWNER: The maximum number of traffic policies that you can create using the current account.<br>- MAX_TRAFFIC_POLICY_INSTANCES_BY_OWNER: The maximum number of traffic policy instances that you can create using the current account. (Traffic policy instances are referred to as traffic flow policy records in the Amazon Route 53 console.) |
| `Value` | long | yes | range 1.. | The current value for the limit that is specified by [Type](https://docs.aws.amazon.com/Route53/latest/APIReference/API_AccountLimit.html#Route53-Type-AccountLimit-Type). |

### AccountLimitType

- Kind: enum

| Value | Description |
|---|---|
| `MAX_HEALTH_CHECKS_BY_OWNER` |  |
| `MAX_HOSTED_ZONES_BY_OWNER` |  |
| `MAX_TRAFFIC_POLICY_INSTANCES_BY_OWNER` |  |
| `MAX_REUSABLE_DELEGATION_SETS_BY_OWNER` |  |
| `MAX_TRAFFIC_POLICIES_BY_OWNER` |  |
| `MAX_HEALTH_CHECK_SOURCES_BY_OWNER` |  |

### AlarmIdentifier

- Kind: structure
- A complex type that identifies the CloudWatch alarm that you want Amazon Route 53 health checkers to use to determine whether the specified health check is healthy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | [CloudWatchRegion](shapes-1.md#cloudwatchregion) | yes | length 1..64 | For the CloudWatch alarm that you want Route 53 health checkers to use to determine whether this health check is healthy, the region that the alarm was created in.<br>For the current list of CloudWatch regions, see [Amazon CloudWatch endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/cw_region.html) in the Amazon Web Services General Reference. |
| `Name` | string | yes | length 1..256 | The name of the CloudWatch alarm that you want Amazon Route 53 health checkers to use to determine whether this health check is healthy.<br>Note:<br>Route 53 supports CloudWatch alarms with the following features:<br>- Standard-resolution metrics. High-resolution metrics aren't supported. For more information, see [High-Resolution Metrics](https://docs.aws.amazon.com/AmazonCloudWatch/latest/DeveloperGuide/publishingMetrics.html#high-resolution-metrics) in the Amazon CloudWatch User Guide.<br>- Statistics: Average, Minimum, Maximum, Sum, and SampleCount. Extended statistics aren't supported. |

### AliasTarget

- Kind: structure
- Alias resource record sets only: Information about the Amazon Web Services resource, such as a CloudFront distribution or an Amazon S3 bucket, that you want to route traffic to.<br>When creating resource record sets for a private hosted zone, note the following:<br>- For information about creating failover resource record sets in a private hosted zone, see [Configuring Failover in a Private Hosted Zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostedZoneId` | string | yes | length 0..32 | Alias resource records sets only: The value used depends on where you want to route traffic:<br>Amazon API Gateway custom regional APIs and edge-optimized APIs<br>Specify the hosted zone ID for your API. You can get the applicable value using the CLI command [get-domain-names](https://docs.aws.amazon.com/cli/latest/reference/apigateway/get-domain-names.html):<br>- For regional APIs, specify the value of `regionalHostedZoneId`.<br>- For edge-optimized APIs, specify the value of `distributionHostedZoneId`.<br>Amazon Virtual Private Cloud interface VPC endpoint<br>Specify the hosted zone ID for your interface endpoint. You can get the value of `HostedZoneId` using the CLI command [describe-vpc-endpoints](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-vpc-endpoints.html).<br>CloudFront distribution<br>Specify `Z2FDTNDATAQYW2`.<br>Note:<br>Alias resource record sets for CloudFront can't be created in a private zone.<br>Elastic Beanstalk environment<br>Specify the hosted zone ID for the region that you created the environment in. The environment must have a regionalized subdomain. For a list of regions and the corresponding hosted zone IDs, see [Elastic Beanstalk endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/elasticbeanstalk.html) in the Amazon Web Services General Reference.<br>ELB load balancer<br>Specify the value of the hosted zone ID for the load balancer. Use the following methods to get the hosted zone ID:<br>- [Elastic Load Balancing endpoints and quotas](https://docs.aws.amazon.com/general/latest/gr/elb.html) topic in the Amazon Web Services General Reference: Use the value that corresponds with the region that you created your load balancer in. Note that there are separate columns for Application and Classic Load Balancers and for Network Load Balancers.<br>- Amazon Web Services Management Console: Go to the Amazon EC2 page, choose Load Balancers in the navigation pane, select the load balancer, and get the value of the Hosted zone field on the Description tab.<br>- Elastic Load Balancing API: Use `DescribeLoadBalancers` to get the applicable value. For more information, see the applicable guide:<br>- Classic Load Balancers: Use [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/2012-06-01/APIReference/API_DescribeLoadBalancers.html) to get the value of `CanonicalHostedZoneNameId`.<br>- Application and Network Load Balancers: Use [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html) to get the value of `CanonicalHostedZoneId`.<br>- CLI: Use `describe-load-balancers` to get the applicable value. For more information, see the applicable guide:<br>- Classic Load Balancers: Use [describe-load-balancers](http://docs.aws.amazon.com/cli/latest/reference/elb/describe-load-balancers.html) to get the value of `CanonicalHostedZoneNameId`.<br>- Application and Network Load Balancers: Use [describe-load-balancers](http://docs.aws.amazon.com/cli/latest/reference/elbv2/describe-load-balancers.html) to get the value of `CanonicalHostedZoneId`.<br>Global Accelerator accelerator<br>Specify `Z2BJ6XQ5FK7U4H`.<br>An Amazon S3 bucket configured as a static website<br>Specify the hosted zone ID for the region that you created the bucket in. For more information about valid values, see the table [Amazon S3 Website Endpoints](https://docs.aws.amazon.com/general/latest/gr/s3.html#s3_website_region_endpoints) in the Amazon Web Services General Reference.<br>Another Route 53 resource record set in your hosted zone<br>Specify the hosted zone ID of your hosted zone. (An alias resource record set can't reference a resource record set in a different hosted zone.) |
| `DNSName` | string | yes | length 0..1024 | Alias resource record sets only: The value that you specify depends on where you want to route queries:<br>Amazon API Gateway custom regional APIs and edge-optimized APIs<br>Specify the applicable domain name for your API. You can get the applicable value using the CLI command [get-domain-names](https://docs.aws.amazon.com/cli/latest/reference/apigateway/get-domain-names.html):<br>- For regional APIs, specify the value of `regionalDomainName`.<br>- For edge-optimized APIs, specify the value of `distributionDomainName`. This is the name of the associated CloudFront distribution, such as `da1b2c3d4e5.cloudfront.net`.<br>Note:<br>The name of the record that you're creating must match a custom domain name for your API, such as `api.example.com`.<br>Amazon Virtual Private Cloud interface VPC endpoint<br>Enter the API endpoint for the interface endpoint, such as `vpce-123456789abcdef01-example-us-east-1a.elasticloadbalancing.us-east-1.vpce.amazonaws.com`. For edge-optimized APIs, this is the domain name for the corresponding CloudFront distribution. You can get the value of `DnsName` using the CLI command [describe-vpc-endpoints](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-vpc-endpoints.html).<br>CloudFront distribution<br>Specify the domain name that CloudFront assigned when you created your distribution.<br>Your CloudFront distribution must include an alternate domain name that matches the name of the resource record set. For example, if the name of the resource record set is acme.example.com, your CloudFront distribution must include acme.example.com as one of the alternate domain names. For more information, see [Using Alternate Domain Names (CNAMEs)](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/CNAMEs.html) in the Amazon CloudFront Developer Guide.<br>You can't create a resource record set in a private hosted zone to route traffic to a CloudFront distribution.<br>Note:<br>For failover alias records, you can't specify a CloudFront distribution for both the primary and secondary records. A distribution must include an alternate domain name that matches the name of the record. However, the primary and secondary records have the same name, and you can't include the same alternate domain name in more than one distribution.<br>Elastic Beanstalk environment<br>If the domain name for your Elastic Beanstalk environment includes the region that you deployed the environment in, you can create an alias record that routes traffic to the environment. For example, the domain name `my-environment.us-west-2.elasticbeanstalk.com` is a regionalized domain name.<br>Important:<br>For environments that were created before early 2016, the domain name doesn't include the region. To route traffic to these environments, you must create a CNAME record instead of an alias record. Note that you can't create a CNAME record for the root domain name. For example, if your domain name is example.com, you can create a record that routes traffic for acme.example.com to your Elastic Beanstalk environment, but you can't create a record that routes traffic for example.com to your Elastic Beanstalk environment.<br>For Elastic Beanstalk environments that have regionalized subdomains, specify the `CNAME` attribute for the environment. You can use the following methods to get the value of the CNAME attribute:<br>- Amazon Web Services Management Console: For information about how to get the value by using the console, see [Using Custom Domains with Elastic Beanstalk](https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/customdomains.html) in the Elastic Beanstalk Developer Guide.<br>- Elastic Beanstalk API: Use the `DescribeEnvironments` action to get the value of the `CNAME` attribute. For more information, see [DescribeEnvironments](https://docs.aws.amazon.com/elasticbeanstalk/latest/api/API_DescribeEnvironments.html) in the Elastic Beanstalk API Reference.<br>- CLI: Use the `describe-environments` command to get the value of the `CNAME` attribute. For more information, see [describe-environments](https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/describe-environments.html) in the CLI Command Reference.<br>ELB load balancer<br>Specify the DNS name that is associated with the load balancer. Get the DNS name by using the Amazon Web Services Management Console, the ELB API, or the CLI.<br>- Amazon Web Services Management Console: Go to the EC2 page, choose Load Balancers in the navigation pane, choose the load balancer, choose the Description tab, and get the value of the DNS name field.<br>If you're routing traffic to a Classic Load Balancer, get the value that begins with dualstack. If you're routing traffic to another type of load balancer, get the value that applies to the record type, A or AAAA.<br>- Elastic Load Balancing API: Use `DescribeLoadBalancers` to get the value of `DNSName`. For more information, see the applicable guide:<br>- Classic Load Balancers: [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/2012-06-01/APIReference/API_DescribeLoadBalancers.html)<br>- Application and Network Load Balancers: [DescribeLoadBalancers](https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeLoadBalancers.html)<br>- CLI: Use `describe-load-balancers` to get the value of `DNSName`. For more information, see the applicable guide:<br>- Classic Load Balancers: [describe-load-balancers](http://docs.aws.amazon.com/cli/latest/reference/elb/describe-load-balancers.html)<br>- Application and Network Load Balancers: [describe-load-balancers](http://docs.aws.amazon.com/cli/latest/reference/elbv2/describe-load-balancers.html)<br>Global Accelerator accelerator<br>Specify the DNS name for your accelerator:<br>- Global Accelerator API: To get the DNS name, use [DescribeAccelerator](https://docs.aws.amazon.com/global-accelerator/latest/api/API_DescribeAccelerator.html).<br>- CLI: To get the DNS name, use [describe-accelerator](https://docs.aws.amazon.com/cli/latest/reference/globalaccelerator/describe-accelerator.html).<br>Amazon S3 bucket that is configured as a static website<br>Specify the domain name of the Amazon S3 website endpoint that you created the bucket in, for example, `s3-website.us-east-2.amazonaws.com`. For more information about valid values, see the table [Amazon S3 Website Endpoints](https://docs.aws.amazon.com/general/latest/gr/s3.html#s3_website_region_endpoints) in the Amazon Web Services General Reference. For more information about using S3 buckets for websites, see [Getting Started with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/getting-started.html) in the Amazon Route 53 Developer Guide.<br>Another Route 53 resource record set<br>Specify the value of the `Name` element for a resource record set in the current hosted zone.<br>Note:<br>If you're creating an alias record that has the same name as the hosted zone (known as the zone apex), you can't specify the domain name for a record for which the value of `Type` is `CNAME`. This is because the alias record must have the same type as the record that you're routing traffic to, and creating a CNAME record for the zone apex isn't supported even for an alias record. |
| `EvaluateTargetHealth` | boolean | yes | model default `false` | Applies only to alias, az-affinity alias, failover alias, geolocation alias, latency alias, and weighted alias resource record sets: When `EvaluateTargetHealth` is `true`, an alias resource record set inherits the health of the referenced Amazon Web Services resource, such as an ELB load balancer or another resource record set in the hosted zone.<br>Note the following:<br>CloudFront distributions<br>You can't set `EvaluateTargetHealth` to `true` when the alias target is a CloudFront distribution.<br>Elastic Beanstalk environments that have regionalized subdomains<br>If you specify an Elastic Beanstalk environment in `DNSName` and the environment contains an ELB load balancer, Elastic Load Balancing routes queries only to the healthy Amazon EC2 instances that are registered with the load balancer. (An environment automatically contains an ELB load balancer if it includes more than one Amazon EC2 instance.) If you set `EvaluateTargetHealth` to `true` and either no Amazon EC2 instances are healthy or the load balancer itself is unhealthy, Route 53 routes queries to other available resources that are healthy, if any.<br>If the environment contains a single Amazon EC2 instance, there are no special requirements.<br>ELB load balancers<br>Health checking behavior depends on the type of load balancer:<br>- Classic Load Balancers: If you specify an ELB Classic Load Balancer in `DNSName`, Elastic Load Balancing routes queries only to the healthy Amazon EC2 instances that are registered with the load balancer. If you set `EvaluateTargetHealth` to `true` and either no EC2 instances are healthy or the load balancer itself is unhealthy, Route 53 routes queries to other resources.<br>- Application and Network Load Balancers: If you specify an ELB Application or Network Load Balancer and you set `EvaluateTargetHealth` to `true`, Route 53 routes queries to the load balancer based on the health of the target groups that are associated with the load balancer:<br>- For an Application or Network Load Balancer to be considered healthy, every target group that contains targets must contain at least one healthy target. If any target group contains only unhealthy targets, the load balancer is considered unhealthy, and Route 53 routes queries to other resources.<br>- A target group that has no registered targets is considered unhealthy.<br>Note:<br>When you create a load balancer, you configure settings for Elastic Load Balancing health checks; they're not Route 53 health checks, but they perform a similar function. Do not create Route 53 health checks for the EC2 instances that you register with an ELB load balancer.<br>API Gateway APIs<br>There are no special requirements for setting `EvaluateTargetHealth` to `true` when the alias target is an API Gateway API. However, because API Gateway is highly available by design, `EvaluateTargetHealth` provides no operational benefit and [Route 53 health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html) are recommended instead for failover scenarios.<br>S3 buckets<br>There are no special requirements for setting `EvaluateTargetHealth` to `true` when the alias target is an S3 bucket. However, because S3 buckets are highly available by design, `EvaluateTargetHealth` provides no operational benefit and [Route 53 health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html) are recommended instead for failover scenarios.<br>VPC interface endpoints<br>There are no special requirements for setting `EvaluateTargetHealth` to `true` when the alias target is a VPC interface endpoint. However, because VPC interface endpoints are highly available by design, `EvaluateTargetHealth` provides no operational benefit and [Route 53 health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html) are recommended instead for failover scenarios.<br>Other records in the same hosted zone<br>If the Amazon Web Services resource that you specify in `DNSName` is a record or a group of records (for example, a group of weighted records) but is not another alias record, we recommend that you associate a health check with all of the records in the alias target. For more information, see [What Happens When You Omit Health Checks?](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-complex-configs.html#dns-failover-complex-configs-hc-omitting) in the Amazon Route 53 Developer Guide.<br>Note:<br>While `EvaluateTargetHealth` can be set to `true` for highly available Amazon Web Services services (such as S3 buckets, VPC interface endpoints, and API Gateway), these services are designed for high availability and rarely experience outages that would be detected by this feature. For failover scenarios with these services, consider using [Route 53 health checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html) that monitor your application's ability to access the service instead.<br>For more information and examples, see [Amazon Route 53 Health Checks and DNS Failover](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html) in the Amazon Route 53 Developer Guide. |

### Change

- Kind: structure
- The information for each resource record set that you want to change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | The action to perform:<br>- `CREATE`: Creates a resource record set that has the specified values.<br>- `DELETE`: Deletes a existing resource record set.<br>Important:<br>To delete the resource record set that is associated with a traffic policy instance, use [DeleteTrafficPolicyInstance](https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeleteTrafficPolicyInstance.html). Amazon Route 53 will delete the resource record set automatically. If you delete the resource record set by using `ChangeResourceRecordSets`, Route 53 doesn't automatically delete the traffic policy instance, and you'll continue to be charged for it even though it's no longer in use.<br>- `UPSERT`: If a resource record set doesn't already exist, Route 53 creates it. If a resource record set does exist, Route 53 updates it with the values in the request. |
| `ResourceRecordSet` | [ResourceRecordSet](shapes-1.md#resourcerecordset) | yes |  | Information about the resource record set to create, delete, or update. |

### ChangeAction

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |
| `DELETE` |  |
| `UPSERT` |  |

### ChangeBatch

- Kind: structure
- The information for a change request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no | length 0..256 | Optional: Any comments you want to include about a change batch request. |
| `Changes` | list<[Change](shapes-1.md#change)> | yes | length 1.. | Information about the changes to make to the record sets. |

### ChangeBatchSummary

- Kind: structure
- A summary of one change batch in the change history of a hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeId` | string | yes | length 0..32 | The ID of the change batch. This is the same ID that `ChangeResourceRecordSets` returns in `ChangeInfo/Id` and that you pass to `GetChange`. |
| `Operation` | [ChangeHistoryOperation](shapes-1.md#changehistoryoperation) | yes |  | The Route 53 API operation that submitted the change batch: `ChangeResourceRecordSets` or `CreateHostedZone`. New values might be added, so ignore values that your code doesn't recognize. |
| `SubmittedAt` | timestamp | yes |  | The date and time, in UTC, when the change batch was submitted. |
| `SubmittedBy` | string | no | length 1..2048 | The Amazon Resource Name of the principal that submitted the request, for example, `arn:aws:sts::111122223333:assumed-role/Admin/my-session`. This element is absent when Route 53 has no principal to record for the change. |
| `RequestId` | string | no | length 1..64 | The request ID of the call that submitted the change batch. CloudTrail records the same value in `requestID`, so you can use it to find the CloudTrail event for the change. This element is absent when there was no request. |
| `Comment` | string | no | length 0..256 | The comment that was submitted with the change batch, if any. |
| `ChangeCount` | long | yes | range 0.. | The number of changes in the change batch. For `CreateHostedZone`, the value is 0. |

### ChangeGuardrail

- Kind: structure
- A Change Guardrail and its status. A Change Guardrail checks each change to the records in a hosted zone, and rejects the change if the check fails.<br>When you submit a `ChangeResourceRecordSets` request, Route 53 checks each change against every guardrail that is turned on. If a check fails, Route 53 rejects the whole request and returns an error that identifies the guardrail. If every check passes, Route 53 applies the changes.<br>For example, suppose that `ALIAS_TARGET_CHECK` is turned on, and an alias record points to `www.example.com`. If you try to delete `www.example.com`, Route 53 rejects the request. To delete the record, first delete or change the alias record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [ChangeGuardrailName](shapes-1.md#changeguardrailname) | yes |  | The name of the guardrail. Valid values are the following:<br>NS_FORMAT_CHECK<br>This guardrail rejects an NS record whose value looks like a Route 53 name server but isn't one.<br>NS_DELEGATION_AUTHORITY_CHECK<br>This guardrail rejects an NS record that delegates a subdomain to Route 53 name servers that don't host it.<br>This guardrail applies only to public hosted zones.<br>NS_OCCLUSION_CHECK<br>This guardrail rejects a change that leaves records under a delegated subdomain, where resolvers never use them.<br>ALIAS_TARGET_CHECK<br>This guardrail rejects deleting a record that an alias record in the same hosted zone points to.<br>ACTIVE_RECORD_CHECK<br>This guardrail rejects deleting a record that still receives DNS queries, if no other record with the same name and type remains to answer them.<br>ACTIVE_DELEGATION_CHECK<br>This guardrail rejects deleting the NS record for a subdomain while resolvers are still referred to it.<br>The tier of the hosted zone determines which guardrails it includes and which ones you can turn on. |
| `Status` | [ChangeGuardrailStatus](shapes-1.md#changeguardrailstatus) | yes |  | The status of the guardrail. Valid values are the following:<br>ENABLED<br>`ENABLED` means that the guardrail is turned on.<br>DISABLED<br>`DISABLED` means that the guardrail is turned off. |

### ChangeGuardrailName

- Kind: enum

| Value | Description |
|---|---|
| `NS_FORMAT_CHECK` |  |
| `NS_DELEGATION_AUTHORITY_CHECK` |  |
| `NS_OCCLUSION_CHECK` |  |
| `ALIAS_TARGET_CHECK` |  |
| `ACTIVE_RECORD_CHECK` |  |
| `ACTIVE_DELEGATION_CHECK` |  |

### ChangeGuardrailStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ChangeHistoryFeature

- Kind: structure
- The status of Change History for the hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureEnablement](shapes-1.md#featureenablement) | no |  | Indicates whether Change History is turned on for the hosted zone. Valid values are the following:<br>- `ENABLED`: Change History is turned on for the hosted zone.<br>- `DISABLED`: Change History is turned off for the hosted zone.<br>Route 53 turns Change History on or off when the hosted zone moves to or from a tier that includes it. |
| `RetentionStartsAt` | timestamp | no |  | The earliest date and time from which you can read the change history of the hosted zone. Route 53 returns this value only when `Status` is `ENABLED`. |

### ChangeHistoryOperation

- Kind: enum

| Value | Description |
|---|---|
| `CreateHostedZone` |  |
| `DeleteHostedZone` |  |
| `ChangeResourceRecordSets` |  |

### ChangeHistorySortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASCENDING` |  |
| `DESCENDING` |  |

### ChangeInfo

- Kind: structure
- A complex type that describes change information about changes made to your hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..32 | This element contains an ID that you use when performing a [GetChange](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetChange.html) action to get detailed information about the change. |
| `Status` | [ChangeStatus](shapes-1.md#changestatus) | yes |  | The current state of the request. `PENDING` indicates that this request has not yet been applied to all Amazon Route 53 DNS servers. |
| `SubmittedAt` | timestamp | yes |  | The date and time that the change request was submitted in [ISO 8601 format](https://en.wikipedia.org/wiki/ISO_8601) and Coordinated Universal Time (UTC). For example, the value `2017-03-27T17:48:16.751Z` represents March 27, 2017 at 17:48:16.751 UTC. |
| `Comment` | string | no | length 0..256 | A comment you can provide. |

### ChangeStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `INSYNC` |  |

### CidrBlockInUseException

- Kind: structure (error, client, HTTP 400)
- This CIDR block is already in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CidrBlockSummary

- Kind: structure
- A complex type that lists the CIDR blocks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no | length 1..50; pattern `\S` | Value for the CIDR block. |
| `LocationName` | string | no | length 1..16; pattern `^[0-9A-Za-z_\-]+$` | The location name of the CIDR block. |

### CidrCollection

- Kind: structure
- A complex type that identifies a CIDR collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048; pattern `\S` | The ARN of the collection. Can be used to reference the collection in IAM policy or in another Amazon Web Services account. |
| `Id` | string | no | pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The unique ID of the CIDR collection. |
| `Name` | string | no | length 1..64; pattern `^[0-9A-Za-z_\-]+$` | The name of a CIDR collection. |
| `Version` | long | no | range 1.. | A sequential counter that Route 53 sets to 1 when you create a CIDR collection and increments by 1 each time you update settings for the CIDR collection. |

### CidrCollectionAlreadyExistsException

- Kind: structure (error, client)
- A CIDR collection with this name and a different caller reference already exists in this account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CidrCollectionChange

- Kind: structure
- A complex type that contains information about the CIDR collection change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationName` | string | yes | length 1..16; pattern `^[0-9A-Za-z_\-]+$` | Name of the location that is associated with the CIDR collection. |
| `Action` | [CidrCollectionChangeAction](shapes-1.md#cidrcollectionchangeaction) | yes |  | CIDR collection change action. |
| `CidrList` | list<string> | yes | length 1..1000 | List of CIDR blocks. |

### CidrCollectionChangeAction

- Kind: enum

| Value | Description |
|---|---|
| `PUT` |  |
| `DELETE_IF_EXISTS` |  |

### CidrCollectionInUseException

- Kind: structure (error, client, HTTP 400)
- This CIDR collection is in use, and isn't empty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CidrCollectionVersionMismatchException

- Kind: structure (error, client, HTTP 409)
- The CIDR collection version you provided, doesn't match the one in the `ListCidrCollections` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CidrRoutingConfig

- Kind: structure
- The object that is specified in resource record set object when you are linking a resource record set to a CIDR location.<br>A `LocationName` with an asterisk “\*” can be used to create a default CIDR record. `CollectionId` is still required for default record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CollectionId` | string | yes | pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The CIDR collection ID. |
| `LocationName` | string | yes | length 1..16; pattern `^[0-9A-Za-z_\-\*]+$` | The CIDR collection location name. |

### CloudWatchRegion

- Kind: enum

| Value | Description |
|---|---|
| `us-east-1` |  |
| `us-east-2` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `ca-central-1` |  |
| `eu-central-1` |  |
| `eu-central-2` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `ap-east-1` |  |
| `me-south-1` |  |
| `me-central-1` |  |
| `ap-south-1` |  |
| `ap-south-2` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-southeast-3` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-northeast-3` |  |
| `eu-north-1` |  |
| `sa-east-1` |  |
| `cn-northwest-1` |  |
| `cn-north-1` |  |
| `af-south-1` |  |
| `eu-south-1` |  |
| `eu-south-2` |  |
| `us-gov-west-1` |  |
| `us-gov-east-1` |  |
| `us-iso-east-1` |  |
| `us-iso-west-1` |  |
| `us-isob-east-1` |  |
| `ap-southeast-4` |  |
| `il-central-1` |  |
| `ca-west-1` |  |
| `ap-southeast-5` |  |
| `mx-central-1` |  |
| `us-isof-south-1` |  |
| `us-isof-east-1` |  |
| `ap-southeast-7` |  |
| `ap-east-2` |  |
| `eu-isoe-west-1` |  |
| `ap-southeast-6` |  |
| `us-isob-west-1` |  |
| `eusc-de-east-1` |  |
| `sa-west-1` |  |

### CollectionSummary

- Kind: structure
- A complex type that is an entry in an [CidrCollection](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CidrCollection.html) array.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048; pattern `\S` | The ARN of the collection summary. Can be used to reference the collection in IAM policy or cross-account. |
| `Id` | string | no | pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | Unique ID for the CIDR collection. |
| `Name` | string | no | length 1..64; pattern `^[0-9A-Za-z_\-]+$` | The name of a CIDR collection. |
| `Version` | long | no | range 1.. | A sequential counter that Route 53 sets to 1 when you create a CIDR collection and increments by 1 each time you update settings for the CIDR collection. |

### ComparisonOperator

- Kind: enum

| Value | Description |
|---|---|
| `GreaterThanOrEqualToThreshold` |  |
| `GreaterThanThreshold` |  |
| `LessThanThreshold` |  |
| `LessThanOrEqualToThreshold` |  |

### ConcurrentModification

- Kind: structure (error, client, HTTP 400)
- Another user submitted a request to create, update, or delete the object at the same time that you did. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictingDomainExists

- Kind: structure (error, client)
- The cause of this error depends on the operation that you're performing:<br>- Create a public hosted zone: Two hosted zones that have the same name or that have a parent/child relationship (example.com and test.example.com) can't have any common name servers. You tried to create a hosted zone that has the same name as an existing hosted zone or that's the parent or child of an existing hosted zone, and you specified a delegation set that shares one or more name servers with the existing hosted zone. For more information, see [CreateReusableDelegationSet](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateReusableDelegationSet.html).<br>- Create a private hosted zone: A hosted zone with the specified name already exists and is already associated with the Amazon VPC that you specified.<br>- Associate VPCs with a private hosted zone: The VPC that you specified is already associated with another hosted zone that has the same name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictingTypes

- Kind: structure (error, client, HTTP 400)
- You tried to update a traffic policy instance by using a traffic policy version that has a different DNS type than the current type for the instance. You specified the type in the JSON document in the `CreateTrafficPolicy` or `CreateTrafficPolicyVersion`request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Coordinates

- Kind: structure
- A complex type that lists the coordinates for a geoproximity resource record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Latitude` | string | yes | length 1..6; pattern `^[-+]?[0-9]{1,2}(\.[0-9]{0,2})?$` | Specifies a coordinate of the north–south position of a geographic point on the surface of the Earth (-90 - 90). |
| `Longitude` | string | yes | length 1..7; pattern `^[-+]?[0-9]{1,3}(\.[0-9]{0,2})?$` | Specifies a coordinate of the east–west position of a geographic point on the surface of the Earth (-180 - 180). |

### DNSSECNotFound

- Kind: structure (error, client, HTTP 400)
- The hosted zone doesn't have any DNSSEC resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DNSSECStatus

- Kind: structure
- A string representing the status of DNSSEC signing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServeSignature` | string | no | length 1..1024 | A string that represents the current hosted zone signing status.<br>Status can have one of the following values:<br>SIGNING<br>DNSSEC signing is enabled for the hosted zone.<br>NOT_SIGNING<br>DNSSEC signing is not enabled for the hosted zone.<br>DELETING<br>DNSSEC signing is in the process of being removed for the hosted zone.<br>ACTION_NEEDED<br>There is a problem with signing in the hosted zone that requires you to take action to resolve. For example, the customer managed key might have been deleted, or the permissions for the customer managed key might have been changed.<br>INTERNAL_FAILURE<br>There was an error during a request. Before you can continue to work with DNSSEC signing, including with key-signing keys (KSKs), you must correct the problem by enabling or disabling DNSSEC signing for the hosted zone. |
| `StatusMessage` | string | no | length 0..512 | The status message provided for the following DNSSEC signing status: `INTERNAL_FAILURE`. The status message includes information about what the problem might be and steps that you can take to correct the issue. |

### DelegationSet

- Kind: structure
- A complex type that lists the name servers in a delegation set, as well as the `CallerReference` and the `ID` for the delegation set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 0..32 | The ID that Amazon Route 53 assigns to a reusable delegation set. |
| `CallerReference` | string | no | length 1..128 | The value that you specified for `CallerReference` when you created the reusable delegation set. |
| `NameServers` | list<string> | yes | length 1.. | A complex type that contains a list of the authoritative name servers for a hosted zone or for a reusable delegation set. |

### DelegationSetAlreadyCreated

- Kind: structure (error, client)
- A delegation set with the same owner and caller reference combination has already been created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DelegationSetAlreadyReusable

- Kind: structure (error, client)
- The specified delegation set has already been marked as reusable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DelegationSetInUse

- Kind: structure (error, client)
- The specified delegation contains associated hosted zones which must be deleted before the reusable delegation set can be deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DelegationSetNotAvailable

- Kind: structure (error, client)
- You can create a hosted zone that has the same name as an existing hosted zone (example.com is common), but there is a limit to the number of hosted zones that have the same name. If you get this error, Amazon Route 53 has reached that limit. If you own the domain name and Route 53 generates this error, contact Customer Support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DelegationSetNotReusable

- Kind: structure (error, client)
- A reusable delegation set with the specified ID does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### Dimension

- Kind: structure
- For the metric that the CloudWatch alarm is associated with, a complex type that contains information about one dimension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255 | For the metric that the CloudWatch alarm is associated with, the name of one dimension. |
| `Value` | string | yes | length 1..255 | For the metric that the CloudWatch alarm is associated with, the value of one dimension. |

### EndpointType

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `PRIVATE` |  |

### FeatureEnablement

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### FeatureNotEnabled

- Kind: structure (error, client, HTTP 403)
- This error occurs when a feature that the operation requires isn't turned on for the hosted zone. For example, the tier of the hosted zone doesn't include Change History. To resolve this error, turn on the feature, or move the hosted zone to a tier that includes it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A message that explains which feature isn't turned on. |

### FeatureStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |
| `ENABLING` |  |
| `DISABLING` |  |

### GeoLocation

- Kind: structure
- A complex type that contains information about a geographic location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContinentCode` | string | no | length 2..2 | The two-letter code for the continent.<br>Amazon Route 53 supports the following continent codes:<br>- AF: Africa<br>- AN: Antarctica<br>- AS: Asia<br>- EU: Europe<br>- OC: Oceania<br>- NA: North America<br>- SA: South America<br>Constraint: Specifying `ContinentCode` with either `CountryCode` or `SubdivisionCode` returns an `InvalidInput` error. |
| `CountryCode` | string | no | length 1..2 | For geolocation resource record sets, the two-letter code for a country.<br>Amazon Route 53 uses the two-letter country codes that are specified in [ISO standard 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2).<br>Route 53 also supports the country code UA for Ukraine. |
| `SubdivisionCode` | string | no | length 1..3 | For geolocation resource record sets, the two-letter code for a state of the United States. Route 53 doesn't support any other values for `SubdivisionCode`. For a list of state abbreviations, see [Appendix B: Two–Letter State and Possession Abbreviations](https://pe.usps.com/text/pub28/28apb.htm) on the United States Postal Service website.<br>If you specify `subdivisioncode`, you must also specify `US` for `CountryCode`. |

### GeoLocationDetails

- Kind: structure
- A complex type that contains the codes and full continent, country, and subdivision names for the specified `geolocation` code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContinentCode` | string | no | length 2..2 | The two-letter code for the continent. |
| `ContinentName` | string | no | length 1..32 | The full name of the continent. |
| `CountryCode` | string | no | length 1..2 | The two-letter code for the country. |
| `CountryName` | string | no | length 1..64 | The name of the country. |
| `SubdivisionCode` | string | no | length 1..3 | The code for the subdivision, such as a particular state within the United States. For a list of US state abbreviations, see [Appendix B: Two–Letter State and Possession Abbreviations](https://pe.usps.com/text/pub28/28apb.htm) on the United States Postal Service website. For a list of all supported subdivision codes, use the [ListGeoLocations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListGeoLocations.html) API. |
| `SubdivisionName` | string | no | length 1..64 | The full name of the subdivision. Route 53 currently supports only states in the United States. |

### GeoProximityLocation

- Kind: structure
- (Resource record sets only): A complex type that lets you specify where your resources are located. Only one of `LocalZoneGroup`, `Coordinates`, or `Amazon Web ServicesRegion` is allowed per request at a time.<br>For more information about geoproximity routing, see [Geoproximity routing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-geoproximity.html) in the Amazon Route 53 Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSRegion` | string | no | length 1..64 | The Amazon Web Services Region the resource you are directing DNS traffic to, is in. |
| `LocalZoneGroup` | string | no | length 1..64 | Specifies an Amazon Web Services Local Zone Group.<br>A local Zone Group is usually the Local Zone code without the ending character. For example, if the Local Zone is `us-east-1-bue-1a` the Local Zone Group is `us-east-1-bue-1`.<br>You can identify the Local Zones Group for a specific Local Zone by using the [describe-availability-zones](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-availability-zones.html) CLI command:<br>This command returns: `"GroupName": "us-west-2-den-1"`, specifying that the Local Zone `us-west-2-den-1a` belongs to the Local Zone Group `us-west-2-den-1`. |
| `Coordinates` | [Coordinates](shapes-1.md#coordinates) | no |  | Contains the longitude and latitude for a geographic region. |
| `Bias` | integer | no | range -99..99 | The bias increases or decreases the size of the geographic region from which Route 53 routes traffic to a resource.<br>To use `Bias` to change the size of the geographic region, specify the applicable value for the bias:<br>- To expand the size of the geographic region from which Route 53 routes traffic to a resource, specify a positive integer from 1 to 99 for the bias. Route 53 shrinks the size of adjacent regions.<br>- To shrink the size of the geographic region from which Route 53 routes traffic to a resource, specify a negative bias of -1 to -99. Route 53 expands the size of adjacent regions. |

### HealthCheckAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The health check you're attempting to create already exists. Amazon Route 53 returns this error when you submit a request that has the following values:<br>- The same value for `CallerReference` as an existing health check, and one or more values that differ from the existing health check that has the same caller reference.<br>- The same value for `CallerReference` as a health check that you created and later deleted, regardless of the other settings in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HealthCheckConfig

- Kind: structure
- A complex type that contains information about the health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IPAddress` | string | no | length 0..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | The IPv4 or IPv6 IP address of the endpoint that you want Amazon Route 53 to perform health checks on. If you don't specify a value for `IPAddress`, Route 53 sends a DNS request to resolve the domain name that you specify in `FullyQualifiedDomainName` at the interval that you specify in `RequestInterval`. Using an IP address returned by DNS, Route 53 then checks the health of the endpoint.<br>Use one of the following formats for the value of `IPAddress`:<br>- IPv4 address: four values between 0 and 255, separated by periods (.), for example, `192.0.2.44`.<br>- IPv6 address: eight groups of four hexadecimal values, separated by colons (:), for example, `2001:0db8:85a3:0000:0000:abcd:0001:2345`. You can also shorten IPv6 addresses as described in RFC 5952, for example, `2001:db8:85a3::abcd:1:2345`.<br>For a public health check, if the endpoint is an EC2 instance, we recommend that you create an Elastic IP address, associate it with your EC2 instance, and specify the Elastic IP address for `IPAddress`. This ensures that the IP address of your instance will never change.<br>For more information, see [FullyQualifiedDomainName](https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-FullyQualifiedDomainName).<br>Constraints: For a public health check (`EndpointType` of `PUBLIC`, the default), Route 53 can't check the health of endpoints for which the IP address is in local, private, non-routable, or multicast ranges. For more information about IP addresses for which you can't create public health checks, see the following documents:<br>- [RFC 5735, Special Use IPv4 Addresses](https://tools.ietf.org/html/rfc5735)<br>- [RFC 6598, IANA-Reserved IPv4 Prefix for Shared Address Space](https://tools.ietf.org/html/rfc6598)<br>- [RFC 5156, Special-Use IPv6 Addresses](https://tools.ietf.org/html/rfc5156)<br>For a private endpoint health check (`EndpointType` of `PRIVATE`), if you specify `IPAddress`, it must be a private IPv4 or IPv6 address. Route 53 sends health checks to it from the health check source that you specify in `HealthCheckSourceId`.<br>When the value of `Type` is `CALCULATED` or `CLOUDWATCH_METRIC`, omit `IPAddress`. |
| `Port` | integer | no | range 1..65535 | The port on the endpoint that you want Amazon Route 53 to perform health checks on.<br>Note:<br>Don't specify a value for `Port` when you specify a value for `Type` of `CLOUDWATCH_METRIC` or `CALCULATED`. |
| `Type` | [HealthCheckType](shapes-1.md#healthchecktype) | yes |  | The type of health check that you want to create, which indicates how Amazon Route 53 determines whether an endpoint is healthy.<br>Important:<br>You can't change the value of `Type` after you create a health check.<br>You can create the following types of health checks:<br>- HTTP: Route 53 tries to establish a TCP connection. If successful, Route 53 submits an HTTP request and waits for an HTTP status code of 200 or greater and less than 400.<br>- HTTPS: Route 53 tries to establish a TCP connection. If successful, Route 53 submits an HTTPS request and waits for an HTTP status code of 200 or greater and less than 400.<br>Important:<br>If you specify `HTTPS` for the value of `Type`, the endpoint must support TLS v1.0, v1.1, or v1.2.<br>- HTTP_STR_MATCH: Route 53 tries to establish a TCP connection. If successful, Route 53 submits an HTTP request and searches the first 5,120 bytes of the response body for the string that you specify in `SearchString`.<br>- HTTPS_STR_MATCH: Route 53 tries to establish a TCP connection. If successful, Route 53 submits an `HTTPS` request and searches the first 5,120 bytes of the response body for the string that you specify in `SearchString`.<br>- TCP: Route 53 tries to establish a TCP connection.<br>- CLOUDWATCH_METRIC: The health check is associated with a CloudWatch alarm. If the state of the alarm is `OK`, the health check is considered healthy. If the state is `ALARM`, the health check is considered unhealthy. If CloudWatch doesn't have sufficient data to determine whether the state is `OK` or `ALARM`, the health check status depends on the setting for `InsufficientDataHealthStatus`: `Healthy`, `Unhealthy`, or `LastKnownStatus`.<br>- CALCULATED: For health checks that monitor the status of other health checks, Route 53 adds up the number of health checks that Route 53 health checkers consider to be healthy and compares that number with the value of `HealthThreshold`.<br>- RECOVERY_CONTROL: The health check is associated with a Route53 Application Recovery Controller routing control. If the routing control state is `ON`, the health check is considered healthy. If the state is `OFF`, the health check is considered unhealthy.<br>For more information, see [How Route 53 Determines Whether an Endpoint Is Healthy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html) in the Amazon Route 53 Developer Guide. |
| `ResourcePath` | string | no | length 0..255 | The path, if any, that you want Amazon Route 53 to request when performing health checks. The path can be any value for which your endpoint will return an HTTP status code of 2xx or 3xx when the endpoint is healthy, for example, the file /docs/route53-health-check.html. You can also include query string parameters, for example, `/welcome.html?language=jp&login=y`. |
| `FullyQualifiedDomainName` | string | no | length 0..255 | Amazon Route 53 behavior depends on whether you specify a value for `IPAddress`.<br>If you specify a value for `IPAddress`:<br>Amazon Route 53 sends health check requests to the specified IPv4 or IPv6 address and passes the value of `FullyQualifiedDomainName` in the `Host` header for all health checks except TCP health checks. This is typically the fully qualified DNS name of the endpoint on which you want Route 53 to perform health checks.<br>When Route 53 checks the health of an endpoint, here is how it constructs the `Host` header:<br>- If you specify a value of `80` for `Port` and `HTTP` or `HTTP_STR_MATCH` for `Type`, Route 53 passes the value of `FullyQualifiedDomainName` to the endpoint in the Host header.<br>- If you specify a value of `443` for `Port` and `HTTPS` or `HTTPS_STR_MATCH` for `Type`, Route 53 passes the value of `FullyQualifiedDomainName` to the endpoint in the `Host` header.<br>- If you specify another value for `Port` and any value except `TCP` for `Type`, Route 53 passes `FullyQualifiedDomainName:Port` to the endpoint in the `Host` header.<br>If you don't specify a value for `FullyQualifiedDomainName`, Route 53 substitutes the value of `IPAddress` in the `Host` header in each of the preceding cases.<br>If you don't specify a value for `IPAddress`:<br>Route 53 sends a DNS request to the domain that you specify for `FullyQualifiedDomainName` at the interval that you specify for `RequestInterval`. Using an IPv4 address that DNS returns, Route 53 then checks the health of the endpoint.<br>Note:<br>If you don't specify a value for `IPAddress`, Route 53 uses only IPv4 to send health checks to the endpoint. If there's no resource record set with a type of A for the name that you specify for `FullyQualifiedDomainName`, the health check fails with a "DNS resolution failed" error.<br>If you want to check the health of weighted, latency, or failover resource record sets and you choose to specify the endpoint only by `FullyQualifiedDomainName`, we recommend that you create a separate health check for each endpoint. For example, create a health check for each HTTP server that is serving content for www.example.com. For the value of `FullyQualifiedDomainName`, specify the domain name of the server (such as us-east-2-www.example.com), not the name of the resource record sets (www.example.com).<br>Important:<br>In this configuration, if you create a health check for which the value of `FullyQualifiedDomainName` matches the name of the resource record sets and you then associate the health check with those resource record sets, health check results will be unpredictable.<br>In addition, if the value that you specify for `Type` is `HTTP`, `HTTPS`, `HTTP_STR_MATCH`, or `HTTPS_STR_MATCH`, Route 53 passes the value of `FullyQualifiedDomainName` in the `Host` header, as it does when you specify a value for `IPAddress`. If the value of `Type` is `TCP`, Route 53 doesn't pass a `Host` header. |
| `SearchString` | string | no | length 0..255 | If the value of Type is `HTTP_STR_MATCH` or `HTTPS_STR_MATCH`, the string that you want Amazon Route 53 to search for in the response body from the specified resource. If the string appears in the response body, Route 53 considers the resource healthy.<br>Route 53 considers case when searching for `SearchString` in the response body. |
| `RequestInterval` | integer | no | range 10..30 | The number of seconds between the time that Amazon Route 53 gets a response from your endpoint and the time that it sends the next health check request. Each Route 53 health checker makes requests at this interval.<br>`RequestInterval` is not supported when you specify a value for `Type` of `RECOVERY_CONTROL`.<br>Important:<br>You can't change the value of `RequestInterval` after you create a health check.<br>If you don't specify a value for `RequestInterval`, the default value is `30` seconds. |
| `FailureThreshold` | integer | no | range 1..10 | The number of consecutive health checks that an endpoint must pass or fail for Amazon Route 53 to change the current status of the endpoint from unhealthy to healthy or vice versa. For more information, see [How Amazon Route 53 Determines Whether an Endpoint Is Healthy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html) in the Amazon Route 53 Developer Guide.<br>`FailureThreshold` is not supported when you specify a value for `Type` of `RECOVERY_CONTROL`.<br>Otherwise, if you don't specify a value for `FailureThreshold`, the default value is three health checks. |
| `MeasureLatency` | boolean | no |  | Specify whether you want Amazon Route 53 to measure the latency between health checkers in multiple Amazon Web Services regions and your endpoint, and to display CloudWatch latency graphs on the Health Checks page in the Route 53 console.<br>`MeasureLatency` is not supported when you specify a value for `Type` of `RECOVERY_CONTROL`.<br>Important:<br>You can't change the value of `MeasureLatency` after you create a health check. |
| `Inverted` | boolean | no |  | Specify whether you want Amazon Route 53 to invert the status of a health check, for example, to consider a health check unhealthy when it otherwise would be considered healthy. |
| `Disabled` | boolean | no |  | Stops Route 53 from performing health checks. When you disable a health check, here's what happens:<br>- Health checks that check the health of endpoints: Route 53 stops submitting requests to your application, server, or other resource.<br>- Calculated health checks: Route 53 stops aggregating the status of the referenced health checks.<br>- Health checks that monitor CloudWatch alarms: Route 53 stops monitoring the corresponding CloudWatch metrics.<br>After you disable a health check, Route 53 considers the status of the health check to always be healthy. If you configured DNS failover, Route 53 continues to route traffic to the corresponding resources. If you want to stop routing traffic to a resource, change the value of [Inverted](https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-Inverted).<br>Charges for a health check still apply when the health check is disabled. For more information, see [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/). |
| `HealthThreshold` | integer | no | range 0..256 | The number of child health checks that are associated with a `CALCULATED` health check that Amazon Route 53 must consider healthy for the `CALCULATED` health check to be considered healthy. To specify the child health checks that you want to associate with a `CALCULATED` health check, use the [ChildHealthChecks](https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-ChildHealthChecks) element.<br>Note the following:<br>- If you specify a number greater than the number of child health checks, Route 53 always considers this health check to be unhealthy.<br>- If you specify `0`, Route 53 always considers this health check to be healthy. |
| `ChildHealthChecks` | list<string> | no | length 0..256 | (CALCULATED Health Checks Only) A complex type that contains one `ChildHealthCheck` element for each health check that you want to associate with a `CALCULATED` health check. |
| `EnableSNI` | boolean | no |  | Specify whether you want Amazon Route 53 to send the value of `FullyQualifiedDomainName` to the endpoint in the `client_hello` message during TLS negotiation. This allows the endpoint to respond to `HTTPS` health check requests with the applicable SSL/TLS certificate.<br>Some endpoints require that `HTTPS` requests include the host name in the `client_hello` message. If you don't enable SNI, the status of the health check will be `SSL alert handshake_failure`. A health check can also have that status for other reasons. If SNI is enabled and you're still getting the error, check the SSL/TLS configuration on your endpoint and confirm that your certificate is valid.<br>The SSL/TLS certificate on your endpoint includes a domain name in the `Common Name` field and possibly several more in the `Subject Alternative Names` field. One of the domain names in the certificate should match the value that you specify for `FullyQualifiedDomainName`. If the endpoint responds to the `client_hello` message with a certificate that does not include the domain name that you specified in `FullyQualifiedDomainName`, a health checker will retry the handshake. In the second attempt, the health checker will omit `FullyQualifiedDomainName` from the `client_hello` message. |
| `Regions` | list<[HealthCheckRegion](shapes-1.md#healthcheckregion)> | no | length 3..64 | A complex type that contains one `Region` element for each region from which you want Amazon Route 53 health checkers to check the specified endpoint.<br>If you don't specify any regions, Route 53 health checkers automatically performs checks from all of the regions that are listed under Valid Values.<br>If you update a health check to remove a region that has been performing health checks, Route 53 will briefly continue to perform checks from that region to ensure that some health checkers are always checking the endpoint (for example, if you replace three regions with four different regions). |
| `AlarmIdentifier` | [AlarmIdentifier](shapes-1.md#alarmidentifier) | no |  | A complex type that identifies the CloudWatch alarm that you want Amazon Route 53 health checkers to use to determine whether the specified health check is healthy. |
| `InsufficientDataHealthStatus` | [InsufficientDataHealthStatus](shapes-1.md#insufficientdatahealthstatus) | no |  | When CloudWatch has insufficient data about the metric to determine the alarm state, the status that you want Amazon Route 53 to assign to the health check:<br>- `Healthy`: Route 53 considers the health check to be healthy.<br>- `Unhealthy`: Route 53 considers the health check to be unhealthy.<br>- `LastKnownStatus`: Route 53 uses the status of the health check from the last time that CloudWatch had sufficient data to determine the alarm state. For new health checks that have no last known status, the default status for the health check is healthy. |
| `RoutingControlArn` | string | no | length 1..255 | The Amazon Resource Name (ARN) for the Route 53 Application Recovery Controller routing control.<br>For more information about Route 53 Application Recovery Controller, see [Route 53 Application Recovery Controller Developer Guide.](https://docs.aws.amazon.com/r53recovery/latest/dg/what-is-route-53-recovery.html). |
| `EndpointType` | [EndpointType](shapes-1.md#endpointtype) | no |  | Specifies whether the health check targets a public endpoint or a private endpoint in a virtual private cloud (VPC). Valid values:<br>- `PUBLIC`: The health check targets an endpoint that is reachable over the internet. This is the default.<br>- `PRIVATE`: The health check targets a private endpoint in your virtual private cloud. You must also specify `HealthCheckSourceId`. `PRIVATE` isn't supported for health checks with a `Type` of `CALCULATED`, `CLOUDWATCH_METRIC`, or `RECOVERY_CONTROL`.<br>Important:<br>You can't change the value of `EndpointType` after you create a health check. |
| `HealthCheckSourceId` | string | no | length 1..64 | The ID of the health check source that Route 53 uses to send health checks to a private endpoint. Required when `EndpointType` is `PRIVATE`.<br>You can change `HealthCheckSourceId` on an existing private health check. You can't add it to a public health check.<br>Each health check source supports a limited number of active health checks. If you reach that limit, specify a different health check source. |

### HealthCheckInUse

- Kind: structure (error, client, HTTP 400)
- Deprecated
- This error code is not in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HealthCheckRegion

- Kind: enum

| Value | Description |
|---|---|
| `us-east-1` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `eu-west-1` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-northeast-1` |  |
| `sa-east-1` |  |

### HealthCheckSourceAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The health check source that you're attempting to create already exists. Route 53 returns this error when you submit a request that has the same value for `CallerReference` as an existing health check source and one or more values that differ from the existing health check source. To create another health check source, specify a new value for `CallerReference`. To find the existing health check source, call `ListHealthCheckSources`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HealthCheckSourceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_PENDING` |  |
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETED` |  |
| `CREATE_FAILED` |  |
| `DELETE_PENDING` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_COMPLETED` |  |
| `DELETE_FAILED` |  |

### HealthCheckSourceStatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INSUFFICIENT_SUBNET_IPS` |  |
| `EC2_LIMIT_EXCEEDED` |  |
| `INVALID_SUBNET` |  |
| `INVALID_SECURITY_GROUP` |  |
| `INVALID_CONFIGURATION` |  |
| `SLR_MISSING_OR_NOT_ASSUMABLE` |  |
| `INTERNAL_ERROR` |  |

### HealthCheckType

- Kind: enum

| Value | Description |
|---|---|
| `HTTP` |  |
| `HTTPS` |  |
| `HTTP_STR_MATCH` |  |
| `HTTPS_STR_MATCH` |  |
| `TCP` |  |
| `CALCULATED` |  |
| `CLOUDWATCH_METRIC` |  |
| `RECOVERY_CONTROL` |  |

### HealthCheckVersionMismatch

- Kind: structure (error, client, HTTP 409)
- The value of `HealthCheckVersion` in the request doesn't match the value of `HealthCheckVersion` in the health check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HostedZone

- Kind: structure
- A complex type that contains general information about the hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 0..32 | The ID that Amazon Route 53 assigned to the hosted zone when you created it. |
| `Name` | string | yes | length 0..1024 | The name of the domain. For public hosted zones, this is the name that you have registered with your DNS registrar.<br>For information about how to specify characters other than `a-z`, `0-9`, and `-` (hyphen) and how to specify internationalized domain names, see [CreateHostedZone](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateHostedZone.html). |
| `CallerReference` | string | yes | length 1..128 | The value that you specified for `CallerReference` when you created the hosted zone. |
| `Config` | [HostedZoneConfig](shapes-1.md#hostedzoneconfig) | no |  | A complex type that includes the `Comment` and `PrivateZone` elements. If you omitted the `HostedZoneConfig` and `Comment` elements from the request, the `Config` and `Comment` elements don't appear in the response. |
| `ResourceRecordSetCount` | long | no |  | The number of resource record sets in the hosted zone. |
| `LinkedService` | [LinkedService](shapes-1.md#linkedservice) | no |  | If the hosted zone was created by another service, the service that created the hosted zone. When a hosted zone is created by another service, you can't edit or delete it using Route 53. |
| `Features` | [HostedZoneFeatures](shapes-1.md#hostedzonefeatures) | no |  | The features configuration for the hosted zone, including accelerated recovery settings and status information. |

### HostedZoneAlreadyExists

- Kind: structure (error, client, HTTP 409)
- The hosted zone you're trying to create already exists. Amazon Route 53 returns this error when a hosted zone has already been created with the specified `CallerReference`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HostedZoneConfig

- Kind: structure
- A complex type that contains an optional comment about your hosted zone. If you don't want to specify a comment, omit both the `HostedZoneConfig` and `Comment` elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Comment` | string | no | length 0..256 | Any comments that you want to include about the hosted zone. |
| `PrivateZone` | boolean | no | model default `false` | A value that indicates whether this is a private hosted zone. |
| `HostedZoneTier` | [HostedZoneTier](shapes-1.md#hostedzonetier) | no |  | The tier of the hosted zone. The tier controls which features you get and which optional features you can turn on. Valid values are the following:<br>STANDARD<br>`STANDARD` is the default tier for new hosted zones.<br>ADVANCED<br>`ADVANCED` is a tier that includes Change History and offers more optional features.<br>If you don't specify a tier when you create a hosted zone, Route 53 uses `STANDARD`. Route 53 always returns this value. For pricing information, see Amazon Route 53 pricing on the [AWS website](https://aws.amazon.com/route53/pricing/). |

### HostedZoneFailureReasons

- Kind: structure
- Contains information about why certain features failed to be enabled or configured for the hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratedRecovery` | string | no |  | The reason why accelerated recovery failed to be enabled or disabled for the hosted zone, if applicable. |

### HostedZoneFeatures

- Kind: structure
- Represents the features configuration for a hosted zone, including the status of various features and any associated failure reasons.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AcceleratedRecoveryStatus` | [AcceleratedRecoveryStatus](shapes-1.md#acceleratedrecoverystatus) | no |  | The current status of accelerated recovery for the hosted zone. |
| `PublicDNSFallbackStatus` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | The current status of public DNS fallback for the hosted zone. Valid values:<br>- `ENABLED`: Public DNS fallback is enabled.<br>- `DISABLED`: Public DNS fallback is disabled.<br>- `ENABLING`: A request to enable public DNS fallback is still propagating.<br>- `DISABLING`: A request to disable public DNS fallback is still propagating. |
| `ChangeHistory` | [ChangeHistoryFeature](shapes-1.md#changehistoryfeature) | no |  | The status of Change History for the hosted zone, and the earliest time from which you can read its change history. |
| `FailureReasons` | [HostedZoneFailureReasons](shapes-1.md#hostedzonefailurereasons) | no |  | Information about any failures that occurred when attempting to enable or configure features for the hosted zone. |
| `ChangeGuardrails` | list<[ChangeGuardrail](shapes-1.md#changeguardrail)> | no | length 1.. | The name and status of each Change Guardrail for the hosted zone. For the guardrail names and statuses, see `ChangeGuardrail`. |

### HostedZoneLimit

- Kind: structure
- A complex type that contains the type of limit that you specified in the request and the current value for that limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [HostedZoneLimitType](shapes-1.md#hostedzonelimittype) | yes |  | The limit that you requested. Valid values include the following:<br>- MAX_RRSETS_BY_ZONE: The maximum number of records that you can create in the specified hosted zone.<br>- MAX_VPCS_ASSOCIATED_BY_ZONE: The maximum number of Amazon VPCs that you can associate with the specified private hosted zone. |
| `Value` | long | yes | range 1.. | The current value for the limit that is specified by `Type`. |

### HostedZoneLimitType

- Kind: enum

| Value | Description |
|---|---|
| `MAX_RRSETS_BY_ZONE` |  |
| `MAX_VPCS_ASSOCIATED_BY_ZONE` |  |

### HostedZoneNotEmpty

- Kind: structure (error, client, HTTP 400)
- The hosted zone contains resource records that are not SOA or NS records.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HostedZoneNotFound

- Kind: structure (error, client)
- The specified HostedZone can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HostedZoneNotPrivate

- Kind: structure (error, client)
- The specified hosted zone is a public hosted zone, not a private hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HostedZoneOwner

- Kind: structure
- A complex type that identifies a hosted zone that a specified Amazon VPC is associated with and the owner of the hosted zone. If there is a value for `OwningAccount`, there is no value for `OwningService`, and vice versa.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwningAccount` | string | no |  | If the hosted zone was created by an Amazon Web Services account, or was created by an Amazon Web Services service that creates hosted zones using the current account, `OwningAccount` contains the account ID of that account. For example, when you use Cloud Map to create a hosted zone, Cloud Map creates the hosted zone using the current Amazon Web Services account. |
| `OwningService` | string | no | length 0..128 | If an Amazon Web Services service uses its own account to create a hosted zone and associate the specified VPC with that hosted zone, `OwningService` contains an abbreviation that identifies the service. For example, if Amazon Elastic File System (Amazon EFS) created a hosted zone and associated a VPC with the hosted zone, the value of `OwningService` is `efs.amazonaws.com`. |

### HostedZonePartiallyDelegated

- Kind: structure (error, client)
- The hosted zone nameservers don't match the parent nameservers. The hosted zone and parent must have the same nameservers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### HostedZoneSummary

- Kind: structure
- In the response to a `ListHostedZonesByVPC` request, the `HostedZoneSummaries` element contains one `HostedZoneSummary` element for each hosted zone that the specified Amazon VPC is associated with. Each `HostedZoneSummary` element contains the hosted zone name and ID, and information about who owns the hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostedZoneId` | string | yes | length 0..32 | The Route 53 hosted zone ID of a private hosted zone that the specified VPC is associated with. |
| `Name` | string | yes | length 0..1024 | The name of the private hosted zone, such as `example.com`. |
| `Owner` | [HostedZoneOwner](shapes-1.md#hostedzoneowner) | yes |  | The owner of a private hosted zone that the specified VPC is associated with. The owner can be either an Amazon Web Services account or an Amazon Web Services service. |

### HostedZoneTier

- Kind: enum

| Value | Description |
|---|---|
| `STANDARD` |  |
| `ADVANCED` |  |

### HostedZoneType

- Kind: enum

| Value | Description |
|---|---|
| `PrivateHostedZone` |  |

### IncompatibleVersion

- Kind: structure (error, client, HTTP 400)
- The resource you're trying to access is unsupported on this Amazon Route 53 endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientCloudWatchLogsResourcePolicy

- Kind: structure (error, client, HTTP 400)
- Amazon Route 53 doesn't have the permissions required to create log streams and send query logs to log streams. Possible causes include the following:<br>- There is no resource policy that specifies the log group ARN in the value for `Resource`.<br>- The resource policy that includes the log group ARN in the value for `Resource` doesn't have the necessary permissions.<br>- The resource policy hasn't finished propagating yet.<br>- The Key management service (KMS) key you specified doesn’t exist or it can’t be used with the log group associated with query log. Update or provide a resource policy to grant permissions for the KMS key.<br>- The Key management service (KMS) key you specified is marked as disabled for the log group associated with query log. Update or provide a resource policy to grant permissions for the KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InsufficientDataHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `Healthy` |  |
| `Unhealthy` |  |
| `LastKnownStatus` |  |

### InvalidArgument

- Kind: structure (error, client)
- Parameter name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidChangeBatch

- Kind: structure (error, client)
- This exception contains a list of messages that might contain one or more error messages. Each error message indicates one error in the change batch.<br>Route 53 also returns this error when the change batch creates, updates, or deletes a resource record set whose name and type have a resource record set protection. To make the change, first delete the protection by using `DeleteResourceRecordSetProtections`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `messages` | list<string> | no |  |  |
| `message` | string | no |  |  |

### InvalidDomainName

- Kind: structure (error, client, HTTP 400)
- The specified domain name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidInput

- Kind: structure (error, client, HTTP 400)
- The input is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidKMSArn

- Kind: structure (error, client)
- The KeyManagementServiceArn that you specified isn't valid to use with DNSSEC signing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidKeySigningKeyName

- Kind: structure (error, client, HTTP 400)
- The key-signing key (KSK) name that you specified isn't a valid name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidKeySigningKeyStatus

- Kind: structure (error, client, HTTP 400)
- The key-signing key (KSK) status isn't valid or another KSK has the status `INTERNAL_FAILURE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidPaginationToken

- Kind: structure (error, client, HTTP 400)
- The value that you specified to get the second or subsequent page of results is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidResourceRecordSetProtectionBatch

- Kind: structure (error, client, HTTP 400)
- One or more entries in the request couldn't be processed, so Route 53 didn't create or delete any of the protections in the request. The `Errors` element lists the failing entries and the reason that each one failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message that explains why Route 53 couldn't process the `CreateResourceRecordSetProtections` or `DeleteResourceRecordSetProtections` request. |
| `Errors` | list<[ProtectionError](shapes-1.md#protectionerror)> | yes |  | The entries that failed, with the reason that each one failed. |

### InvalidSigningStatus

- Kind: structure (error, client)
- Your hosted zone status isn't valid for this operation. In the hosted zone, change the status to enable `DNSSEC` or disable `DNSSEC`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidTrafficPolicyDocument

- Kind: structure (error, client, HTTP 400)
- The format of the traffic policy document that you specified in the `Document` element is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidVPCId

- Kind: structure (error, client, HTTP 400)
- The VPC ID that you specified either isn't a valid ID or the current account is not authorized to access this VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KeySigningKey

- Kind: structure
- A key-signing key (KSK) is a complex type that represents a public/private key pair. The private key is used to generate a digital signature for the zone signing key (ZSK). The public key is stored in the DNS and is used to authenticate the ZSK. A KSK is always associated with a hosted zone; it cannot exist by itself.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 3..128 | A string used to identify a key-signing key (KSK). `Name` can include numbers, letters, and underscores (\_). `Name` must be unique for each key-signing key in the same hosted zone. |
| `KmsArn` | string | no |  | The Amazon resource name (ARN) used to identify the customer managed key in Key Management Service (KMS). The `KmsArn` must be unique for each key-signing key (KSK) in a single hosted zone.<br>You must configure the customer managed key as follows:<br>Status<br>Enabled<br>Key spec<br>ECC_NIST_P256<br>Key usage<br>Sign and verify<br>Key policy<br>The key policy must give permission for the following actions:<br>- DescribeKey<br>- GetPublicKey<br>- Sign<br>The key policy must also include the Amazon Route 53 service in the principal for your account. Specify the following:<br>- `"Service": "dnssec-route53.amazonaws.com"`<br>For more information about working with the customer managed key in KMS, see [Key Management Service concepts](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html). |
| `Flag` | integer | no | model default `0` | An integer that specifies how the key is used. For key-signing key (KSK), this value is always 257. |
| `SigningAlgorithmMnemonic` | string | no |  | A string used to represent the signing algorithm. This value must follow the guidelines provided by [RFC-8624 Section 3.1](https://tools.ietf.org/html/rfc8624#section-3.1). |
| `SigningAlgorithmType` | integer | no | model default `0` | An integer used to represent the signing algorithm. This value must follow the guidelines provided by [RFC-8624 Section 3.1](https://tools.ietf.org/html/rfc8624#section-3.1). |
| `DigestAlgorithmMnemonic` | string | no |  | A string used to represent the delegation signer digest algorithm. This value must follow the guidelines provided by [RFC-8624 Section 3.3](https://tools.ietf.org/html/rfc8624#section-3.3). |
| `DigestAlgorithmType` | integer | no | model default `0` | An integer used to represent the delegation signer digest algorithm. This value must follow the guidelines provided by [RFC-8624 Section 3.3](https://tools.ietf.org/html/rfc8624#section-3.3). |
| `KeyTag` | integer | no | range 0..65536; model default `0` | An integer used to identify the DNSSEC record for the domain name. The process used to calculate the value is described in [RFC-4034 Appendix B](https://tools.ietf.org/rfc/rfc4034.txt). |
| `DigestValue` | string | no |  | A cryptographic digest of a DNSKEY resource record (RR). DNSKEY records are used to publish the public key that resolvers can use to verify DNSSEC signatures that are used to secure certain kinds of information provided by the DNS system. |
| `PublicKey` | string | no |  | The public key, represented as a Base64 encoding, as required by [RFC-4034 Page 5](https://tools.ietf.org/rfc/rfc4034.txt). |
| `DSRecord` | string | no |  | A string that represents a delegation signer (DS) record. |
| `DNSKEYRecord` | string | no |  | A string that represents a DNSKEY record. |
| `Status` | string | no | length 5..150 | A string that represents the current key-signing key (KSK) status.<br>Status can have one of the following values:<br>ACTIVE<br>The KSK is being used for signing.<br>INACTIVE<br>The KSK is not being used for signing.<br>DELETING<br>The KSK is in the process of being deleted.<br>ACTION_NEEDED<br>There is a problem with the KSK that requires you to take action to resolve. For example, the customer managed key might have been deleted, or the permissions for the customer managed key might have been changed.<br>INTERNAL_FAILURE<br>There was an error during a request. Before you can continue to work with DNSSEC signing, including actions that involve this KSK, you must correct the problem. For example, you may need to activate or deactivate the KSK. |
| `StatusMessage` | string | no | length 0..512 | The status message provided for the following key-signing key (KSK) statuses: `ACTION_NEEDED` or `INTERNAL_FAILURE`. The status message includes information about what the problem might be and steps that you can take to correct the issue. |
| `CreatedDate` | timestamp | no |  | The date when the key-signing key (KSK) was created. |
| `LastModifiedDate` | timestamp | no |  | The last time that the key-signing key (KSK) was changed. |

### KeySigningKeyAlreadyExists

- Kind: structure (error, client, HTTP 409)
- You've already created a key-signing key (KSK) with this name or with the same customer managed key ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KeySigningKeyInParentDSRecord

- Kind: structure (error, client, HTTP 400)
- The key-signing key (KSK) is specified in a parent DS record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KeySigningKeyInUse

- Kind: structure (error, client)
- The key-signing key (KSK) that you specified can't be deactivated because it's the only KSK for a currently-enabled DNSSEC. Disable DNSSEC signing, or add or enable another KSK.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KeySigningKeyWithActiveStatusNotFound

- Kind: structure (error, client)
- A key-signing key (KSK) with `ACTIVE` status wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LastVPCAssociation

- Kind: structure (error, client, HTTP 400)
- The VPC that you're trying to disassociate from the private hosted zone is the last VPC that is associated with the hosted zone. Amazon Route 53 doesn't support disassociating the last VPC from a hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LimitsExceeded

- Kind: structure (error, client)
- This operation can't be completed because the current account has reached the limit on the resource you are trying to create. To request a higher limit, [create a case](http://aws.amazon.com/route53-request) with the Amazon Web Services Support Center.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### LinkedService

- Kind: structure
- If a health check or hosted zone was created by another service, `LinkedService` is a complex type that describes the service that created the resource. When a resource is created by another service, you can't edit or delete it using Amazon Route 53.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | no | length 0..128 | If the health check or hosted zone was created by another service, the service that created the resource. When a resource is created by another service, you can't edit or delete it using Amazon Route 53. |
| `Description` | string | no | length 0..256 | If the health check or hosted zone was created by another service, an optional description that can be provided by the other service. When a resource is created by another service, you can't edit or delete it using Amazon Route 53. |

### LocationSummary

- Kind: structure
- A complex type that contains information about the CIDR location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocationName` | string | no | length 1..16; pattern `^[0-9A-Za-z_\-\*]+$` | A string that specifies a location name. |

### NoSuchChange

- Kind: structure (error, client, HTTP 404)
- A change with the specified change ID does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchCidrCollectionException

- Kind: structure (error, client, HTTP 404)
- The CIDR collection you specified, doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchCidrLocationException

- Kind: structure (error, client, HTTP 404)
- The CIDR collection location doesn't match any locations in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NoSuchCloudWatchLogsLogGroup

- Kind: structure (error, client, HTTP 404)
- There is no CloudWatch Logs log group with the specified ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchDelegationSet

- Kind: structure (error, client)
- A reusable delegation set with the specified ID does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchGeoLocation

- Kind: structure (error, client, HTTP 404)
- Amazon Route 53 doesn't support the specified geographic location. For a list of supported geolocation codes, see the [GeoLocation](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GeoLocation.html) data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchHealthCheck

- Kind: structure (error, client, HTTP 404)
- No health check exists with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchHealthCheckSource

- Kind: structure (error, client, HTTP 404)
- No health check source exists with the specified ID. Verify that the ID is correct and that the health check source hasn't been deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchHostedZone

- Kind: structure (error, client, HTTP 404)
- No hosted zone exists with the ID that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchKeySigningKey

- Kind: structure (error, client, HTTP 404)
- The specified key-signing key (KSK) doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchQueryLoggingConfig

- Kind: structure (error, client, HTTP 404)
- There is no DNS query logging configuration with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchTrafficPolicy

- Kind: structure (error, client, HTTP 404)
- No traffic policy exists with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NoSuchTrafficPolicyInstance

- Kind: structure (error, client, HTTP 404)
- No traffic policy instance exists with the specified ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### NotAuthorizedException

- Kind: structure (error, client, HTTP 401)
- Associating the specified VPC with the specified hosted zone has not been authorized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PriorRequestNotComplete

- Kind: structure (error, client, HTTP 400)
- If Amazon Route 53 can't process a request before the next request arrives, it will reject subsequent requests for the same hosted zone and return an `HTTP 400 error` (`Bad request`). If Route 53 returns this error repeatedly for the same request, we recommend that you wait, in intervals of increasing duration, before you try the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ProtectionAlreadyExists

- Kind: structure (error, client, HTTP 409)
- A protection already exists for every name and type in the request, so Route 53 didn't create any protections. The `Errors` element lists each entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | A message that explains that a protection already exists for every name and type in the `CreateResourceRecordSetProtections` request. |
| `Errors` | list<[ProtectionError](shapes-1.md#protectionerror)> | yes |  | The entries that already have a protection. |

### ProtectionError

- Kind: structure
- Describes one entry in a `CreateResourceRecordSetProtections` or `DeleteResourceRecordSetProtections` request that Route 53 couldn't process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordName` | string | yes | length 0..1024 | The name in the failing entry. |
| `RecordType` | [RRType](shapes-1.md#rrtype) | yes |  | The record type in the failing entry. |
| `Code` | string | yes |  | The reason that the entry failed. Valid values include the following:<br>- `InvalidInput` means that the entry isn't valid. For example, the name isn't a valid DNS name, the name isn't in the hosted zone, the record type can't be protected, or the same name and type appear more than once in the request.<br>- `ProtectionAlreadyExists` means that a protection already exists for the name and type.<br>- `ProtectionNotFound` means that no protection exists for the name and type. |
| `Message` | string | yes |  | A message that explains why Route 53 couldn't process the entry. |

### PublicZoneVPCAssociation

- Kind: structure (error, client, HTTP 400)
- You're trying to associate a VPC with a public hosted zone. Amazon Route 53 doesn't support associating a VPC with a public hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### QueryLoggingConfig

- Kind: structure
- A complex type that contains information about a configuration for DNS query logging.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36 | The ID for a configuration for DNS query logging. |
| `HostedZoneId` | string | yes | length 0..32 | The ID of the hosted zone that CloudWatch Logs is logging queries for. |
| `CloudWatchLogsLogGroupArn` | string | yes |  | The Amazon Resource Name (ARN) of the CloudWatch Logs log group that Amazon Route 53 is publishing logs to. |

### QueryLoggingConfigAlreadyExists

- Kind: structure (error, client, HTTP 409)
- You can create only one query logging configuration for a hosted zone, and a query logging configuration already exists for this hosted zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### RRType

- Kind: enum

| Value | Description |
|---|---|
| `SOA` |  |
| `A` |  |
| `TXT` |  |
| `NS` |  |
| `CNAME` |  |
| `MX` |  |
| `NAPTR` |  |
| `PTR` |  |
| `SRV` |  |
| `SPF` |  |
| `AAAA` |  |
| `CAA` |  |
| `DS` |  |
| `TLSA` |  |
| `SSHFP` |  |
| `SVCB` |  |
| `HTTPS` |  |

### ResettableElementName

- Kind: enum

| Value | Description |
|---|---|
| `FullyQualifiedDomainName` |  |
| `Regions` |  |
| `ResourcePath` |  |
| `ChildHealthChecks` |  |

### ResourceRecord

- Kind: structure
- Information specific to the resource record.<br>Note:<br>If you're creating an alias resource record set, omit `ResourceRecord`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 0..4000 | The current or new DNS record value, not to exceed 4,000 characters. In the case of a `DELETE` action, if the current value does not match the actual value, an error is returned. For descriptions about how to format `Value` for different record types, see [Supported DNS Resource Record Types](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ResourceRecordTypes.html) in the Amazon Route 53 Developer Guide.<br>You can specify more than one value for all record types except `CNAME` and `SOA`.<br>Note:<br>If you're creating an alias resource record set, omit `Value`. |

### ResourceRecordSet

- Kind: structure
- Information about the resource record set to create or delete.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..1024 | For `ChangeResourceRecordSets` requests, the name of the record that you want to create, update, or delete. For `ListResourceRecordSets` responses, the name of a record in the specified hosted zone.<br>ChangeResourceRecordSets Only<br>Enter a fully qualified domain name, for example, `www.example.com`. You can optionally include a trailing dot. If you omit the trailing dot, Amazon Route 53 assumes that the domain name that you specify is fully qualified. This means that Route 53 treats `www.example.com` (without a trailing dot) and `www.example.com.` (with a trailing dot) as identical.<br>For information about how to specify characters other than `a-z`, `0-9`, and `-` (hyphen) and how to specify internationalized domain names, see [DNS Domain Name Format](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DomainNameFormat.html) in the Amazon Route 53 Developer Guide.<br>You can use the asterisk (\*) wildcard to replace the leftmost label in a domain name, for example, `*.example.com`. Note the following:<br>- The \* must replace the entire label. For example, you can't specify `*prod.example.com` or `prod*.example.com`.<br>- The \* can't replace any of the middle labels, for example, marketing.\*.example.com.<br>- If you include \* in any position other than the leftmost label in a domain name, DNS treats it as an \* character (ASCII 42), not as a wildcard.<br>Important:<br>You can't use the \* wildcard for resource records sets that have a type of NS. |
| `Type` | [RRType](shapes-1.md#rrtype) | yes |  | The DNS record type. For information about different record types and how data is encoded for them, see [Supported DNS Resource Record Types](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ResourceRecordTypes.html) in the Amazon Route 53 Developer Guide.<br>Valid values for basic resource record sets: `A` \| `AAAA` \| `CAA` \| `CNAME` \| `DS` \|`MX` \| `NAPTR` \| `NS` \| `PTR` \| `SOA` \| `SPF` \| `SRV` \| `TXT`\| `TLSA`\| `SSHFP`\| `SVCB`\| `HTTPS`<br>Values for weighted, latency, geolocation, and failover resource record sets: `A` \| `AAAA` \| `CAA` \| `CNAME` \| `MX` \| `NAPTR` \| `PTR` \| `SPF` \| `SRV` \| `TXT`\| `TLSA`\| `SSHFP`\| `SVCB`\| `HTTPS`. When creating a group of weighted, latency, geolocation, or failover resource record sets, specify the same value for all of the resource record sets in the group.<br>Valid values for multivalue answer resource record sets: `A` \| `AAAA` \| `MX` \| `NAPTR` \| `PTR` \| `SPF` \| `SRV` \| `TXT`\| `CAA`\| `TLSA`\| `SSHFP`\| `SVCB`\| `HTTPS`<br>Note:<br>SPF records were formerly used to verify the identity of the sender of email messages. However, we no longer recommend that you create resource record sets for which the value of `Type` is `SPF`. RFC 7208, Sender Policy Framework (SPF) for Authorizing Use of Domains in Email, Version 1, has been updated to say, "...[I]ts existence and mechanism defined in [RFC4408] have led to some interoperability issues. Accordingly, its use is no longer appropriate for SPF version 1; implementations are not to use it." In RFC 7208, see section 14.1, [The SPF DNS Record Type](http://tools.ietf.org/html/rfc7208#section-14.1).<br>Values for alias resource record sets:<br>- Amazon API Gateway custom regional APIs and edge-optimized APIs: `A`<br>- CloudFront distributions: `A`<br>If IPv6 is enabled for the distribution, create two resource record sets to route traffic to your distribution, one with a value of `A` and one with a value of `AAAA`.<br>- Amazon API Gateway environment that has a regionalized subdomain: `A`<br>- ELB load balancers: `A` \| `AAAA`<br>- Amazon S3 buckets: `A`<br>- Amazon Virtual Private Cloud interface VPC endpoints `A`<br>- Another resource record set in this hosted zone: Specify the type of the resource record set that you're creating the alias for. All values are supported except `NS` and `SOA`.<br>Note:<br>If you're creating an alias record that has the same name as the hosted zone (known as the zone apex), you can't route traffic to a record for which the value of `Type` is `CNAME`. This is because the alias record must have the same type as the record you're routing traffic to, and creating a CNAME record for the zone apex isn't supported even for an alias record. |
| `SetIdentifier` | string | no | length 1..128 | Resource record sets that have a routing policy other than simple: An identifier that differentiates among multiple resource record sets that have the same combination of name and type, such as multiple weighted resource record sets named acme.example.com that have a type of A. In a group of resource record sets that have the same name and type, the value of `SetIdentifier` must be unique for each resource record set.<br>For information about routing policies, see [Choosing a Routing Policy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html) in the Amazon Route 53 Developer Guide. |
| `Weight` | long | no | range 0..255 | Weighted resource record sets only: Among resource record sets that have the same combination of DNS name and type, a value that determines the proportion of DNS queries that Amazon Route 53 responds to using the current resource record set. Route 53 calculates the sum of the weights for the resource record sets that have the same combination of DNS name and type. Route 53 then responds to queries based on the ratio of a resource's weight to the total. Note the following:<br>- You must specify a value for the `Weight` element for every weighted resource record set.<br>- You can only specify one `ResourceRecord` per weighted resource record set.<br>- You can't create latency, failover, or geolocation resource record sets that have the same values for the `Name` and `Type` elements as weighted resource record sets.<br>- You can create a maximum of 100 weighted resource record sets that have the same values for the `Name` and `Type` elements.<br>- For weighted (but not weighted alias) resource record sets, if you set `Weight` to `0` for a resource record set, Route 53 never responds to queries with the applicable value for that resource record set. However, if you set `Weight` to `0` for all resource record sets that have the same combination of DNS name and type, traffic is routed to all resources with equal probability.<br>The effect of setting `Weight` to `0` is different when you associate health checks with weighted resource record sets. For more information, see [Options for Configuring Route 53 Active-Active and Active-Passive Failover](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-configuring-options.html) in the Amazon Route 53 Developer Guide. |
| `Region` | [ResourceRecordSetRegion](shapes-1.md#resourcerecordsetregion) | no | length 1..64 | Latency-based resource record sets only: The Amazon EC2 Region where you created the resource that this resource record set refers to. The resource typically is an Amazon Web Services resource, such as an EC2 instance or an ELB load balancer, and is referred to by an IP address or a DNS domain name, depending on the record type.<br>When Amazon Route 53 receives a DNS query for a domain name and type for which you have created latency resource record sets, Route 53 selects the latency resource record set that has the lowest latency between the end user and the associated Amazon EC2 Region. Route 53 then returns the value that is associated with the selected resource record set.<br>Note the following:<br>- You can only specify one `ResourceRecord` per latency resource record set.<br>- You can only create one latency resource record set for each Amazon EC2 Region.<br>- You aren't required to create latency resource record sets for all Amazon EC2 Regions. Route 53 will choose the region with the best latency from among the regions that you create latency resource record sets for.<br>- You can't create non-latency resource record sets that have the same values for the `Name` and `Type` elements as latency resource record sets. |
| `GeoLocation` | [GeoLocation](shapes-1.md#geolocation) | no |  | Geolocation resource record sets only: A complex type that lets you control how Amazon Route 53 responds to DNS queries based on the geographic origin of the query. For example, if you want all queries from Africa to be routed to a web server with an IP address of `192.0.2.111`, create a resource record set with a `Type` of `A` and a `ContinentCode` of `AF`.<br>If you create separate resource record sets for overlapping geographic regions (for example, one resource record set for a continent and one for a country on the same continent), priority goes to the smallest geographic region. This allows you to route most queries for a continent to one resource and to route queries for a country on that continent to a different resource.<br>You can't create two geolocation resource record sets that specify the same geographic location.<br>The value `*` in the `CountryCode` element matches all geographic locations that aren't specified in other geolocation resource record sets that have the same values for the `Name` and `Type` elements.<br>Important:<br>Geolocation works by mapping IP addresses to locations. However, some IP addresses aren't mapped to geographic locations, so even if you create geolocation resource record sets that cover all seven continents, Route 53 will receive some DNS queries from locations that it can't identify. We recommend that you create a resource record set for which the value of `CountryCode` is `*`. Two groups of queries are routed to the resource that you specify in this record: queries that come from locations for which you haven't created geolocation resource record sets and queries from IP addresses that aren't mapped to a location. If you don't create a `*` resource record set, Route 53 returns a "no answer" response for queries from those locations.<br>You can't create non-geolocation resource record sets that have the same values for the `Name` and `Type` elements as geolocation resource record sets. |
| `Failover` | [ResourceRecordSetFailover](shapes-1.md#resourcerecordsetfailover) | no |  | Failover resource record sets only: To configure failover, you add the `Failover` element to two resource record sets. For one resource record set, you specify `PRIMARY` as the value for `Failover`; for the other resource record set, you specify `SECONDARY`. In addition, you include the `HealthCheckId` element and specify the health check that you want Amazon Route 53 to perform for each resource record set.<br>Except where noted, the following failover behaviors assume that you have included the `HealthCheckId` element in both resource record sets:<br>- When the primary resource record set is healthy, Route 53 responds to DNS queries with the applicable value from the primary resource record set regardless of the health of the secondary resource record set.<br>- When the primary resource record set is unhealthy and the secondary resource record set is healthy, Route 53 responds to DNS queries with the applicable value from the secondary resource record set.<br>- When the secondary resource record set is unhealthy, Route 53 responds to DNS queries with the applicable value from the primary resource record set regardless of the health of the primary resource record set.<br>- If you omit the `HealthCheckId` element for the secondary resource record set, and if the primary resource record set is unhealthy, Route 53 always responds to DNS queries with the applicable value from the secondary resource record set. This is true regardless of the health of the associated endpoint.<br>You can't create non-failover resource record sets that have the same values for the `Name` and `Type` elements as failover resource record sets.<br>For failover alias resource record sets, you must also include the `EvaluateTargetHealth` element and set the value to true.<br>For more information about configuring failover for Route 53, see the following topics in the Amazon Route 53 Developer Guide:<br>- [Route 53 Health Checks and DNS Failover](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html)<br>- [Configuring Failover in a Private Hosted Zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html) |
| `MultiValueAnswer` | boolean | no |  | Multivalue answer resource record sets only: To route traffic approximately randomly to multiple resources, such as web servers, create one multivalue answer record for each resource and specify `true` for `MultiValueAnswer`. Note the following:<br>- If you associate a health check with a multivalue answer resource record set, Amazon Route 53 responds to DNS queries with the corresponding IP address only when the health check is healthy.<br>- If you don't associate a health check with a multivalue answer record, Route 53 always considers the record to be healthy.<br>- Route 53 responds to DNS queries with up to eight healthy records; if you have eight or fewer healthy records, Route 53 responds to all DNS queries with all the healthy records.<br>- If you have more than eight healthy records, Route 53 responds to different DNS resolvers with different combinations of healthy records.<br>- When all records are unhealthy, Route 53 responds to DNS queries with up to eight unhealthy records.<br>- If a resource becomes unavailable after a resolver caches a response, client software typically tries another of the IP addresses in the response.<br>You can't create multivalue answer alias records. |
| `TTL` | long | no | range 0..2147483647 | The resource record cache time to live (TTL), in seconds. Note the following:<br>- If you're creating or updating an alias resource record set, omit `TTL`. Amazon Route 53 uses the value of `TTL` for the alias target.<br>- If you're associating this resource record set with a health check (if you're adding a `HealthCheckId` element), we recommend that you specify a `TTL` of 60 seconds or less so clients respond quickly to changes in health status.<br>- All of the resource record sets in a group of weighted resource record sets must have the same value for `TTL`.<br>- If a group of weighted resource record sets includes one or more weighted alias resource record sets for which the alias target is an ELB load balancer, we recommend that you specify a `TTL` of 60 seconds for all of the non-alias weighted resource record sets that have the same name and type. Values other than 60 seconds (the TTL for load balancers) will change the effect of the values that you specify for `Weight`. |
| `ResourceRecords` | list<[ResourceRecord](shapes-1.md#resourcerecord)> | no | length 1.. | Information about the resource records to act upon.<br>Note:<br>If you're creating an alias resource record set, omit `ResourceRecords`. |
| `AliasTarget` | [AliasTarget](shapes-1.md#aliastarget) | no |  | Alias resource record sets only: Information about the Amazon Web Services resource, such as a CloudFront distribution or an Amazon S3 bucket, that you want to route traffic to.<br>If you're creating resource records sets for a private hosted zone, note the following:<br>- You can't create an alias resource record set in a private hosted zone to route traffic to a CloudFront distribution.<br>- For information about creating failover resource record sets in a private hosted zone, see [Configuring Failover in a Private Hosted Zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html) in the Amazon Route 53 Developer Guide. |
| `HealthCheckId` | string | no | length 0..64 | If you want Amazon Route 53 to return this resource record set in response to a DNS query only when the status of a health check is healthy, include the `HealthCheckId` element and specify the ID of the applicable health check.<br>Route 53 determines whether a resource record set is healthy based on one of the following:<br>- By periodically sending a request to the endpoint that is specified in the health check<br>- By aggregating the status of a specified group of health checks (calculated health checks)<br>- By determining the current state of a CloudWatch alarm (CloudWatch metric health checks)<br>Important:<br>Route 53 doesn't check the health of the endpoint that is specified in the resource record set, for example, the endpoint specified by the IP address in the `Value` element. When you add a `HealthCheckId` element to a resource record set, Route 53 checks the health of the endpoint that you specified in the health check.<br>For more information, see the following topics in the Amazon Route 53 Developer Guide:<br>- [How Amazon Route 53 Determines Whether an Endpoint Is Healthy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html)<br>- [Route 53 Health Checks and DNS Failover](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover.html)<br>- [Configuring Failover in a Private Hosted Zone](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-private-hosted-zones.html)<br>When to Specify HealthCheckId<br>Specifying a value for `HealthCheckId` is useful only when Route 53 is choosing between two or more resource record sets to respond to a DNS query, and you want Route 53 to base the choice in part on the status of a health check. Configuring health checks makes sense only in the following configurations:<br>- Non-alias resource record sets: You're checking the health of a group of non-alias resource record sets that have the same routing policy, name, and type (such as multiple weighted records named www.example.com with a type of A) and you specify health check IDs for all the resource record sets.<br>If the health check status for a resource record set is healthy, Route 53 includes the record among the records that it responds to DNS queries with.<br>If the health check status for a resource record set is unhealthy, Route 53 stops responding to DNS queries using the value for that resource record set.<br>If the health check status for all resource record sets in the group is unhealthy, Route 53 considers all resource record sets in the group healthy and responds to DNS queries accordingly.<br>- Alias resource record sets: You specify the following settings:<br>- You set `EvaluateTargetHealth` to true for an alias resource record set in a group of resource record sets that have the same routing policy, name, and type (such as multiple weighted records named www.example.com with a type of A).<br>- You configure the alias resource record set to route traffic to a non-alias resource record set in the same hosted zone.<br>- You specify a health check ID for the non-alias resource record set.<br>If the health check status is healthy, Route 53 considers the alias resource record set to be healthy and includes the alias record among the records that it responds to DNS queries with.<br>If the health check status is unhealthy, Route 53 stops responding to DNS queries using the alias resource record set.<br>Note:<br>The alias resource record set can also route traffic to a group of non-alias resource record sets that have the same routing policy, name, and type. In that configuration, associate health checks with all of the resource record sets in the group of non-alias resource record sets.<br>Geolocation Routing<br>For geolocation resource record sets, if an endpoint is unhealthy, Route 53 looks for a resource record set for the larger, associated geographic region. For example, suppose you have resource record sets for a state in the United States, for the entire United States, for North America, and a resource record set that has `*` for `CountryCode` is `*`, which applies to all locations. If the endpoint for the state resource record set is unhealthy, Route 53 checks for healthy resource record sets in the following order until it finds a resource record set for which the endpoint is healthy:<br>- The United States<br>- North America<br>- The default resource record set<br>Specifying the Health Check Endpoint by Domain Name<br>If your health checks specify the endpoint only by domain name, we recommend that you create a separate health check for each endpoint. For example, create a health check for each `HTTP` server that is serving content for `www.example.com`. For the value of `FullyQualifiedDomainName`, specify the domain name of the server (such as `us-east-2-www.example.com`), not the name of the resource record sets (`www.example.com`).<br>Important:<br>Health check results will be unpredictable if you do the following:<br>- Create a health check that has the same value for `FullyQualifiedDomainName` as the name of a resource record set.<br>- Associate that health check with the resource record set. |
| `TrafficPolicyInstanceId` | string | no | length 1..36 | When you create a traffic policy instance, Amazon Route 53 automatically creates a resource record set. `TrafficPolicyInstanceId` is the ID of the traffic policy instance that Route 53 created this resource record set for.<br>Important:<br>To delete the resource record set that is associated with a traffic policy instance, use `DeleteTrafficPolicyInstance`. Route 53 will delete the resource record set automatically. If you delete the resource record set by using `ChangeResourceRecordSets`, Route 53 doesn't automatically delete the traffic policy instance, and you'll continue to be charged for it even though it's no longer in use. |
| `CidrRoutingConfig` | [CidrRoutingConfig](shapes-1.md#cidrroutingconfig) | no |  |  |
| `GeoProximityLocation` | [GeoProximityLocation](shapes-1.md#geoproximitylocation) | no |  | GeoproximityLocation resource record sets only: A complex type that lets you control how Route 53 responds to DNS queries based on the geographic origin of the query and your resources. |
| `AZAffinity` | [AZAffinity](shapes-1.md#azaffinity) | no |  | AZ-affinity resource record sets only: The location that this resource record set answers DNS queries from, such as an Availability Zone (AZ) or an Amazon Web Services Region. For each query, Route 53 starts with the most specific location that the query matches and falls back to a less specific location when there's no record for that location or the record is unhealthy (its health check fails or, for an alias record that has `EvaluateTargetHealth` set to `true`, its target is unhealthy). You must also specify `SetIdentifier`, and you can't specify another routing policy element, such as `Weight`, in the same resource record set.<br>For more information, see [AZ-affinity routing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy-azaffinity.html) in the Amazon Route 53 Developer Guide. |

### ResourceRecordSetChange

- Kind: structure
- One change to a resource record set in the change history of a hosted zone, with the resource record set that the change wrote or deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeId` | string | yes | length 0..32 | The ID of the change batch that contains the change. To get every change in the change batch, specify this ID in `GetHostedZoneChangeBatch`. |
| `Operation` | [ChangeHistoryOperation](shapes-1.md#changehistoryoperation) | yes |  | The Route 53 API operation that submitted the change. New values might be added, so ignore values that your code doesn't recognize. |
| `SubmittedAt` | timestamp | yes |  | The date and time, in UTC, when the change batch that contains the change was submitted. |
| `SubmittedBy` | string | no | length 1..2048 | The Amazon Resource Name of the principal that submitted the request. This element is absent when Route 53 has no principal to record for the change. |
| `RequestId` | string | no | length 1..64 | The request ID of the call that submitted the change. CloudTrail records the same value in `requestID`. This element is absent when there was no request. |
| `Action` | [ChangeAction](shapes-1.md#changeaction) | yes |  | The action in the change: `CREATE`, `DELETE`, or `UPSERT`. |
| `ResourceRecordSet` | [ResourceRecordSet](shapes-1.md#resourcerecordset) | yes |  | The resource record set that the change wrote or deleted, in the same form that `ListResourceRecordSets` returns. For example, the name is in lowercase and ends with a dot. For an `UPSERT` or a `DELETE`, the response doesn't contain the values that the resource record set had before the change. |

### ResourceRecordSetFailover

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `SECONDARY` |  |

### ResourceRecordSetProtection

- Kind: structure
- A protection for the resource record sets in a hosted zone that have the specified name and type. While the protection exists, Route 53 rejects `ChangeResourceRecordSets` requests that create, update, or delete those resource record sets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordName` | string | yes | length 0..1024 | The name of the protected resource record sets. |
| `RecordType` | [RRType](shapes-1.md#rrtype) | yes |  | The DNS record type of the protected resource record sets. |
| `Comment` | string | no | length 0..256 | The comment that was specified when the protection was created, if any. |

### ResourceRecordSetProtectionConfig

- Kind: structure
- A protection to create for the resource record sets in a hosted zone that have the specified name and type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordName` | string | yes | length 0..1024 | The name of the resource record sets to protect, for example, `www.example.com`. The name must be the name of the hosted zone or a subdomain of it. |
| `RecordType` | [RRType](shapes-1.md#rrtype) | yes |  | The DNS record type of the resource record sets to protect. You can't protect records of type `DNAME` or of the DNSSEC record types that Route 53 manages. |
| `Comment` | string | no | length 0..256 | An optional comment about the protection, for example, the reason that the resource record sets are protected. The comment can be up to 256 characters long. If you don't specify a comment, the protection doesn't have a comment. When Route 53 rejects a `ChangeResourceRecordSets` request because of this protection, the error message includes the comment, so don't include sensitive information. |

### ResourceRecordSetProtectionKey

- Kind: structure
- The name and type that identify a resource record set protection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordName` | string | yes | length 0..1024 | The name of the protected resource record sets. |
| `RecordType` | [RRType](shapes-1.md#rrtype) | yes |  | The DNS record type of the protected resource record sets. |

### ResourceRecordSetRegion

- Kind: enum

| Value | Description |
|---|---|
| `us-east-1` |  |
| `us-east-2` |  |
| `us-west-1` |  |
| `us-west-2` |  |
| `ca-central-1` |  |
| `eu-west-1` |  |
| `eu-west-2` |  |
| `eu-west-3` |  |
| `eu-central-1` |  |
| `eu-central-2` |  |
| `ap-southeast-1` |  |
| `ap-southeast-2` |  |
| `ap-southeast-3` |  |
| `ap-northeast-1` |  |
| `ap-northeast-2` |  |
| `ap-northeast-3` |  |
| `eu-north-1` |  |
| `sa-east-1` |  |
| `cn-north-1` |  |
| `cn-northwest-1` |  |
| `ap-east-1` |  |
| `me-south-1` |  |
| `me-central-1` |  |
| `ap-south-1` |  |
| `ap-south-2` |  |
| `af-south-1` |  |
| `eu-south-1` |  |
| `eu-south-2` |  |
| `ap-southeast-4` |  |
| `il-central-1` |  |
| `ca-west-1` |  |
| `ap-southeast-5` |  |
| `mx-central-1` |  |
| `ap-southeast-7` |  |
| `us-gov-east-1` |  |
| `us-gov-west-1` |  |
| `ap-east-2` |  |
| `ap-southeast-6` |  |
| `eusc-de-east-1` |  |
| `sa-west-1` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the data type `HealthCheckInUse` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).

## Related

- [README](README.md)

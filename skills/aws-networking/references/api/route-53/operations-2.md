---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json
---

# Amazon Route 53 operations (route-53) (part 2/2)

## Signature / Usage

Operations of `route-53` (sdkId `Route 53`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetDNSSEC`

- Returns information about DNSSEC for a specific hosted zone, including the key-signing keys (KSKs) in the hosted zone.
- HTTP: `GET /2013-04-01/hostedzone/{HostedZoneId}/dnssec` (success 200)
- CLI: `aws route53 get-dnssec`
- boto3: `get_dnssec` (client `route53`)
- IAM actions: `route53:GetDNSSEC`

Request (`GetDNSSECRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | A unique string used to identify a hosted zone. |

Response (`GetDNSSECResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DNSSECStatus](shapes-1.md#dnssecstatus) | body |  | A string representing the status of DNSSEC. |
| `KeySigningKeys` | list<[KeySigningKey](shapes-1.md#keysigningkey)> | body |  | The key-signing keys (KSKs) in your account. |

Errors: [`InvalidArgument`](shapes-1.md#invalidargument), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `GetGeoLocation`

- Gets information about whether a specified geographic location is supported for Amazon Route 53 geolocation resource record sets.<br>Route 53 does not perform authorization for this API because it retrieves information that is already available to the public.<br>Use the following syntax to determine whether a continent is supported for geolocation:<br>`GET /2013-04-01/geolocation?continentcode=two-letter abbreviation for a continent`<br>Use the following syntax to determine whether a country is supported for geolocation:<br>`GET /2013-04-01/geolocation?countrycode=two-character country code`<br>Use the following syntax to determine whether a subdivision of a country is supported for geolocation:<br>`GET /2013-04-01/geolocation?countrycode=two-character country code&subdivisioncode=subdivision code`
- HTTP: `GET /2013-04-01/geolocation` (success 200)
- CLI: `aws route53 get-geo-location`
- boto3: `get_geo_location` (client `route53`)
- IAM actions: `route53:GetGeoLocation`

Request (`GetGeoLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ContinentCode` | string | query `continentcode` | no | length 2..2 | For geolocation resource record sets, a two-letter abbreviation that identifies a continent. Amazon Route 53 supports the following continent codes:<br>- AF: Africa<br>- AN: Antarctica<br>- AS: Asia<br>- EU: Europe<br>- OC: Oceania<br>- NA: North America<br>- SA: South America |
| `CountryCode` | string | query `countrycode` | no | length 1..2 | Amazon Route 53 uses the two-letter country codes that are specified in [ISO standard 3166-1 alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2).<br>Route 53 also supports the country code UA for Ukraine. |
| `SubdivisionCode` | string | query `subdivisioncode` | no | length 1..3 | The code for the subdivision, such as a particular state within the United States. For a list of US state abbreviations, see [Appendix B: Two–Letter State and Possession Abbreviations](https://pe.usps.com/text/pub28/28apb.htm) on the United States Postal Service website. For a list of all supported subdivision codes, use the [ListGeoLocations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListGeoLocations.html) API. |

Response (`GetGeoLocationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GeoLocationDetails` | [GeoLocationDetails](shapes-1.md#geolocationdetails) | body |  | A complex type that contains the codes and full continent, country, and subdivision names for the specified geolocation code. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchGeoLocation`](shapes-1.md#nosuchgeolocation)

### `GetHealthCheck`

- Gets information about a specified health check.
- HTTP: `GET /2013-04-01/healthcheck/{HealthCheckId}` (success 200)
- CLI: `aws route53 get-health-check`
- boto3: `get_health_check` (client `route53`)
- IAM actions: `route53:GetHealthCheck`

Request (`GetHealthCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckId` | string | uri | yes | length 0..64 | The identifier that Amazon Route 53 assigned to the health check when you created it. When you add or update a resource record set, you use this value to specify which health check to use. The value can be up to 64 characters long. |

Response (`GetHealthCheckResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheck` | [HealthCheck](shapes-2.md#healthcheck) | body |  | A complex type that contains information about one health check that is associated with the current Amazon Web Services account. |

Errors: [`IncompatibleVersion`](shapes-1.md#incompatibleversion), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck)

### `GetHealthCheckCount`

- Retrieves the number of health checks that are associated with the current Amazon Web Services account.
- HTTP: `GET /2013-04-01/healthcheckcount` (success 200)
- CLI: `aws route53 get-health-check-count`
- boto3: `get_health_check_count` (client `route53`)
- IAM actions: `route53:GetHealthCheckCount`

Request (`GetHealthCheckCountRequest`):

(no members)

Response (`GetHealthCheckCountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckCount` | long | body |  | The number of health checks associated with the current Amazon Web Services account. |

### `GetHealthCheckLastFailureReason`

- Gets the reason that a specified health check failed most recently.
- HTTP: `GET /2013-04-01/healthcheck/{HealthCheckId}/lastfailurereason` (success 200)
- CLI: `aws route53 get-health-check-last-failure-reason`
- boto3: `get_health_check_last_failure_reason` (client `route53`)
- IAM actions: `route53:GetHealthCheckLastFailureReason`

Request (`GetHealthCheckLastFailureReasonRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckId` | string | uri | yes | length 0..64 | The ID for the health check for which you want the last failure reason. When you created the health check, `CreateHealthCheck` returned the ID in the response, in the `HealthCheckId` element.<br>Note:<br>If you want to get the last failure reason for a calculated health check, you must use the Amazon Route 53 console or the CloudWatch console. You can't use `GetHealthCheckLastFailureReason` for a calculated health check. |

Response (`GetHealthCheckLastFailureReasonResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckObservations` | list<[HealthCheckObservation](shapes-2.md#healthcheckobservation)> | body |  | A list that contains one `Observation` element for each Amazon Route 53 health checker that is reporting a last failure reason. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck)

### `GetHealthCheckSource`

- Gets information about a specified health check source, including its status and the virtual private cloud (VPC), subnets, and security groups that it uses.
- HTTP: `GET /2013-04-01/healthchecksource/{HealthCheckSourceId}` (success 200)
- CLI: `aws route53 get-health-check-source`
- boto3: `get_health_check_source` (client `route53`)
- IAM actions: `route53:GetHealthCheckSource`

Request (`GetHealthCheckSourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckSourceId` | string | uri | yes | length 1..64 | The ID of the health check source that you want to get information about. |

Response (`GetHealthCheckSourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckSource` | [HealthCheckSource](shapes-2.md#healthchecksource) | body |  | A complex type that contains information about the specified health check source. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheckSource`](shapes-1.md#nosuchhealthchecksource)

### `GetHealthCheckStatus`

- Gets status of a specified health check.<br>Important:<br>This API is intended for use during development to diagnose behavior. It doesn’t support production use-cases with high query rates that require immediate and actionable responses.
- HTTP: `GET /2013-04-01/healthcheck/{HealthCheckId}/status` (success 200)
- CLI: `aws route53 get-health-check-status`
- boto3: `get_health_check_status` (client `route53`)
- IAM actions: `route53:GetHealthCheckStatus`

Request (`GetHealthCheckStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckId` | string | uri | yes | length 0..64 | The ID for the health check that you want the current status for. When you created the health check, `CreateHealthCheck` returned the ID in the response, in the `HealthCheckId` element.<br>Note:<br>If you want to check the status of a calculated health check, you must use the Amazon Route 53 console or the CloudWatch console. You can't use `GetHealthCheckStatus` to get the status of a calculated health check. |

Response (`GetHealthCheckStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckObservations` | list<[HealthCheckObservation](shapes-2.md#healthcheckobservation)> | body |  | A list that contains one `HealthCheckObservation` element for each Amazon Route 53 health checker that is reporting a status about the health check endpoint. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck)

### `GetHostedZone`

- Gets information about a specified hosted zone including the four name servers assigned to the hosted zone.<br> returns the VPCs associated with the specified hosted zone and does not reflect the VPC associations by Route 53 Profiles. To get the associations to a Profile, call the [ListProfileAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53profiles_ListProfileAssociations.html) API.
- HTTP: `GET /2013-04-01/hostedzone/{Id}` (success 200)
- CLI: `aws route53 get-hosted-zone`
- boto3: `get_hosted_zone` (client `route53`)
- IAM actions: `route53:GetHostedZone`

Request (`GetHostedZoneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 0..32 | The ID of the hosted zone that you want to get information about. |

Response (`GetHostedZoneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZone` | [HostedZone](shapes-1.md#hostedzone) | body |  | A complex type that contains general information about the specified hosted zone. |
| `DelegationSet` | [DelegationSet](shapes-1.md#delegationset) | body |  | A complex type that lists the Amazon Route 53 name servers for the specified hosted zone. |
| `VPCs` | list<[VPC](shapes-2.md#vpc)> | body | length 1.. | A complex type that contains information about the VPCs that are associated with the specified hosted zone. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

Example from the model (`smithy.api#examples` of `GetHostedZone`, lines 8250-8275 of the model file, verbatim): To get information about a hosted zone

```json
          {
            "title": "To get information about a hosted zone",
            "documentation": "The following example gets information about the Z3M3LMPEXAMPLE hosted zone.",
            "input": {
              "Id": "Z3M3LMPEXAMPLE"
            },
            "output": {
              "HostedZone": {
                "ResourceRecordSetCount": 8,
                "CallerReference": "C741617D-04E4-F8DE-B9D7-0D150FC61C2E",
                "Config": {
                  "PrivateZone": false
                },
                "Id": "/hostedzone/Z3M3LMPEXAMPLE",
                "Name": "myawsbucket.com."
              },
              "DelegationSet": {
                "NameServers": [
                  "ns-2048.awsdns-64.com",
                  "ns-2049.awsdns-65.net",
                  "ns-2050.awsdns-66.org",
                  "ns-2051.awsdns-67.co.uk"
                ]
              }
            }
          }
```

### `GetHostedZoneChangeBatch`

- Returns one change batch from the change history of a hosted zone, including every change in the batch. Each resource record set is in the same form that `ListResourceRecordSets` returns. For example, the name is in lowercase and ends with a dot. For an `UPSERT` or a `DELETE`, the response doesn't contain the values that the resource record set had before the change.<br>If the change batch isn't in the hosted zone's retained change history, for example because it's in another hosted zone, it expired, or it's from before `RetentionStartsAt`, Route 53 returns a `NoSuchChange` error. If Change History isn't turned on for the hosted zone, Route 53 returns a `FeatureNotEnabled` error.
- HTTP: `GET /2013-04-01/hostedzone/{HostedZoneId}/changebatches/{ChangeId}` (success 200)
- CLI: `aws route53 get-hosted-zone-change-batch`
- boto3: `get_hosted_zone_change_batch` (client `route53`)
- IAM actions: `route53:GetHostedZoneChangeBatch`, `route53:ListResourceRecordSets`

Request (`GetHostedZoneChangeBatchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that contains the change batch. |
| `ChangeId` | string | uri | yes | length 0..32 | The ID of the change batch that you want to get. This is the ID that `ChangeResourceRecordSets` returns in `ChangeInfo/Id`. You can specify the ID with or without the `/change/` prefix. |

Response (`GetHostedZoneChangeBatchResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeBatchSummary` | [ChangeBatchSummary](shapes-1.md#changebatchsummary) | body |  | A summary of the change batch, including who submitted it and when. |
| `ChangeBatch` | [ChangeBatch](shapes-1.md#changebatch) | body |  | The changes in the change batch. Each resource record set is in the same form that `ListResourceRecordSets` returns. For example, the name is in lowercase and ends with a dot. |

Errors: [`FeatureNotEnabled`](shapes-1.md#featurenotenabled), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchChange`](shapes-1.md#nosuchchange), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `GetHostedZoneCount`

- Retrieves the number of hosted zones that are associated with the current Amazon Web Services account.
- HTTP: `GET /2013-04-01/hostedzonecount` (success 200)
- CLI: `aws route53 get-hosted-zone-count`
- boto3: `get_hosted_zone_count` (client `route53`)
- IAM actions: `route53:GetHostedZoneCount`

Request (`GetHostedZoneCountRequest`):

(no members)

Response (`GetHostedZoneCountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZoneCount` | long | body |  | The total number of public and private hosted zones that are associated with the current Amazon Web Services account. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `GetHostedZoneLimit`

- Gets the specified limit for a specified hosted zone, for example, the maximum number of records that you can create in the hosted zone.<br>For the default limit, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide. To request a higher limit, [open a case](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-route53).
- HTTP: `GET /2013-04-01/hostedzonelimit/{HostedZoneId}/{Type}` (success 200)
- CLI: `aws route53 get-hosted-zone-limit`
- boto3: `get_hosted_zone_limit` (client `route53`)
- IAM actions: `route53:GetHostedZoneLimit`

Request (`GetHostedZoneLimitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Type` | [HostedZoneLimitType](shapes-1.md#hostedzonelimittype) | uri | yes |  | The limit that you want to get. Valid values include the following:<br>- MAX_RRSETS_BY_ZONE: The maximum number of records that you can create in the specified hosted zone.<br>- MAX_VPCS_ASSOCIATED_BY_ZONE: The maximum number of Amazon VPCs that you can associate with the specified private hosted zone. |
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that you want to get a limit for. |

Response (`GetHostedZoneLimitResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Limit` | [HostedZoneLimit](shapes-1.md#hostedzonelimit) | body |  | The current setting for the specified limit. For example, if you specified `MAX_RRSETS_BY_ZONE` for the value of `Type` in the request, the value of `Limit` is the maximum number of records that you can create in the specified hosted zone. |
| `Count` | long | body | range 0..; model default `0` | The current number of entities that you have created of the specified type. For example, if you specified `MAX_RRSETS_BY_ZONE` for the value of `Type` in the request, the value of `Count` is the current number of records that you have created in the specified hosted zone. |

Errors: [`HostedZoneNotPrivate`](shapes-1.md#hostedzonenotprivate), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `GetQueryLoggingConfig`

- Gets information about a specified configuration for DNS query logging.<br>For more information about DNS query logs, see [CreateQueryLoggingConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateQueryLoggingConfig.html) and [Logging DNS Queries](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html).
- HTTP: `GET /2013-04-01/queryloggingconfig/{Id}` (success 200)
- CLI: `aws route53 get-query-logging-config`
- boto3: `get_query_logging_config` (client `route53`)
- IAM actions: `route53:GetQueryLoggingConfig`

Request (`GetQueryLoggingConfigRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the configuration for DNS query logging that you want to get information about. |

Response (`GetQueryLoggingConfigResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryLoggingConfig` | [QueryLoggingConfig](shapes-1.md#queryloggingconfig) | body |  | A complex type that contains information about the query logging configuration that you specified in a [GetQueryLoggingConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GetQueryLoggingConfig.html) request. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchQueryLoggingConfig`](shapes-1.md#nosuchqueryloggingconfig)

### `GetReusableDelegationSet`

- Retrieves information about a specified reusable delegation set, including the four name servers that are assigned to the delegation set.
- HTTP: `GET /2013-04-01/delegationset/{Id}` (success 200)
- CLI: `aws route53 get-reusable-delegation-set`
- boto3: `get_reusable_delegation_set` (client `route53`)
- IAM actions: `route53:GetReusableDelegationSet`

Request (`GetReusableDelegationSetRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 0..32 | The ID of the reusable delegation set that you want to get a list of name servers for. |

Response (`GetReusableDelegationSetResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DelegationSet` | [DelegationSet](shapes-1.md#delegationset) | body |  | A complex type that contains information about the reusable delegation set. |

Errors: [`DelegationSetNotReusable`](shapes-1.md#delegationsetnotreusable), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchDelegationSet`](shapes-1.md#nosuchdelegationset)

### `GetReusableDelegationSetLimit`

- Gets the maximum number of hosted zones that you can associate with the specified reusable delegation set.<br>For the default limit, see [Limits](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DNSLimitations.html) in the Amazon Route 53 Developer Guide. To request a higher limit, [open a case](https://console.aws.amazon.com/support/home#/case/create?issueType=service-limit-increase&limitType=service-code-route53).
- HTTP: `GET /2013-04-01/reusabledelegationsetlimit/{DelegationSetId}/{Type}` (success 200)
- CLI: `aws route53 get-reusable-delegation-set-limit`
- boto3: `get_reusable_delegation_set_limit` (client `route53`)
- IAM actions: `route53:GetReusableDelegationSetLimit`

Request (`GetReusableDelegationSetLimitRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Type` | [ReusableDelegationSetLimitType](shapes-2.md#reusabledelegationsetlimittype) | uri | yes |  | Specify `MAX_ZONES_BY_REUSABLE_DELEGATION_SET` to get the maximum number of hosted zones that you can associate with the specified reusable delegation set. |
| `DelegationSetId` | string | uri | yes | length 0..32 | The ID of the delegation set that you want to get the limit for. |

Response (`GetReusableDelegationSetLimitResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Limit` | [ReusableDelegationSetLimit](shapes-2.md#reusabledelegationsetlimit) | body |  | The current setting for the limit on hosted zones that you can associate with the specified reusable delegation set. |
| `Count` | long | body | range 0..; model default `0` | The current number of hosted zones that you can associate with the specified reusable delegation set. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchDelegationSet`](shapes-1.md#nosuchdelegationset)

### `GetTrafficPolicy`

- Gets information about a specific traffic policy version.<br>For information about how of deleting a traffic policy affects the response from `GetTrafficPolicy`, see [DeleteTrafficPolicy](https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeleteTrafficPolicy.html).
- HTTP: `GET /2013-04-01/trafficpolicy/{Id}/{Version}` (success 200)
- CLI: `aws route53 get-traffic-policy`
- boto3: `get_traffic_policy` (client `route53`)
- IAM actions: `route53:GetTrafficPolicy`

Request (`GetTrafficPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the traffic policy that you want to get information about. |
| `Version` | integer | uri | yes | range 1..1000 | The version number of the traffic policy that you want to get information about. |

Response (`GetTrafficPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicy` | [TrafficPolicy](shapes-2.md#trafficpolicy) | body |  | A complex type that contains settings for the specified traffic policy. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy)

### `GetTrafficPolicyInstance`

- Gets information about a specified traffic policy instance.<br>Note:<br>Use `GetTrafficPolicyInstance` with the `id` of new traffic policy instance to confirm that the `CreateTrafficPolicyInstance` or an `UpdateTrafficPolicyInstance` request completed successfully. For more information, see the `State` response element.<br>Note:<br>In the Route 53 console, traffic policy instances are known as policy records.
- HTTP: `GET /2013-04-01/trafficpolicyinstance/{Id}` (success 200)
- CLI: `aws route53 get-traffic-policy-instance`
- boto3: `get_traffic_policy_instance` (client `route53`)
- IAM actions: `route53:GetTrafficPolicyInstance`

Request (`GetTrafficPolicyInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the traffic policy instance that you want to get information about. |

Response (`GetTrafficPolicyInstanceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyInstance` | [TrafficPolicyInstance](shapes-2.md#trafficpolicyinstance) | body |  | A complex type that contains settings for the traffic policy instance. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicyInstance`](shapes-1.md#nosuchtrafficpolicyinstance)

### `GetTrafficPolicyInstanceCount`

- Gets the number of traffic policy instances that are associated with the current Amazon Web Services account.
- HTTP: `GET /2013-04-01/trafficpolicyinstancecount` (success 200)
- CLI: `aws route53 get-traffic-policy-instance-count`
- boto3: `get_traffic_policy_instance_count` (client `route53`)
- IAM actions: `route53:GetTrafficPolicyInstanceCount`

Request (`GetTrafficPolicyInstanceCountRequest`):

(no members)

Response (`GetTrafficPolicyInstanceCountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyInstanceCount` | integer | body |  | The number of traffic policy instances that are associated with the current Amazon Web Services account. |

### `ListCidrBlocks`

- Returns a paginated list of location objects and their CIDR blocks.
- HTTP: `GET /2013-04-01/cidrcollection/{CollectionId}/cidrblocks` (success 200)
- CLI: `aws route53 list-cidr-blocks`
- boto3: `list_cidr_blocks` (client `route53`)
- IAM actions: `route53:ListCidrBlocks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CidrBlocks`, pageSize `MaxResults`

Request (`ListCidrBlocksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CollectionId` | string | uri | yes | pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The UUID of the CIDR collection. |
| `LocationName` | string | query `location` | no | length 1..16; pattern `^[0-9A-Za-z_\-]+$` | The name of the CIDR collection location. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | An opaque pagination token to indicate where the service is to begin enumerating results. |
| `MaxResults` | integer | query `maxresults` | no |  | Maximum number of results you want returned. |

Response (`ListCidrBlocksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..1024 | An opaque pagination token to indicate where the service is to begin enumerating results.<br>If no value is provided, the listing of results starts from the beginning. |
| `CidrBlocks` | list<[CidrBlockSummary](shapes-1.md#cidrblocksummary)> | body |  | A complex type that contains information about the CIDR blocks. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchCidrCollectionException`](shapes-1.md#nosuchcidrcollectionexception), [`NoSuchCidrLocationException`](shapes-1.md#nosuchcidrlocationexception)

### `ListCidrCollections`

- Returns a paginated list of CIDR collections in the Amazon Web Services account (metadata only).
- HTTP: `GET /2013-04-01/cidrcollection` (success 200)
- CLI: `aws route53 list-cidr-collections`
- boto3: `list_cidr_collections` (client `route53`)
- IAM actions: `route53:ListCidrCollections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CidrCollections`, pageSize `MaxResults`

Request (`ListCidrCollectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | An opaque pagination token to indicate where the service is to begin enumerating results.<br>If no value is provided, the listing of results starts from the beginning. |
| `MaxResults` | integer | query `maxresults` | no |  | The maximum number of CIDR collections to return in the response. |

Response (`ListCidrCollectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..1024 | An opaque pagination token to indicate where the service is to begin enumerating results.<br>If no value is provided, the listing of results starts from the beginning. |
| `CidrCollections` | list<[CollectionSummary](shapes-1.md#collectionsummary)> | body |  | A complex type with information about the CIDR collection. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListCidrLocations`

- Returns a paginated list of CIDR locations for the given collection (metadata only, does not include CIDR blocks).
- HTTP: `GET /2013-04-01/cidrcollection/{CollectionId}` (success 200)
- CLI: `aws route53 list-cidr-locations`
- boto3: `list_cidr_locations` (client `route53`)
- IAM actions: `route53:ListCidrLocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CidrLocations`, pageSize `MaxResults`

Request (`ListCidrLocationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CollectionId` | string | uri | yes | pattern `^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$` | The CIDR collection ID. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | An opaque pagination token to indicate where the service is to begin enumerating results.<br>If no value is provided, the listing of results starts from the beginning. |
| `MaxResults` | integer | query `maxresults` | no |  | The maximum number of CIDR collection locations to return in the response. |

Response (`ListCidrLocationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body | length 0..1024 | An opaque pagination token to indicate where the service is to begin enumerating results.<br>If no value is provided, the listing of results starts from the beginning. |
| `CidrLocations` | list<[LocationSummary](shapes-1.md#locationsummary)> | body |  | A complex type that contains information about the list of CIDR locations. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchCidrCollectionException`](shapes-1.md#nosuchcidrcollectionexception)

### `ListGeoLocations`

- Retrieves a list of supported geographic locations.<br>Countries are listed first, and continents are listed last. If Amazon Route 53 supports subdivisions for a country (for example, states or provinces), the subdivisions for that country are listed in alphabetical order immediately after the corresponding country.<br>Route 53 does not perform authorization for this API because it retrieves information that is already available to the public.<br>For a list of supported geolocation codes, see the [GeoLocation](https://docs.aws.amazon.com/Route53/latest/APIReference/API_GeoLocation.html) data type.
- HTTP: `GET /2013-04-01/geolocations` (success 200)
- CLI: `aws route53 list-geo-locations`
- boto3: `list_geo_locations` (client `route53`)
- IAM actions: `route53:ListGeoLocations`

Request (`ListGeoLocationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StartContinentCode` | string | query `startcontinentcode` | no | length 2..2 | The code for the continent with which you want to start listing locations that Amazon Route 53 supports for geolocation. If Route 53 has already returned a page or more of results, if `IsTruncated` is true, and if `NextContinentCode` from the previous response has a value, enter that value in `startcontinentcode` to return the next page of results.<br>Include `startcontinentcode` only if you want to list continents. Don't include `startcontinentcode` when you're listing countries or countries with their subdivisions. |
| `StartCountryCode` | string | query `startcountrycode` | no | length 1..2 | The code for the country with which you want to start listing locations that Amazon Route 53 supports for geolocation. If Route 53 has already returned a page or more of results, if `IsTruncated` is `true`, and if `NextCountryCode` from the previous response has a value, enter that value in `startcountrycode` to return the next page of results. |
| `StartSubdivisionCode` | string | query `startsubdivisioncode` | no | length 1..3 | The code for the state of the United States with which you want to start listing locations that Amazon Route 53 supports for geolocation. If Route 53 has already returned a page or more of results, if `IsTruncated` is `true`, and if `NextSubdivisionCode` from the previous response has a value, enter that value in `startsubdivisioncode` to return the next page of results.<br>To list subdivisions (U.S. states), you must include both `startcountrycode` and `startsubdivisioncode`. |
| `MaxItems` | integer | query `maxitems` | no |  | (Optional) The maximum number of geolocations to be included in the response body for this request. If more than `maxitems` geolocations remain to be listed, then the value of the `IsTruncated` element in the response is `true`. |

Response (`ListGeoLocationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GeoLocationDetailsList` | list<[GeoLocationDetails](shapes-1.md#geolocationdetails)> | body |  | A complex type that contains one `GeoLocationDetails` element for each location that Amazon Route 53 supports for geolocation. |
| `IsTruncated` | boolean | body | model default `false` | A value that indicates whether more locations remain to be listed after the last location in this response. If so, the value of `IsTruncated` is `true`. To get more values, submit another request and include the values of `NextContinentCode`, `NextCountryCode`, and `NextSubdivisionCode` in the `startcontinentcode`, `startcountrycode`, and `startsubdivisioncode`, as applicable. |
| `NextContinentCode` | string | body | length 2..2 | If `IsTruncated` is `true`, you can make a follow-up request to display more locations. Enter the value of `NextContinentCode` in the `startcontinentcode` parameter in another `ListGeoLocations` request. |
| `NextCountryCode` | string | body | length 1..2 | If `IsTruncated` is `true`, you can make a follow-up request to display more locations. Enter the value of `NextCountryCode` in the `startcountrycode` parameter in another `ListGeoLocations` request. |
| `NextSubdivisionCode` | string | body | length 1..3 | If `IsTruncated` is `true`, you can make a follow-up request to display more locations. Enter the value of `NextSubdivisionCode` in the `startsubdivisioncode` parameter in another `ListGeoLocations` request. |
| `MaxItems` | integer | body |  | The value that you specified for `MaxItems` in the request. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListHealthCheckSources`

- Retrieves a list of the health check sources that are associated with the current Amazon Web Services account.<br>Results are paginated. To get more results, specify the `NextToken` value from the previous response for `NextToken`.
- HTTP: `GET /2013-04-01/healthchecksource` (success 200)
- CLI: `aws route53 list-health-check-sources`
- boto3: `list_health_check_sources` (client `route53`)
- IAM actions: `route53:ListHealthCheckSources`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HealthCheckSources`, pageSize `MaxResults`

Request (`ListHealthCheckSourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `nexttoken` | no | length 0..64 | The `NextToken` value from the previous response, if it included one. Specify it to get the next group of health check sources. |
| `MaxResults` | integer | query `maxresults` | no |  | The maximum number of health check sources that you want `ListHealthCheckSources` to return. Route 53 returns a maximum of 100 health check sources. If you specify a value greater than 100, Route 53 returns only the first 100. |

Response (`ListHealthCheckSourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheckSources` | list<[HealthCheckSource](shapes-2.md#healthchecksource)> | body |  | A complex type that contains one `HealthCheckSource` element for each health check source that is associated with the current Amazon Web Services account. |
| `NextToken` | string | body | length 0..64 | A pagination token. If there are more health check sources to list, specify this value for `NextToken` in the next request. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListHealthChecks`

- Retrieve a list of the health checks that are associated with the current Amazon Web Services account.
- HTTP: `GET /2013-04-01/healthcheck` (success 200)
- CLI: `aws route53 list-health-checks`
- boto3: `list_health_checks` (client `route53`)
- IAM actions: `route53:ListHealthChecks`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `HealthChecks`, pageSize `MaxItems`

Request (`ListHealthChecksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `marker` | no | length 0..64 | If the value of `IsTruncated` in the previous response was `true`, you have more health checks. To get another group, submit another `ListHealthChecks` request.<br>For the value of `marker`, specify the value of `NextMarker` from the previous response, which is the ID of the first health check that Amazon Route 53 will return if you submit another request.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more health checks to get. |
| `MaxItems` | integer | query `maxitems` | no |  | The maximum number of health checks that you want `ListHealthChecks` to return in response to the current request. Amazon Route 53 returns a maximum of 1000 items. If you set `MaxItems` to a value greater than 1000, Route 53 returns only the first 1000 health checks. |

Response (`ListHealthChecksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthChecks` | list<[HealthCheck](shapes-2.md#healthcheck)> | body |  | A complex type that contains one `HealthCheck` element for each health check that is associated with the current Amazon Web Services account. |
| `Marker` | string | body | length 0..64 | For the second and subsequent calls to `ListHealthChecks`, `Marker` is the value that you specified for the `marker` parameter in the previous request. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more health checks to be listed. If the response was truncated, you can get the next group of health checks by submitting another `ListHealthChecks` request and specifying the value of `NextMarker` in the `marker` parameter. |
| `NextMarker` | string | body | length 0..64 | If `IsTruncated` is `true`, the value of `NextMarker` identifies the first health check that Amazon Route 53 returns if you submit another `ListHealthChecks` request and specify the value of `NextMarker` in the `marker` parameter. |
| `MaxItems` | integer | body |  | The value that you specified for the `maxitems` parameter in the call to `ListHealthChecks` that produced the current response. |

Errors: [`IncompatibleVersion`](shapes-1.md#incompatibleversion), [`InvalidInput`](shapes-1.md#invalidinput)

### `ListHealthChecksBySource`

- Retrieves a list of the health checks that use a specified health check source.<br>Results are paginated. If `IsTruncated` is `true`, specify the `NextMarker` value for `marker` to get more results.
- HTTP: `GET /2013-04-01/healthchecks/source/{HealthCheckSourceId}` (success 200)
- CLI: `aws route53 list-health-checks-by-source`
- boto3: `list_health_checks_by_source` (client `route53`)
- IAM actions: `route53:ListHealthChecksBySource`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `HealthChecks`, pageSize `MaxItems`

Request (`ListHealthChecksBySourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckSourceId` | string | uri | yes | length 1..64 | The ID of the health check source whose health checks you want to list. |
| `Marker` | string | query `marker` | no | length 0..64 | The `NextMarker` value from the previous response, if the value of `IsTruncated` was `true`. Specify it to get the next group of health checks. If `IsTruncated` was `false`, there are no more health checks to get. |
| `MaxItems` | integer | query `maxitems` | no |  | The maximum number of health checks that you want `ListHealthChecksBySource` to return. Route 53 returns a maximum of 1000 health checks. If you specify a value greater than 1000, Route 53 returns only the first 1000. |

Response (`ListHealthChecksBySourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthChecks` | list<[HealthCheck](shapes-2.md#healthcheck)> | body |  | A complex type that contains one `HealthCheck` element for each health check that uses the specified health check source. |
| `Marker` | string | body | length 0..64 | The value that you specified for the `marker` parameter in the call to `ListHealthChecksBySource` that produced the current response. This value is present for the second and subsequent calls to `ListHealthChecksBySource`. |
| `IsTruncated` | boolean | body | model default `false` | Specifies whether there are more health checks to list. If the value is `true`, specify the `NextMarker` value for `marker` to get the next group of health checks. |
| `NextMarker` | string | body | length 0..64 | The identifier of the first health check in the next group of health checks. If `IsTruncated` is `true`, specify this value in the `marker` parameter of another `ListHealthChecksBySource` request. |
| `MaxItems` | integer | body |  | The value that you specified for the `maxitems` parameter in the call to `ListHealthChecksBySource` that produced the current response. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheckSource`](shapes-1.md#nosuchhealthchecksource)

### `ListHostedZoneChangeBatches`

- Lists the change batches in an Amazon Route 53 hosted zone. For each change batch, the response contains its change ID, the operation that submitted it, and when and by whom it was submitted. It also contains the request ID, the comment if there is one, and the number of changes. Use this list to review who changed the hosted zone and when.<br>Each change batch records one `ChangeResourceRecordSets` or `CreateHostedZone` request. A `CreateHostedZone` change batch has a `ChangeCount` of 0.<br>You can read a change batch for 365 days after it was submitted, but not from before the `RetentionStartsAt` time that `GetHostedZone` returns in `Features/ChangeHistory`. If Change History isn't turned on for the hosted zone, Route 53 returns a `FeatureNotEnabled` error.<br>Results are paginated. To get the next page, use the `NextToken` value from the response. To get the changes in a change batch, use `GetHostedZoneChangeBatch`.
- HTTP: `GET /2013-04-01/hostedzone/{HostedZoneId}/changebatches` (success 200)
- CLI: `aws route53 list-hosted-zone-change-batches`
- boto3: `list_hosted_zone_change_batches` (client `route53`)
- IAM actions: `route53:ListHostedZoneChangeBatches`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ChangeBatchSummaries`, pageSize `MaxResults`

Request (`ListHostedZoneChangeBatchesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that you want to list change batches for. |
| `SubmittedAfter` | string | query `submittedafter` | no | length 0..35; pattern `^[0-9]{4}-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([01][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]{1,9})?(Z\|[+-]([01][0-9]\|2[0-3]):[0-5][0-9])$` | The start of the time range, in ISO 8601 format with a UTC offset, for example `2026-12-01T00:00:00Z` or `2026-12-01T05:30:00.123+05:30`. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range includes `SubmittedAfter`.<br>If you don't specify a value, the range starts at `RetentionStartsAt`. If you specify a value that's earlier than `RetentionStartsAt`, Route 53 returns an `InvalidInput` error that includes the earliest time that you can specify.<br>Because submit times can be slightly out of order, a returned `SubmittedAt` can fall just outside the range that you requested. |
| `SubmittedBefore` | string | query `submittedbefore` | no | length 0..35; pattern `^[0-9]{4}-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([01][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]{1,9})?(Z\|[+-]([01][0-9]\|2[0-3]):[0-5][0-9])$` | The end of the time range, in ISO 8601 format with a UTC offset, for example `2026-12-02T00:00:00Z` or `2026-12-02T05:30:00.123+05:30`. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range excludes `SubmittedBefore`. The value must be at least one millisecond later than `SubmittedAfter`, or later than `RetentionStartsAt` if you omit `SubmittedAfter`.<br>If the range ends within a few seconds of the current time, a later request for the same range might return more change batches. |
| `StartAfterChangeId` | string | query `startafterchangeid` | no | length 0..32 | Returns the change batches after the specified change batch, not including it. Use this to read new change batches since the last change batch that you processed.<br>If you specify `StartAfterChangeId`, you must also specify `SortOrder` `ASCENDING`, and you can't specify `SubmittedAfter` or `SubmittedBefore`. If the change batch has expired, is from before `RetentionStartsAt`, or isn't in the hosted zone, Route 53 returns an `InvalidInput` error. |
| `SortOrder` | [ChangeHistorySortOrder](shapes-1.md#changehistorysortorder) | query `sortorder` | no |  | The order in which you want Route 53 to return change batches. Valid values:<br>- `DESCENDING` – Newest first. This is the default.<br>- `ASCENDING` – Oldest first. |
| `MaxResults` | integer | query `maxresults` | no |  | The maximum number of change batches that you want Route 53 to return in this response. Specify a value from 1 to 1,000. If you don't specify a value, Route 53 returns up to 100 change batches. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | If the response to a previous `ListHostedZoneChangeBatches` request included a `NextToken` element, specify that value here to get the next page of results. If the previous request included any of the following parameters, include them with exactly the same values: `SubmittedAfter`, `SubmittedBefore`, `SortOrder`, and `StartAfterChangeId`. If you don't, Route 53 returns an `InvalidInput` error. If you don't specify `NextToken`, Route 53 returns the first page of results.<br>A `NextToken` expires 24 hours after Route 53 returns it, and you can use it only with the hosted zone that it was returned for. |

Response (`ListHostedZoneChangeBatchesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ChangeBatchSummaries` | list<[ChangeBatchSummary](shapes-1.md#changebatchsummary)> | body |  | A summary of each change batch on this page of results. The list is empty if there are no change batches in the range that you specified. |
| `NextToken` | string | body | length 0..1024 | If there might be more change batches to list, a token that you can specify in the `NextToken` parameter of another request to get the next page of results. If there are no more change batches to list, the response doesn't include `NextToken`. |

Errors: [`FeatureNotEnabled`](shapes-1.md#featurenotenabled), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `ListHostedZones`

- Retrieves a list of the public and private hosted zones that are associated with the current Amazon Web Services account. The response includes a `HostedZones` child element for each hosted zone.<br>Amazon Route 53 returns a maximum of 100 items in each response. If you have a lot of hosted zones, you can use the `maxitems` parameter to list them in groups of up to 100.
- HTTP: `GET /2013-04-01/hostedzone` (success 200)
- CLI: `aws route53 list-hosted-zones`
- boto3: `list_hosted_zones` (client `route53`)
- IAM actions: `route53:ListHostedZones`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `HostedZones`, pageSize `MaxItems`

Request (`ListHostedZonesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `marker` | no | length 0..64 | If the value of `IsTruncated` in the previous response was `true`, you have more hosted zones. To get more hosted zones, submit another `ListHostedZones` request.<br>For the value of `marker`, specify the value of `NextMarker` from the previous response, which is the ID of the first hosted zone that Amazon Route 53 will return if you submit another request.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more hosted zones to get. |
| `MaxItems` | integer | query `maxitems` | no |  | (Optional) The maximum number of hosted zones that you want Amazon Route 53 to return. If you have more than `maxitems` hosted zones, the value of `IsTruncated` in the response is `true`, and the value of `NextMarker` is the hosted zone ID of the first hosted zone that Route 53 will return if you submit another request. |
| `DelegationSetId` | string | query `delegationsetid` | no | length 0..32 | If you're using reusable delegation sets and you want to list all of the hosted zones that are associated with a reusable delegation set, specify the ID of that reusable delegation set. |
| `HostedZoneType` | [HostedZoneType](shapes-1.md#hostedzonetype) | query `hostedzonetype` | no |  | (Optional) Specifies if the hosted zone is private. |

Response (`ListHostedZonesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZones` | list<[HostedZone](shapes-1.md#hostedzone)> | body |  | A complex type that contains general information about the hosted zone. |
| `Marker` | string | body | length 0..64 | For the second and subsequent calls to `ListHostedZones`, `Marker` is the value that you specified for the `marker` parameter in the request that produced the current response. |
| `IsTruncated` | boolean | body | model default `false` | A flag indicating whether there are more hosted zones to be listed. If the response was truncated, you can get more hosted zones by submitting another `ListHostedZones` request and specifying the value of `NextMarker` in the `marker` parameter. |
| `NextMarker` | string | body | length 0..64 | If `IsTruncated` is `true`, the value of `NextMarker` identifies the first hosted zone in the next group of hosted zones. Submit another `ListHostedZones` request, and specify the value of `NextMarker` from the response in the `marker` parameter.<br>This element is present only if `IsTruncated` is `true`. |
| `MaxItems` | integer | body |  | The value that you specified for the `maxitems` parameter in the call to `ListHostedZones` that produced the current response. |

Errors: [`DelegationSetNotReusable`](shapes-1.md#delegationsetnotreusable), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchDelegationSet`](shapes-1.md#nosuchdelegationset)

### `ListHostedZonesByName`

- Retrieves a list of your hosted zones in lexicographic order. The response includes a `HostedZones` child element for each hosted zone created by the current Amazon Web Services account.<br>`ListHostedZonesByName` sorts hosted zones by name with the labels reversed. For example:<br>`com.example.www.`<br>Note the trailing dot, which can change the sort order in some circumstances.<br>If the domain name includes escape characters or Punycode, `ListHostedZonesByName` alphabetizes the domain name using the escaped or Punycoded value, which is the format that Amazon Route 53 saves in its database. For example, to create a hosted zone for exämple.com, you specify ex\344mple.com for the domain name. `ListHostedZonesByName` alphabetizes it as:<br>`com.ex\344mple.`<br>The labels are reversed and alphabetized using the escaped value. For more information about valid domain name formats, including internationalized domain names, see [DNS Domain Name Format](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DomainNameFormat.html) in the Amazon Route 53 Developer Guide.<br>Route 53 returns up to 100 items in each response. If you have a lot of hosted zones, use the `MaxItems` parameter to list them in groups of up to 100. The response includes values that help navigate from one group of `MaxItems` hosted zones to the next:<br>- The `DNSName` and `HostedZoneId` elements in the response contain the values, if any, specified for the `dnsname` and `hostedzoneid` parameters in the request that produced the current response.<br>- The `MaxItems` element in the response contains the value, if any, that you specified for the `maxitems` parameter in the request that produced the current response.<br>- If the value of `IsTruncated` in the response is true, there are more hosted zones associated with the current Amazon Web Services account.<br>If `IsTruncated` is false, this response includes the last hosted zone that is associated with the current account. The `NextDNSName` element and `NextHostedZoneId` elements are omitted from the response.<br>- The `NextDNSName` and `NextHostedZoneId` elements in the response contain the domain name and the hosted zone ID of the next hosted zone that is associated with the current Amazon Web Services account. If you want to list more hosted zones, make another call to `ListHostedZonesByName`, and specify the value of `NextDNSName` and `NextHostedZoneId` in the `dnsname` and `hostedzoneid` parameters, respectively.
- HTTP: `GET /2013-04-01/hostedzonesbyname` (success 200)
- CLI: `aws route53 list-hosted-zones-by-name`
- boto3: `list_hosted_zones_by_name` (client `route53`)
- IAM actions: `route53:ListHostedZonesByName`

Request (`ListHostedZonesByNameRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `DNSName` | string | query `dnsname` | no | length 0..1024 | (Optional) For your first request to `ListHostedZonesByName`, include the `dnsname` parameter only if you want to specify the name of the first hosted zone in the response. If you don't include the `dnsname` parameter, Amazon Route 53 returns all of the hosted zones that were created by the current Amazon Web Services account, in ASCII order. For subsequent requests, include both `dnsname` and `hostedzoneid` parameters. For `dnsname`, specify the value of `NextDNSName` from the previous response. |
| `HostedZoneId` | string | query `hostedzoneid` | no | length 0..32 | (Optional) For your first request to `ListHostedZonesByName`, do not include the `hostedzoneid` parameter.<br>If you have more hosted zones than the value of `maxitems`, `ListHostedZonesByName` returns only the first `maxitems` hosted zones. To get the next group of `maxitems` hosted zones, submit another request to `ListHostedZonesByName` and include both `dnsname` and `hostedzoneid` parameters. For the value of `hostedzoneid`, specify the value of the `NextHostedZoneId` element from the previous response. |
| `MaxItems` | integer | query `maxitems` | no |  | The maximum number of hosted zones to be included in the response body for this request. If you have more than `maxitems` hosted zones, then the value of the `IsTruncated` element in the response is true, and the values of `NextDNSName` and `NextHostedZoneId` specify the first hosted zone in the next group of `maxitems` hosted zones. |

Response (`ListHostedZonesByNameResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZones` | list<[HostedZone](shapes-1.md#hostedzone)> | body |  | A complex type that contains general information about the hosted zone. |
| `DNSName` | string | body | length 0..1024 | For the second and subsequent calls to `ListHostedZonesByName`, `DNSName` is the value that you specified for the `dnsname` parameter in the request that produced the current response. |
| `HostedZoneId` | string | body | length 0..32 | The ID that Amazon Route 53 assigned to the hosted zone when you created it. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more hosted zones to be listed. If the response was truncated, you can get the next group of `maxitems` hosted zones by calling `ListHostedZonesByName` again and specifying the values of `NextDNSName` and `NextHostedZoneId` elements in the `dnsname` and `hostedzoneid` parameters. |
| `NextDNSName` | string | body | length 0..1024 | If `IsTruncated` is true, the value of `NextDNSName` is the name of the first hosted zone in the next group of `maxitems` hosted zones. Call `ListHostedZonesByName` again and specify the value of `NextDNSName` and `NextHostedZoneId` in the `dnsname` and `hostedzoneid` parameters, respectively.<br>This element is present only if `IsTruncated` is `true`. |
| `NextHostedZoneId` | string | body | length 0..32 | If `IsTruncated` is `true`, the value of `NextHostedZoneId` identifies the first hosted zone in the next group of `maxitems` hosted zones. Call `ListHostedZonesByName` again and specify the value of `NextDNSName` and `NextHostedZoneId` in the `dnsname` and `hostedzoneid` parameters, respectively.<br>This element is present only if `IsTruncated` is `true`. |
| `MaxItems` | integer | body |  | The value that you specified for the `maxitems` parameter in the call to `ListHostedZonesByName` that produced the current response. |

Errors: [`InvalidDomainName`](shapes-1.md#invaliddomainname), [`InvalidInput`](shapes-1.md#invalidinput)

### `ListHostedZonesByVPC`

- Lists all the private hosted zones that a specified VPC is associated with, regardless of which Amazon Web Services account or Amazon Web Services service owns the hosted zones. The `HostedZoneOwner` structure in the response contains one of the following values:<br>- An `OwningAccount` element, which contains the account number of either the current Amazon Web Services account or another Amazon Web Services account. Some services, such as Cloud Map, create hosted zones using the current account.<br>- An `OwningService` element, which identifies the Amazon Web Services service that created and owns the hosted zone. For example, if a hosted zone was created by Amazon Elastic File System (Amazon EFS), the value of `Owner` is `efs.amazonaws.com`.<br>`ListHostedZonesByVPC` returns the hosted zones associated with the specified VPC and does not reflect the hosted zone associations to VPCs via Route 53 Profiles. To get the associations to a Profile, call the [ListProfileResourceAssociations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_route53profiles_ListProfileResourceAssociations.html) API.<br>Note:<br>When listing private hosted zones, the hosted zone and the Amazon VPC must belong to the same partition where the hosted zones were created. A partition is a group of Amazon Web Services Regions. Each Amazon Web Services account is scoped to one partition.<br>The following are the supported partitions:<br>- `aws` - Amazon Web Services Regions<br>- `aws-cn` - China Regions<br>- `aws-us-gov` - Amazon Web Services GovCloud (US) Region<br>For more information, see [Access Management](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference.
- HTTP: `GET /2013-04-01/hostedzonesbyvpc` (success 200)
- CLI: `aws route53 list-hosted-zones-by-vpc`
- boto3: `list_hosted_zones_by_vpc` (client `route53`)
- IAM actions: `route53:ListHostedZonesByVPC`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `HostedZoneSummaries`, pageSize `MaxItems`

Request (`ListHostedZonesByVPCRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VPCId` | string | query `vpcid` | yes | length 0..1024 | The ID of the Amazon VPC that you want to list hosted zones for. |
| `VPCRegion` | [VPCRegion](shapes-2.md#vpcregion) | query `vpcregion` | yes | length 1..64 | For the Amazon VPC that you specified for `VPCId`, the Amazon Web Services Region that you created the VPC in. |
| `MaxItems` | integer | query `maxitems` | no |  | (Optional) The maximum number of hosted zones that you want Amazon Route 53 to return. If the specified VPC is associated with more than `MaxItems` hosted zones, the response includes a `NextToken` element. `NextToken` contains an encrypted token that identifies the first hosted zone that Route 53 will return if you submit another request. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | If the previous response included a `NextToken` element, the specified VPC is associated with more hosted zones. To get more hosted zones, submit another `ListHostedZonesByVPC` request.<br>For the value of `NextToken`, specify the value of `NextToken` from the previous response.<br>If the previous response didn't include a `NextToken` element, there are no more hosted zones to get. |

Response (`ListHostedZonesByVPCResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZoneSummaries` | list<[HostedZoneSummary](shapes-1.md#hostedzonesummary)> | body |  | A list that contains one `HostedZoneSummary` element for each hosted zone that the specified Amazon VPC is associated with. Each `HostedZoneSummary` element contains the hosted zone name and ID, and information about who owns the hosted zone. |
| `MaxItems` | integer | body |  | The value that you specified for `MaxItems` in the most recent `ListHostedZonesByVPC` request. |
| `NextToken` | string | body | length 0..1024 | The value that you will use for `NextToken` in the next `ListHostedZonesByVPC` request. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken)

### `ListQueryLoggingConfigs`

- Lists the configurations for DNS query logging that are associated with the current Amazon Web Services account or the configuration that is associated with a specified hosted zone.<br>For more information about DNS query logs, see [CreateQueryLoggingConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_CreateQueryLoggingConfig.html). Additional information, including the format of DNS query logs, appears in [Logging DNS Queries](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/query-logs.html) in the Amazon Route 53 Developer Guide.
- HTTP: `GET /2013-04-01/queryloggingconfig` (success 200)
- CLI: `aws route53 list-query-logging-configs`
- boto3: `list_query_logging_configs` (client `route53`)
- IAM actions: `route53:ListQueryLoggingConfigs`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `QueryLoggingConfigs`, pageSize `MaxResults`

Request (`ListQueryLoggingConfigsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | query `hostedzoneid` | no | length 0..32 | (Optional) If you want to list the query logging configuration that is associated with a hosted zone, specify the ID in `HostedZoneId`.<br>If you don't specify a hosted zone ID, `ListQueryLoggingConfigs` returns all of the configurations that are associated with the current Amazon Web Services account. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | (Optional) If the current Amazon Web Services account has more than `MaxResults` query logging configurations, use `NextToken` to get the second and subsequent pages of results.<br>For the first `ListQueryLoggingConfigs` request, omit this value.<br>For the second and subsequent requests, get the value of `NextToken` from the previous response and specify that value for `NextToken` in the request. |
| `MaxResults` | integer | query `maxresults` | no |  | (Optional) The maximum number of query logging configurations that you want Amazon Route 53 to return in response to the current request. If the current Amazon Web Services account has more than `MaxResults` configurations, use the value of [NextToken](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListQueryLoggingConfigs.html#API_ListQueryLoggingConfigs_RequestSyntax) in the response to get the next page of results.<br>If you don't specify a value for `MaxResults`, Route 53 returns up to 100 configurations. |

Response (`ListQueryLoggingConfigsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `QueryLoggingConfigs` | list<[QueryLoggingConfig](shapes-1.md#queryloggingconfig)> | body |  | An array that contains one [QueryLoggingConfig](https://docs.aws.amazon.com/Route53/latest/APIReference/API_QueryLoggingConfig.html) element for each configuration for DNS query logging that is associated with the current Amazon Web Services account. |
| `NextToken` | string | body | length 0..1024 | If a response includes the last of the query logging configurations that are associated with the current Amazon Web Services account, `NextToken` doesn't appear in the response.<br>If a response doesn't include the last of the configurations, you can get more configurations by submitting another [ListQueryLoggingConfigs](https://docs.aws.amazon.com/Route53/latest/APIReference/API_ListQueryLoggingConfigs.html) request. Get the value of `NextToken` that Amazon Route 53 returned in the previous response and include it in `NextToken` in the next request. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `ListResourceRecordSetChanges`

- Lists the individual changes in the change history of a hosted zone. Each entry is one change, with the full resource record set that the change wrote or deleted. To list only the changes to the resource record sets that have a specific name and type, specify `RecordName` and `RecordType`. Weighted, latency, and other resource record sets that have the same name and type appear as separate entries, each with its `SetIdentifier`.<br>A change can take a few seconds to appear in `ListResourceRecordSetChanges` after it appears in `ListHostedZoneChangeBatches`. For a complete, ordered list of changes, use `ListHostedZoneChangeBatches`.<br>Results are paginated. To get the next page, use the `NextToken` value from the response.<br>If Change History isn't turned on for the hosted zone, Route 53 returns a `FeatureNotEnabled` error.
- HTTP: `GET /2013-04-01/hostedzone/{HostedZoneId}/rrsetchanges` (success 200)
- CLI: `aws route53 list-resource-record-set-changes`
- boto3: `list_resource_record_set_changes` (client `route53`)
- IAM actions: `route53:GetHostedZoneChangeBatch`, `route53:ListResourceRecordSets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceRecordSetChanges`, pageSize `MaxResults`

Request (`ListResourceRecordSetChangesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that you want to list changes for. |
| `RecordName` | string | query `recordname` | no | length 0..1024 | The name of the resource record sets that you want to list changes for, for example, `www.example.com`. The name must be the name of the hosted zone or a subdomain of it. If you specify `RecordName`, you must also specify `RecordType`. If you specify neither, the results include every change in the hosted zone. |
| `RecordType` | [RRType](shapes-1.md#rrtype) | query `recordtype` | no |  | The DNS record type of the resource record sets that you want to list changes for. If you specify `RecordType`, you must also specify `RecordName`. |
| `SubmittedAfter` | string | query `submittedafter` | no | length 0..35; pattern `^[0-9]{4}-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([01][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]{1,9})?(Z\|[+-]([01][0-9]\|2[0-3]):[0-5][0-9])$` | The start of the time range, in ISO 8601 format with a UTC offset, for example `2026-12-01T00:00:00Z` or `2026-12-01T05:30:00.123+05:30`. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range includes `SubmittedAfter`.<br>If you don't specify a value, the range starts at `RetentionStartsAt`. If you specify a value that's earlier than `RetentionStartsAt`, Route 53 returns an `InvalidInput` error that includes the earliest time that you can specify.<br>Because submit times can be slightly out of order, a returned `SubmittedAt` can fall just outside the range that you requested. |
| `SubmittedBefore` | string | query `submittedbefore` | no | length 0..35; pattern `^[0-9]{4}-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([01][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]{1,9})?(Z\|[+-]([01][0-9]\|2[0-3]):[0-5][0-9])$` | The end of the time range, in ISO 8601 format with a UTC offset, for example `2026-12-02T00:00:00Z` or `2026-12-02T05:30:00.123+05:30`. You can specify up to nine fractional digits. Route 53 rounds a value with more than millisecond precision up to the next millisecond. The range excludes `SubmittedBefore`. The value must be at least one millisecond later than `SubmittedAfter`, or later than `RetentionStartsAt` if you omit `SubmittedAfter`.<br>If the range ends within a few seconds of the current time, a later request for the same range might return more changes. |
| `SortOrder` | [ChangeHistorySortOrder](shapes-1.md#changehistorysortorder) | query `sortorder` | no |  | The order in which you want Route 53 to return changes. Valid values:<br>- `DESCENDING` – Newest first. This is the default.<br>- `ASCENDING` – Oldest first. |
| `MaxResults` | integer | query `maxresults` | no |  | The maximum number of changes that you want Route 53 to return in this response. Specify a value from 1 to 100. If you don't specify a value, Route 53 returns up to 100 changes. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | If the response to a previous `ListResourceRecordSetChanges` request included a `NextToken` element, specify that value here to get the next page of results. If the previous request included any of the following parameters, include them with exactly the same values: `SubmittedAfter`, `SubmittedBefore`, `SortOrder`, `RecordName`, and `RecordType`. If you don't, Route 53 returns an `InvalidInput` error. If you don't specify `NextToken`, Route 53 returns the first page of results.<br>A `NextToken` expires 24 hours after Route 53 returns it, and you can use it only with the hosted zone that it was returned for. |

Response (`ListResourceRecordSetChangesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceRecordSetChanges` | list<[ResourceRecordSetChange](shapes-1.md#resourcerecordsetchange)> | body |  | The changes on this page of results. The list is empty if there are no changes that match the request. |
| `NextToken` | string | body | length 0..1024 | If there might be more changes to list, a token that you can specify in the `NextToken` parameter of another request to get the next page of results. If there are no more changes to list, the response doesn't include `NextToken`. |

Errors: [`FeatureNotEnabled`](shapes-1.md#featurenotenabled), [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `ListResourceRecordSetProtections`

- Lists the resource record set protections in a hosted zone. We recommend using pagination to ensure that the operation returns quickly and successfully.<br>If the response includes a `NextToken` element, there are more protections to list. To get the next page of results, submit another request and specify the value of `NextToken` in the `NextToken` parameter.
- HTTP: `GET /2013-04-01/hostedzone/{HostedZoneId}/rrsetprotection` (success 200)
- CLI: `aws route53 list-resource-record-set-protections`
- boto3: `list_resource_record_set_protections` (client `route53`)
- IAM actions: `route53:ListResourceRecordSetProtections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourceRecordSetProtections`, pageSize `MaxResults`

Request (`ListResourceRecordSetProtectionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that contains the protections that you want to list. |
| `StartRecordName` | string | query `name` | no | length 0..1024 | The first resource record set name that you want Route 53 to list protections for. If you don't specify a value, the list starts with the first protection in the hosted zone.<br>If you specify `NextToken`, Route 53 ignores `StartRecordName`. |
| `StartRecordType` | [RRType](shapes-1.md#rrtype) | query `type` | no |  | The first resource record set type, within the name specified by `StartRecordName`, that you want Route 53 to list protections for. If you specify `StartRecordType`, you must also specify `StartRecordName`.<br>If you specify `NextToken`, Route 53 ignores `StartRecordType`. |
| `MaxResults` | integer | query `maxresults` | no |  | The maximum number of protections that you want Route 53 to return in this response. If you don't specify a value, or if you specify a value greater than 300, Route 53 returns up to 300 protections. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | If the response to a previous `ListResourceRecordSetProtections` request included a `NextToken` element, specify that value here to get the next page of results. |

Response (`ListResourceRecordSetProtectionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceRecordSetProtections` | list<[ResourceRecordSetProtection](shapes-1.md#resourcerecordsetprotection)> | body |  | The protections in the hosted zone. The list is empty if the hosted zone has no protections. |
| `NextToken` | string | body | length 0..1024 | If there are more protections to list, a token that you can specify in the `NextToken` parameter of another request to get the next page of results. If there are no more protections to list, the response doesn't include `NextToken`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `ListResourceRecordSets`

- Lists the resource record sets in a specified hosted zone.<br>`ListResourceRecordSets` returns up to 300 resource record sets at a time in ASCII order, beginning at a position specified by the `name` and `type` elements.<br>Sort order<br>`ListResourceRecordSets` sorts results first by DNS name with the labels reversed, for example:<br>`com.example.www.`<br>Note the trailing dot, which can change the sort order when the record name contains characters that appear before `.` (decimal 46) in the ASCII table. These characters include the following: `! " # $ % & ' ( ) * + , -`<br>When multiple records have the same DNS name, `ListResourceRecordSets` sorts results by the record type.<br>Specifying where to start listing records<br>You can use the name and type elements to specify the resource record set that the list begins with:<br>If you do not specify Name or Type<br>The results begin with the first resource record set that the hosted zone contains.<br>If you specify Name but not Type<br>The results begin with the first resource record set in the list whose name is greater than or equal to `Name`.<br>If you specify Type but not Name<br>Amazon Route 53 returns the `InvalidInput` error.<br>If you specify both Name and Type<br>The results begin with the first resource record set in the list whose name is greater than or equal to `Name`, and whose type is greater than or equal to `Type`.<br>Note:<br>Type is only used to sort between records with the same record Name.<br>Resource record sets that are PENDING<br>This action returns the most current version of the records. This includes records that are `PENDING`, and that are not yet available on all Route 53 DNS servers.<br>Changing resource record sets<br>To ensure that you get an accurate listing of the resource record sets for a hosted zone at a point in time, do not submit a `ChangeResourceRecordSets` request while you're paging through the results of a `ListResourceRecordSets` request. If you do, some pages may display results without the latest changes while other pages display results with the latest changes.<br>Displaying the next page of results<br>If a `ListResourceRecordSets` command returns more than one page of results, the value of `IsTruncated` is `true`. To display the next page of results, get the values of `NextRecordName`, `NextRecordType`, and `NextRecordIdentifier` (if any) from the response. Then submit another `ListResourceRecordSets` request, and specify those values for `StartRecordName`, `StartRecordType`, and `StartRecordIdentifier`.
- HTTP: `GET /2013-04-01/hostedzone/{HostedZoneId}/rrset` (success 200)
- CLI: `aws route53 list-resource-record-sets`
- boto3: `list_resource_record_sets` (client `route53`)
- IAM actions: `route53:ListResourceRecordSets`

Request (`ListResourceRecordSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone that contains the resource record sets that you want to list. |
| `StartRecordName` | string | query `name` | no | length 0..1024 | The first name in the lexicographic ordering of resource record sets that you want to list. If the specified record name doesn't exist, the results begin with the first resource record set that has a name greater than the value of `name`. |
| `StartRecordType` | [RRType](shapes-1.md#rrtype) | query `type` | no |  | The type of resource record set to begin the record listing from.<br>Valid values for basic resource record sets: `A` \| `AAAA` \| `CAA` \| `CNAME` \| `MX` \| `NAPTR` \| `NS` \| `PTR` \| `SOA` \| `SPF` \| `SRV` \| `TXT`<br>Values for weighted, latency, geolocation, and failover resource record sets: `A` \| `AAAA` \| `CAA` \| `CNAME` \| `MX` \| `NAPTR` \| `PTR` \| `SPF` \| `SRV` \| `TXT`<br>Values for alias resource record sets:<br>- API Gateway custom regional API or edge-optimized API: A<br>- CloudFront distribution: A or AAAA<br>- Elastic Beanstalk environment that has a regionalized subdomain: A<br>- Elastic Load Balancing load balancer: A \| AAAA<br>- S3 bucket: A<br>- VPC interface VPC endpoint: A<br>- Another resource record set in this hosted zone: The type of the resource record set that the alias references.<br>Constraint: Specifying `type` without specifying `name` returns an `InvalidInput` error. |
| `StartRecordIdentifier` | string | query `identifier` | no | length 1..128 | Resource record sets that have a routing policy other than simple: If results were truncated for a given DNS name and type, specify the value of `NextRecordIdentifier` from the previous response to get the next resource record set that has the current DNS name and type. |
| `MaxItems` | integer | query `maxitems` | no |  | (Optional) The maximum number of resource records sets to include in the response body for this request. If the response includes more than `maxitems` resource record sets, the value of the `IsTruncated` element in the response is `true`, and the values of the `NextRecordName` and `NextRecordType` elements in the response identify the first resource record set in the next group of `maxitems` resource record sets. |

Response (`ListResourceRecordSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceRecordSets` | list<[ResourceRecordSet](shapes-1.md#resourcerecordset)> | body |  | Information about multiple resource record sets. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether more resource record sets remain to be listed. If your results were truncated, you can make a follow-up pagination request by using the `NextRecordName` element. |
| `NextRecordName` | string | body | length 0..1024 | If the results were truncated, the name of the next record in the list.<br>This element is present only if `IsTruncated` is true. |
| `NextRecordType` | [RRType](shapes-1.md#rrtype) | body |  | If the results were truncated, the type of the next record in the list.<br>This element is present only if `IsTruncated` is true. |
| `NextRecordIdentifier` | string | body | length 1..128 | Resource record sets that have a routing policy other than simple: If results were truncated for a given DNS name and type, the value of `SetIdentifier` for the next resource record set that has the current DNS name and type.<br>For information about routing policies, see [Choosing a Routing Policy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-policy.html) in the Amazon Route 53 Developer Guide. |
| `MaxItems` | integer | body |  | The maximum number of records you requested. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `ListReusableDelegationSets`

- Retrieves a list of the reusable delegation sets that are associated with the current Amazon Web Services account.
- HTTP: `GET /2013-04-01/delegationset` (success 200)
- CLI: `aws route53 list-reusable-delegation-sets`
- boto3: `list_reusable_delegation_sets` (client `route53`)
- IAM actions: `route53:ListReusableDelegationSets`

Request (`ListReusableDelegationSetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Marker` | string | query `marker` | no | length 0..64 | If the value of `IsTruncated` in the previous response was `true`, you have more reusable delegation sets. To get another group, submit another `ListReusableDelegationSets` request.<br>For the value of `marker`, specify the value of `NextMarker` from the previous response, which is the ID of the first reusable delegation set that Amazon Route 53 will return if you submit another request.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more reusable delegation sets to get. |
| `MaxItems` | integer | query `maxitems` | no |  | The number of reusable delegation sets that you want Amazon Route 53 to return in the response to this request. If you specify a value greater than 100, Route 53 returns only the first 100 reusable delegation sets. |

Response (`ListReusableDelegationSetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `DelegationSets` | list<[DelegationSet](shapes-1.md#delegationset)> | body |  | A complex type that contains one `DelegationSet` element for each reusable delegation set that was created by the current Amazon Web Services account. |
| `Marker` | string | body | length 0..64 | For the second and subsequent calls to `ListReusableDelegationSets`, `Marker` is the value that you specified for the `marker` parameter in the request that produced the current response. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more reusable delegation sets to be listed. |
| `NextMarker` | string | body | length 0..64 | If `IsTruncated` is `true`, the value of `NextMarker` identifies the next reusable delegation set that Amazon Route 53 will return if you submit another `ListReusableDelegationSets` request and specify the value of `NextMarker` in the `marker` parameter. |
| `MaxItems` | integer | body |  | The value that you specified for the `maxitems` parameter in the call to `ListReusableDelegationSets` that produced the current response. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListTagsForResource`

- Lists tags for one health check or hosted zone.<br>For information about using tags for cost allocation, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Billing and Cost Management User Guide.
- HTTP: `GET /2013-04-01/tags/{ResourceType}/{ResourceId}` (success 200)
- CLI: `aws route53 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `route53`)
- IAM actions: `route53:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceType` | [TagResourceType](shapes-2.md#tagresourcetype) | uri | yes |  | The type of the resource.<br>- The resource type for health checks is `healthcheck`.<br>- The resource type for health check sources is `healthchecksource`.<br>- The resource type for hosted zones is `hostedzone`. |
| `ResourceId` | string | uri | yes | length 0..64 | The ID of the resource for which you want to retrieve tags. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceTagSet` | [ResourceTagSet](shapes-2.md#resourcetagset) | body |  | A `ResourceTagSet` containing tags associated with the specified resource. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck), [`NoSuchHealthCheckSource`](shapes-1.md#nosuchhealthchecksource), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListTagsForResources`

- Lists tags for up to 10 health checks or hosted zones.<br>For information about using tags for cost allocation, see [Using Cost Allocation Tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) in the Billing and Cost Management User Guide.
- HTTP: `POST /2013-04-01/tags/{ResourceType}` (success 200)
- CLI: `aws route53 list-tags-for-resources`
- boto3: `list_tags_for_resources` (client `route53`)
- IAM actions: `route53:ListTagsForResources`

Request (`ListTagsForResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceType` | [TagResourceType](shapes-2.md#tagresourcetype) | uri | yes |  | The type of the resources.<br>- The resource type for health checks is `healthcheck`.<br>- The resource type for health check sources is `healthchecksource`.<br>- The resource type for hosted zones is `hostedzone`. |
| `ResourceIds` | list<string> | body | yes | length 1..10 | A complex type that contains the ResourceId element for each resource for which you want to get a list of tags. |

Response (`ListTagsForResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ResourceTagSets` | list<[ResourceTagSet](shapes-2.md#resourcetagset)> | body |  | A list of `ResourceTagSet`s containing tags associated with the specified resources. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck), [`NoSuchHealthCheckSource`](shapes-1.md#nosuchhealthchecksource), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete), [`ThrottlingException`](shapes-2.md#throttlingexception)

### `ListTrafficPolicies`

- Gets information about the latest version for every traffic policy that is associated with the current Amazon Web Services account. Policies are listed in the order that they were created in.<br>For information about how of deleting a traffic policy affects the response from `ListTrafficPolicies`, see [DeleteTrafficPolicy](https://docs.aws.amazon.com/Route53/latest/APIReference/API_DeleteTrafficPolicy.html).
- HTTP: `GET /2013-04-01/trafficpolicies` (success 200)
- CLI: `aws route53 list-traffic-policies`
- boto3: `list_traffic_policies` (client `route53`)
- IAM actions: `route53:ListTrafficPolicies`

Request (`ListTrafficPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TrafficPolicyIdMarker` | string | query `trafficpolicyid` | no | length 1..36 | (Conditional) For your first request to `ListTrafficPolicies`, don't include the `TrafficPolicyIdMarker` parameter.<br>If you have more traffic policies than the value of `MaxItems`, `ListTrafficPolicies` returns only the first `MaxItems` traffic policies. To get the next group of policies, submit another request to `ListTrafficPolicies`. For the value of `TrafficPolicyIdMarker`, specify the value of `TrafficPolicyIdMarker` that was returned in the previous response. |
| `MaxItems` | integer | query `maxitems` | no |  | (Optional) The maximum number of traffic policies that you want Amazon Route 53 to return in response to this request. If you have more than `MaxItems` traffic policies, the value of `IsTruncated` in the response is `true`, and the value of `TrafficPolicyIdMarker` is the ID of the first traffic policy that Route 53 will return if you submit another request. |

Response (`ListTrafficPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicySummaries` | list<[TrafficPolicySummary](shapes-2.md#trafficpolicysummary)> | body |  | A list that contains one `TrafficPolicySummary` element for each traffic policy that was created by the current Amazon Web Services account. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more traffic policies to be listed. If the response was truncated, you can get the next group of traffic policies by submitting another `ListTrafficPolicies` request and specifying the value of `TrafficPolicyIdMarker` in the `TrafficPolicyIdMarker` request parameter. |
| `TrafficPolicyIdMarker` | string | body | length 1..36 | If the value of `IsTruncated` is `true`, `TrafficPolicyIdMarker` is the ID of the first traffic policy in the next group of `MaxItems` traffic policies. |
| `MaxItems` | integer | body |  | The value that you specified for the `MaxItems` parameter in the `ListTrafficPolicies` request that produced the current response. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListTrafficPolicyInstances`

- Gets information about the traffic policy instances that you created by using the current Amazon Web Services account.<br>Note:<br>After you submit an `UpdateTrafficPolicyInstance` request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. For more information, see the `State` response element.<br>Route 53 returns a maximum of 100 items in each response. If you have a lot of traffic policy instances, you can use the `MaxItems` parameter to list them in groups of up to 100.
- HTTP: `GET /2013-04-01/trafficpolicyinstances` (success 200)
- CLI: `aws route53 list-traffic-policy-instances`
- boto3: `list_traffic_policy_instances` (client `route53`)
- IAM actions: `route53:ListTrafficPolicyInstances`

Request (`ListTrafficPolicyInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneIdMarker` | string | query `hostedzoneid` | no | length 0..32 | If the value of `IsTruncated` in the previous response was `true`, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstances` request. For the value of `HostedZoneId`, specify the value of `HostedZoneIdMarker` from the previous response, which is the hosted zone ID of the first traffic policy instance in the next group of traffic policy instances.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `TrafficPolicyInstanceNameMarker` | string | query `trafficpolicyinstancename` | no | length 0..1024 | If the value of `IsTruncated` in the previous response was `true`, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstances` request. For the value of `trafficpolicyinstancename`, specify the value of `TrafficPolicyInstanceNameMarker` from the previous response, which is the name of the first traffic policy instance in the next group of traffic policy instances.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `TrafficPolicyInstanceTypeMarker` | [RRType](shapes-1.md#rrtype) | query `trafficpolicyinstancetype` | no |  | If the value of `IsTruncated` in the previous response was `true`, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstances` request. For the value of `trafficpolicyinstancetype`, specify the value of `TrafficPolicyInstanceTypeMarker` from the previous response, which is the type of the first traffic policy instance in the next group of traffic policy instances.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `MaxItems` | integer | query `maxitems` | no |  | The maximum number of traffic policy instances that you want Amazon Route 53 to return in response to a `ListTrafficPolicyInstances` request. If you have more than `MaxItems` traffic policy instances, the value of the `IsTruncated` element in the response is `true`, and the values of `HostedZoneIdMarker`, `TrafficPolicyInstanceNameMarker`, and `TrafficPolicyInstanceTypeMarker` represent the first traffic policy instance in the next group of `MaxItems` traffic policy instances. |

Response (`ListTrafficPolicyInstancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyInstances` | list<[TrafficPolicyInstance](shapes-2.md#trafficpolicyinstance)> | body |  | A list that contains one `TrafficPolicyInstance` element for each traffic policy instance that matches the elements in the request. |
| `HostedZoneIdMarker` | string | body | length 0..32 | If `IsTruncated` is `true`, `HostedZoneIdMarker` is the ID of the hosted zone of the first traffic policy instance that Route 53 will return if you submit another `ListTrafficPolicyInstances` request. |
| `TrafficPolicyInstanceNameMarker` | string | body | length 0..1024 | If `IsTruncated` is `true`, `TrafficPolicyInstanceNameMarker` is the name of the first traffic policy instance that Route 53 will return if you submit another `ListTrafficPolicyInstances` request. |
| `TrafficPolicyInstanceTypeMarker` | [RRType](shapes-1.md#rrtype) | body |  | If `IsTruncated` is `true`, `TrafficPolicyInstanceTypeMarker` is the DNS type of the resource record sets that are associated with the first traffic policy instance that Amazon Route 53 will return if you submit another `ListTrafficPolicyInstances` request. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more traffic policy instances to be listed. If the response was truncated, you can get more traffic policy instances by calling `ListTrafficPolicyInstances` again and specifying the values of the `HostedZoneIdMarker`, `TrafficPolicyInstanceNameMarker`, and `TrafficPolicyInstanceTypeMarker` in the corresponding request parameters. |
| `MaxItems` | integer | body |  | The value that you specified for the `MaxItems` parameter in the call to `ListTrafficPolicyInstances` that produced the current response. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicyInstance`](shapes-1.md#nosuchtrafficpolicyinstance)

### `ListTrafficPolicyInstancesByHostedZone`

- Gets information about the traffic policy instances that you created in a specified hosted zone.<br>Note:<br>After you submit a `CreateTrafficPolicyInstance` or an `UpdateTrafficPolicyInstance` request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. For more information, see the `State` response element.<br>Route 53 returns a maximum of 100 items in each response. If you have a lot of traffic policy instances, you can use the `MaxItems` parameter to list them in groups of up to 100.
- HTTP: `GET /2013-04-01/trafficpolicyinstances/hostedzone` (success 200)
- CLI: `aws route53 list-traffic-policy-instances-by-hosted-zone`
- boto3: `list_traffic_policy_instances_by_hosted_zone` (client `route53`)
- IAM actions: `route53:ListTrafficPolicyInstancesByHostedZone`

Request (`ListTrafficPolicyInstancesByHostedZoneRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | query `id` | yes | length 0..32 | The ID of the hosted zone that you want to list traffic policy instances for. |
| `TrafficPolicyInstanceNameMarker` | string | query `trafficpolicyinstancename` | no | length 0..1024 | If the value of `IsTruncated` in the previous response is true, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstances` request. For the value of `trafficpolicyinstancename`, specify the value of `TrafficPolicyInstanceNameMarker` from the previous response, which is the name of the first traffic policy instance in the next group of traffic policy instances.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `TrafficPolicyInstanceTypeMarker` | [RRType](shapes-1.md#rrtype) | query `trafficpolicyinstancetype` | no |  | If the value of `IsTruncated` in the previous response is true, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstances` request. For the value of `trafficpolicyinstancetype`, specify the value of `TrafficPolicyInstanceTypeMarker` from the previous response, which is the type of the first traffic policy instance in the next group of traffic policy instances.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `MaxItems` | integer | query `maxitems` | no |  | The maximum number of traffic policy instances to be included in the response body for this request. If you have more than `MaxItems` traffic policy instances, the value of the `IsTruncated` element in the response is `true`, and the values of `HostedZoneIdMarker`, `TrafficPolicyInstanceNameMarker`, and `TrafficPolicyInstanceTypeMarker` represent the first traffic policy instance that Amazon Route 53 will return if you submit another request. |

Response (`ListTrafficPolicyInstancesByHostedZoneResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyInstances` | list<[TrafficPolicyInstance](shapes-2.md#trafficpolicyinstance)> | body |  | A list that contains one `TrafficPolicyInstance` element for each traffic policy instance that matches the elements in the request. |
| `TrafficPolicyInstanceNameMarker` | string | body | length 0..1024 | If `IsTruncated` is `true`, `TrafficPolicyInstanceNameMarker` is the name of the first traffic policy instance in the next group of traffic policy instances. |
| `TrafficPolicyInstanceTypeMarker` | [RRType](shapes-1.md#rrtype) | body |  | If `IsTruncated` is true, `TrafficPolicyInstanceTypeMarker` is the DNS type of the resource record sets that are associated with the first traffic policy instance in the next group of traffic policy instances. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more traffic policy instances to be listed. If the response was truncated, you can get the next group of traffic policy instances by submitting another `ListTrafficPolicyInstancesByHostedZone` request and specifying the values of `HostedZoneIdMarker`, `TrafficPolicyInstanceNameMarker`, and `TrafficPolicyInstanceTypeMarker` in the corresponding request parameters. |
| `MaxItems` | integer | body |  | The value that you specified for the `MaxItems` parameter in the `ListTrafficPolicyInstancesByHostedZone` request that produced the current response. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`NoSuchTrafficPolicyInstance`](shapes-1.md#nosuchtrafficpolicyinstance)

### `ListTrafficPolicyInstancesByPolicy`

- Gets information about the traffic policy instances that you created by using a specify traffic policy version.<br>Note:<br>After you submit a `CreateTrafficPolicyInstance` or an `UpdateTrafficPolicyInstance` request, there's a brief delay while Amazon Route 53 creates the resource record sets that are specified in the traffic policy definition. For more information, see the `State` response element.<br>Route 53 returns a maximum of 100 items in each response. If you have a lot of traffic policy instances, you can use the `MaxItems` parameter to list them in groups of up to 100.
- HTTP: `GET /2013-04-01/trafficpolicyinstances/trafficpolicy` (success 200)
- CLI: `aws route53 list-traffic-policy-instances-by-policy`
- boto3: `list_traffic_policy_instances_by_policy` (client `route53`)
- IAM actions: `route53:ListTrafficPolicyInstancesByPolicy`

Request (`ListTrafficPolicyInstancesByPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TrafficPolicyId` | string | query `id` | yes | length 1..36 | The ID of the traffic policy for which you want to list traffic policy instances. |
| `TrafficPolicyVersion` | integer | query `version` | yes | range 1..1000 | The version of the traffic policy for which you want to list traffic policy instances. The version must be associated with the traffic policy that is specified by `TrafficPolicyId`. |
| `HostedZoneIdMarker` | string | query `hostedzoneid` | no | length 0..32 | If the value of `IsTruncated` in the previous response was `true`, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstancesByPolicy` request.<br>For the value of `hostedzoneid`, specify the value of `HostedZoneIdMarker` from the previous response, which is the hosted zone ID of the first traffic policy instance that Amazon Route 53 will return if you submit another request.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `TrafficPolicyInstanceNameMarker` | string | query `trafficpolicyinstancename` | no | length 0..1024 | If the value of `IsTruncated` in the previous response was `true`, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstancesByPolicy` request.<br>For the value of `trafficpolicyinstancename`, specify the value of `TrafficPolicyInstanceNameMarker` from the previous response, which is the name of the first traffic policy instance that Amazon Route 53 will return if you submit another request.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `TrafficPolicyInstanceTypeMarker` | [RRType](shapes-1.md#rrtype) | query `trafficpolicyinstancetype` | no |  | If the value of `IsTruncated` in the previous response was `true`, you have more traffic policy instances. To get more traffic policy instances, submit another `ListTrafficPolicyInstancesByPolicy` request.<br>For the value of `trafficpolicyinstancetype`, specify the value of `TrafficPolicyInstanceTypeMarker` from the previous response, which is the name of the first traffic policy instance that Amazon Route 53 will return if you submit another request.<br>If the value of `IsTruncated` in the previous response was `false`, there are no more traffic policy instances to get. |
| `MaxItems` | integer | query `maxitems` | no |  | The maximum number of traffic policy instances to be included in the response body for this request. If you have more than `MaxItems` traffic policy instances, the value of the `IsTruncated` element in the response is `true`, and the values of `HostedZoneIdMarker`, `TrafficPolicyInstanceNameMarker`, and `TrafficPolicyInstanceTypeMarker` represent the first traffic policy instance that Amazon Route 53 will return if you submit another request. |

Response (`ListTrafficPolicyInstancesByPolicyResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyInstances` | list<[TrafficPolicyInstance](shapes-2.md#trafficpolicyinstance)> | body |  | A list that contains one `TrafficPolicyInstance` element for each traffic policy instance that matches the elements in the request. |
| `HostedZoneIdMarker` | string | body | length 0..32 | If `IsTruncated` is `true`, `HostedZoneIdMarker` is the ID of the hosted zone of the first traffic policy instance in the next group of traffic policy instances. |
| `TrafficPolicyInstanceNameMarker` | string | body | length 0..1024 | If `IsTruncated` is `true`, `TrafficPolicyInstanceNameMarker` is the name of the first traffic policy instance in the next group of `MaxItems` traffic policy instances. |
| `TrafficPolicyInstanceTypeMarker` | [RRType](shapes-1.md#rrtype) | body |  | If `IsTruncated` is `true`, `TrafficPolicyInstanceTypeMarker` is the DNS type of the resource record sets that are associated with the first traffic policy instance in the next group of `MaxItems` traffic policy instances. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more traffic policy instances to be listed. If the response was truncated, you can get the next group of traffic policy instances by calling `ListTrafficPolicyInstancesByPolicy` again and specifying the values of the `HostedZoneIdMarker`, `TrafficPolicyInstanceNameMarker`, and `TrafficPolicyInstanceTypeMarker` elements in the corresponding request parameters. |
| `MaxItems` | integer | body |  | The value that you specified for the `MaxItems` parameter in the call to `ListTrafficPolicyInstancesByPolicy` that produced the current response. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy), [`NoSuchTrafficPolicyInstance`](shapes-1.md#nosuchtrafficpolicyinstance)

### `ListTrafficPolicyVersions`

- Gets information about all of the versions for a specified traffic policy.<br>Traffic policy versions are listed in numerical order by `VersionNumber`.
- HTTP: `GET /2013-04-01/trafficpolicies/{Id}/versions` (success 200)
- CLI: `aws route53 list-traffic-policy-versions`
- boto3: `list_traffic_policy_versions` (client `route53`)
- IAM actions: `route53:ListTrafficPolicyVersions`

Request (`ListTrafficPolicyVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | Specify the value of `Id` of the traffic policy for which you want to list all versions. |
| `TrafficPolicyVersionMarker` | string | query `trafficpolicyversion` | no | length 0..4 | For your first request to `ListTrafficPolicyVersions`, don't include the `TrafficPolicyVersionMarker` parameter.<br>If you have more traffic policy versions than the value of `MaxItems`, `ListTrafficPolicyVersions` returns only the first group of `MaxItems` versions. To get more traffic policy versions, submit another `ListTrafficPolicyVersions` request. For the value of `TrafficPolicyVersionMarker`, specify the value of `TrafficPolicyVersionMarker` in the previous response. |
| `MaxItems` | integer | query `maxitems` | no |  | The maximum number of traffic policy versions that you want Amazon Route 53 to include in the response body for this request. If the specified traffic policy has more than `MaxItems` versions, the value of `IsTruncated` in the response is `true`, and the value of the `TrafficPolicyVersionMarker` element is the ID of the first version that Route 53 will return if you submit another request. |

Response (`ListTrafficPolicyVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicies` | list<[TrafficPolicy](shapes-2.md#trafficpolicy)> | body |  | A list that contains one `TrafficPolicy` element for each traffic policy version that is associated with the specified traffic policy. |
| `IsTruncated` | boolean | body | model default `false` | A flag that indicates whether there are more traffic policies to be listed. If the response was truncated, you can get the next group of traffic policies by submitting another `ListTrafficPolicyVersions` request and specifying the value of `NextMarker` in the `marker` parameter. |
| `TrafficPolicyVersionMarker` | string | body | length 0..4 | If `IsTruncated` is `true`, the value of `TrafficPolicyVersionMarker` identifies the first traffic policy that Amazon Route 53 will return if you submit another request. Call `ListTrafficPolicyVersions` again and specify the value of `TrafficPolicyVersionMarker` in the `TrafficPolicyVersionMarker` request parameter.<br>This element is present only if `IsTruncated` is `true`. |
| `MaxItems` | integer | body |  | The value that you specified for the `maxitems` parameter in the `ListTrafficPolicyVersions` request that produced the current response. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy)

### `ListVPCAssociationAuthorizations`

- Gets a list of the VPCs that were created by other accounts and that can be associated with a specified hosted zone because you've submitted one or more `CreateVPCAssociationAuthorization` requests.<br>The response includes a `VPCs` element with a `VPC` child element for each VPC that can be associated with the hosted zone.
- HTTP: `GET /2013-04-01/hostedzone/{HostedZoneId}/authorizevpcassociation` (success 200)
- CLI: `aws route53 list-vpc-association-authorizations`
- boto3: `list_vpc_association_authorizations` (client `route53`)
- IAM actions: `route53:ListVPCAssociationAuthorizations`

Request (`ListVPCAssociationAuthorizationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone for which you want a list of VPCs that can be associated with the hosted zone. |
| `NextToken` | string | query `nexttoken` | no | length 0..1024 | Optional: If a response includes a `NextToken` element, there are more VPCs that can be associated with the specified hosted zone. To get the next page of results, submit another request, and include the value of `NextToken` from the response in the `nexttoken` parameter in another `ListVPCAssociationAuthorizations` request. |
| `MaxResults` | integer | query `maxresults` | no |  | Optional: An integer that specifies the maximum number of VPCs that you want Amazon Route 53 to return. If you don't specify a value for `MaxResults`, Route 53 returns up to 50 VPCs per page. |

Response (`ListVPCAssociationAuthorizationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZoneId` | string | body | length 0..32 | The ID of the hosted zone that you can associate the listed VPCs with. |
| `NextToken` | string | body | length 0..1024 | When the response includes a `NextToken` element, there are more VPCs that can be associated with the specified hosted zone. To get the next page of VPCs, submit another `ListVPCAssociationAuthorizations` request, and include the value of the `NextToken` element from the response in the `nexttoken` request parameter. |
| `VPCs` | list<[VPC](shapes-2.md#vpc)> | body | length 1.. | The list of VPCs that are authorized to be associated with the specified hosted zone. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`InvalidPaginationToken`](shapes-1.md#invalidpaginationtoken), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `TestDNSAnswer`

- Gets the value that Amazon Route 53 returns in response to a DNS request for a specified record name and type. You can optionally specify the IP address of a DNS resolver, an EDNS0 client subnet IP address, and a subnet mask.<br>This call only supports querying public hosted zones.<br>Note:<br>The `TestDnsAnswer` returns information similar to what you would expect from the answer section of the `dig` command. Therefore, if you query for the name servers of a subdomain that point to the parent name servers, those will not be returned.
- HTTP: `GET /2013-04-01/testdnsanswer` (success 200)
- CLI: `aws route53 test-dns-answer`
- boto3: `test_dns_answer` (client `route53`)
- IAM actions: `route53:TestDNSAnswer`

Request (`TestDNSAnswerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | query `hostedzoneid` | yes | length 0..32 | The ID of the hosted zone that you want Amazon Route 53 to simulate a query for. |
| `RecordName` | string | query `recordname` | yes | length 0..1024 | The name of the resource record set that you want Amazon Route 53 to simulate a query for. |
| `RecordType` | [RRType](shapes-1.md#rrtype) | query `recordtype` | yes |  | The type of the resource record set. |
| `ResolverIP` | string | query `resolverip` | no | length 0..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | If you want to simulate a request from a specific DNS resolver, specify the IP address for that resolver. If you omit this value, `TestDnsAnswer` uses the IP address of a DNS resolver in the Amazon Web Services US East (N. Virginia) Region (`us-east-1`). |
| `EDNS0ClientSubnetIP` | string | query `edns0clientsubnetip` | no | length 0..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | If the resolver that you specified for resolverip supports EDNS0, specify the IPv4 or IPv6 address of a client in the applicable location, for example, `192.0.2.44` or `2001:db8:85a3::8a2e:370:7334`. |
| `EDNS0ClientSubnetMask` | string | query `edns0clientsubnetmask` | no | length 0..3 | If you specify an IP address for `edns0clientsubnetip`, you can optionally specify the number of bits of the IP address that you want the checking tool to include in the DNS query. For example, if you specify `192.0.2.44` for `edns0clientsubnetip` and `24` for `edns0clientsubnetmask`, the checking tool will simulate a request from 192.0.2.0/24. The default value is 24 bits for IPv4 addresses and 64 bits for IPv6 addresses.<br>The range of valid values depends on whether `edns0clientsubnetip` is an IPv4 or an IPv6 address:<br>- IPv4: Specify a value between 0 and 32<br>- IPv6: Specify a value between 0 and 128 |

Response (`TestDNSAnswerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Nameserver` | string | body | length 0..255 | The Amazon Route 53 name server used to respond to the request. |
| `RecordName` | string | body | length 0..1024 | The name of the resource record set that you submitted a request for. |
| `RecordType` | [RRType](shapes-1.md#rrtype) | body |  | The type of the resource record set that you submitted a request for. |
| `RecordData` | list<string> | body |  | A list that contains values that Amazon Route 53 returned for this resource record set. |
| `ResponseCode` | string | body |  | A code that indicates whether the request is valid or not. The most common response code is `NOERROR`, meaning that the request is valid. If the response is not valid, Amazon Route 53 returns a response code that describes the error. For a list of possible response codes, see [DNS RCODES](http://www.iana.org/assignments/dns-parameters/dns-parameters.xhtml#dns-parameters-6) on the IANA website. |
| `Protocol` | string | body |  | The protocol that Amazon Route 53 used to respond to the request, either `UDP` or `TCP`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone)

### `UpdateHealthCheck`

- Updates an existing health check. Note that some values can't be updated.<br>For more information about updating health checks, see [Creating, Updating, and Deleting Health Checks](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/health-checks-creating-deleting.html) in the Amazon Route 53 Developer Guide.
- HTTP: `POST /2013-04-01/healthcheck/{HealthCheckId}` (success 200)
- CLI: `aws route53 update-health-check`
- boto3: `update_health_check` (client `route53`)
- IAM actions: `route53:UpdateHealthCheck`

Request (`UpdateHealthCheckRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HealthCheckId` | string | uri | yes | length 0..64 | The ID for the health check for which you want detailed information. When you created the health check, `CreateHealthCheck` returned the ID in the response, in the `HealthCheckId` element. |
| `HealthCheckVersion` | long | body | no | range 1.. | A sequential counter that Amazon Route 53 sets to `1` when you create a health check and increments by 1 each time you update settings for the health check.<br>We recommend that you use `GetHealthCheck` or `ListHealthChecks` to get the current value of `HealthCheckVersion` for the health check that you want to update, and that you include that value in your `UpdateHealthCheck` request. This prevents Route 53 from overwriting an intervening update:<br>- If the value in the `UpdateHealthCheck` request matches the value of `HealthCheckVersion` in the health check, Route 53 updates the health check with the new settings.<br>- If the value of `HealthCheckVersion` in the health check is greater, the health check was changed after you got the version number. Route 53 does not update the health check, and it returns a `HealthCheckVersionMismatch` error. |
| `IPAddress` | string | body | no | length 0..45; pattern `^(^((([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5]))$\|^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3,3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$)$` | The IPv4 or IPv6 IP address for the endpoint that you want Amazon Route 53 to perform health checks on. If you don't specify a value for `IPAddress`, Route 53 sends a DNS request to resolve the domain name that you specify in `FullyQualifiedDomainName` at the interval that you specify in `RequestInterval`. Using an IP address that is returned by DNS, Route 53 then checks the health of the endpoint.<br>Use one of the following formats for the value of `IPAddress`:<br>- IPv4 address: four values between 0 and 255, separated by periods (.), for example, `192.0.2.44`.<br>- IPv6 address: eight groups of four hexadecimal values, separated by colons (:), for example, `2001:0db8:85a3:0000:0000:abcd:0001:2345`. You can also shorten IPv6 addresses as described in RFC 5952, for example, `2001:db8:85a3::abcd:1:2345`.<br>For a public health check, if the endpoint is an EC2 instance, we recommend that you create an Elastic IP address, associate it with your EC2 instance, and specify the Elastic IP address for `IPAddress`. This ensures that the IP address of your instance never changes. For more information, see the applicable documentation:<br>- Linux: [Elastic IP Addresses (EIP)](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the Amazon EC2 User Guide for Linux Instances<br>- Windows: [Elastic IP Addresses (EIP)](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/elastic-ip-addresses-eip.html) in the Amazon EC2 User Guide for Windows Instances<br>Note:<br>If a health check already has a value for `IPAddress`, you can change the value. However, you can't update an existing health check to add or remove the value of `IPAddress`.<br>For more information, see [FullyQualifiedDomainName](https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-FullyQualifiedDomainName).<br>Constraints: For a public health check (`EndpointType` of `PUBLIC`, the default), Route 53 can't check the health of endpoints for which the IP address is in local, private, non-routable, or multicast ranges. For more information about IP addresses for which you can't create public health checks, see the following documents:<br>- [RFC 5735, Special Use IPv4 Addresses](https://tools.ietf.org/html/rfc5735)<br>- [RFC 6598, IANA-Reserved IPv4 Prefix for Shared Address Space](https://tools.ietf.org/html/rfc6598)<br>- [RFC 5156, Special-Use IPv6 Addresses](https://tools.ietf.org/html/rfc5156)<br>For a private endpoint health check (`EndpointType` of `PRIVATE`), if you specify `IPAddress`, it must be a private IPv4 or IPv6 address. Route 53 sends health checks to it from the health check source that you specify in `HealthCheckSourceId`. |
| `Port` | integer | body | no | range 1..65535 | The port on the endpoint that you want Amazon Route 53 to perform health checks on.<br>Note:<br>Don't specify a value for `Port` when you specify a value for `Type` of `CLOUDWATCH_METRIC` or `CALCULATED`. |
| `ResourcePath` | string | body | no | length 0..255 | The path that you want Amazon Route 53 to request when performing health checks. The path can be any value for which your endpoint will return an HTTP status code of 2xx or 3xx when the endpoint is healthy, for example the file /docs/route53-health-check.html. You can also include query string parameters, for example, `/welcome.html?language=jp&login=y`.<br>Specify this value only if you want to change it. |
| `FullyQualifiedDomainName` | string | body | no | length 0..255 | Amazon Route 53 behavior depends on whether you specify a value for `IPAddress`.<br>Note:<br>If a health check already has a value for `IPAddress`, you can change the value. However, you can't update an existing health check to add or remove the value of `IPAddress`.<br>If you specify a value for `IPAddress`:<br>Route 53 sends health check requests to the specified IPv4 or IPv6 address and passes the value of `FullyQualifiedDomainName` in the `Host` header for all health checks except TCP health checks. This is typically the fully qualified DNS name of the endpoint on which you want Route 53 to perform health checks.<br>When Route 53 checks the health of an endpoint, here is how it constructs the `Host` header:<br>- If you specify a value of `80` for `Port` and `HTTP` or `HTTP_STR_MATCH` for `Type`, Route 53 passes the value of `FullyQualifiedDomainName` to the endpoint in the `Host` header.<br>- If you specify a value of `443` for `Port` and `HTTPS` or `HTTPS_STR_MATCH` for `Type`, Route 53 passes the value of `FullyQualifiedDomainName` to the endpoint in the `Host` header.<br>- If you specify another value for `Port` and any value except `TCP` for `Type`, Route 53 passes `FullyQualifiedDomainName`:`Port` to the endpoint in the `Host` header.<br>If you don't specify a value for `FullyQualifiedDomainName`, Route 53 substitutes the value of `IPAddress` in the `Host` header in each of the above cases.<br>If you don't specify a value for `IPAddress`:<br>If you don't specify a value for `IPAddress`, Route 53 sends a DNS request to the domain that you specify in `FullyQualifiedDomainName` at the interval you specify in `RequestInterval`. Using an IPv4 address that is returned by DNS, Route 53 then checks the health of the endpoint.<br>If you don't specify a value for `IPAddress`, you can’t update the health check to remove the `FullyQualifiedDomainName`; if you don’t specify a value for `IPAddress` on creation, a `FullyQualifiedDomainName` is required.<br>Note:<br>If you don't specify a value for `IPAddress`, Route 53 uses only IPv4 to send health checks to the endpoint. If there's no resource record set with a type of A for the name that you specify for `FullyQualifiedDomainName`, the health check fails with a "DNS resolution failed" error.<br>If you want to check the health of weighted, latency, or failover resource record sets and you choose to specify the endpoint only by `FullyQualifiedDomainName`, we recommend that you create a separate health check for each endpoint. For example, create a health check for each HTTP server that is serving content for www.example.com. For the value of `FullyQualifiedDomainName`, specify the domain name of the server (such as `us-east-2-www.example.com`), not the name of the resource record sets (www.example.com).<br>Important:<br>In this configuration, if the value of `FullyQualifiedDomainName` matches the name of the resource record sets and you then associate the health check with those resource record sets, health check results will be unpredictable.<br>In addition, if the value of `Type` is `HTTP`, `HTTPS`, `HTTP_STR_MATCH`, or `HTTPS_STR_MATCH`, Route 53 passes the value of `FullyQualifiedDomainName` in the `Host` header, as it does when you specify a value for `IPAddress`. If the value of `Type` is `TCP`, Route 53 doesn't pass a `Host` header. |
| `SearchString` | string | body | no | length 0..255 | If the value of `Type` is `HTTP_STR_MATCH` or `HTTPS_STR_MATCH`, the string that you want Amazon Route 53 to search for in the response body from the specified resource. If the string appears in the response body, Route 53 considers the resource healthy. (You can't change the value of `Type` when you update a health check.) |
| `FailureThreshold` | integer | body | no | range 1..10 | The number of consecutive health checks that an endpoint must pass or fail for Amazon Route 53 to change the current status of the endpoint from unhealthy to healthy or vice versa. For more information, see [How Amazon Route 53 Determines Whether an Endpoint Is Healthy](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-failover-determining-health-of-endpoints.html) in the Amazon Route 53 Developer Guide.<br>Otherwise, if you don't specify a value for `FailureThreshold`, the default value is three health checks. |
| `Inverted` | boolean | body | no |  | Specify whether you want Amazon Route 53 to invert the status of a health check, for example, to consider a health check unhealthy when it otherwise would be considered healthy. |
| `Disabled` | boolean | body | no |  | Stops Route 53 from performing health checks. When you disable a health check, here's what happens:<br>- Health checks that check the health of endpoints: Route 53 stops submitting requests to your application, server, or other resource.<br>- Calculated health checks: Route 53 stops aggregating the status of the referenced health checks.<br>- Health checks that monitor CloudWatch alarms: Route 53 stops monitoring the corresponding CloudWatch metrics.<br>After you disable a health check, Route 53 considers the status of the health check to always be healthy. If you configured DNS failover, Route 53 continues to route traffic to the corresponding resources. Additionally, in disabled state, you can also invert the status of the health check to route traffic differently. For more information, see [Inverted](https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-Inverted).<br>Charges for a health check still apply when the health check is disabled. For more information, see [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/). |
| `HealthThreshold` | integer | body | no | range 0..256 | The number of child health checks that are associated with a `CALCULATED` health that Amazon Route 53 must consider healthy for the `CALCULATED` health check to be considered healthy. To specify the child health checks that you want to associate with a `CALCULATED` health check, use the `ChildHealthChecks` and `ChildHealthCheck` elements.<br>Note the following:<br>- If you specify a number greater than the number of child health checks, Route 53 always considers this health check to be unhealthy.<br>- If you specify `0`, Route 53 always considers this health check to be healthy. |
| `ChildHealthChecks` | list<string> | body | no | length 0..256 | A complex type that contains one `ChildHealthCheck` element for each health check that you want to associate with a `CALCULATED` health check. |
| `EnableSNI` | boolean | body | no |  | Specify whether you want Amazon Route 53 to send the value of `FullyQualifiedDomainName` to the endpoint in the `client_hello` message during `TLS` negotiation. This allows the endpoint to respond to `HTTPS` health check requests with the applicable SSL/TLS certificate.<br>Some endpoints require that HTTPS requests include the host name in the `client_hello` message. If you don't enable SNI, the status of the health check will be SSL alert `handshake_failure`. A health check can also have that status for other reasons. If SNI is enabled and you're still getting the error, check the SSL/TLS configuration on your endpoint and confirm that your certificate is valid.<br>The SSL/TLS certificate on your endpoint includes a domain name in the `Common Name` field and possibly several more in the `Subject Alternative Names` field. One of the domain names in the certificate should match the value that you specify for `FullyQualifiedDomainName`. If the endpoint responds to the `client_hello` message with a certificate that does not include the domain name that you specified in `FullyQualifiedDomainName`, a health checker will retry the handshake. In the second attempt, the health checker will omit `FullyQualifiedDomainName` from the `client_hello` message. |
| `Regions` | list<[HealthCheckRegion](shapes-1.md#healthcheckregion)> | body | no | length 3..64 | A complex type that contains one `Region` element for each region that you want Amazon Route 53 health checkers to check the specified endpoint from. |
| `AlarmIdentifier` | [AlarmIdentifier](shapes-1.md#alarmidentifier) | body | no |  | A complex type that identifies the CloudWatch alarm that you want Amazon Route 53 health checkers to use to determine whether the specified health check is healthy. |
| `InsufficientDataHealthStatus` | [InsufficientDataHealthStatus](shapes-1.md#insufficientdatahealthstatus) | body | no |  | When CloudWatch has insufficient data about the metric to determine the alarm state, the status that you want Amazon Route 53 to assign to the health check:<br>- `Healthy`: Route 53 considers the health check to be healthy.<br>- `Unhealthy`: Route 53 considers the health check to be unhealthy.<br>- `LastKnownStatus`: By default, Route 53 uses the status of the health check from the last time CloudWatch had sufficient data to determine the alarm state. For new health checks that have no last known status, the status for the health check is healthy. |
| `ResetElements` | list<[ResettableElementName](shapes-1.md#resettableelementname)> | body | no | length 0..64 | A complex type that contains one `ResettableElementName` element for each element that you want to reset to the default value. Valid values for `ResettableElementName` include the following:<br>- `ChildHealthChecks`: Amazon Route 53 resets [ChildHealthChecks](https://docs.aws.amazon.com/Route53/latest/APIReference/API_HealthCheckConfig.html#Route53-Type-HealthCheckConfig-ChildHealthChecks) to null.<br>- `FullyQualifiedDomainName`: Route 53 resets [FullyQualifiedDomainName](https://docs.aws.amazon.com/Route53/latest/APIReference/API_UpdateHealthCheck.html#Route53-UpdateHealthCheck-request-FullyQualifiedDomainName). to null.<br>- `Regions`: Route 53 resets the [Regions](https://docs.aws.amazon.com/Route53/latest/APIReference/API_HealthCheckConfig.html#Route53-Type-HealthCheckConfig-Regions) list to the default set of regions.<br>- `ResourcePath`: Route 53 resets [ResourcePath](https://docs.aws.amazon.com/Route53/latest/APIReference/API_HealthCheckConfig.html#Route53-Type-HealthCheckConfig-ResourcePath) to null. |
| `HealthCheckSourceId` | string | body | no | length 1..64 | The ID of the health check source from which Route 53 sends requests to the endpoint. Applies only to health checks that have an `EndpointType` of `PRIVATE`. The health check source must be in the same account and have a status of `CREATE_COMPLETED`.<br>Each health check source supports a limited number of active health checks. If you reach that limit, specify a different health check source. |

Response (`UpdateHealthCheckResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HealthCheck` | [HealthCheck](shapes-2.md#healthcheck) | body |  | A complex type that contains the response to an `UpdateHealthCheck` request. |

Errors: [`HealthCheckVersionMismatch`](shapes-1.md#healthcheckversionmismatch), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHealthCheck`](shapes-1.md#nosuchhealthcheck)

### `UpdateHostedZoneComment`

- Updates the comment for a specified hosted zone.
- HTTP: `POST /2013-04-01/hostedzone/{Id}` (success 200)
- CLI: `aws route53 update-hosted-zone-comment`
- boto3: `update_hosted_zone_comment` (client `route53`)
- IAM actions: `route53:UpdateHostedZoneComment`

Request (`UpdateHostedZoneCommentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 0..32 | The ID for the hosted zone that you want to update the comment for. |
| `Comment` | string | body | no | length 0..256 | The new comment for the hosted zone. If you don't specify a value for `Comment`, Amazon Route 53 deletes the existing value of the `Comment` element, if any. |

Response (`UpdateHostedZoneCommentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `HostedZone` | [HostedZone](shapes-1.md#hostedzone) | body |  | A complex type that contains the response to the `UpdateHostedZoneComment` request. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

### `UpdateHostedZoneFeatures`

- Updates the features configuration for a hosted zone. This operation allows you to enable or disable specific features for your hosted zone, such as accelerated recovery and public DNS fallback.<br>Accelerated recovery enables you to update DNS records in your public hosted zone even when the us-east-1 region is unavailable.<br>Public DNS fallback enables Route 53 to retry a query against public DNS when a query for a domain name in a private hosted zone matches no existing name (`NXDOMAIN`). Fallback does not occur when the name exists but has no record of the requested type. Public DNS fallback is supported only for private hosted zones.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/features` (success 200)
- CLI: `aws route53 update-hosted-zone-features`
- boto3: `update_hosted_zone_features` (client `route53`)
- IAM actions: `route53:UpdateHostedZoneFeatures`

Request (`UpdateHostedZoneFeaturesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | The ID of the hosted zone for which you want to update features. This is the unique identifier for your hosted zone. |
| `EnableAcceleratedRecovery` | boolean | body | no |  | Specifies whether to enable accelerated recovery for the hosted zone. Set to `true` to enable accelerated recovery, or `false` to disable it. |
| `EnablePublicDNSFallback` | boolean | body | no |  | Specifies whether to enable public DNS fallback for the hosted zone. Set to `true` to enable public DNS fallback, or `false` to disable it.<br>Public DNS fallback applies to the entire hosted zone and to all VPCs that are associated with it. To check whether a change has propagated, call `GetHostedZone` and review `PublicDNSFallbackStatus` in the response.<br>Public DNS fallback is supported only for private hosted zones. |
| `ChangeGuardrails` | list<[ChangeGuardrail](shapes-1.md#changeguardrail)> | body | no | length 1.. | Specify the Change Guardrails to turn on or off for the hosted zone. Each entry specifies the name of a guardrail and one of the following statuses:<br>- `ENABLED`: Turns on the guardrail.<br>- `DISABLED`: Turns off the guardrail.<br>Guardrails that aren't in the request keep their current status.<br>You can turn on an optional guardrail only if the tier of the hosted zone offers it. You can't turn off a guardrail that the tier includes, such as `NS_FORMAT_CHECK`. In either case, Route 53 returns an `InvalidInput` error. |
| `DryRun` | boolean | body | no | model default `false` | Specifies whether to validate the request without changing any features. Route 53 returns the same errors as for a real request, but doesn't change the hosted zone. The default is `false`. |

Response (`UpdateHostedZoneFeaturesResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`LimitsExceeded`](shapes-1.md#limitsexceeded), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

### `UpdateHostedZoneTier`

- Changes the tier of a hosted zone. The tier determines which features the hosted zone includes and which optional features you can turn on. For pricing information, see [Amazon Route 53 pricing](https://aws.amazon.com/route53/pricing/) on the AWS website.<br>When the hosted zone moves to a new tier, Route 53 turns on the features that the new tier includes. Route 53 also disables any enabled features that the new tier doesn't include.<br>Before you move a hosted zone to a tier that doesn't offer an optional feature that you turned on, turn off that feature. You can't change the tier of a hosted zone that uses a CloudFront flat-rate pricing plan.
- HTTP: `POST /2013-04-01/hostedzone/{HostedZoneId}/tier` (success 200)
- CLI: `aws route53 update-hosted-zone-tier`
- boto3: `update_hosted_zone_tier` (client `route53`)
- IAM actions: `route53:UpdateHostedZoneTier`

Request (`UpdateHostedZoneTierRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `HostedZoneId` | string | uri | yes | length 0..32 | Specify the ID of the hosted zone whose tier you want to change. |
| `HostedZoneTier` | [HostedZoneTier](shapes-1.md#hostedzonetier) | body | yes |  | Specify the tier to move the hosted zone to. Valid values are the following:<br>- `STANDARD`: The default tier for new hosted zones.<br>- `ADVANCED`: A tier that includes Change History and offers more optional features. |
| `DryRun` | boolean | body | no | model default `false` | Specifies whether to validate the request without changing the tier. Route 53 returns the same errors as for a real request, but doesn't change the hosted zone. The default is `false`. |

Response (`UpdateHostedZoneTierResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchHostedZone`](shapes-1.md#nosuchhostedzone), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

### `UpdateTrafficPolicyComment`

- Updates the comment for a specified traffic policy version.
- HTTP: `POST /2013-04-01/trafficpolicy/{Id}/{Version}` (success 200)
- CLI: `aws route53 update-traffic-policy-comment`
- boto3: `update_traffic_policy_comment` (client `route53`)
- IAM actions: `route53:UpdateTrafficPolicyComment`

Request (`UpdateTrafficPolicyCommentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The value of `Id` for the traffic policy that you want to update the comment for. |
| `Version` | integer | uri | yes | range 1..1000 | The value of `Version` for the traffic policy that you want to update the comment for. |
| `Comment` | string | body | yes | length 0..1024 | The new comment for the specified traffic policy and version. |

Response (`UpdateTrafficPolicyCommentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicy` | [TrafficPolicy](shapes-2.md#trafficpolicy) | body |  | A complex type that contains settings for the specified traffic policy. |

Errors: [`ConcurrentModification`](shapes-1.md#concurrentmodification), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy)

### `UpdateTrafficPolicyInstance`

- Note:<br>After you submit a `UpdateTrafficPolicyInstance` request, there's a brief delay while Route 53 creates the resource record sets that are specified in the traffic policy definition. Use `GetTrafficPolicyInstance` with the `id` of updated traffic policy instance confirm that the `UpdateTrafficPolicyInstance` request completed successfully. For more information, see the `State` response element.<br>Updates the resource record sets in a specified hosted zone that were created based on the settings in a specified traffic policy version.<br>When you update a traffic policy instance, Amazon Route 53 continues to respond to DNS queries for the root resource record set name (such as example.com) while it replaces one group of resource record sets with another. Route 53 performs the following operations:<br>- Route 53 creates a new group of resource record sets based on the specified traffic policy. This is true regardless of how significant the differences are between the existing resource record sets and the new resource record sets.<br>- When all of the new resource record sets have been created, Route 53 starts to respond to DNS queries for the root resource record set name (such as example.com) by using the new resource record sets.<br>- Route 53 deletes the old group of resource record sets that are associated with the root resource record set name.
- HTTP: `POST /2013-04-01/trafficpolicyinstance/{Id}` (success 200)
- CLI: `aws route53 update-traffic-policy-instance`
- boto3: `update_traffic_policy_instance` (client `route53`)
- IAM actions: `route53:UpdateTrafficPolicyInstance`

Request (`UpdateTrafficPolicyInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Id` | string | uri | yes | length 1..36 | The ID of the traffic policy instance that you want to update. |
| `TTL` | long | body | yes | range 0..2147483647 | The TTL that you want Amazon Route 53 to assign to all of the updated resource record sets. |
| `TrafficPolicyId` | string | body | yes | length 1..36 | The ID of the traffic policy that you want Amazon Route 53 to use to update resource record sets for the specified traffic policy instance. |
| `TrafficPolicyVersion` | integer | body | yes | range 1..1000 | The version of the traffic policy that you want Amazon Route 53 to use to update resource record sets for the specified traffic policy instance. |

Response (`UpdateTrafficPolicyInstanceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TrafficPolicyInstance` | [TrafficPolicyInstance](shapes-2.md#trafficpolicyinstance) | body |  | A complex type that contains settings for the updated traffic policy instance. |

Errors: [`ConflictingTypes`](shapes-1.md#conflictingtypes), [`InvalidInput`](shapes-1.md#invalidinput), [`NoSuchTrafficPolicy`](shapes-1.md#nosuchtrafficpolicy), [`NoSuchTrafficPolicyInstance`](shapes-1.md#nosuchtrafficpolicyinstance), [`PriorRequestNotComplete`](shapes-1.md#priorrequestnotcomplete)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/route-53/service/2013-04-01/route-53-2013-04-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/route53/2013-04-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

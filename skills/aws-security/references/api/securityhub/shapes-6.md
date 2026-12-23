---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub data types (securityhub) (part 6/9)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `securityhub`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json#L41923-L41933 (shape `RecommendationType`, lines 41923-41933 of the model file, verbatim):

```json
    "com.amazonaws.securityhub#RecommendationType": {
      "type": "enum",
      "members": {
        "UNUSED_PERMISSION_RECOMMENDATION": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "UNUSED_PERMISSION_RECOMMENDATION"
          }
        }
      }
    },
```

## Options / Props

### Action

- Kind: structure
- Provides details about one of the following actions that affects or that was taken on a resource:<br>- A remote IP address issued an Amazon Web Services API call<br>- A DNS request was received<br>- A remote IP address attempted to connect to an EC2 instance<br>- A remote IP address attempted a port probe on an EC2 instance

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionType` | string | no | pattern `\S` | The type of action that was detected. The possible action types are:<br>- `NETWORK_CONNECTION`<br>- `AWS_API_CALL`<br>- `DNS_REQUEST`<br>- `PORT_PROBE` |
| `NetworkConnectionAction` | [NetworkConnectionAction](shapes-6.md#networkconnectionaction) | no |  | Included if `ActionType` is `NETWORK_CONNECTION`. Provides details about the network connection that was detected. |
| `AwsApiCallAction` | [AwsApiCallAction](shapes-6.md#awsapicallaction) | no |  | Included if `ActionType` is `AWS_API_CALL`. Provides details about the API call that was detected. |
| `DnsRequestAction` | [DnsRequestAction](shapes-5.md#dnsrequestaction) | no |  | Included if `ActionType` is `DNS_REQUEST`. Provides details about the DNS request that was detected. |
| `PortProbeAction` | [PortProbeAction](shapes-6.md#portprobeaction) | no |  | Included if `ActionType` is `PORT_PROBE`. Provides details about the port probe that was detected. |

### ActionRemoteIpDetails

- Kind: structure
- For `AwsApiAction`, `NetworkConnectionAction`, and `PortProbeAction`, `RemoteIpDetails` provides information about the remote IP address that was involved in the action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddressV4` | string | no | pattern `\S` | The IP address. |
| `Organization` | [IpOrganizationDetails](shapes-6.md#iporganizationdetails) | no |  | The internet service provider (ISP) organization associated with the remote IP address. |
| `Country` | [Country](shapes-5.md#country) | no |  | The country where the remote IP address is located. |
| `City` | [City](shapes-5.md#city) | no |  | The city where the remote IP address is located. |
| `GeoLocation` | [GeoLocation](shapes-6.md#geolocation) | no |  | The coordinates of the location of the remote IP address. |

### AwsApiCallAction

- Kind: structure
- Provided if `ActionType` is `AWS_API_CALL`. It provides details about the API call that was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Api` | string | no | pattern `\S` | The name of the API method that was issued.<br>Length Constraints: 128. |
| `ServiceName` | string | no | pattern `\S` | The name of the Amazon Web Services service that the API method belongs to.<br>Length Constraints: 128. |
| `CallerType` | string | no | pattern `\S` | Indicates whether the API call originated from a remote IP address (`remoteip`) or from a DNS domain (`domain`). |
| `RemoteIpDetails` | [ActionRemoteIpDetails](shapes-6.md#actionremoteipdetails) | no |  | Provided if `CallerType` is `remoteip`. Provides information about the remote IP address that the API call originated from. |
| `DomainDetails` | [AwsApiCallActionDomainDetails](shapes-1.md#awsapicallactiondomaindetails) | no |  | Provided if `CallerType` is `domain`. Provides information about the DNS domain that the API call originated from. |
| `AffectedResources` | map<string, string> | no |  | Identifies the resources that were affected by the API call. |
| `FirstSeen` | string | no | pattern `\S` | A timestamp that indicates when the API call was first observed.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `LastSeen` | string | no | pattern `\S` | A timestamp that indicates when the API call was most recently observed.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### AwsEc2NetworkAclDetails

- Kind: structure
- Contains details about an Amazon EC2 network access control list (ACL).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsDefault` | boolean | no |  | Whether this is the default network ACL for the VPC. |
| `NetworkAclId` | string | no | pattern `\S` | The identifier of the network ACL. |
| `OwnerId` | string | no | pattern `\S` | The identifier of the Amazon Web Services account that owns the network ACL. |
| `VpcId` | string | no | pattern `\S` | The identifier of the VPC for the network ACL. |
| `Associations` | list<[AwsEc2NetworkAclAssociation](shapes-2.md#awsec2networkaclassociation)> | no |  | Associations between the network ACL and subnets. |
| `Entries` | list<[AwsEc2NetworkAclEntry](shapes-6.md#awsec2networkaclentry)> | no |  | The set of rules in the network ACL. |

### AwsEc2NetworkAclEntry

- Kind: structure
- A rule for the network ACL. Each rule allows or denies access based on the IP address, traffic direction, port, and protocol.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlock` | string | no | pattern `\S` | The IPV4 network range for which to deny or allow access. |
| `Egress` | boolean | no |  | Whether the rule is an egress rule. An egress rule is a rule that applies to traffic that leaves the subnet. |
| `IcmpTypeCode` | [IcmpTypeCode](shapes-6.md#icmptypecode) | no |  | The Internet Control Message Protocol (ICMP) type and code for which to deny or allow access. |
| `Ipv6CidrBlock` | string | no | pattern `\S` | The IPV6 network range for which to deny or allow access. |
| `PortRange` | [PortRangeFromTo](shapes-6.md#portrangefromto) | no |  | For TCP or UDP protocols, the range of ports that the rule applies to. |
| `Protocol` | string | no | pattern `\S` | The protocol that the rule applies to. To deny or allow access to all protocols, use the value `-1`. |
| `RuleAction` | string | no | pattern `\S` | Whether the rule is used to allow access or deny access. |
| `RuleNumber` | integer | no |  | The rule number. The rules are processed in order by their number. |

### AwsEc2SubnetDetails

- Kind: structure
- Contains information about a subnet in Amazon EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssignIpv6AddressOnCreation` | boolean | no |  | Whether to assign an IPV6 address to a network interface that is created in this subnet. |
| `AvailabilityZone` | string | no | pattern `\S` | The Availability Zone for the subnet. |
| `AvailabilityZoneId` | string | no | pattern `\S` | The identifier of the Availability Zone for the subnet. |
| `AvailableIpAddressCount` | integer | no |  | The number of available IPV4 addresses in the subnet. Does not include addresses for stopped instances. |
| `CidrBlock` | string | no | pattern `\S` | The IPV4 CIDR block that is assigned to the subnet. |
| `DefaultForAz` | boolean | no |  | Whether this subnet is the default subnet for the Availability Zone. |
| `MapPublicIpOnLaunch` | boolean | no |  | Whether instances in this subnet receive a public IP address. |
| `OwnerId` | string | no | pattern `\S` | The identifier of the Amazon Web Services account that owns the subnet. |
| `State` | string | no | pattern `\S` | The current state of the subnet. Valid values are `available` or `pending`. |
| `SubnetArn` | string | no | pattern `\S` | The ARN of the subnet. |
| `SubnetId` | string | no | pattern `\S` | The identifier of the subnet. |
| `VpcId` | string | no | pattern `\S` | The identifier of the VPC that contains the subnet. |
| `Ipv6CidrBlockAssociationSet` | list<[Ipv6CidrBlockAssociation](shapes-6.md#ipv6cidrblockassociation)> | no |  | The IPV6 CIDR blocks that are associated with the subnet. |

### AwsEc2VpcDetails

- Kind: structure
- Details about an EC2 VPC.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrBlockAssociationSet` | list<[CidrBlockAssociation](shapes-5.md#cidrblockassociation)> | no |  | Information about the IPv4 CIDR blocks associated with the VPC. |
| `Ipv6CidrBlockAssociationSet` | list<[Ipv6CidrBlockAssociation](shapes-6.md#ipv6cidrblockassociation)> | no |  | Information about the IPv6 CIDR blocks associated with the VPC. |
| `DhcpOptionsId` | string | no | pattern `\S` | The identifier of the set of Dynamic Host Configuration Protocol (DHCP) options that are associated with the VPC. If the default options are associated with the VPC, then this is default. |
| `State` | string | no | pattern `\S` | The current state of the VPC. Valid values are `available` or `pending`. |

### AwsElbv2LoadBalancerDetails

- Kind: structure
- Information about a load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZones` | list<[AvailabilityZone](shapes-1.md#availabilityzone)> | no |  | The Availability Zones for the load balancer. |
| `CanonicalHostedZoneId` | string | no | pattern `\S` | The ID of the Amazon Route 53 hosted zone associated with the load balancer. |
| `CreatedTime` | string | no | pattern `\S` | Indicates when the load balancer was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `DNSName` | string | no | pattern `\S` | The public DNS name of the load balancer. |
| `IpAddressType` | string | no | pattern `\S` | The type of IP addresses used by the subnets for your load balancer. The possible values are `ipv4` (for IPv4 addresses) and `dualstack` (for IPv4 and IPv6 addresses). |
| `Scheme` | string | no | pattern `\S` | The nodes of an Internet-facing load balancer have public IP addresses. |
| `SecurityGroups` | list<string> | no |  | The IDs of the security groups for the load balancer. |
| `State` | [LoadBalancerState](shapes-6.md#loadbalancerstate) | no |  | The state of the load balancer. |
| `Type` | string | no | pattern `\S` | The type of load balancer. |
| `VpcId` | string | no | pattern `\S` | The ID of the VPC for the load balancer. |
| `LoadBalancerAttributes` | list<[AwsElbv2LoadBalancerAttribute](shapes-3.md#awselbv2loadbalancerattribute)> | no |  | Attributes of the load balancer. |

### BatchUpdateFindingsV2ProcessedFinding

- Kind: structure
- The list of findings that were updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingIdentifier` | [OcsfFindingIdentifier](shapes-6.md#ocsffindingidentifier) | no |  | The finding identifier of a processed finding. |
| `MetadataUid` | string | no | pattern `\S` | The metadata.uid of a processed finding. |

### BatchUpdateFindingsV2UnprocessedFinding

- Kind: structure
- The list of findings that were not updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingIdentifier` | [OcsfFindingIdentifier](shapes-6.md#ocsffindingidentifier) | no |  | The finding identifier of an unprocessed finding. |
| `MetadataUid` | string | no | pattern `\S` | The metadata.uid of an unprocessed finding. |
| `ErrorCode` | [BatchUpdateFindingsV2UnprocessedFindingErrorCode](shapes-5.md#batchupdatefindingsv2unprocessedfindingerrorcode) | no |  | Indicates the specific type of error preventing successful processing of a finding during a batch update operation. |
| `ErrorMessage` | string | no | pattern `\S` | A detailed description of why a finding could not be processed during a batch update operation. |

### CspmHealthCheck

- Kind: structure
- Information about the operational status and health of a CSPM connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorStatus` | [CspmConnectorStatus](shapes-5.md#cspmconnectorstatus) | yes |  | The connectivity status of the connector. |
| `Message` | string | no | pattern `\S` | A message describing the reason for the current connector status. |
| `LastCheckedAt` | timestamp | yes |  | The ISO 8601 UTC timestamp indicating when the health status was last checked. |
| `Issues` | list<[HealthIssue](shapes-6.md#healthissue)> | no |  | A list of health issues associated with the connector. |

### CustomDataIdentifiersDetections

- Kind: structure
- The list of detected instances of sensitive data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Count` | long | no |  | The total number of occurrences of sensitive data that were detected. |
| `Arn` | string | no | pattern `\S` | The ARN of the custom identifier that was used to detect the sensitive data. |
| `Name` | string | no | pattern `\S` | he name of the custom identifier that detected the sensitive data. |
| `Occurrences` | [Occurrences](shapes-6.md#occurrences) | no |  | Details about the sensitive data that was detected. |

### CustomDataIdentifiersResult

- Kind: structure
- Contains an instance of sensitive data that was detected by a customer-defined identifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Detections` | list<[CustomDataIdentifiersDetections](shapes-6.md#customdataidentifiersdetections)> | no |  | The list of detected instances of sensitive data. |
| `TotalCount` | long | no |  | The total number of occurrences of sensitive data. |

### GcpDetail

- Kind: structure
- The detailed GCP configuration for a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSConfigConnectorArn` | string | yes | pattern `\S` | The ARN of the multi-cloud configuration connector used to establish the connection to GCP. |
| `ScopeConfiguration` | [GcpScopeConfiguration](shapes-5.md#gcpscopeconfiguration) | yes |  | The scope configuration that defines which GCP resources are monitored. |
| `GCPRegions` | list<string> | yes | length 1..256 | The list of GCP regions being monitored. |

### GcpProviderConfiguration

- Kind: structure
- The configuration for connecting to a GCP environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSConfigConnectorArn` | string | yes | pattern `\S` | The ARN of the multi-cloud configuration connector used to establish the connection to GCP. |
| `ScopeConfiguration` | [GcpScopeConfiguration](shapes-5.md#gcpscopeconfiguration) | yes |  | The scope configuration that defines which GCP resources are monitored. |
| `GCPRegions` | list<string> | yes | length 1..256 | The list of GCP regions to monitor. |

### GcpUpdateConfiguration

- Kind: structure
- The configuration for updating a GCP connector's scope and regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScopeConfiguration` | [GcpScopeConfiguration](shapes-5.md#gcpscopeconfiguration) | yes |  | The updated scope configuration. |
| `GCPRegions` | list<string> | yes | length 1..256 | The updated list of GCP regions to monitor. |

### GeneratorDetails

- Kind: structure
- Provides metadata for the Amazon CodeGuru detector associated with a finding. This field pertains to findings that relate to Lambda functions. Amazon Inspector identifies policy violations and vulnerabilities in Lambda function code based on internal detectors developed in collaboration with Amazon CodeGuru. Security Hub CSPM receives those findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the detector used to identify the code vulnerability. |
| `Description` | string | no | pattern `\S` | The description of the detector used to identify the code vulnerability. |
| `Labels` | list<string> | no |  | An array of tags used to identify the detector associated with the finding.<br>Array Members: Minimum number of 0 items. Maximum number of 10 items. |

### GeoLocation

- Kind: structure
- Provides the latitude and longitude coordinates of a location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Lon` | double | no |  | The longitude of the location. |
| `Lat` | double | no |  | The latitude of the location. |

### GranularityField

- Kind: enum

| Value | Description |
|---|---|
| `Daily` |  |
| `Weekly` |  |
| `Monthly` |  |

### GroupByField

- Kind: enum

| Value | Description |
|---|---|
| `activity_name` |  |
| `cloud.account.uid` |  |
| `cloud.provider` |  |
| `cloud.region` |  |
| `compliance.assessments.name` |  |
| `compliance.status` |  |
| `compliance.control` |  |
| `finding_info.title` |  |
| `finding_info.related_events.traits.category` |  |
| `finding_info.types` |  |
| `impact` |  |
| `likelihood` |  |
| `metadata.product.name` |  |
| `metadata.product.uid` |  |
| `resources.type` |  |
| `resources.cloud_partition` |  |
| `resources.criticality` |  |
| `resources.name` |  |
| `resources.owner.account.uid` |  |
| `resources.owner.org.uid` |  |
| `resources.owner.account.name` |  |
| `resources.provider` |  |
| `resources.region` |  |
| `resources.uid` |  |
| `severity` |  |
| `status` |  |
| `vulnerabilities.fix_coverage` |  |
| `class_name` |  |
| `vulnerabilities.affected_packages.name` |  |
| `finding_info.analytic.name` |  |
| `compliance.standards` |  |
| `cloud.account.name` |  |
| `vendor_attributes.severity` |  |
| `metadata.product.vendor_name` |  |

### GroupByResult

- Kind: structure
- Represents finding statistics grouped by `GroupedByField`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupByField` | string | no | pattern `\S` | The attribute by which filtered security findings should be grouped. |
| `GroupByValues` | list<[GroupByValue](shapes-6.md#groupbyvalue)> | no |  | An array of grouped values and their respective counts for each `GroupByField`. |

### GroupByValue

- Kind: structure
- Represents individual aggregated results when grouping security findings for each `GroupByField`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldValue` | string | no | pattern `\S` | The value of the field by which findings are grouped. |
| `Count` | integer | no |  | The number of findings for a specific `FieldValue` and `GroupByField`. |

### GuidanceFormat

- Kind: enum

| Value | Description |
|---|---|
| `All` |  |
| `AwsCli` |  |
| `Cli` |  |
| `Python` |  |
| `Terraform` |  |
| `Cdk` |  |
| `CloudFormation` |  |
| `IaC` |  |
| `Template` |  |

### HealthCheck

- Kind: structure
- Information about the operational status and health of a connectorV2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectorStatus` | [ConnectorStatus](shapes-5.md#connectorstatus) | yes |  | The status of the connectorV2. |
| `Message` | string | no | pattern `\S` | The message for the reason of connectorStatus change. |
| `LastCheckedAt` | timestamp | yes |  | ISO 8601 UTC timestamp for the time check the health status of the connectorV2. |
| `Issues` | list<[HealthIssue](shapes-6.md#healthissue)> | no |  | A list of health issues associated with the connector, including error codes and messages. |

### HealthIssue

- Kind: structure
- Represents a specific health issue detected for a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [HealthIssueCode](shapes-6.md#healthissuecode) | yes |  | The error code that identifies the type of health issue. |
| `Message` | string | yes | pattern `\S` | A human-readable message that describes the health issue. |

### HealthIssueCode

- Kind: enum
- The error code for a connector health issue.

| Value | Description |
|---|---|
| `AUTHENTICATION_FAILURE` |  |
| `STREAM_AUTHORIZATION_FAILURE` |  |
| `DISCOVERY_FAILURE` |  |
| `STREAM_LIMIT_EXCEEDED` |  |
| `STREAM_DISCONNECTED` |  |
| `RECORDING_FAILURE` |  |
| `NO_HEALTH_DATA` |  |

### IcmpTypeCode

- Kind: structure
- An Internet Control Message Protocol (ICMP) type and code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | integer | no |  | The ICMP code for which to deny or allow access. To deny or allow all codes, use the value `-1`. |
| `Type` | integer | no |  | The ICMP type for which to deny or allow access. To deny or allow all types, use the value `-1`. |

### ImportFindingsError

- Kind: structure
- The list of the findings that cannot be imported. For each finding, the list provides the error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `\S` | The identifier of the finding that could not be updated. |
| `ErrorCode` | string | yes | pattern `\S` | The code of the error returned by the `BatchImportFindings` operation. |
| `ErrorMessage` | string | yes | pattern `\S` | The message of the error returned by the `BatchImportFindings` operation. |

### Indicator

- Kind: structure
- Contains information about the indicators observed in an Amazon GuardDuty Extended Threat Detection attack sequence. Indicators include a set of signals, which can be API activities or findings that GuardDuty uses to detect an attack sequence finding. GuardDuty generates an attack sequence finding when multiple signals align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty and GuardDuty S3 Protection enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | pattern `\S` | The name of the indicator that’s present in the attack sequence finding. |
| `Values` | list<string> | no |  | Values associated with each indicator key. For example, if the indicator key is `SUSPICIOUS_NETWORK`, then the value will be the name of the network. If the indicator key is `ATTACK_TACTIC`, then the value will be one of the MITRE tactics. |
| `Title` | string | no | pattern `\S` | The title describing the indicator. |
| `Type` | string | no | pattern `\S` | The type of indicator. |

### InsightResultValue

- Kind: structure
- The insight result values returned by the `GetInsightResults` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupByAttributeValue` | string | yes | pattern `\S` | The value of the attribute that the findings are grouped by for the insight whose results are returned by the `GetInsightResults` operation. |
| `Count` | integer | yes |  | The number of findings returned for each `GroupByAttributeValue`. |

### InsightResults

- Kind: structure
- The insight results returned by the `GetInsightResults` operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InsightArn` | string | yes | pattern `\S` | The ARN of the insight whose results are returned by the `GetInsightResults` operation. |
| `GroupByAttribute` | string | yes | pattern `\S` | The attribute that the findings are grouped by for the insight whose results are returned by the `GetInsightResults` operation. |
| `ResultValues` | list<[InsightResultValue](shapes-6.md#insightresultvalue)> | yes |  | The list of insight result values returned by the `GetInsightResults` operation. |

### IntegerConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter that is an integer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | integer | no |  | The Security Hub CSPM default value for a control parameter that is an integer. |
| `Min` | integer | no |  | The minimum valid value for a control parameter that is an integer. |
| `Max` | integer | no |  | The maximum valid value for a control parameter that is an integer. |

### IntegerListConfigurationOptions

- Kind: structure
- The options for customizing a security control parameter that is a list of integers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefaultValue` | list<integer> | no |  | The Security Hub CSPM default value for a control parameter that is a list of integers. |
| `Min` | integer | no |  | The minimum valid value for a control parameter that is a list of integers. |
| `Max` | integer | no |  | The maximum valid value for a control parameter that is a list of integers. |
| `MaxItems` | integer | no |  | The maximum number of list items that an interger list control parameter can accept. |

### IntegrationType

- Kind: enum

| Value | Description |
|---|---|
| `SEND_FINDINGS_TO_SECURITY_HUB` |  |
| `RECEIVE_FINDINGS_FROM_SECURITY_HUB` |  |
| `UPDATE_FINDINGS_IN_SECURITY_HUB` |  |

### IntegrationV2Type

- Kind: enum

| Value | Description |
|---|---|
| `SEND_FINDINGS_TO_SECURITY_HUB` |  |
| `RECEIVE_FINDINGS_FROM_SECURITY_HUB` |  |
| `UPDATE_FINDINGS_IN_SECURITY_HUB` |  |
| `EXTENDED_PLAN` |  |

### InternalException

- Kind: structure (error, server, HTTP 500)
- Internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request has failed due to an internal failure of the service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### InvalidAccessException

- Kind: structure (error, client, HTTP 401)
- The account doesn't have permission to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because you supplied an invalid or out-of-range value for an input parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### Invitation

- Kind: structure
- Details about an invitation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The account ID of the Security Hub CSPM administrator account that the invitation was sent from. |
| `InvitationId` | string | no | pattern `\S` | The ID of the invitation sent to the member account. |
| `InvitedAt` | timestamp | no |  | The timestamp of when the invitation was sent. |
| `MemberStatus` | string | no | pattern `\S` | The current status of the association between the member and administrator accounts. |

### IpFilter

- Kind: structure
- The IP filter for querying findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Cidr` | string | no | pattern `\S` | A finding's CIDR value. |

### IpOrganizationDetails

- Kind: structure
- Provides information about an internet provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Asn` | integer | no |  | The Autonomous System Number (ASN) of the internet provider |
| `AsnOrg` | string | no | pattern `\S` | The name of the organization that registered the ASN. |
| `Isp` | string | no | pattern `\S` | The ISP information for the internet provider. |
| `Org` | string | no | pattern `\S` | The name of the internet provider. |

### Ipv6CidrBlockAssociation

- Kind: structure
- An IPV6 CIDR block association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | pattern `\S` | The association ID for the IPv6 CIDR block. |
| `Ipv6CidrBlock` | string | no | pattern `\S` | The IPv6 CIDR block. |
| `CidrBlockState` | string | no | pattern `\S` | Information about the state of the CIDR block. Valid values are as follows:<br>- `associating`<br>- `associated`<br>- `disassociating`<br>- `disassociated`<br>- `failed`<br>- `failing` |

### JiraCloudDetail

- Kind: structure
- Information about the configuration and status of a Jira Cloud integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudId` | string | no | pattern `\S` | The cloud id of the Jira Cloud. |
| `ProjectKey` | string | no | pattern `\S` | The projectKey of Jira Cloud. |
| `Domain` | string | no | pattern `\S` | The URL domain of your Jira Cloud instance. |
| `AuthUrl` | string | no | pattern `\S` | The URL to provide to customers for OAuth auth code flow. |
| `AuthStatus` | [ConnectorAuthStatus](shapes-5.md#connectorauthstatus) | no |  | The status of the authorization between Jira Cloud and the service. |

### JiraCloudProviderConfiguration

- Kind: structure
- The initial configuration settings required to establish an integration between Security Hub and Jira Cloud.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectKey` | string | no | pattern `\S` | The project key for a JiraCloud instance. |

### JiraCloudUpdateConfiguration

- Kind: structure
- The parameters used to modify an existing Jira Cloud integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectKey` | string | no | pattern `\S` | The project key for a JiraCloud instance. |

### KbArticle

- Kind: structure
- A knowledge base article that provides additional guidance related to the remediation target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | yes | pattern `\S` | The title of the `KbArticle`. |
| `Url` | string | yes | pattern `\S` | The URL of the `KbArticle`. |

### KeywordFilter

- Kind: structure
- A keyword filter for querying findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no | pattern `\S` | A value for the keyword. |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- The request was rejected because it attempted to create resources beyond the current Amazon Web Services account or throttling limits. The error code describes the limit exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### LoadBalancerState

- Kind: structure
- Information about the state of the load balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no | pattern `\S` | The state code. The initial state of the load balancer is provisioning.<br>After the load balancer is fully set up and ready to route traffic, its state is active.<br>If the load balancer could not be set up, its state is failed. |
| `Reason` | string | no | pattern `\S` | A description of the state. |

### Malware

- Kind: structure
- A list of malware related to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `\S` | The name of the malware that was observed.<br>Length Constraints: Minimum of 1. Maximum of 64. |
| `Type` | [MalwareType](shapes-6.md#malwaretype) | no |  | The type of the malware that was observed. |
| `Path` | string | no | pattern `\S` | The file system path of the malware that was observed.<br>Length Constraints: Minimum of 1. Maximum of 512. |
| `State` | [MalwareState](shapes-6.md#malwarestate) | no |  | The state of the malware that was observed. |

### MalwareState

- Kind: enum

| Value | Description |
|---|---|
| `OBSERVED` |  |
| `REMOVAL_FAILED` |  |
| `REMOVED` |  |

### MalwareType

- Kind: enum

| Value | Description |
|---|---|
| `ADWARE` |  |
| `BLENDED_THREAT` |  |
| `BOTNET_AGENT` |  |
| `COIN_MINER` |  |
| `EXPLOIT_KIT` |  |
| `KEYLOGGER` |  |
| `MACRO` |  |
| `POTENTIALLY_UNWANTED` |  |
| `SPYWARE` |  |
| `RANSOMWARE` |  |
| `REMOTE_ACCESS` |  |
| `ROOTKIT` |  |
| `TROJAN` |  |
| `VIRUS` |  |
| `WORM` |  |

### MapFilter

- Kind: structure
- A map filter for filtering Security Hub CSPM findings. Each map filter provides the field to check for, the value to check for, and the comparison operator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | pattern `\S` | The key of the map filter. For example, for `ResourceTags`, `Key` identifies the name of the tag. For `UserDefinedFields`, `Key` is the name of the field. |
| `Value` | string | no | pattern `\S` | The value for the key in the map filter. Filter values are case sensitive. For example, one of the values for a tag called `Department` might be `Security`. If you provide `security` as the filter value, then there's no match. |
| `Comparison` | [MapFilterComparison](shapes-6.md#mapfiltercomparison) | no |  | The condition to apply to the key value when filtering Security Hub CSPM findings with a map filter.<br>To search for values that have the filter value, use one of the following comparison operators:<br>- To search for values that include the filter value, use `CONTAINS`. For example, for the `ResourceTags` field, the filter `Department CONTAINS Security` matches findings that include the value `Security` for the `Department` tag. In the same example, a finding with a value of `Security team` for the `Department` tag is a match.<br>- To search for values that exactly match the filter value, use `EQUALS`. For example, for the `ResourceTags` field, the filter `Department EQUALS Security` matches findings that have the value `Security` for the `Department` tag.<br>`CONTAINS` and `EQUALS` filters on the same field are joined by `OR`. A finding matches if it matches any one of those filters. For example, the filters `Department CONTAINS Security OR Department CONTAINS Finance` match a finding that includes either `Security`, `Finance`, or both values.<br>To search for values that don't have the filter value, use one of the following comparison operators:<br>- To search for values that exclude the filter value, use `NOT_CONTAINS`. For example, for the `ResourceTags` field, the filter `Department NOT_CONTAINS Finance` matches findings that exclude the value `Finance` for the `Department` tag.<br>- To search for values other than the filter value, use `NOT_EQUALS`. For example, for the `ResourceTags` field, the filter `Department NOT_EQUALS Finance` matches findings that don’t have the value `Finance` for the `Department` tag.<br>`NOT_CONTAINS` and `NOT_EQUALS` filters on the same field are joined by `AND`. A finding matches only if it matches all of those filters. For example, the filters `Department NOT_CONTAINS Security AND Department NOT_CONTAINS Finance` match a finding that excludes both the `Security` and `Finance` values.<br>`CONTAINS` filters can only be used with other `CONTAINS` filters. `NOT_CONTAINS` filters can only be used with other `NOT_CONTAINS` filters.<br>You can’t have both a `CONTAINS` filter and a `NOT_CONTAINS` filter on the same field. Similarly, you can’t have both an `EQUALS` filter and a `NOT_EQUALS` filter on the same field. Combining filters in this way returns an error.<br>`CONTAINS` and `NOT_CONTAINS` operators can be used only with automation rules. For more information, see [Automation rules](https://docs.aws.amazon.com/securityhub/latest/userguide/automation-rules.html) in the Security Hub CSPM User Guide. |

### MapFilterComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `NOT_EQUALS` |  |
| `CONTAINS` |  |
| `NOT_CONTAINS` |  |

### Member

- Kind: structure
- The details about a member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The Amazon Web Services account ID of the member account. |
| `Email` | string | no | pattern `\S` | The email address of the member account. |
| `MasterId` | string | no | pattern `\S`; deprecated: This field is deprecated, use AdministratorId instead. | This is replaced by `AdministratorID`.<br>The Amazon Web Services account ID of the Security Hub CSPM administrator account associated with this member account. |
| `AdministratorId` | string | no | pattern `\S` | The Amazon Web Services account ID of the Security Hub CSPM administrator account associated with this member account. |
| `MemberStatus` | string | no | pattern `\S` | The status of the relationship between the member account and its administrator account.<br>The status can have one of the following values:<br>- `Created` - Indicates that the administrator account added the member account, but has not yet invited the member account.<br>- `Invited` - Indicates that the administrator account invited the member account. The member account has not yet responded to the invitation.<br>- `Enabled` - Indicates that the member account is currently active. For manually invited member accounts, indicates that the member account accepted the invitation.<br>- `Removed` - Indicates that the administrator account disassociated the member account.<br>- `Resigned` - Indicates that the member account disassociated themselves from the administrator account.<br>- `Deleted` - Indicates that the administrator account deleted the member account.<br>- `AccountSuspended` - Indicates that an organization account was suspended from Amazon Web Services at the same time that the administrator account tried to enable the organization account as a member account. |
| `InvitedAt` | timestamp | no |  | A timestamp for the date and time when the invitation was sent to the member account. |
| `UpdatedAt` | timestamp | no |  | The timestamp for the date and time when the member account was updated. |

### Network

- Kind: structure
- The details of network-related information about a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Direction` | [NetworkDirection](shapes-6.md#networkdirection) | no |  | The direction of network traffic associated with a finding. |
| `Protocol` | string | no | pattern `\S` | The protocol of network-related information about a finding.<br>Length Constraints: Minimum of 1. Maximum of 16. |
| `OpenPortRange` | [PortRange](shapes-6.md#portrange) | no |  | The range of open ports that is present on the network. |
| `SourceIpV4` | string | no | pattern `\S` | The source IPv4 address of network-related information about a finding. |
| `SourceIpV6` | string | no | pattern `\S` | The source IPv6 address of network-related information about a finding. |
| `SourcePort` | integer | no |  | The source port of network-related information about a finding. |
| `SourceDomain` | string | no | pattern `\S` | The source domain of network-related information about a finding.<br>Length Constraints: Minimum of 1. Maximum of 128. |
| `SourceMac` | string | no | pattern `\S` | The source media access control (MAC) address of network-related information about a finding. |
| `DestinationIpV4` | string | no | pattern `\S` | The destination IPv4 address of network-related information about a finding. |
| `DestinationIpV6` | string | no | pattern `\S` | The destination IPv6 address of network-related information about a finding. |
| `DestinationPort` | integer | no |  | The destination port of network-related information about a finding. |
| `DestinationDomain` | string | no | pattern `\S` | The destination domain of network-related information about a finding.<br>Length Constraints: Minimum of 1. Maximum of 128. |

### NetworkAutonomousSystem

- Kind: structure
- Contains information about the Autonomous System (AS) of the network endpoints involved in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name associated with the AS. |
| `Number` | integer | no |  | The unique number that identifies the AS. |

### NetworkConnection

- Kind: structure
- Contains information about the network connection involved in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Direction` | [ConnectionDirection](shapes-5.md#connectiondirection) | no |  | The direction in which the network traffic is flowing. |

### NetworkConnectionAction

- Kind: structure
- Provided if `ActionType` is `NETWORK_CONNECTION`. It provides details about the attempted network connection that was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionDirection` | string | no | pattern `\S` | The direction of the network connection request (`IN` or `OUT`). |
| `RemoteIpDetails` | [ActionRemoteIpDetails](shapes-6.md#actionremoteipdetails) | no |  | Information about the remote IP address that issued the network connection request. |
| `RemotePortDetails` | [ActionRemotePortDetails](shapes-1.md#actionremoteportdetails) | no |  | Information about the port on the remote IP address. |
| `LocalPortDetails` | [ActionLocalPortDetails](shapes-1.md#actionlocalportdetails) | no |  | Information about the port on the EC2 instance. |
| `Protocol` | string | no | pattern `\S` | The protocol used to make the network connection request.<br>Length Constraints: Minimum length of 1. Maximum length of 64. |
| `Blocked` | boolean | no |  | Indicates whether the network connection attempt was blocked. |

### NetworkDirection

- Kind: enum

| Value | Description |
|---|---|
| `IN` |  |
| `OUT` |  |

### NetworkEndpoint

- Kind: structure
- Contains information about network endpoints involved in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.<br>This field can provide information about the network endpoints associated with the resource in the attack sequence finding, or about a specific network endpoint used for the attack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | pattern `\S` | The identifier of the network endpoint involved in the attack sequence. |
| `Ip` | string | no | pattern `\S` | The IP address used in the network endpoint. |
| `Domain` | string | no | pattern `\S` | The domain information for the network endpoint. |
| `Port` | integer | no |  | The port number associated with the network endpoint. |
| `Location` | [NetworkGeoLocation](shapes-6.md#networkgeolocation) | no |  | Information about the location of the network endpoint. |
| `AutonomousSystem` | [NetworkAutonomousSystem](shapes-6.md#networkautonomoussystem) | no |  | The Autonomous System Number (ASN) of the network endpoint. |
| `Connection` | [NetworkConnection](shapes-6.md#networkconnection) | no |  | Information about the network connection. |

### NetworkGeoLocation

- Kind: structure
- Contains information about the location of a network endpoint involved in an Amazon GuardDuty Extended Threat Detection attack sequence. GuardDuty generates an attack sequence finding when multiple events align to a potentially suspicious activity. To receive GuardDuty attack sequence findings in Security Hub CSPM, you must have GuardDuty enabled. For more information, see [GuardDuty Extended Threat Detection](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty-extended-threat-detection.html) in the Amazon GuardDuty User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `City` | string | no | pattern `\S` | The name of the city. |
| `Country` | string | no | pattern `\S` | The name of the country. |
| `Lat` | double | no |  | The latitude information of the endpoint location. |
| `Lon` | double | no |  | The longitude information of the endpoint location. |

### NetworkHeader

- Kind: structure
- Details about a network path component that occurs before or after the current component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | string | no | pattern `\S` | The protocol used for the component.<br>Length Constraints: Minimum of 1. Maximum of 16. |
| `Destination` | [NetworkPathComponentDetails](shapes-6.md#networkpathcomponentdetails) | no |  | Information about the destination of the component. |
| `Source` | [NetworkPathComponentDetails](shapes-6.md#networkpathcomponentdetails) | no |  | Information about the origin of the component. |

### NetworkPathComponent

- Kind: structure
- Information about a network path component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComponentId` | string | no | pattern `\S` | The identifier of a component in the network path.<br>Length Constraints: Minimum of 1. Maximum of 32. |
| `ComponentType` | string | no | pattern `\S` | The type of component.<br>Length Constraints: Minimum of 1. Maximum of 32. |
| `Egress` | [NetworkHeader](shapes-6.md#networkheader) | no |  | Information about the component that comes after the current component in the network path. |
| `Ingress` | [NetworkHeader](shapes-6.md#networkheader) | no |  | Information about the component that comes before the current node in the network path. |

### NetworkPathComponentDetails

- Kind: structure
- Information about the destination of the next component in the network path.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Address` | list<string> | no |  | The IP addresses of the destination. |
| `PortRanges` | list<[PortRange](shapes-6.md#portrange)> | no |  | A list of port ranges for the destination. |

### Note

- Kind: structure
- A user-defined note added to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | pattern `\S` | The text of a note.<br>Length Constraints: Minimum of 1. Maximum of 512. |
| `UpdatedBy` | string | yes | pattern `\S` | The principal that created a note. |
| `UpdatedAt` | string | yes | pattern `\S` | A timestamp that indicates when the note was updated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### NoteUpdate

- Kind: structure
- The updated note.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | yes | pattern `\S` | The updated note text. |
| `UpdatedBy` | string | yes | pattern `\S` | The principal that updated the note. |

### NumberFilter

- Kind: structure
- A number filter for querying findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Gte` | double | no |  | The greater-than-equal condition to be applied to a single field when querying for findings. |
| `Lte` | double | no |  | The less-than-equal condition to be applied to a single field when querying for findings. |
| `Eq` | double | no |  | The equal-to condition to be applied to a single field when querying for findings. |
| `Gt` | double | no |  | The greater-than condition to be applied to a single field when querying for findings. |
| `Lt` | double | no |  | The less-than condition to be applied to a single field when querying for findings. |

### Occurrences

- Kind: structure
- The detected occurrences of sensitive data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineRanges` | list<[Range](shapes-6.md#range)> | no |  | Occurrences of sensitive data detected in a non-binary text file or a Microsoft Word file. Non-binary text files include files such as HTML, XML, JSON, and TXT files. |
| `OffsetRanges` | list<[Range](shapes-6.md#range)> | no |  | Occurrences of sensitive data detected in a binary text file. |
| `Pages` | list<[Page](shapes-6.md#page)> | no |  | Occurrences of sensitive data in an Adobe Portable Document Format (PDF) file. |
| `Records` | list<[Record](shapes-6.md#record)> | no |  | Occurrences of sensitive data in an Apache Avro object container or an Apache Parquet file. |
| `Cells` | list<[Cell](shapes-5.md#cell)> | no |  | Occurrences of sensitive data detected in Microsoft Excel workbooks, comma-separated value (CSV) files, or tab-separated value (TSV) files. |

### OcsfBooleanField

- Kind: enum

| Value | Description |
|---|---|
| `compliance.assessments.meets_criteria` |  |
| `vulnerabilities.is_exploit_available` |  |
| `vulnerabilities.is_fix_available` |  |

### OcsfBooleanFilter

- Kind: structure
- Enables filtering of security findings based on boolean field values in OCSF.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [OcsfBooleanField](shapes-6.md#ocsfbooleanfield) | no |  | The name of the field. |
| `Filter` | [BooleanFilter](shapes-5.md#booleanfilter) | no |  |  |

### OcsfDateField

- Kind: enum

| Value | Description |
|---|---|
| `finding_info.created_time_dt` |  |
| `finding_info.first_seen_time_dt` |  |
| `finding_info.last_seen_time_dt` |  |
| `finding_info.modified_time_dt` |  |
| `resources.image.created_time_dt` |  |
| `resources.image.last_used_time_dt` |  |
| `resources.modified_time_dt` |  |

### OcsfDateFilter

- Kind: structure
- Enables filtering of security findings based on date and timestamp fields in OCSF.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [OcsfDateField](shapes-6.md#ocsfdatefield) | no |  | The name of the field. |
| `Filter` | [DateFilter](shapes-5.md#datefilter) | no |  |  |

### OcsfFindingIdentifier

- Kind: structure
- Provides a standard to identify security findings using OCSF.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudAccountUid` | string | yes | pattern `\S` | Finding cloud.account.uid, which is a unique identifier in the Amazon Web Services account.. |
| `FindingInfoUid` | string | yes | pattern `\S` | Finding finding_info.uid, which is a unique identifier for the finding from the finding provider. |
| `MetadataProductUid` | string | yes | pattern `\S` | Finding metadata.product.uid, which is a unique identifier for the product. |

### OcsfIpField

- Kind: enum

| Value | Description |
|---|---|
| `evidences.dst_endpoint.ip` |  |
| `evidences.src_endpoint.ip` |  |

### OcsfIpFilter

- Kind: structure
- The structure for filtering findings based on IP address attributes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [OcsfIpField](shapes-6.md#ocsfipfield) | no |  | The name of the IP address field to filter on. |
| `Filter` | [IpFilter](shapes-6.md#ipfilter) | no |  |  |

### OcsfMapField

- Kind: enum

| Value | Description |
|---|---|
| `resources.tags` |  |
| `compliance.control_parameters` |  |
| `databucket.tags` |  |
| `finding_info.tags` |  |

### OcsfMapFilter

- Kind: structure
- Enables filtering of security findings based on map field values in OCSF.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [OcsfMapField](shapes-6.md#ocsfmapfield) | no |  | The name of the field. |
| `Filter` | [MapFilter](shapes-6.md#mapfilter) | no |  |  |

### OcsfNumberField

- Kind: enum

| Value | Description |
|---|---|
| `activity_id` |  |
| `compliance.status_id` |  |
| `confidence_score` |  |
| `severity_id` |  |
| `status_id` |  |
| `finding_info.related_events_count` |  |
| `evidences.api.response.code` |  |
| `evidences.dst_endpoint.autonomous_system.number` |  |
| `evidences.dst_endpoint.port` |  |
| `evidences.src_endpoint.autonomous_system.number` |  |
| `evidences.src_endpoint.port` |  |
| `resources.image.in_use_count` |  |
| `vulnerabilities.cve.cvss.base_score` |  |
| `vendor_attributes.severity_id` |  |

### OcsfNumberFilter

- Kind: structure
- Enables filtering of security findings based on numerical field values in OCSF.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FieldName` | [OcsfNumberField](shapes-6.md#ocsfnumberfield) | no |  | The name of the field. |
| `Filter` | [NumberFilter](shapes-6.md#numberfilter) | no |  |  |

### OcsfStringField

- Kind: enum

| Value | Description |
|---|---|
| `metadata.uid` |  |
| `activity_name` |  |
| `cloud.account.uid` |  |
| `cloud.provider` |  |
| `cloud.region` |  |
| `compliance.assessments.category` |  |
| `compliance.assessments.name` |  |
| `compliance.control` |  |
| `compliance.status` |  |
| `compliance.standards` |  |
| `finding_info.desc` |  |
| `finding_info.src_url` |  |
| `finding_info.title` |  |
| `finding_info.types` |  |
| `finding_info.uid` |  |
| `finding_info.related_events.traits.category` |  |
| `finding_info.related_events.uid` |  |
| `finding_info.related_events.product.uid` |  |
| `finding_info.related_events.title` |  |
| `impact` |  |
| `likelihood` |  |
| `metadata.product.name` |  |
| `metadata.product.uid` |  |
| `metadata.product.vendor_name` |  |
| `remediation.desc` |  |
| `remediation.references` |  |
| `resources.cloud_partition` |  |
| `resources.criticality` |  |
| `resources.name` |  |
| `resources.owner.account.uid` |  |
| `resources.owner.org.uid` |  |
| `resources.owner.account.name` |  |
| `resources.provider` |  |
| `resources.region` |  |
| `resources.type` |  |
| `resources.uid` |  |
| `severity` |  |
| `status` |  |
| `comment` |  |
| `vulnerabilities.fix_coverage` |  |
| `class_name` |  |
| `databucket.encryption_details.algorithm` |  |
| `databucket.encryption_details.key_uid` |  |
| `databucket.file.data_classifications.classifier_details.type` |  |
| `evidences.actor.user.account.uid` |  |
| `evidences.api.operation` |  |
| `evidences.api.response.error_message` |  |
| `evidences.api.service.name` |  |
| `evidences.connection_info.direction` |  |
| `evidences.connection_info.protocol_name` |  |
| `evidences.dst_endpoint.autonomous_system.name` |  |
| `evidences.dst_endpoint.location.city` |  |
| `evidences.dst_endpoint.location.country` |  |
| `evidences.src_endpoint.autonomous_system.name` |  |
| `evidences.src_endpoint.hostname` |  |
| `evidences.src_endpoint.location.city` |  |
| `evidences.src_endpoint.location.country` |  |
| `finding_info.analytic.name` |  |
| `malware.name` |  |
| `malware_scan_info.uid` |  |
| `malware.severity` |  |
| `resources.cloud_function.layers.uid_alt` |  |
| `resources.cloud_function.runtime` |  |
| `resources.cloud_function.user.uid` |  |
| `resources.device.encryption_details.key_uid` |  |
| `resources.device.image.uid` |  |
| `resources.image.architecture` |  |
| `resources.image.registry_uid` |  |
| `resources.image.repository_name` |  |
| `resources.image.uid` |  |
| `resources.subnet_info.uid` |  |
| `resources.vpc_uid` |  |
| `vulnerabilities.affected_code.file.path` |  |
| `vulnerabilities.affected_packages.name` |  |
| `vulnerabilities.cve.epss.score` |  |
| `vulnerabilities.cve.uid` |  |
| `vulnerabilities.related_vulnerabilities` |  |
| `cloud.account.name` |  |
| `vendor_attributes.severity` |  |

### OrganizationConfiguration

- Kind: structure
- Provides information about the way an organization is configured in Security Hub CSPM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationType` | [OrganizationConfigurationConfigurationType](shapes-6.md#organizationconfigurationconfigurationtype) | no |  | Indicates whether the organization uses local or central configuration.<br>If you use local configuration, the Security Hub CSPM delegated administrator can set `AutoEnable` to `true` and `AutoEnableStandards` to `DEFAULT`. This automatically enables Security Hub CSPM and default security standards in new organization accounts. These new account settings must be set separately in each Amazon Web Services Region, and settings may be different in each Region.<br>If you use central configuration, the delegated administrator can create configuration policies. Configuration policies can be used to configure Security Hub CSPM, security standards, and security controls in multiple accounts and Regions. If you want new organization accounts to use a specific configuration, you can create a configuration policy and associate it with the root or specific organizational units (OUs). New accounts will inherit the policy from the root or their assigned OU. |
| `Status` | [OrganizationConfigurationStatus](shapes-6.md#organizationconfigurationstatus) | no |  | Describes whether central configuration could be enabled as the `ConfigurationType` for the organization. If your `ConfigurationType` is local configuration, then the value of `Status` is always `ENABLED`.<br>If the value of `Status` is `DISABLED`, central configuration is disabled because the organization is managed by Security Hub CSPM policies in Organizations. |
| `StatusMessage` | string | no | pattern `\S` | Provides an explanation if the value of `Status` is equal to `FAILED` when `ConfigurationType` is equal to `CENTRAL`. |

### OrganizationConfigurationConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `CENTRAL` |  |
| `LOCAL` |  |

### OrganizationConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `ENABLED` |  |
| `FAILED` |  |
| `DISABLED` |  |

### OrganizationNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request failed because one or more organizations specified in the request don't exist or don't belong to the caller's organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### OrganizationalUnitNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request failed because one or more organizational units specified in the request don't exist within the caller's organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | pattern `\S` |  |
| `Code` | string | no | pattern `\S` |  |

### Page

- Kind: structure
- An occurrence of sensitive data in an Adobe Portable Document Format (PDF) file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PageNumber` | long | no |  | The page number of the page that contains the sensitive data. |
| `LineRange` | [Range](shapes-6.md#range) | no |  | An occurrence of sensitive data detected in a non-binary text file or a Microsoft Word file. Non-binary text files include files such as HTML, XML, JSON, and TXT files. |
| `OffsetRange` | [Range](shapes-6.md#range) | no |  | An occurrence of sensitive data detected in a binary text file. |

### ParameterConfiguration

- Kind: structure
- An object that provides the current value of a security control parameter and identifies whether it has been customized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ValueType` | [ParameterValueType](shapes-6.md#parametervaluetype) | yes |  | Identifies whether a control parameter uses a custom user-defined value or subscribes to the default Security Hub CSPM behavior.<br>When `ValueType` is set equal to `DEFAULT`, the default behavior can be a specific Security Hub CSPM default value, or the default behavior can be to ignore a specific parameter. When `ValueType` is set equal to `DEFAULT`, Security Hub CSPM ignores user-provided input for the `Value` field.<br>When `ValueType` is set equal to `CUSTOM`, the `Value` field can't be empty. |
| `Value` | [ParameterValue](shapes-6.md#parametervalue) | no |  | The current value of a control parameter. |

### ParameterValue

- Kind: union
- An object that includes the data type of a security control parameter and its current value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Integer` | integer | no |  | A control parameter that is an integer. |
| `IntegerList` | list<integer> | no |  | A control parameter that is a list of integers. |
| `Double` | double | no |  | A control parameter that is a double. |
| `String` | string | no | pattern `\S` | A control parameter that is a string. |
| `StringList` | list<string> | no |  | A control parameter that is a list of strings. |
| `Boolean` | boolean | no |  | A control parameter that is a boolean. |
| `Enum` | string | no | pattern `\S` | A control parameter that is an enum. |
| `EnumList` | list<string> | no |  | A control parameter that is a list of enums. |

### ParameterValueType

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |
| `CUSTOM` |  |

### Partition

- Kind: enum

| Value | Description |
|---|---|
| `aws` |  |
| `aws-cn` |  |
| `aws-us-gov` |  |
| `aws-us-iso` |  |
| `aws-us-iso-b` |  |
| `AzureCloud` |  |

### PatchSummary

- Kind: structure
- Provides an overview of the patch compliance status for an instance against a selected compliance standard.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `\S` | The identifier of the compliance standard that was used to determine the patch compliance status.<br>Length Constraints: Minimum length of 1. Maximum length of 256. |
| `InstalledCount` | integer | no |  | The number of patches from the compliance standard that were installed successfully.<br>The value can be an integer from `0` to `100000`. |
| `MissingCount` | integer | no |  | The number of patches that are part of the compliance standard but are not installed. The count includes patches that failed to install.<br>The value can be an integer from `0` to `100000`. |
| `FailedCount` | integer | no |  | The number of patches from the compliance standard that failed to install.<br>The value can be an integer from `0` to `100000`. |
| `InstalledOtherCount` | integer | no |  | The number of installed patches that are not part of the compliance standard.<br>The value can be an integer from `0` to `100000`. |
| `InstalledRejectedCount` | integer | no |  | The number of patches that are installed but are also on a list of patches that the customer rejected.<br>The value can be an integer from `0` to `100000`. |
| `InstalledPendingReboot` | integer | no |  | The number of patches that were applied, but that require the instance to be rebooted in order to be marked as installed.<br>The value can be an integer from `0` to `100000`. |
| `OperationStartTime` | string | no | pattern `\S` | Indicates when the operation started.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `OperationEndTime` | string | no | pattern `\S` | Indicates when the operation completed.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `RebootOption` | string | no | pattern `\S` | The reboot option specified for the instance.<br>Length Constraints: Minimum length of 1. Maximum length of 256. |
| `Operation` | string | no | pattern `\S` | The type of patch operation performed. For Patch Manager, the values are `SCAN` and `INSTALL`.<br>Length Constraints: Minimum length of 1. Maximum length of 256. |

### PortProbeAction

- Kind: structure
- Provided if `ActionType` is `PORT_PROBE`. It provides details about the attempted port probe that was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PortProbeDetails` | list<[PortProbeDetail](shapes-6.md#portprobedetail)> | no |  | Information about the ports affected by the port probe. |
| `Blocked` | boolean | no |  | Indicates whether the port probe was blocked. |

### PortProbeDetail

- Kind: structure
- A port scan that was part of the port probe. For each scan, PortProbeDetails provides information about the local IP address and port that were scanned, and the remote IP address that the scan originated from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalPortDetails` | [ActionLocalPortDetails](shapes-1.md#actionlocalportdetails) | no |  | Provides information about the port that was scanned. |
| `LocalIpDetails` | [ActionLocalIpDetails](shapes-1.md#actionlocalipdetails) | no |  | Provides information about the IP address where the scanned port is located. |
| `RemoteIpDetails` | [ActionRemoteIpDetails](shapes-6.md#actionremoteipdetails) | no |  | Provides information about the remote IP address that performed the scan. |

### PortRange

- Kind: structure
- A range of ports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Begin` | integer | no |  | The first port in the port range. |
| `End` | integer | no |  | The last port in the port range. |

### PortRangeFromTo

- Kind: structure
- A range of ports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `From` | integer | no |  | The first port in the port range. |
| `To` | integer | no |  | The last port in the port range. |

### ProcessDetails

- Kind: structure
- The details of process-related information about a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `\S` | The name of the process.<br>Length Constraints: Minimum of 1. Maximum of 64. |
| `Path` | string | no | pattern `\S` | The path to the process executable.<br>Length Constraints: Minimum of 1. Maximum of 512. |
| `Pid` | integer | no |  | The process ID. |
| `ParentPid` | integer | no |  | The parent process ID. This field accepts positive integers between `O` and `2147483647`. |
| `LaunchedAt` | string | no | pattern `\S` | Indicates when the process was launched.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `TerminatedAt` | string | no | pattern `\S` | Indicates when the process was terminated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

### Product

- Kind: structure
- Contains details about a product.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductArn` | string | yes | pattern `\S` | The ARN assigned to the product. |
| `ProductName` | string | no | pattern `\S` | The name of the product. |
| `CompanyName` | string | no | pattern `\S` | The name of the company that provides the product. |
| `Description` | string | no | pattern `\S` | A description of the product. |
| `Categories` | list<string> | no |  | The categories assigned to the product. |
| `IntegrationTypes` | list<[IntegrationType](shapes-6.md#integrationtype)> | no |  | The types of integration that the product supports. Available values are the following.<br>- `SEND_FINDINGS_TO_SECURITY_HUB` - The integration sends findings to Security Hub CSPM.<br>- `RECEIVE_FINDINGS_FROM_SECURITY_HUB` - The integration receives findings from Security Hub CSPM.<br>- `UPDATE_FINDINGS_IN_SECURITY_HUB` - The integration does not send new findings to Security Hub CSPM, but does make updates to the findings that it receives from Security Hub CSPM. |
| `MarketplaceUrl` | string | no | pattern `\S` | For integrations with Amazon Web Services services, the Amazon Web Services Console URL from which to activate the service.<br>For integrations with third-party products, the Amazon Web Services Marketplace URL from which to subscribe to or purchase the product. |
| `ActivationUrl` | string | no | pattern `\S` | The URL to the service or product documentation about the integration with Security Hub CSPM, including how to activate the integration. |
| `ProductSubscriptionResourcePolicy` | string | no | pattern `\S` | The resource policy associated with the product. |

### ProductV2

- Kind: structure
- Defines the structure for the productV2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductV2Name` | string | no | pattern `\S` | The name of the productV2. |
| `CompanyName` | string | no | pattern `\S` | The name of the organization or vendor that provides the productV2. |
| `Description` | string | no | pattern `\S` | Detailed information about the productV2. |
| `Categories` | list<string> | no |  | The domains or functional areas the productV2 addresses. |
| `IntegrationV2Types` | list<[IntegrationV2Type](shapes-6.md#integrationv2type)> | no |  | The type of integration. |
| `MarketplaceUrl` | string | no | pattern `\S` | The console URL where you can purchase or subscribe to products. |
| `ActivationUrl` | string | no | pattern `\S` | The URL to the serviceV@ or productV2 documentation about the integration, which includes how to activate the integration. |
| `MarketplaceProductId` | string | no | pattern `\S` | The identifier for the Amazon Web Services Marketplace product associated with this integration. |

### PropagatingVgwSetDetails

- Kind: structure
- Describes a virtual private gateway propagating route.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GatewayId` | string | no | pattern `\S` | The ID of the virtual private gateway. |

### Range

- Kind: structure
- Identifies where the sensitive data begins and ends.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | long | no |  | The number of lines (for a line range) or characters (for an offset range) from the beginning of the file to the end of the sensitive data. |
| `End` | long | no |  | The number of lines (for a line range) or characters (for an offset range) from the beginning of the file to the end of the sensitive data. |
| `StartColumn` | long | no |  | In the line where the sensitive data starts, the column within the line where the sensitive data starts. |

### Recommendation

- Kind: structure
- A recommendation on how to remediate the issue identified in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | string | no | pattern `\S` | Describes the recommended steps to take to remediate an issue identified in a finding.<br>Length Constraints: Minimum of 1 length. Maximum of 512 length. |
| `Url` | string | no | pattern `\S` | A URL to a page or site that contains information about how to remediate a finding. |

### RecommendationError

- Kind: structure
- Contains information about the reason that the retrieval of a recommended policy for a finding failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no | pattern `\S` | The error code for a failed retrieval of a recommended policy for a finding. |
| `Message` | string | no | pattern `\S` | The error message for a failed retrieval of a recommended policy for a finding. |

### RecommendationStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### RecommendationType

- Kind: enum

| Value | Description |
|---|---|
| `UNUSED_PERMISSION_RECOMMENDATION` |  |

### Record

- Kind: structure
- An occurrence of sensitive data in an Apache Avro object container or an Apache Parquet file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JsonPath` | string | no | pattern `\S` | The path, as a JSONPath expression, to the field in the record that contains the data. If the field name is longer than 20 characters, it is truncated. If the path is longer than 250 characters, it is truncated. |
| `RecordIndex` | long | no |  | The record index, starting from 0, for the record that contains the data. |

### RecordState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `ARCHIVED` |  |

### RegionAvailabilityStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `UNAVAILABLE` |  |

### RelatedFinding

- Kind: structure
- Details about a related finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProductArn` | string | yes | pattern `\S` | The ARN of the product that generated a related finding. |
| `Id` | string | yes | pattern `\S` | The product-generated identifier for a related finding. |

### Remediation

- Kind: structure
- Details about the remediation steps for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Recommendation` | [Recommendation](shapes-6.md#recommendation) | no |  | A recommendation on the steps to take to remediate the issue identified by a finding. |

### RemediationGuidanceContext

- Kind: structure
- The context behind the remediation target's existence and guidance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProblemStatement` | string | no | pattern `\S` | Explains the cause which directly created the remediation target. |
| `RiskAssessment` | string | no | pattern `\S` | An assessment of the existing risk the remediation target creates. |
| `AffectedScope` | string | no | pattern `\S` | The scope of the resources affected by the resolution of the remediation target. |
| `Prerequisites` | list<string> | no | length 0..50 | An array of prerequisite steps in resolving the remediation target. |

### RemediationGuidanceExamples

- Kind: structure
- Provided remediation guidance examples in different formats that can be run for remediating the target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AwsCli` | string | no | pattern `\S` | An CLI snippet version of the example. |
| `Cli` | string | no | pattern `\S` | A CLI snippet version of the example. |
| `Python` | string | no | pattern `\S` | A Python snippet version of the example. |
| `Terraform` | string | no | pattern `\S` | A Terraform snippet version of the example. |
| `Cdk` | string | no | pattern `\S` | A CDK snippet version of the example. |
| `CloudFormation` | string | no | pattern `\S` | A CloudFormation snippet version of the example. |
| `IaC` | string | no | pattern `\S` | An IaC snippet version of the example. |
| `Template` | string | no | pattern `\S` | A Template snippet version of the example. |

### RemediationGuidanceMetadata

- Kind: structure
- The metadata of the remediation guidance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes | pattern `\S` | The resource type of the remediation target. |
| `ExposureType` | string | yes | pattern `\S` | The exposure type of the related exposure findings. |
| `TraitTitles` | list<string> | yes | length 0..50 | The titles of traits this guidance applies to. |
| `Reversibility` | string | yes | pattern `\S` | The extent to which changes made in accordance with the guidance can be reversed, for example `Fully reversible`. |
| `FixEffect` | string | yes | pattern `\S` | When the fix takes effect, for example `Immediate` or `Deferred`. |
| `RiskLevel` | string | yes | pattern `\S` | The risk when implementing the guidance provided. |
| `AutomationLevel` | string | no | pattern `\S` | The extent to which the guidance can be automated, for example `Full`. |
| `HumanReviewRequired` | boolean | no |  | Specifies whether human review is required. |
| `GeneratedAt` | timestamp | no |  | Timestamp of when the guidance was generated.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `VerificationStatus` | string | no | pattern `\S` | Verification status of the guidance. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `Member`: `MasterId` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field is deprecated, use AdministratorId instead.").

## Related

- [README](README.md)

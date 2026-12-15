---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing/service/2012-06-01/elastic-load-balancing-2012-06-01.json
---

# Elastic Load Balancing operations (elastic-load-balancing) (part 1/2)

## Signature / Usage

Operations of `elastic-load-balancing` (sdkId `Elastic Load Balancing`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AddTags`

- Adds the specified tags to the specified load balancer. Each load balancer can have a maximum of 10 tags.<br>Each tag consists of a key and an optional value. If a tag with the same key is already associated with the load balancer, `AddTags` updates its value.<br>For more information, see [Tag Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/add-remove-tags.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=AddTags`
- CLI: `aws elb add-tags`
- boto3: `add_tags` (client `elb`)
- IAM actions: `elasticloadbalancing:AddTags`

Request (`AddTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerNames` | list<string> | yes |  | The name of the load balancer. You can specify one load balancer only. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 1.. | The tags. |

Response (`AddTagsOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

Example from the model (`smithy.api#examples` of `AddTags`, lines 164-182 of the model file, verbatim): To add tags to a load balancer

```json
          {
            "title": "To add tags to a load balancer",
            "documentation": "This example adds two tags to the specified load balancer.",
            "input": {
              "LoadBalancerNames": [
                "my-load-balancer"
              ],
              "Tags": [
                {
                  "Key": "project",
                  "Value": "lima"
                },
                {
                  "Key": "department",
                  "Value": "digital-media"
                }
              ]
            }
          }
```

### `ApplySecurityGroupsToLoadBalancer`

- Associates one or more security groups with your load balancer in a virtual private cloud (VPC). The specified security groups override the previously associated security groups.<br>For more information, see [Security Groups for Load Balancers in a VPC](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-security-groups.html#elb-vpc-security-groups) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=ApplySecurityGroupsToLoadBalancer`
- CLI: `aws elb apply-security-groups-to-load-balancer`
- boto3: `apply_security_groups_to_load_balancer` (client `elb`)
- IAM actions: `elasticloadbalancing:ApplySecurityGroupsToLoadBalancer`

Request (`ApplySecurityGroupsToLoadBalancerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `SecurityGroups` | list<string> | yes |  | The IDs of the security groups to associate with the load balancer. Note that you cannot specify the name of the security group. |

Response (`ApplySecurityGroupsToLoadBalancerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecurityGroups` | list<string> |  | The IDs of the security groups associated with the load balancer. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidSecurityGroupException`](shapes-1.md#invalidsecuritygroupexception)

Example from the model (`smithy.api#examples` of `ApplySecurityGroupsToLoadBalancer`, lines 317-331 of the model file, verbatim): To associate a security group with a load balancer in a VPC

```json
          {
            "title": "To associate a security group with a load balancer in a VPC",
            "documentation": "This example associates a security group with the specified load balancer in a VPC.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "SecurityGroups": [
                "sg-fc448899"
              ]
            },
            "output": {
              "SecurityGroups": [
                "sg-fc448899"
              ]
            }
          }
```

### `AttachLoadBalancerToSubnets`

- Adds one or more subnets to the set of configured subnets for the specified load balancer.<br>The load balancer evenly distributes requests across all registered subnets. For more information, see [Add or Remove Subnets for Your Load Balancer in a VPC](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-manage-subnets.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=AttachLoadBalancerToSubnets`
- CLI: `aws elb attach-load-balancer-to-subnets`
- boto3: `attach_load_balancer_to_subnets` (client `elb`)
- IAM actions: `elasticloadbalancing:AttachLoadBalancerToSubnets`

Request (`AttachLoadBalancerToSubnetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `Subnets` | list<string> | yes |  | The IDs of the subnets to add. You can add only one subnet per Availability Zone. |

Response (`AttachLoadBalancerToSubnetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subnets` | list<string> |  | The IDs of the subnets attached to the load balancer. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidSubnetException`](shapes-1.md#invalidsubnetexception), [`SubnetNotFoundException`](shapes-1.md#subnetnotfoundexception)

Example from the model (`smithy.api#examples` of `AttachLoadBalancerToSubnets`, lines 398-413 of the model file, verbatim): To attach subnets to a load balancer

```json
          {
            "title": "To attach subnets to a load balancer",
            "documentation": "This example adds the specified subnet to the set of configured subnets for the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Subnets": [
                "subnet-0ecac448"
              ]
            },
            "output": {
              "Subnets": [
                "subnet-15aaab61",
                "subnet-0ecac448"
              ]
            }
          }
```

### `ConfigureHealthCheck`

- Specifies the health check settings to use when evaluating the health state of your EC2 instances.<br>For more information, see [Configure Health Checks for Your Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-healthchecks.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=ConfigureHealthCheck`
- CLI: `aws elb configure-health-check`
- boto3: `configure_health_check` (client `elb`)
- IAM actions: `elasticloadbalancing:ConfigureHealthCheck`

Request (`ConfigureHealthCheckInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `HealthCheck` | [HealthCheck](shapes-1.md#healthcheck) | yes |  | The configuration information. |

Response (`ConfigureHealthCheckOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HealthCheck` | [HealthCheck](shapes-1.md#healthcheck) |  | The updated health check. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception)

Example from the model (`smithy.api#examples` of `ConfigureHealthCheck`, lines 535-557 of the model file, verbatim): To specify the health check settings for your backend EC2 instances

```json
          {
            "title": "To specify the health check settings for your backend EC2 instances",
            "documentation": "This example specifies the health check settings used to evaluate the health of your backend EC2 instances.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "HealthCheck": {
                "Target": "HTTP:80/png",
                "Interval": 30,
                "Timeout": 3,
                "UnhealthyThreshold": 2,
                "HealthyThreshold": 2
              }
            },
            "output": {
              "HealthCheck": {
                "HealthyThreshold": 2,
                "Interval": 30,
                "Target": "HTTP:80/png",
                "Timeout": 3,
                "UnhealthyThreshold": 2
              }
            }
          }
```

### `CreateAppCookieStickinessPolicy`

- Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated cookie. This policy can be associated only with HTTP/HTTPS listeners.<br>This policy is similar to the policy created by CreateLBCookieStickinessPolicy, except that the lifetime of the special Elastic Load Balancing cookie, `AWSELB`, follows the lifetime of the application-generated cookie specified in the policy configuration. The load balancer only inserts a new stickiness cookie when the application response includes a new application cookie.<br>If the application cookie is explicitly removed or expires, the session stops being sticky until a new application cookie is issued.<br>For more information, see [Application-Controlled Session Stickiness](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html#enable-sticky-sessions-application) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=CreateAppCookieStickinessPolicy`
- CLI: `aws elb create-app-cookie-stickiness-policy`
- boto3: `create_app_cookie_stickiness_policy` (client `elb`)
- IAM actions: `elasticloadbalancing:CreateAppCookieStickinessPolicy`

Request (`CreateAppCookieStickinessPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `PolicyName` | string | yes |  | The name of the policy being created. Policy names must consist of alphanumeric characters and dashes (-). This name must be unique within the set of policies for this load balancer. |
| `CookieName` | string | yes |  | The name of the application cookie used for stickiness. |

Response (`CreateAppCookieStickinessPolicyOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`DuplicatePolicyNameException`](shapes-1.md#duplicatepolicynameexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`TooManyPoliciesException`](shapes-1.md#toomanypoliciesexception)

Example from the model (`smithy.api#examples` of `CreateAppCookieStickinessPolicy`, lines 744-752 of the model file, verbatim): To generate a stickiness policy for your load balancer

```json
          {
            "title": "To generate a stickiness policy for your load balancer",
            "documentation": "This example generates a stickiness policy that follows the sticky session lifetimes of the application-generated cookie.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "PolicyName": "my-app-cookie-policy",
              "CookieName": "my-app-cookie"
            }
          }
```

### `CreateLBCookieStickinessPolicy`

- Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners.<br>When a load balancer implements this policy, the load balancer uses a special cookie to track the instance for each request. When the load balancer receives a request, it first checks to see if this cookie is present in the request. If so, the load balancer sends the request to the application server specified in the cookie. If not, the load balancer sends the request to a server that is chosen based on the existing load-balancing algorithm.<br>A cookie is inserted into the response for binding subsequent requests from the same user to that server. The validity of the cookie is based on the cookie expiration time, which is specified in the policy configuration.<br>For more information, see [Duration-Based Session Stickiness](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html#enable-sticky-sessions-duration) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=CreateLBCookieStickinessPolicy`
- CLI: `aws elb create-lb-cookie-stickiness-policy`
- boto3: `create_lb_cookie_stickiness_policy` (client `elb`)
- IAM actions: `elasticloadbalancing:CreateLBCookieStickinessPolicy`

Request (`CreateLBCookieStickinessPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `PolicyName` | string | yes |  | The name of the policy being created. Policy names must consist of alphanumeric characters and dashes (-). This name must be unique within the set of policies for this load balancer. |
| `CookieExpirationPeriod` | long | no |  | The time period, in seconds, after which the cookie should be considered stale. If you do not specify this parameter, the default value is 0, which indicates that the sticky session should last for the duration of the browser session. |

Response (`CreateLBCookieStickinessPolicyOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`DuplicatePolicyNameException`](shapes-1.md#duplicatepolicynameexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`TooManyPoliciesException`](shapes-1.md#toomanypoliciesexception)

Example from the model (`smithy.api#examples` of `CreateLBCookieStickinessPolicy`, lines 819-827 of the model file, verbatim): To generate a duration-based stickiness policy for your load balancer

```json
          {
            "title": "To generate a duration-based stickiness policy for your load balancer",
            "documentation": "This example generates a stickiness policy with sticky session lifetimes controlled by the specified expiration period.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "PolicyName": "my-duration-cookie-policy",
              "CookieExpirationPeriod": 60
            }
          }
```

### `CreateLoadBalancer`

- Creates a Classic Load Balancer.<br>You can add listeners, security groups, subnets, and tags when you create your load balancer, or you can add them later using CreateLoadBalancerListeners, ApplySecurityGroupsToLoadBalancer, AttachLoadBalancerToSubnets, and AddTags.<br>To describe your current load balancers, see DescribeLoadBalancers. When you are finished with a load balancer, you can delete it using DeleteLoadBalancer.<br>You can create up to 20 load balancers per region per account. You can request an increase for the number of load balancers for your account. For more information, see [Limits for Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-limits.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=CreateLoadBalancer`
- CLI: `aws elb create-load-balancer`
- boto3: `create_load_balancer` (client `elb`)
- IAM actions: `elasticloadbalancing:AddTags`, `elasticloadbalancing:CreateLoadBalancer`

Request (`CreateAccessPointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer.<br>This name must be unique within your set of load balancers for the region, must have a maximum of 32 characters, must contain only alphanumeric characters or hyphens, and cannot begin or end with a hyphen. |
| `Listeners` | list<[Listener](shapes-1.md#listener)> | yes |  | The listeners.<br>For more information, see [Listeners for Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-listener-config.html) in the Classic Load Balancers Guide. |
| `AvailabilityZones` | list<string> | no |  | One or more Availability Zones from the same region as the load balancer.<br>You must specify at least one Availability Zone.<br>You can add more Availability Zones after you create the load balancer using EnableAvailabilityZonesForLoadBalancer. |
| `Subnets` | list<string> | no |  | The IDs of the subnets in your VPC to attach to the load balancer. Specify one subnet per Availability Zone specified in `AvailabilityZones`. |
| `SecurityGroups` | list<string> | no |  | The IDs of the security groups to assign to the load balancer. |
| `Scheme` | string | no |  | The type of a load balancer. Valid only for load balancers in a VPC.<br>By default, Elastic Load Balancing creates an Internet-facing load balancer with a DNS name that resolves to public IP addresses. For more information about Internet-facing and Internal load balancers, see [Load Balancer Scheme](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html#load-balancer-scheme) in the Elastic Load Balancing User Guide.<br>Specify `internal` to create a load balancer with a DNS name that resolves to private IP addresses. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 1.. | A list of tags to assign to the load balancer.<br>For more information about tagging your load balancer, see [Tag Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/add-remove-tags.html) in the Classic Load Balancers Guide. |

Response (`CreateAccessPointOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DNSName` | string |  | The DNS name of the load balancer. |

Errors: [`CertificateNotFoundException`](shapes-1.md#certificatenotfoundexception), [`DuplicateAccessPointNameException`](shapes-1.md#duplicateaccesspointnameexception), [`DuplicateTagKeysException`](shapes-1.md#duplicatetagkeysexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`InvalidSchemeException`](shapes-1.md#invalidschemeexception), [`InvalidSecurityGroupException`](shapes-1.md#invalidsecuritygroupexception), [`InvalidSubnetException`](shapes-1.md#invalidsubnetexception), [`OperationNotPermittedException`](shapes-1.md#operationnotpermittedexception), [`SubnetNotFoundException`](shapes-1.md#subnetnotfoundexception), [`TooManyAccessPointsException`](shapes-1.md#toomanyaccesspointsexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception), [`UnsupportedProtocolException`](shapes-1.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `CreateLoadBalancer`, lines 917-940 of the model file, verbatim): To create an HTTP load balancer in a VPC

```json
          {
            "title": "To create an HTTP load balancer in a VPC",
            "documentation": "This example creates a load balancer with an HTTP listener in a VPC.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "LoadBalancerPort": 80,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80
                }
              ],
              "Subnets": [
                "subnet-15aaab61"
              ],
              "SecurityGroups": [
                "sg-a61988c3"
              ]
            },
            "output": {
              "DNSName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancer`, lines 941-961 of the model file, verbatim): To create an HTTP load balancer in EC2-Classic

```json
          {
            "title": "To create an HTTP load balancer in EC2-Classic",
            "documentation": "This example creates a load balancer with an HTTP listener in EC2-Classic.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "LoadBalancerPort": 80,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80
                }
              ],
              "AvailabilityZones": [
                "us-west-2a"
              ]
            },
            "output": {
              "DNSName": "my-load-balancer-123456789.us-west-2.elb.amazonaws.com"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancer`, lines 962-992 of the model file, verbatim): To create an HTTPS load balancer in a VPC

```json
          {
            "title": "To create an HTTPS load balancer in a VPC",
            "documentation": "This example creates a load balancer with an HTTPS listener in a VPC.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "LoadBalancerPort": 80,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80
                },
                {
                  "Protocol": "HTTPS",
                  "LoadBalancerPort": 443,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80,
                  "SSLCertificateId": "arn:aws:iam::123456789012:server-certificate/my-server-cert"
                }
              ],
              "Subnets": [
                "subnet-15aaab61"
              ],
              "SecurityGroups": [
                "sg-a61988c3"
              ]
            },
            "output": {
              "DNSName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancer`, lines 993-1020 of the model file, verbatim): To create an HTTPS load balancer in EC2-Classic

```json
          {
            "title": "To create an HTTPS load balancer in EC2-Classic",
            "documentation": "This example creates a load balancer with an HTTPS listener in EC2-Classic.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "LoadBalancerPort": 80,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80
                },
                {
                  "Protocol": "HTTPS",
                  "LoadBalancerPort": 443,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80,
                  "SSLCertificateId": "arn:aws:iam::123456789012:server-certificate/my-server-cert"
                }
              ],
              "AvailabilityZones": [
                "us-west-2a"
              ]
            },
            "output": {
              "DNSName": "my-load-balancer-123456789.us-west-2.elb.amazonaws.com"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancer`, lines 1021-1045 of the model file, verbatim): To create an internal load balancer

```json
          {
            "title": "To create an internal load balancer",
            "documentation": "This example creates an internal load balancer with an HTTP listener in a VPC.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "LoadBalancerPort": 80,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80
                }
              ],
              "Subnets": [
                "subnet-15aaab61"
              ],
              "SecurityGroups": [
                "sg-a61988c3"
              ],
              "Scheme": "internal"
            },
            "output": {
              "DNSName": "internal-my-load-balancer-123456789.us-west-2.elb.amazonaws.com"
            }
          }
```

### `CreateLoadBalancerListeners`

- Creates one or more listeners for the specified load balancer. If a listener with the specified port does not already exist, it is created; otherwise, the properties of the new listener must match the properties of the existing listener.<br>For more information, see [Listeners for Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-listener-config.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=CreateLoadBalancerListeners`
- CLI: `aws elb create-load-balancer-listeners`
- boto3: `create_load_balancer_listeners` (client `elb`)
- IAM actions: `elasticloadbalancing:CreateLoadBalancerListeners`

Request (`CreateLoadBalancerListenerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `Listeners` | list<[Listener](shapes-1.md#listener)> | yes |  | The listeners. |

Response (`CreateLoadBalancerListenerOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`CertificateNotFoundException`](shapes-1.md#certificatenotfoundexception), [`DuplicateListenerException`](shapes-1.md#duplicatelistenerexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`UnsupportedProtocolException`](shapes-1.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `CreateLoadBalancerListeners`, lines 1108-1122 of the model file, verbatim): To create an HTTP listener for a load balancer

```json
          {
            "title": "To create an HTTP listener for a load balancer",
            "documentation": "This example creates a listener for your load balancer at port 80 using the HTTP protocol.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Listeners": [
                {
                  "Protocol": "HTTP",
                  "LoadBalancerPort": 80,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancerListeners`, lines 1123-1138 of the model file, verbatim): To create an HTTPS listener for a load balancer

```json
          {
            "title": "To create an HTTPS listener for a load balancer",
            "documentation": "This example creates a listener for your load balancer at port 443 using the HTTPS protocol.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Listeners": [
                {
                  "Protocol": "HTTPS",
                  "LoadBalancerPort": 443,
                  "InstanceProtocol": "HTTP",
                  "InstancePort": 80,
                  "SSLCertificateId": "arn:aws:iam::123456789012:server-certificate/my-server-cert"
                }
              ]
            }
          }
```

### `CreateLoadBalancerPolicy`

- Creates a policy with the specified attributes for the specified load balancer.<br>Policies are settings that are saved for your load balancer and that can be applied to the listener or the application server, depending on the policy type.
- HTTP: `POST /` with `Action=CreateLoadBalancerPolicy`
- CLI: `aws elb create-load-balancer-policy`
- boto3: `create_load_balancer_policy` (client `elb`)
- IAM actions: `elasticloadbalancing:CreateLoadBalancerPolicy`

Request (`CreateLoadBalancerPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `PolicyName` | string | yes |  | The name of the load balancer policy to be created. This name must be unique within the set of policies for this load balancer. |
| `PolicyTypeName` | string | yes |  | The name of the base policy type. To get the list of policy types, use DescribeLoadBalancerPolicyTypes. |
| `PolicyAttributes` | list<[PolicyAttribute](shapes-1.md#policyattribute)> | no |  | The policy attributes. |

Response (`CreateLoadBalancerPolicyOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`DuplicatePolicyNameException`](shapes-1.md#duplicatepolicynameexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`PolicyTypeNotFoundException`](shapes-1.md#policytypenotfoundexception), [`TooManyPoliciesException`](shapes-1.md#toomanypoliciesexception)

Example from the model (`smithy.api#examples` of `CreateLoadBalancerPolicy`, lines 1170-1184 of the model file, verbatim): To create a policy that enables Proxy Protocol on a load balancer

```json
          {
            "title": "To create a policy that enables Proxy Protocol on a load balancer",
            "documentation": "This example creates a policy that enables Proxy Protocol on the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "PolicyName": "my-ProxyProtocol-policy",
              "PolicyTypeName": "ProxyProtocolPolicyType",
              "PolicyAttributes": [
                {
                  "AttributeName": "ProxyProtocol",
                  "AttributeValue": "true"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancerPolicy`, lines 1185-1199 of the model file, verbatim): To create a public key policy

```json
          {
            "title": "To create a public key policy",
            "documentation": "This example creates a public key policy.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "PolicyName": "my-PublicKey-policy",
              "PolicyTypeName": "PublicKeyPolicyType",
              "PolicyAttributes": [
                {
                  "AttributeName": "PublicKey",
                  "AttributeValue": "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAwAYUjnfyEyXr1pxjhFWBpMlggUcqoi3kl+dS74kj//c6x7ROtusUaeQCTgIUkayttRDWchuqo1pHC1u+n5xxXnBBe2ejbb2WRsKIQ5rXEeixsjFpFsojpSQKkzhVGI6mJVZBJDVKSHmswnwLBdofLhzvllpovBPTHe+o4haAWvDBALJU0pkSI1FecPHcs2hwxf14zHoXy1e2k36A64nXW43wtfx5qcVSIxtCEOjnYRg7RPvybaGfQ+v6Iaxb/+7J5kEvZhTFQId+bSiJImF1FSUT1W1xwzBZPUbcUkkXDj45vC2s3Z8E+Lk7a3uZhvsQHLZnrfuWjBWGWvZ/MhZYgEXAMPLE"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateLoadBalancerPolicy`, lines 1200-1214 of the model file, verbatim): To create a backend server authentication policy

```json
          {
            "title": "To create a backend server authentication policy",
            "documentation": "This example creates a backend server authentication policy that enables authentication on your backend instance using a public key policy.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "PolicyName": "my-authentication-policy",
              "PolicyTypeName": "BackendServerAuthenticationPolicyType",
              "PolicyAttributes": [
                {
                  "AttributeName": "PublicKeyPolicyName",
                  "AttributeValue": "my-PublicKey-policy"
                }
              ]
            }
          }
```

### `DeleteLoadBalancer`

- Deletes the specified load balancer.<br>If you are attempting to recreate a load balancer, you must reconfigure all settings. The DNS name associated with a deleted load balancer are no longer usable. The name and associated DNS record of the deleted load balancer no longer exist and traffic sent to any of its IP addresses is no longer delivered to your instances.<br>If the load balancer does not exist or has already been deleted, the call to `DeleteLoadBalancer` still succeeds.
- HTTP: `POST /` with `Action=DeleteLoadBalancer`
- CLI: `aws elb delete-load-balancer`
- boto3: `delete_load_balancer` (client `elb`)
- IAM actions: `elasticloadbalancing:DeleteLoadBalancer`

Request (`DeleteAccessPointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |

Response (`DeleteAccessPointOutput`):

(no members)

Example from the model (`smithy.api#examples` of `DeleteLoadBalancer`, lines 1328-1334 of the model file, verbatim): To delete a load balancer

```json
          {
            "title": "To delete a load balancer",
            "documentation": "This example deletes the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer"
            }
          }
```

### `DeleteLoadBalancerListeners`

- Deletes the specified listeners from the specified load balancer.
- HTTP: `POST /` with `Action=DeleteLoadBalancerListeners`
- CLI: `aws elb delete-load-balancer-listeners`
- boto3: `delete_load_balancer_listeners` (client `elb`)
- IAM actions: `elasticloadbalancing:DeleteLoadBalancerListeners`

Request (`DeleteLoadBalancerListenerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `LoadBalancerPorts` | list<integer> | yes |  | The client port numbers of the listeners. |

Response (`DeleteLoadBalancerListenerOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteLoadBalancerListeners`, lines 1385-1394 of the model file, verbatim): To delete a listener from your load balancer

```json
          {
            "title": "To delete a listener from your load balancer",
            "documentation": "This example deletes the listener for the specified port from the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "LoadBalancerPorts": [
                80
              ]
            }
          }
```

### `DeleteLoadBalancerPolicy`

- Deletes the specified policy from the specified load balancer. This policy must not be enabled for any listeners.
- HTTP: `POST /` with `Action=DeleteLoadBalancerPolicy`
- CLI: `aws elb delete-load-balancer-policy`
- boto3: `delete_load_balancer_policy` (client `elb`)
- IAM actions: `elasticloadbalancing:DeleteLoadBalancerPolicy`

Request (`DeleteLoadBalancerPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `PolicyName` | string | yes |  | The name of the policy. |

Response (`DeleteLoadBalancerPolicyOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception)

Example from the model (`smithy.api#examples` of `DeleteLoadBalancerPolicy`, lines 1417-1424 of the model file, verbatim): To delete a policy from your load balancer

```json
          {
            "title": "To delete a policy from your load balancer",
            "documentation": "This example deletes the specified policy from the specified load balancer. The policy must not be enabled on any listener.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "PolicyName": "my-duration-cookie-policy"
            }
          }
```

### `DeregisterInstancesFromLoadBalancer`

- Deregisters the specified instances from the specified load balancer. After the instance is deregistered, it no longer receives traffic from the load balancer.<br>You can use DescribeLoadBalancers to verify that the instance is deregistered from the load balancer.<br>For more information, see [Register or De-Register EC2 Instances](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-deregister-register-instances.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=DeregisterInstancesFromLoadBalancer`
- CLI: `aws elb deregister-instances-from-load-balancer`
- boto3: `deregister_instances_from_load_balancer` (client `elb`)
- IAM actions: `elasticloadbalancing:DeregisterInstancesFromLoadBalancer`

Request (`DeregisterEndPointsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `Instances` | list<[Instance](shapes-1.md#instance)> | yes |  | The IDs of the instances. |

Response (`DeregisterEndPointsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[Instance](shapes-1.md#instance)> |  | The remaining instances registered with the load balancer. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidEndPointException`](shapes-1.md#invalidendpointexception)

Example from the model (`smithy.api#examples` of `DeregisterInstancesFromLoadBalancer`, lines 1533-1554 of the model file, verbatim): To deregister instances from a load balancer

```json
          {
            "title": "To deregister instances from a load balancer",
            "documentation": "This example deregisters the specified instance from the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Instances": [
                {
                  "InstanceId": "i-d6f6fae3"
                }
              ]
            },
            "output": {
              "Instances": [
                {
                  "InstanceId": "i-207d9717"
                },
                {
                  "InstanceId": "i-afefb49b"
                }
              ]
            }
          }
```

### `DescribeAccountLimits`

- Describes the current Elastic Load Balancing resource limits for your AWS account.<br>For more information, see [Limits for Your Classic Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-limits.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=DescribeAccountLimits`
- CLI: `aws elb describe-account-limits`
- boto3: `describe_account_limits` (client `elb`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DescribeAccountLimitsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call. |

Response (`DescribeAccountLimitsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Limits` | list<[Limit](shapes-1.md#limit)> |  | Information about the limits. |
| `NextMarker` | string |  | The marker to use when requesting the next set of results. If there are no additional results, the string is empty. |

### `DescribeInstanceHealth`

- Describes the state of the specified instances with respect to the specified load balancer. If no instances are specified, the call describes the state of all instances that are currently registered with the load balancer. If instances are specified, their state is returned even if they are no longer registered with the load balancer. The state of terminated instances is not returned.
- HTTP: `POST /` with `Action=DescribeInstanceHealth`
- CLI: `aws elb describe-instance-health`
- boto3: `describe_instance_health` (client `elb`)
- IAM actions: `elasticloadbalancing:DescribeInstanceHealth`

Request (`DescribeEndPointStateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `Instances` | list<[Instance](shapes-1.md#instance)> | no |  | The IDs of the instances. |

Response (`DescribeEndPointStateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InstanceStates` | list<[InstanceState](shapes-1.md#instancestate)> |  | Information about the health of the instances. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidEndPointException`](shapes-1.md#invalidendpointexception)

Example from the model (`smithy.api#examples` of `DescribeInstanceHealth`, lines 1714-1736 of the model file, verbatim): To describe the health of the instances for a load balancer

```json
          {
            "title": "To describe the health of the instances for a load balancer",
            "documentation": "This example describes the health of the instances for the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer"
            },
            "output": {
              "InstanceStates": [
                {
                  "InstanceId": "i-207d9717",
                  "ReasonCode": "N/A",
                  "State": "InService",
                  "Description": "N/A"
                },
                {
                  "InstanceId": "i-afefb49b",
                  "ReasonCode": "N/A",
                  "State": "InService",
                  "Description": "N/A"
                }
              ]
            }
          }
```

### `DescribeLoadBalancerAttributes`

- Describes the attributes for the specified load balancer.
- HTTP: `POST /` with `Action=DescribeLoadBalancerAttributes`
- CLI: `aws elb describe-load-balancer-attributes`
- boto3: `describe_load_balancer_attributes` (client `elb`)
- IAM actions: `elasticloadbalancing:DescribeLoadBalancerAttributes`

Request (`DescribeLoadBalancerAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |

Response (`DescribeLoadBalancerAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadBalancerAttributes` | [LoadBalancerAttributes](shapes-1.md#loadbalancerattributes) |  | Information about the load balancer attributes. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`LoadBalancerAttributeNotFoundException`](shapes-1.md#loadbalancerattributenotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancerAttributes`, lines 1821-1844 of the model file, verbatim): To describe the attributes of a load balancer

```json
          {
            "title": "To describe the attributes of a load balancer",
            "documentation": "This example describes the attributes of the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer"
            },
            "output": {
              "LoadBalancerAttributes": {
                "ConnectionDraining": {
                  "Enabled": false,
                  "Timeout": 300
                },
                "CrossZoneLoadBalancing": {
                  "Enabled": false
                },
                "ConnectionSettings": {
                  "IdleTimeout": 60
                },
                "AccessLog": {
                  "Enabled": false
                }
              }
            }
          }
```

### `DescribeLoadBalancerPolicies`

- Describes the specified policies.<br>If you specify a load balancer name, the action returns the descriptions of all policies created for the load balancer. If you specify a policy name associated with your load balancer, the action returns the description of that policy. If you don't specify a load balancer name, the action returns descriptions of the specified sample policies, or descriptions of all sample policies. The names of the sample policies have the `ELBSample-` prefix.
- HTTP: `POST /` with `Action=DescribeLoadBalancerPolicies`
- CLI: `aws elb describe-load-balancer-policies`
- boto3: `describe_load_balancer_policies` (client `elb`)
- IAM actions: `elasticloadbalancing:DescribeLoadBalancerPolicies`

Request (`DescribeLoadBalancerPoliciesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | no |  | The name of the load balancer. |
| `PolicyNames` | list<string> | no |  | The names of the policies. |

Response (`DescribeLoadBalancerPoliciesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyDescriptions` | list<[PolicyDescription](shapes-1.md#policydescription)> |  | Information about the policies. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancerPolicies`, lines 1898-1921 of the model file, verbatim): To describe a policy associated with a load balancer

```json
          {
            "title": "To describe a policy associated with a load balancer",
            "documentation": "This example describes the specified policy associated with the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "PolicyNames": [
                "my-authentication-policy"
              ]
            },
            "output": {
              "PolicyDescriptions": [
                {
                  "PolicyAttributeDescriptions": [
                    {
                      "AttributeName": "PublicKeyPolicyName",
                      "AttributeValue": "my-PublicKey-policy"
                    }
                  ],
                  "PolicyName": "my-authentication-policy",
                  "PolicyTypeName": "BackendServerAuthenticationPolicyType"
                }
              ]
            }
          }
```

### `DescribeLoadBalancerPolicyTypes`

- Describes the specified load balancer policy types or all load balancer policy types.<br>The description of each type indicates how it can be used. For example, some policies can be used only with layer 7 listeners, some policies can be used only with layer 4 listeners, and some policies can be used only with your EC2 instances.<br>You can use CreateLoadBalancerPolicy to create a policy configuration for any of these policy types. Then, depending on the policy type, use either SetLoadBalancerPoliciesOfListener or SetLoadBalancerPoliciesForBackendServer to set the policy.
- HTTP: `POST /` with `Action=DescribeLoadBalancerPolicyTypes`
- CLI: `aws elb describe-load-balancer-policy-types`
- boto3: `describe_load_balancer_policy_types` (client `elb`)
- IAM actions: `elasticloadbalancing:DescribeLoadBalancerPolicyTypes`

Request (`DescribeLoadBalancerPolicyTypesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyTypeNames` | list<string> | no |  | The names of the policy types. If no names are specified, describes all policy types defined by Elastic Load Balancing. |

Response (`DescribeLoadBalancerPolicyTypesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyTypeDescriptions` | list<[PolicyTypeDescription](shapes-1.md#policytypedescription)> |  | Information about the policy types. |

Errors: [`PolicyTypeNotFoundException`](shapes-1.md#policytypenotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancerPolicyTypes`, lines 1977-2000 of the model file, verbatim): To describe a load balancer policy type defined by Elastic Load Balancing

```json
          {
            "title": "To describe a load balancer policy type defined by Elastic Load Balancing",
            "documentation": "This example describes the specified load balancer policy type.",
            "input": {
              "PolicyTypeNames": [
                "ProxyProtocolPolicyType"
              ]
            },
            "output": {
              "PolicyTypeDescriptions": [
                {
                  "PolicyAttributeTypeDescriptions": [
                    {
                      "Cardinality": "ONE",
                      "AttributeName": "ProxyProtocol",
                      "AttributeType": "Boolean"
                    }
                  ],
                  "PolicyTypeName": "ProxyProtocolPolicyType",
                  "Description": "Policy that controls whether to include the IP address and port of the originating request for TCP messages. This policy operates on TCP listeners only."
                }
              ]
            }
          }
```

### `DescribeLoadBalancers`

- Describes the specified the load balancers. If no load balancers are specified, the call describes all of your load balancers.
- HTTP: `POST /` with `Action=DescribeLoadBalancers`
- CLI: `aws elb describe-load-balancers`
- boto3: `describe_load_balancers` (client `elb`)
- IAM actions: `elasticloadbalancing:DescribeLoadBalancers`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `LoadBalancerDescriptions`

Request (`DescribeAccessPointsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerNames` | list<string> | no |  | The names of the load balancers. |
| `Marker` | string | no |  | The marker for the next set of results. (You received this marker from a previous call.) |
| `PageSize` | integer | no | range 1..400 | The maximum number of results to return with this call (a number from 1 to 400). The default is 400. |

Response (`DescribeAccessPointsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadBalancerDescriptions` | list<[LoadBalancerDescription](shapes-1.md#loadbalancerdescription)> |  | Information about the load balancers. |
| `NextMarker` | string |  | The marker to use when requesting the next set of results. If there are no additional results, the string is empty. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`DependencyThrottleException`](shapes-1.md#dependencythrottleexception)

Example from the model (`smithy.api#examples` of `DescribeLoadBalancers`, lines 2053-2149 of the model file, verbatim): To describe one of your load balancers

```json
          {
            "title": "To describe one of your load balancers",
            "documentation": "This example describes the specified load balancer.",
            "input": {
              "LoadBalancerNames": [
                "my-load-balancer"
              ]
            },
            "output": {
              "LoadBalancerDescriptions": [
                {
                  "Subnets": [
                    "subnet-15aaab61"
                  ],
                  "CanonicalHostedZoneNameID": "Z3DZXE0EXAMPLE",
                  "CanonicalHostedZoneName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com",
                  "ListenerDescriptions": [
                    {
                      "Listener": {
                        "InstancePort": 80,
                        "LoadBalancerPort": 80,
                        "Protocol": "HTTP",
                        "InstanceProtocol": "HTTP"
                      },
                      "PolicyNames": []
                    },
                    {
                      "Listener": {
                        "InstancePort": 443,
                        "SSLCertificateId": "arn:aws:iam::123456789012:server-certificate/my-server-cert",
                        "LoadBalancerPort": 443,
                        "Protocol": "HTTPS",
                        "InstanceProtocol": "HTTPS"
                      },
                      "PolicyNames": [
                        "ELBSecurityPolicy-2015-03"
                      ]
                    }
                  ],
                  "HealthCheck": {
                    "HealthyThreshold": 2,
                    "Interval": 30,
                    "Target": "HTTP:80/png",
                    "Timeout": 3,
                    "UnhealthyThreshold": 2
                  },
                  "VPCId": "vpc-a01106c2",
                  "BackendServerDescriptions": [
                    {
                      "InstancePort": 80,
                      "PolicyNames": [
                        "my-ProxyProtocol-policy"
                      ]
                    }
                  ],
                  "Instances": [
                    {
                      "InstanceId": "i-207d9717"
                    },
                    {
                      "InstanceId": "i-afefb49b"
                    }
                  ],
                  "DNSName": "my-load-balancer-1234567890.us-west-2.elb.amazonaws.com",
                  "SecurityGroups": [
                    "sg-a61988c3"
                  ],
                  "Policies": {
                    "LBCookieStickinessPolicies": [
                      {
                        "PolicyName": "my-duration-cookie-policy",
                        "CookieExpirationPeriod": 60
                      }
                    ],
                    "AppCookieStickinessPolicies": [],
                    "OtherPolicies": [
                      "my-PublicKey-policy",
                      "my-authentication-policy",
                      "my-SSLNegotiation-policy",
                      "my-ProxyProtocol-policy",
                      "ELBSecurityPolicy-2015-03"
                    ]
                  },
                  "LoadBalancerName": "my-load-balancer",
                  "CreatedTime": "2015-03-19T03:24:02.650Z",
                  "AvailabilityZones": [
                    "us-west-2a"
                  ],
                  "Scheme": "internet-facing",
                  "SourceSecurityGroup": {
                    "OwnerAlias": "123456789012",
                    "GroupName": "my-elb-sg"
                  }
                }
              ]
            }
          }
```

### `DescribeTags`

- Describes the tags associated with the specified load balancers.
- HTTP: `POST /` with `Action=DescribeTags`
- CLI: `aws elb describe-tags`
- boto3: `describe_tags` (client `elb`)
- IAM actions: `elasticloadbalancing:DescribeTags`

Request (`DescribeTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerNames` | list<string> | yes | length 1..20 | The names of the load balancers. |

Response (`DescribeTagsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagDescriptions` | list<[TagDescription](shapes-1.md#tagdescription)> |  | Information about the tags. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception)

Example from the model (`smithy.api#examples` of `DescribeTags`, lines 2202-2227 of the model file, verbatim): To describe the tags for a load balancer

```json
          {
            "title": "To describe the tags for a load balancer",
            "documentation": "This example describes the tags for the specified load balancer.",
            "input": {
              "LoadBalancerNames": [
                "my-load-balancer"
              ]
            },
            "output": {
              "TagDescriptions": [
                {
                  "Tags": [
                    {
                      "Key": "project",
                      "Value": "lima"
                    },
                    {
                      "Key": "department",
                      "Value": "digital-media"
                    }
                  ],
                  "LoadBalancerName": "my-load-balancer"
                }
              ]
            }
          }
```

### `DetachLoadBalancerFromSubnets`

- Removes the specified subnets from the set of configured subnets for the load balancer.<br>After a subnet is removed, all EC2 instances registered with the load balancer in the removed subnet go into the `OutOfService` state. Then, the load balancer balances the traffic among the remaining routable subnets.
- HTTP: `POST /` with `Action=DetachLoadBalancerFromSubnets`
- CLI: `aws elb detach-load-balancer-from-subnets`
- boto3: `detach_load_balancer_from_subnets` (client `elb`)
- IAM actions: `elasticloadbalancing:DetachLoadBalancerFromSubnets`

Request (`DetachLoadBalancerFromSubnetsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `Subnets` | list<string> | yes |  | The IDs of the subnets. |

Response (`DetachLoadBalancerFromSubnetsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Subnets` | list<string> |  | The IDs of the remaining subnets for the load balancer. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception)

Example from the model (`smithy.api#examples` of `DetachLoadBalancerFromSubnets`, lines 2284-2298 of the model file, verbatim): To detach a load balancer from a subnet

```json
          {
            "title": "To detach a load balancer from a subnet",
            "documentation": "This example detaches the specified load balancer from the specified subnet.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Subnets": [
                "subnet-0ecac448"
              ]
            },
            "output": {
              "Subnets": [
                "subnet-15aaab61"
              ]
            }
          }
```

### `DisableAvailabilityZonesForLoadBalancer`

- Removes the specified Availability Zones from the set of Availability Zones for the specified load balancer in EC2-Classic or a default VPC.<br>For load balancers in a non-default VPC, use DetachLoadBalancerFromSubnets.<br>There must be at least one Availability Zone registered with a load balancer at all times. After an Availability Zone is removed, all instances registered with the load balancer that are in the removed Availability Zone go into the `OutOfService` state. Then, the load balancer attempts to equally balance the traffic among its remaining Availability Zones.<br>For more information, see [Add or Remove Availability Zones](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-disable-az.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=DisableAvailabilityZonesForLoadBalancer`
- CLI: `aws elb disable-availability-zones-for-load-balancer`
- boto3: `disable_availability_zones_for_load_balancer` (client `elb`)
- IAM actions: `elasticloadbalancing:DisableAvailabilityZonesForLoadBalancer`

Request (`RemoveAvailabilityZonesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `AvailabilityZones` | list<string> | yes |  | The Availability Zones. |

Response (`RemoveAvailabilityZonesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityZones` | list<string> |  | The remaining Availability Zones for the load balancer. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception)

Example from the model (`smithy.api#examples` of `DisableAvailabilityZonesForLoadBalancer`, lines 2359-2373 of the model file, verbatim): To disable an Availability Zone for a load balancer

```json
          {
            "title": "To disable an Availability Zone for a load balancer",
            "documentation": "This example removes the specified Availability Zone from the set of Availability Zones for the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "AvailabilityZones": [
                "us-west-2a"
              ]
            },
            "output": {
              "AvailabilityZones": [
                "us-west-2b"
              ]
            }
          }
```

### `EnableAvailabilityZonesForLoadBalancer`

- Adds the specified Availability Zones to the set of Availability Zones for the specified load balancer in EC2-Classic or a default VPC.<br>For load balancers in a non-default VPC, use AttachLoadBalancerToSubnets.<br>The load balancer evenly distributes requests across all its registered Availability Zones that contain instances. For more information, see [Add or Remove Availability Zones](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-disable-az.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=EnableAvailabilityZonesForLoadBalancer`
- CLI: `aws elb enable-availability-zones-for-load-balancer`
- boto3: `enable_availability_zones_for_load_balancer` (client `elb`)
- IAM actions: `elasticloadbalancing:EnableAvailabilityZonesForLoadBalancer`

Request (`AddAvailabilityZonesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `AvailabilityZones` | list<string> | yes |  | The Availability Zones. These must be in the same region as the load balancer. |

Response (`AddAvailabilityZonesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AvailabilityZones` | list<string> |  | The updated list of Availability Zones for the load balancer. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception)

Example from the model (`smithy.api#examples` of `EnableAvailabilityZonesForLoadBalancer`, lines 3758-3773 of the model file, verbatim): To enable an Availability Zone for a load balancer

```json
          {
            "title": "To enable an Availability Zone for a load balancer",
            "documentation": "This example adds the specified Availability Zone to the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "AvailabilityZones": [
                "us-west-2b"
              ]
            },
            "output": {
              "AvailabilityZones": [
                "us-west-2a",
                "us-west-2b"
              ]
            }
          }
```

### `ModifyLoadBalancerAttributes`

- Modifies the attributes of the specified load balancer.<br>You can modify the load balancer attributes, such as `AccessLogs`, `ConnectionDraining`, and `CrossZoneLoadBalancing` by either enabling or disabling them. Or, you can modify the load balancer attribute `ConnectionSettings` by specifying an idle connection timeout value for your load balancer.<br>For more information, see the following in the Classic Load Balancers Guide:<br>- [Cross-Zone Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-disable-crosszone-lb.html)<br>- [Connection Draining](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/config-conn-drain.html)<br>- [Access Logs](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/access-log-collection.html)<br>- [Idle Connection Timeout](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/config-idle-timeout.html)
- HTTP: `POST /` with `Action=ModifyLoadBalancerAttributes`
- CLI: `aws elb modify-load-balancer-attributes`
- boto3: `modify_load_balancer_attributes` (client `elb`)
- IAM actions: `elasticloadbalancing:ModifyLoadBalancerAttributes`

Request (`ModifyLoadBalancerAttributesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `LoadBalancerAttributes` | [LoadBalancerAttributes](shapes-1.md#loadbalancerattributes) | yes |  | The attributes for the load balancer. |

Response (`ModifyLoadBalancerAttributesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LoadBalancerName` | string |  | The name of the load balancer. |
| `LoadBalancerAttributes` | [LoadBalancerAttributes](shapes-1.md#loadbalancerattributes) |  | Information about the load balancer attributes. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`LoadBalancerAttributeNotFoundException`](shapes-1.md#loadbalancerattributenotfoundexception)

Example from the model (`smithy.api#examples` of `ModifyLoadBalancerAttributes`, lines 4377-4396 of the model file, verbatim): To enable cross-zone load balancing

```json
          {
            "title": "To enable cross-zone load balancing",
            "documentation": "This example enables cross-zone load balancing for the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "LoadBalancerAttributes": {
                "CrossZoneLoadBalancing": {
                  "Enabled": true
                }
              }
            },
            "output": {
              "LoadBalancerName": "my-load-balancer",
              "LoadBalancerAttributes": {
                "CrossZoneLoadBalancing": {
                  "Enabled": true
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `ModifyLoadBalancerAttributes`, lines 4397-4418 of the model file, verbatim): To enable connection draining

```json
          {
            "title": "To enable connection draining",
            "documentation": "This example enables connection draining for the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "LoadBalancerAttributes": {
                "ConnectionDraining": {
                  "Enabled": true,
                  "Timeout": 300
                }
              }
            },
            "output": {
              "LoadBalancerName": "my-load-balancer",
              "LoadBalancerAttributes": {
                "ConnectionDraining": {
                  "Enabled": true,
                  "Timeout": 300
                }
              }
            }
          }
```

### `RegisterInstancesWithLoadBalancer`

- Adds the specified instances to the specified load balancer.<br>The instance must be a running instance in the same network as the load balancer (EC2-Classic or the same VPC). If you have EC2-Classic instances and a load balancer in a VPC with ClassicLink enabled, you can link the EC2-Classic instances to that VPC and then register the linked EC2-Classic instances with the load balancer in the VPC.<br>Note that `RegisterInstanceWithLoadBalancer` completes when the request has been registered. Instance registration takes a little time to complete. To check the state of the registered instances, use DescribeLoadBalancers or DescribeInstanceHealth.<br>After the instance is registered, it starts receiving traffic and requests from the load balancer. Any instance that is not in one of the Availability Zones registered for the load balancer is moved to the `OutOfService` state. If an Availability Zone is added to the load balancer later, any instances registered with the load balancer move to the `InService` state.<br>To deregister instances from a load balancer, use DeregisterInstancesFromLoadBalancer.<br>For more information, see [Register or De-Register EC2 Instances](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-deregister-register-instances.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=RegisterInstancesWithLoadBalancer`
- CLI: `aws elb register-instances-with-load-balancer`
- boto3: `register_instances_with_load_balancer` (client `elb`)
- IAM actions: `elasticloadbalancing:RegisterInstancesWithLoadBalancer`

Request (`RegisterEndPointsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `Instances` | list<[Instance](shapes-1.md#instance)> | yes |  | The IDs of the instances. |

Response (`RegisterEndPointsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Instances` | list<[Instance](shapes-1.md#instance)> |  | The updated list of instances for the load balancer. |

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidEndPointException`](shapes-1.md#invalidendpointexception)

Example from the model (`smithy.api#examples` of `RegisterInstancesWithLoadBalancer`, lines 4802-4826 of the model file, verbatim): To register instances with a load balancer

```json
          {
            "title": "To register instances with a load balancer",
            "documentation": "This example registers the specified instance with the specified load balancer.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "Instances": [
                {
                  "InstanceId": "i-d6f6fae3"
                }
              ]
            },
            "output": {
              "Instances": [
                {
                  "InstanceId": "i-d6f6fae3"
                },
                {
                  "InstanceId": "i-207d9717"
                },
                {
                  "InstanceId": "i-afefb49b"
                }
              ]
            }
          }
```

### `RemoveTags`

- Removes one or more tags from the specified load balancer.
- HTTP: `POST /` with `Action=RemoveTags`
- CLI: `aws elb remove-tags`
- boto3: `remove_tags` (client `elb`)
- IAM actions: `elasticloadbalancing:RemoveTags`

Request (`RemoveTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerNames` | list<string> | yes |  | The name of the load balancer. You can specify a maximum of one load balancer name. |
| `Tags` | list<[TagKeyOnly](shapes-1.md#tagkeyonly)> | yes | length 1.. | The list of tag keys to remove. |

Response (`RemoveTagsOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception)

Example from the model (`smithy.api#examples` of `RemoveTags`, lines 4884-4897 of the model file, verbatim): To remove tags from a load balancer

```json
          {
            "title": "To remove tags from a load balancer",
            "documentation": "This example removes the specified tag from the specified load balancer.",
            "input": {
              "LoadBalancerNames": [
                "my-load-balancer"
              ],
              "Tags": [
                {
                  "Key": "project"
                }
              ]
            }
          }
```

## Notes

- Deprecated: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Non-VPC2VPC.html (retrieved 2026-12-15) states "EC2-Classic was retired on August 15, 2022. If you haven't migrated from EC2-Classic to a VPC, we recommend that you migrate as soon as possible." The Amazon EC2 User Guide document history (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/DocumentHistory.html, retrieved 2026-12-15) lists "EC2-Classic has been deprecated" with the date "August 8, 2023" and says "Amazon VPC replaces EC2-Classic."
- EC2-Classic and ClassicLink in this API: the model text of `CreateLoadBalancer` (the examples titled "To create an HTTP load balancer in EC2-Classic" and "To create an HTTPS load balancer in EC2-Classic"), `DisableAvailabilityZonesForLoadBalancer`, `EnableAvailabilityZonesForLoadBalancer` and `RegisterInstancesWithLoadBalancer` refers to EC2-Classic or ClassicLink and is kept verbatim. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/DocumentHistory.html (retrieved 2026-12-15) describes ClassicLink as "ClassicLink enables you to link your EC2-Classic instance to a VPC in your account."; https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableVpcClassicLink.html (retrieved 2026-12-15) states "This action is deprecated." for the EC2 action that "Enables a VPC for ClassicLink. You can then link EC2-Classic instances to your ClassicLink-enabled VPC to allow communication over private IP addresses." For a load balancer in a VPC, use the `CreateLoadBalancer` examples titled "To create an HTTP load balancer in a VPC" and "To create an HTTPS load balancer in a VPC".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing/service/2012-06-01/elastic-load-balancing-2012-06-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `DescribeAccountLimits`: the entry lists `elasticloadbalancing:DescribeAccountLimits`; the actions table links `elasticloadbalancing:DescribeAccountLimits` to https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/API_DescribeAccountLimits.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elb/2012-06-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing/service/2012-06-01/elastic-load-balancing-2012-06-01.json
---

# Elastic Load Balancing operations (elastic-load-balancing) (part 2/2)

## Signature / Usage

Operations of `elastic-load-balancing` (sdkId `Elastic Load Balancing`, protocol `awsQuery`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `SetLoadBalancerListenerSSLCertificate`

- Sets the certificate that terminates the specified listener's SSL connections. The specified certificate replaces any prior certificate that was used on the same load balancer and port.<br>For more information about updating your SSL certificate, see [Replace the SSL Certificate for Your Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-update-ssl-cert.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=SetLoadBalancerListenerSSLCertificate`
- CLI: `aws elb set-load-balancer-listener-ssl-certificate`
- boto3: `set_load_balancer_listener_ssl_certificate` (client `elb`)
- IAM actions: `elasticloadbalancing:SetLoadBalancerListenerSSLCertificate`

Request (`SetLoadBalancerListenerSSLCertificateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `LoadBalancerPort` | integer | yes | model default `0` | The port that uses the specified SSL certificate. |
| `SSLCertificateId` | string | yes |  | The Amazon Resource Name (ARN) of the SSL certificate. |

Response (`SetLoadBalancerListenerSSLCertificateOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`CertificateNotFoundException`](shapes-1.md#certificatenotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`UnsupportedProtocolException`](shapes-1.md#unsupportedprotocolexception)

Example from the model (`smithy.api#examples` of `SetLoadBalancerListenerSSLCertificate`, lines 4981-4989 of the model file, verbatim): To update the SSL certificate for an HTTPS listener

```json
          {
            "title": "To update the SSL certificate for an HTTPS listener",
            "documentation": "This example replaces the existing SSL certificate for the specified HTTPS listener.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "LoadBalancerPort": 443,
              "SSLCertificateId": "arn:aws:iam::123456789012:server-certificate/new-server-cert"
            }
          }
```

### `SetLoadBalancerPoliciesForBackendServer`

- Replaces the set of policies associated with the specified port on which the EC2 instance is listening with a new set of policies. At this time, only the back-end server authentication policy type can be applied to the instance ports; this policy type is composed of multiple public key policies.<br>Each time you use `SetLoadBalancerPoliciesForBackendServer` to enable the policies, use the `PolicyNames` parameter to list the policies that you want to enable.<br>You can use DescribeLoadBalancers or DescribeLoadBalancerPolicies to verify that the policy is associated with the EC2 instance.<br>For more information about enabling back-end instance authentication, see [Configure Back-end Instance Authentication](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-create-https-ssl-load-balancer.html#configure_backendauth_clt) in the Classic Load Balancers Guide. For more information about Proxy Protocol, see [Configure Proxy Protocol Support](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/enable-proxy-protocol.html) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=SetLoadBalancerPoliciesForBackendServer`
- CLI: `aws elb set-load-balancer-policies-for-backend-server`
- boto3: `set_load_balancer_policies_for_backend_server` (client `elb`)
- IAM actions: `elasticloadbalancing:SetLoadBalancerPoliciesForBackendServer`

Request (`SetLoadBalancerPoliciesForBackendServerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `InstancePort` | integer | yes |  | The port number associated with the EC2 instance. |
| `PolicyNames` | list<string> | yes |  | The names of the policies. If the list is empty, then all current polices are removed from the EC2 instance. |

Response (`SetLoadBalancerPoliciesForBackendServerOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception)

Example from the model (`smithy.api#examples` of `SetLoadBalancerPoliciesForBackendServer`, lines 5054-5064 of the model file, verbatim): To replace the policies associated with a port for a backend instance

```json
          {
            "title": "To replace the policies associated with a port for a backend instance",
            "documentation": "This example replaces the policies that are currently associated with the specified port.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "InstancePort": 80,
              "PolicyNames": [
                "my-ProxyProtocol-policy"
              ]
            }
          }
```

### `SetLoadBalancerPoliciesOfListener`

- Replaces the current set of policies for the specified load balancer port with the specified set of policies.<br>To enable back-end server authentication, use SetLoadBalancerPoliciesForBackendServer.<br>For more information about setting policies, see [Update the SSL Negotiation Configuration](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/ssl-config-update.html), [Duration-Based Session Stickiness](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html#enable-sticky-sessions-duration), and [Application-Controlled Session Stickiness](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-sticky-sessions.html#enable-sticky-sessions-application) in the Classic Load Balancers Guide.
- HTTP: `POST /` with `Action=SetLoadBalancerPoliciesOfListener`
- CLI: `aws elb set-load-balancer-policies-of-listener`
- boto3: `set_load_balancer_policies_of_listener` (client `elb`)
- IAM actions: `elasticloadbalancing:SetLoadBalancerPoliciesOfListener`

Request (`SetLoadBalancerPoliciesOfListenerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LoadBalancerName` | string | yes |  | The name of the load balancer. |
| `LoadBalancerPort` | integer | yes | model default `0` | The external port of the load balancer. |
| `PolicyNames` | list<string> | yes |  | The names of the policies. This list must include all policies to be enabled. If you omit a policy that is currently enabled, it is disabled. If the list is empty, all current policies are disabled. |

Response (`SetLoadBalancerPoliciesOfListenerOutput`):

(no members)

Errors: [`AccessPointNotFoundException`](shapes-1.md#accesspointnotfoundexception), [`InvalidConfigurationRequestException`](shapes-1.md#invalidconfigurationrequestexception), [`ListenerNotFoundException`](shapes-1.md#listenernotfoundexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception)

Example from the model (`smithy.api#examples` of `SetLoadBalancerPoliciesOfListener`, lines 5131-5141 of the model file, verbatim): To replace the policies associated with a listener

```json
          {
            "title": "To replace the policies associated with a listener",
            "documentation": "This example replaces the policies that are currently associated with the specified listener.",
            "input": {
              "LoadBalancerName": "my-load-balancer",
              "LoadBalancerPort": 80,
              "PolicyNames": [
                "my-SSLNegotiation-policy"
              ]
            }
          }
```

## Notes

- Deprecated: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_VPC.Non-VPC2VPC.html (retrieved 2026-12-15) states "EC2-Classic was retired on August 15, 2022. If you haven't migrated from EC2-Classic to a VPC, we recommend that you migrate as soon as possible." The Amazon EC2 User Guide document history (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/DocumentHistory.html, retrieved 2026-12-15) lists "EC2-Classic has been deprecated" with the date "August 8, 2023" and says "Amazon VPC replaces EC2-Classic."
- EC2-Classic and ClassicLink in this API: the model text of `CreateLoadBalancer` (the examples titled "To create an HTTP load balancer in EC2-Classic" and "To create an HTTPS load balancer in EC2-Classic"), `DisableAvailabilityZonesForLoadBalancer`, `EnableAvailabilityZonesForLoadBalancer` and `RegisterInstancesWithLoadBalancer` refers to EC2-Classic or ClassicLink and is kept verbatim. https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/DocumentHistory.html (retrieved 2026-12-15) describes ClassicLink as "ClassicLink enables you to link your EC2-Classic instance to a VPC in your account."; https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_EnableVpcClassicLink.html (retrieved 2026-12-15) states "This action is deprecated." for the EC2 action that "Enables a VPC for ClassicLink. You can then link EC2-Classic instances to your ClassicLink-enabled VPC to allow communication over private IP addresses." For a load balancer in a VPC, use the `CreateLoadBalancer` examples titled "To create an HTTP load balancer in a VPC" and "To create an HTTPS load balancer in a VPC".
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing/service/2012-06-01/elastic-load-balancing-2012-06-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/elb/2012-06-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)

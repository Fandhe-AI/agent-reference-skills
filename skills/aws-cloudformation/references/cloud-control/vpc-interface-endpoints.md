---
source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/vpc-interface-endpoints.html
---

# Cloud Control API and interface VPC endpoints (AWS PrivateLink)

## Signature / Usage

You can use AWS PrivateLink to create a private connection between your VPC and AWS Cloud Control API. You can access Cloud Control API as if it were in your VPC, without the use of an internet gateway, NAT device, VPN connection, or Direct Connect connection. Instances in your VPC don't need public IP addresses to access Cloud Control API.

You establish this private connection by creating an *interface endpoint*, powered by AWS PrivateLink. We create an endpoint network interface in each subnet that you enable for the interface endpoint. These are requester-managed network interfaces that serve as the entry point for traffic destined for Cloud Control API. 

Cloud Control API supports making calls to all of its API actions through the interface endpoint.

### Considerations for Cloud Control API VPC endpoints

Before you set up an interface VPC endpoint for Cloud Control API, first make sure you have met the prerequisites in the [Access an AWS service using an interface VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html) topic in the *AWS PrivateLink Guide*.

### Creating an interface VPC endpoint for Cloud Control API

You can create a VPC endpoint for Cloud Control API using either the Amazon VPC console or the AWS Command Line Interface (AWS CLI). For more information, see [Create a VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html#create-interface-endpoint-aws) in the *AWS PrivateLink Guide*.

Create an interface endpoint for Cloud Control API using the following service name:
- com.amazonaws.{{region}}.cloudcontrolapi

If you enable private DNS for the endpoint, you can make API requests to Cloud Control API using its default DNS name for the Region, for example, `cloudcontrolapi.us-east-1.amazonaws.com`.

For more information, see [Access an AWS service using an interface VPC endpoint](https://docs.aws.amazon.com/vpc/latest/userguide/vpce-interface.html#access-service-though-endpoint) in the *Amazon VPC User Guide*.

### Creating a VPC endpoint policy for Cloud Control API

You can attach an endpoint policy to your VPC endpoint that controls access to Cloud Control API. The policy specifies the following information:
- The principal that can perform actions.
- The actions that can be performed.
- The resources on which actions can be performed.

For more information, see [Control access to VPC endpoints using endpoint policies](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the *AWS PrivateLink Guide*.

> [!IMPORTANT]
> VPCE endpoint policy details are not passed to any downstream services invoked by Cloud Control API for evaluation. Because of this, policies specifying actions or resources that belong to downstream services are not enforced.
> For example, suppose you created an Amazon EC2 instance in a VPC instance with a VPC endpoint for Cloud Control API in a subnet with no Internet access. Next, you attach the following VPC endpoint policy to the VPCE:
>
> ```json
> {
>   "Statement": [
>     {
>       "Action": [
>         "cloudformation:*",
>         "ec2:*",
>         "lambda:*"
>       ],
>       "Effect": "Allow",
>       "Principal": "*",
>       "Resource": "*"
>     }
>   ]
> }
> ```
> If a user with administrator access then sends a request to access an Amazon S3 bucket in the instance, no service error would be returned, even though Amazon S3 access is not granted in the VPCE policy.

**Example: VPC endpoint policy for Cloud Control API actions**  
The following is an example of an endpoint policy for Cloud Control API. When attached to an endpoint, this policy grants access to the listed Cloud Control API actions for all principals on all resources. The following example denies all users the permission to create resources through the VPC endpoint, and allows full access to all other actions on the Cloud Control API service.

```json
{
  "Statement": [
    {
      "Action": "cloudformation:*",
      "Effect": "Allow",
      "Principal": "*",
      "Resource": "*"
    },
    {
      "Action": "cloudformation:CreateResource",
      "Effect": "Deny",
      "Principal": "*",
      "Resource": "*"
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/vpc-interface-endpoints.html (Markdown twin https://docs.aws.amazon.com/cloudcontrolapi/latest/userguide/vpc-interface-endpoints.md; retrieved 2026-12-02; guide Document history latest entry 2025-12-16)
- Omitted: the "See also" link list (AWS services that integrate with AWS PrivateLink).
- Safety: the VPC endpoint policies on this page (`"Principal": "*"`, `"Resource": "*"`, and `cloudformation:*` / `ec2:*` / `lambda:*`) are intentionally broad examples; restrict principals, actions and resources before real use.
- `com.amazonaws.{{region}}.cloudcontrolapi` is shown as in the source; `{{region}}` stands for the AWS Region (compare `cloudcontrolapi.us-east-1.amazonaws.com` in the same page).
- This page is the Cloud Control API guide's own PrivateLink page; the CloudFormation service endpoint is covered by a separate page in the CloudFormation user guide.

## Related

- [cloud-control](./README.md)
- [Security in AWS Cloud Control API](./security.md)
- [Cloud Control API resource operations](./resource-operations.md)

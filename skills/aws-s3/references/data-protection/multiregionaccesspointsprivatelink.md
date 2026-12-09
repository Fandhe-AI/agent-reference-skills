---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointsPrivateLink.html
---

# Configuring a Multi-Region Access Point for use with AWS PrivateLink

## Signature / Usage

### Configuring a Multi-Region Access Point for use with AWS PrivateLink

You can use Multi-Region Access Points to route Amazon S3 request traffic between AWS Regions. Each Multi-Region Access Point global endpoint routes Amazon S3 data request traffic from multiple sources without your having to build complex networking configurations with separate endpoints. These data-request traffic sources include:
- Traffic originating in a virtual private cloud (VPC)
- Traffic from on-premises data centers traveling over AWS PrivateLink
- Traffic from the public internet

If you establish an AWS PrivateLink connection to an S3 Multi-Region Access Point, you can route S3 requests into AWS, or across multiple AWS Regions, over a private connection by using a simple network architecture and configuration. When you use AWS PrivateLink, you don't need to configure a VPC peering connection.

AWS PrivateLink provides you with private connectivity to Amazon S3 using private IP addresses in your virtual private cloud (VPC). You can provision one or more interface endpoints inside your VPC to connect to Amazon S3 Multi-Region Access Points.

You can create **com.amazonaws.s3-global.accesspoint** endpoints for Multi-Region Access Points through the AWS Management Console, AWS CLI, or AWS SDKs. To learn more about how to configure an interface endpoint for Multi-Region Access Point, see [Interface VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpce-interface.html) in the *VPC User Guide*.

To make requests to a Multi-Region Access Point through interface endpoints, follow these steps to configure the VPC and the Multi-Region Access Point.

**To configure a Multi-Region Access Point to use with AWS PrivateLink**

1. Create or have an appropriate VPC endpoint that can connect to Multi-Region Access Points. For more information about creating VPC endpoints, see [Interface VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpce-interface.html) in the *VPC User Guide*.

   > [!IMPORTANT]
   > Make sure to create a **com.amazonaws.s3-global.accesspoint** endpoint. Other endpoint types cannot access Multi-Region Access Points.

   After this VPC endpoint is created, all Multi-Region Access Point requests in the VPC route through this endpoint if you have private DNS enabled for the endpoint. This is enabled by default.

1. If the Multi-Region Access Point policy does not support connections from VPC endpoints, you will need to update it.

1. Verify that the individual bucket policies will allow access to the users of the Multi-Region Access Point.

Remember that Multi-Region Access Points work by routing requests to buckets, not by fulfilling requests themselves. This is important to remember because the originator of the request must have permissions to the Multi-Region Access Point and be allowed to access the individual buckets in the Multi-Region Access Point. Otherwise, the request might be routed to a bucket where the originator doesn't have permissions to fulfill the request. A Multi-Region Access Point and the buckets associated can be owned by the same or another AWS account. However, VPCs from different accounts can use a Multi-Region Access Point if the permissions are configured correctly.

Because of this, the VPC endpoint policy must allow access both to the Multi-Region Access Point and to each underlying bucket that you want to be able to fulfill requests.

As mentioned previously, you also must make sure that the Multi-Region Access Point policy is configured to support access through a VPC endpoint. You don't need to specify the VPC endpoint that is requesting access. The following sample policy would grant access to any requester trying to use the Multi-Region Access Point for the `GetObject` requests.

```json
{
    "Version":"2012-10-17",
    "Statement": [
    {
        "Sid": "Open-read-MRAP-policy",
        "Effect": "Allow",
        "Principal": "*",
        "Action": [
            "s3:GetObject"
          ],
        "Resource": "arn:aws:s3::{{111122223333}}:accesspoint/mfzwi23gnjvgw.mrap/object/*"
    }]
}
```

And of course, the individual buckets would each need a policy to support access from requests submitted through VPC endpoint. The following example policy grants read access to any anonymous users. This would include requests made through the VPC endpoint.

Adapted (not in the official docs): the first `Resource` is the object ARN (`{{amzn-s3-demo-bucket1}}/*`) instead of the bucket ARN, so that `s3:GetObject` applies to the objects.

```json
{
    "Version":"2012-10-17",
   "Statement": [
   {
       "Sid": "Public-read",
       "Effect": "Allow",
       "Principal": "*",
       "Action": "s3:GetObject",
       "Resource": [
           "arn:aws:s3:::{{amzn-s3-demo-bucket1}}/*",
           "arn:aws:s3:::{{amzn-s3-demo-bucket2}}/*"]
    }]
}
```

For more information about editing a VPC endpoint policy, see [Control access to services with VPC endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-access.html) in the *VPC User Guide*.

### Removing access to a Multi-Region Access Point from a VPC endpoint

If you own a Multi-Region Access Point and want to remove access to it from an interface endpoint, you must supply a new access policy for the Multi-Region Access Point that prevents access for requests coming through VPC endpoints. However, if the buckets in your Multi-Region Access Point support requests through VPC endpoints, they will continue to support these requests. If you want to prevent that support, you must also update the policies for the buckets. Supplying a new access policy to the Multi-Region Access Point prevents access only to the Multi-Region Access Point, not to the underlying buckets.

> [!NOTE]
> You can't delete an access policy for a Multi-Region Access Point. To remove access to a Multi-Region Access Point, you must provide a new access policy with the modified access that you want.

Instead of updating the access policy for the Multi-Region Access Point, you can update the bucket policies to prevent requests through VPC endpoints. In this case, users can still access the Multi-Region Access Point through the VPC endpoint. However, if the Multi-Region Access Point request is routed to a bucket where the bucket policy prevents access, the request will generate an error message.

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointsPrivateLink.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointsPrivateLink.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessConfiguration.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessConfiguration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Configuring a Multi-Region Access Point for use with AWS PrivateLink" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/RemovingMultiRegionAccessPointAccess.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/RemovingMultiRegionAccessPointAccess.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Removing access to a Multi-Region Access Point from a VPC endpoint" (decision 2026-12-02).
- Caution: both example policies use `"Principal": "*"`, which grants `s3:GetObject` to anyone who can reach the resource; the source uses them to show a policy that supports access through a VPC endpoint. Restrict the principal (for example with a VPC endpoint condition) in real use. Block Public Access, which is enabled by default for a Multi-Region Access Point, blocks public policies.
- Caution: in the bucket policy example, the `Resource` of `{{amzn-s3-demo-bucket1}}` is the bucket ARN without `/*`, while `s3:GetObject` applies to object ARNs (`{{amzn-s3-demo-bucket2}}/*`); the example is corrected to `{{amzn-s3-demo-bucket1}}/*`.

## Related

- [data-protection](./README.md)
- [Managing multi-Region traffic with Multi-Region Access Points](./multiregionaccesspoints.md)
- [Configuring Multi-Region Access Point opt-in Regions](./configuringmrapoptinregions.md)
- [Making requests through a Multi-Region Access Point](./multiregionaccesspointrequests.md)
- [Permissions](./multiregionaccesspointpermissions.md)

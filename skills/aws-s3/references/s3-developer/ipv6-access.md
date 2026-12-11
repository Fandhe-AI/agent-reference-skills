---
source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ipv6-access.html
---

# Making requests to Amazon S3 over IPv6

## Signature / Usage

Amazon Simple Storage Service (Amazon S3) supports the ability to access S3 buckets using the Internet Protocol version 6 (IPv6), in addition to the IPv4 protocol. Amazon S3 dual-stack endpoints support requests to S3 buckets over IPv6 and IPv4. There are no additional charges for accessing Amazon S3 over IPv6. For more information about pricing, see [Amazon S3 Pricing](https://aws.amazon.com/s3/pricing/).

> [!NOTE]
> The following information is for public Amazon S3 IPv6 endpoints. For information about AWS Virtual Private Cloud (VPC) endpoints, refer to [AWS PrivateLink for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/privatelink-interface-endpoints.html).

### Getting started making requests over IPv6

To make a request to an S3 bucket over IPv6, you need to use a dual-stack endpoint. The next section describes how to make requests over IPv6 by using dual-stack endpoints. 

The following are some things you should know before trying to access a bucket over IPv6: 
- The client and the network accessing the bucket must be enabled to use IPv6. 
- Both virtual hosted-style and path style requests are supported for IPv6 access. For more information, see [Amazon S3 dual-stack endpoints](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/dual-stack-endpoints.html#dual-stack-endpoints-description).
- If you use source IP address filtering in your AWS Identity and Access Management (IAM) user or bucket policies, you need to update the policies to include IPv6 address ranges. For more information, see [Using IPv6 addresses in IAM policies](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ipv6-access.html#ipv6-access-iam).
- When using IPv6, server access log files output IP addresses in an IPv6 format. You need to update existing tools, scripts, and software that you use to parse Amazon S3 log files so that they can parse the IPv6 formatted `Remote IP` addresses. For more information, see [Logging requests with server access logging](https://docs.aws.amazon.com/AmazonS3/latest/userguide/ServerLogs.html). 

> [!NOTE]
> If you experience issues related to the presence of IPv6 addresses in log files, contact [AWS Support](https://aws.amazon.com/premiumsupport/).

#### Making requests over IPv6 by using dual-stack endpoints

You make requests with Amazon S3 API calls over IPv6 by using dual-stack endpoints. The Amazon S3 API operations work the same way whether you're accessing Amazon S3 over IPv6 or over IPv4. Performance should be the same too.

When using the REST API, you access a dual-stack endpoint directly. For more information, see [Dual-stack endpoints](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/dual-stack-endpoints.html#dual-stack-endpoints-description).

When using the AWS Command Line Interface (AWS CLI) and AWS SDKs, you can use a parameter or flag to change to a dual-stack endpoint. You can also specify the dual-stack endpoint directly as an override of the Amazon S3 endpoint in the config file.

You can use a dual-stack endpoint to access a bucket over IPv6 from any of the following:
- The AWS CLI, see [Using dual-stack endpoints from the AWS CLI](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/dual-stack-endpoints.html#dual-stack-endpoints-cli).
- The AWS SDKs, see [Using dual-stack endpoints from the AWS SDKs](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/dual-stack-endpoints.html#dual-stack-endpoints-sdks).
- The REST API, see [Making requests to dual-stack endpoints by using the REST API](https://docs.aws.amazon.com/AmazonS3/latest/developerguide/RESTAPI.html#rest-api-dual-stack).

#### Features not available over IPv6

The following feature is currently not supported when accessing an S3 bucket over IPv6: Static website hosting from an S3 bucket.

### Using IPv6 addresses in IAM policies

Before trying to access a bucket using IPv6, you must ensure that any IAM user or S3 bucket polices that are used for IP address filtering are updated to include IPv6 address ranges. IP address filtering policies that are not updated to handle IPv6 addresses may result in clients incorrectly losing or gaining access to the bucket when they start using IPv6. For more information about managing access permissions with IAM, see [Identity and Access Management for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/security-iam.html) .

IAM policies that filter IP addresses use [IP Address Condition Operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements.html#Conditions_IPAddress). The following bucket policy identifies the 54.240.143.\* range of allowed IPv4 addresses by using IP address condition operators. This policy is an `Allow`, so IP addresses outside of this range are not granted access to the bucket (`examplebucket`) by this statement (implicit deny; access can still be granted by other policies, and refusing out-of-range addresses regardless requires an explicit `Deny`). Since all IPv6 addresses are outside of the allowed range, this policy does not grant IPv6 addresses access to `examplebucket`. 

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "IPAllow",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::{{examplebucket}}/*",
      "Condition": {
         "IpAddress": {"aws:SourceIp": "54.240.143.0/24"}
      } 
    } 
  ]
}
```

You can modify the bucket policy's `Condition` element to allow both IPv4 (`54.240.143.0/24`) and IPv6 (`2001:DB8:1234:5678::/64`) address ranges as shown in the following example. You can use the same type of `Condition` block shown in the example to update both your IAM user and bucket policies.

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```
       "Condition": {
         "IpAddress": {
            "aws:SourceIp": [
              "54.240.143.0/24",
               "2001:DB8:1234:5678::/64"
             ]
          }
        }
```

Before using IPv6 you must update all relevant IAM user and bucket policies that use IP address filtering. Avoid using IP address filtering in bucket policies. 

You can review your IAM user policies using the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/). For more information about IAM, see the [IAM User Guide](https://docs.aws.amazon.com/IAM/latest/UserGuide/). For information about editing S3 bucket policies, see [Adding a bucket policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/add-bucket-policy.html). 

### Testing IP address compatibility

If you are using use Linux/Unix or Mac OS X, you can test whether you can access a dual-stack endpoint over IPv6 by using the `curl` command as shown in the following example:

**Example**  

Adapted (not in the official docs): the language tag was changed from java to bash; the block is not Java code and its content is otherwise unchanged.

```bash
curl -v  http://s3.dualstack.us-west-2.amazonaws.com/
```
You get back information similar to the following example. If you are connected over IPv6 the connected IP address will be an IPv6 address.   

Adapted (not in the official docs): the language tag was changed from java to text; the block is not Java code and its content is otherwise unchanged.

```text
* About to connect() to s3-us-west-2.amazonaws.com port 80 (#0)
*   Trying {{IPv6 address}}... connected
* Connected to s3.dualstack.us-west-2.amazonaws.com ({{IPv6 address}}) port 80 (#0)
> GET / HTTP/1.1
> User-Agent: curl/7.18.1 (x86_64-unknown-linux-gnu) libcurl/7.18.1 OpenSSL/1.0.1t zlib/1.2.3
> Host: s3.dualstack.us-west-2.amazonaws.com
```

If you are using Microsoft 7 or 10, you can test whether you can access a dual-stack endpoint over IPv6 or IPv4 by using the `ping` command as shown in the following example.

Adapted (not in the official docs): the language tag was changed from java to bat; the block is not Java code and its content is otherwise unchanged.

```bat
ping ipv6.s3.dualstack.us-west-2.amazonaws.com 
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ipv6-access.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ipv6-access.md; retrieved 2026-12-02; guide Document history latest entry 2026-06-15)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 1 code block; they are removed so the code can be copied as it is (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Dropped languages: none of the source's Java code remains to drop; the source tags 3 non-Java blocks (a `curl` command, its output and a `ping` command) with `java` (see the Adapted lines) (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Adapted (not in the official docs): the 3 code blocks tagged `java` in the source are a `curl` command (now `bash`), its output (now `text`) and a `ping` command (now `bat`); the block contents are unchanged.
- Corrected from the official docs: the source says "Any IP addresses outside of this range will be denied access to the bucket (`examplebucket`). Since all IPv6 addresses are outside of the allowed range, this policy prevents IPv6 addresses from being able to access"; https://docs.aws.amazon.com/AmazonS3/latest/developerguide/ipv6-access.html (same page, retrieved 2026-12-02) shows that an `Allow` statement only grants access to the matching range (implicit deny), and an explicit `Deny` (for example with `NotIpAddress`) is needed to refuse other addresses, as in the example bucket policies using condition keys.
- The bucket policy example uses `"Effect": "Allow"`, `"Principal": "*"` and `"Action": "s3:*"` with an IP address condition; it is intentionally broad to illustrate IPv4 filtering and must be narrowed (specific principals, actions and resources) for real use.
- The `curl` example uses an `http://` dual-stack endpoint URL as in the source.

## Related

- [s3-developer](./README.md)
- [Using Amazon S3 dual-stack endpoints](./dual-stack-endpoints.md)
- [Making requests](./makingrequests.md)
- [Making requests using the REST API](./restapi.md)

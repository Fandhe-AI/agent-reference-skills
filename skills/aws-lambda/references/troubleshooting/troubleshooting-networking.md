---
source: https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-networking.html
---

# Troubleshoot networking issues in Lambda

## Signature / Usage

By default, Lambda runs your functions in an internal virtual private cloud (VPC) with connectivity to AWS services and the internet. To access local network resources, you can [configure your function to connect to a VPC in your account](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html). When you use this feature, you manage the Lambda Event Function's internet access and network connectivity with Amazon Virtual Private Cloud (Amazon VPC) resources.

Network connectivity errors can result from issues with your VPC's routing configuration, security group rules, AWS Identity and Access Management (IAM) role permissions, or network address translation (NAT), or from the availability of resources such as IP addresses or network interfaces. Depending on the issue, you might see a specific error or timeout if a request can't reach its destination.

### VPC: Function loses internet access or times out

**Issue:** *Your Lambda function loses internet access after connecting to a VPC.*

**Error:** *Error: connect ETIMEDOUT 176.32.98.189:443*

**Error:** *Error: Task timed out after 10.00 seconds*

**Error:** *ReadTimeoutError: Read timed out. (read timeout=15)*

When you connect a function to a VPC, all outbound requests go through the VPC. To connect to the internet, configure your VPC to send outbound traffic from the function's subnet to a NAT gateway in a public subnet. For more information and sample VPC configurations, see [Enable internet access for VPC-connected Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc-internet.html).

If some of your TCP connections are timing out, see [VPC: TCP or UDP connection intermittently fails](https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-networking.html#troubleshooting-networking-tcp-udp) if your subnet is using a network access control list (NACL). Otherwise, this is likely due to packet fragmentation. Lambda functions cannot handle incoming fragmented TCP requests, since Lambda does not support IP fragmentation for TCP or ICMP.

### VPC: TCP or UDP connection intermittently fails

> [!NOTE]
> This issue applies only if your subnet uses a [network access control list (ACL)](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-network-acls.html#nacl-basics). Network ACLs aren't required for Lambda to connect to your subnets.

**Issue:** *Lambda intermittently loses connection to your VPC subnets, which you have configured a network access control list (ACL) for.*

For VPC-enabled Lambda functions, AWS creates [hyperplane ENIs](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html#configuration-vpc-enis) in the customer's account, and uses ephemeral ports `1024` to `65535` to connect Lambda to the customer's VPC. If you use network ACLs in the target subnet, you must allow the port range `1024` to `65535` for both TCP and UDP. Not allowing this full port range can cause intermittent connection failures.

### VPC: Function needs access to AWS services without using the internet

**Issue:** *Your Lambda function needs access to AWS services without using the internet.*

To connect a function to AWS services from a private subnet with no internet access, use VPC endpoints.

### VPC: Elastic network interface limit reached

**Error:** *ENILimitReachedException: The elastic network interface limit was reached for the function's VPC.*

When you connect a Lambda function to a VPC, Lambda creates an elastic network interface for each combination of subnet and security group attached to the function. The default service quota is 3,000 network interfaces per VPC. To request a quota increase, use the [Service Quotas console](https://console.aws.amazon.com/servicequotas/home/services/lambda/quotas/L-9FEE3D26).

### EC2: Elastic network interface with type of "lambda"

 **Error Code:** *Client.OperationNotPermitted*

 **Error message:** *The security group can not be modified for this type of interface*

You receive this error if you attempt to modify an elastic network interface (ENI) that is managed by Lambda. The `ModifyNetworkInterfaceAttribute` is not included in the Lambda API for update operations on elastic network interfaces created by Lambda.

### DNS: Fail to connect to hosts with UNKNOWNHOSTEXCEPTION

 **Error Message:** *UNKNOWNHOSTEXCEPTION*

Lambda functions support a maximum of 20 concurrent TCP connections for DNS resolution. Your function might be exhausting that limit. Most common DNS requests are done over UDP. If your function is only making UDP DNS connections, this is unlikely to be your issue. This error is commonly thrown due to misconfiguration or degraded infrastructure, so before examining your DNS traffic in depth, confirm that your DNS infrastructure is properly configured and healthy and that your Lambda function is referring to a host specified in DNS.

If you diagnose your issue as related to the TCP connection maximum, note that you cannot request an increase to this limit. If your Lambda function is falling back to TCP DNS because of large DNS payloads, confirm that your solution is using libraries that support EDNS. For more information about EDNS, see [the RFC 6891 standard](https://datatracker.ietf.org/doc/html/rfc6891). If your DNS payloads consistently exceed EDNS max sizes, your solution might still exhaust the TCP DNS limit.

### IPv6: Local server fails to listen on localhost

**Issue:** *A local server in your Lambda function fails to start when it listens on localhost.*

**Error:** *EADDRNOTAVAIL: Cannot assign requested address*

The name `localhost` can resolve to both `127.0.0.1` (IPv4) and `::1` (IPv6). For Lambda functions that don't use IPv6 networking, the loopback interface in the execution environment has no IPv6 address, so attempts to listen on `::1` fail with `EADDRNOTAVAIL`. Some language runtimes and libraries stop at this error instead of trying the next address, so the server fails to start.

To avoid this error, configure your server to listen on `127.0.0.1` instead of `localhost`. This works in all runtimes and container images.

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html

```
aws lambda create-function --function-name {{my-function}} \
--runtime {{nodejs24.x}} --handler {{index.handler}} --zip-file {{fileb://function.zip}} \
--role {{arn:aws:iam::123456789012:role/lambda-role}} \
--vpc-config Ipv6AllowedForDualStack={{true}},SubnetIds={{subnet-071f712345678e7c8}},{{subnet-07fd123456788a036}},SecurityGroupIds={{sg-085912345678492fb}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-networking.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/troubleshooting-networking.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page has a section on IPv6 connections from a function, and the borrowed AWS CLI command creates a function with `Ipv6AllowedForDualStack=true` in its VPC configuration, which is the setting that enables IPv6 connections from the function.
- Corrected from the official docs: the source `create-function` example uses `index.js` as the handler; the handler is `<file>.<exported function>`, so `index.handler` is used, matching the corrected example in configuration-vpc.

## Related

- [troubleshooting](./README.md)
- [troubleshooting-event-source-mapping](./troubleshooting-event-source-mapping.md)
- [best-practices](./best-practices.md)

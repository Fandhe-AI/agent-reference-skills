---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_servicediscovery-readme.html
---

# Amazon ECS Service Discovery Construct Library

## Signature / Usage

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

This package contains constructs for working with **AWS Cloud Map**

AWS Cloud Map is a fully managed service that you can use to create and
maintain a map of the backend services and resources that your applications
depend on.

For further information on AWS Cloud Map,
see the [AWS Cloud Map documentation](https://docs.aws.amazon.com/cloud-map)

### HTTP Namespace Example

The following example creates an AWS Cloud Map namespace that
supports API calls, creates a service in that namespace, and
registers an instance to it:

Adapted (not in the official docs): the imports of the CDK source tree (`../../core`, `../lib`) were replaced with the public `aws-cdk-lib` imports.

```ts lit=aws-servicediscovery/test/integ.service-with-http-namespace.lit.ts
import * as cdk from 'aws-cdk-lib';
import * as servicediscovery from 'aws-cdk-lib/aws-servicediscovery';

const app = new cdk.App();
const stack = new cdk.Stack(app, 'aws-servicediscovery-integ');

const namespace = new servicediscovery.HttpNamespace(stack, 'MyNamespace', {
  name: 'MyHTTPNamespace',
});

const service1 = namespace.createService('NonIpService', {
  description: 'service registering non-ip instances',
});

service1.registerNonIpInstance('NonIpInstance', {
  customAttributes: { arn: 'arn:aws:s3:::amzn-s3-demo-bucket' },
});

const service2 = namespace.createService('IpService', {
  description: 'service registering ip instances',
  healthCheck: {
    type: servicediscovery.HealthCheckType.HTTP,
    resourcePath: '/check',
  },
});

service2.registerIpInstance('IpInstance', {
  ipv4: '54.239.25.192',
});

app.synth();

```

### Private DNS Namespace Example

The following example creates an AWS Cloud Map namespace that
supports both API calls and DNS queries within a vpc, creates a
service in that namespace, and registers a loadbalancer as an
instance.

A secondary service is also configured which only supports API based discovery, a
non ip based resource is registered to this service:

Adapted (not in the official docs): the imports of the CDK source tree (`../../aws-ec2`, `../../aws-elasticloadbalancingv2`, `../../core`, `../lib`) were replaced with the public `aws-cdk-lib` imports.

```ts lit=aws-servicediscovery/test/integ.service-with-private-dns-namespace.lit.ts
import * as ec2 from 'aws-cdk-lib/aws-ec2';
import * as elbv2 from 'aws-cdk-lib/aws-elasticloadbalancingv2';
import * as cdk from 'aws-cdk-lib';
import * as servicediscovery from 'aws-cdk-lib/aws-servicediscovery';

const app = new cdk.App();
const stack = new cdk.Stack(app, 'aws-servicediscovery-integ');

const vpc = new ec2.Vpc(stack, 'Vpc', { maxAzs: 2 });

const namespace = new servicediscovery.PrivateDnsNamespace(stack, 'Namespace', {
  name: 'boobar.com',
  vpc,
});

const service = namespace.createService('Service', {
  dnsRecordType: servicediscovery.DnsRecordType.A_AAAA,
  dnsTtl: cdk.Duration.seconds(30),
  loadBalancer: true,
});

const loadbalancer = new elbv2.ApplicationLoadBalancer(stack, 'LB', { vpc, internetFacing: true });

service.registerLoadBalancer('Loadbalancer', loadbalancer);

const arnService = namespace.createService('ArnService', {
  discoveryType: servicediscovery.DiscoveryType.API,
});

arnService.registerNonIpInstance('NonIpInstance', {
  customAttributes: { arn: 'arn://' },
});

app.synth();

```

### Public DNS Namespace Example

The following example creates an AWS Cloud Map namespace that
supports both API calls and public DNS queries, creates a service in
that namespace, and registers an IP instance:

Adapted (not in the official docs): the imports of the CDK source tree (`../../core`, `../lib`) were replaced with the public `aws-cdk-lib` imports.

```ts lit=aws-servicediscovery/test/integ.service-with-public-dns-namespace.lit.ts
import * as cdk from 'aws-cdk-lib';
import * as servicediscovery from 'aws-cdk-lib/aws-servicediscovery';

const app = new cdk.App();
const stack = new cdk.Stack(app, 'aws-servicediscovery-integ');

const namespace = new servicediscovery.PublicDnsNamespace(stack, 'Namespace', {
  name: 'foobar.com',
});

const service = namespace.createService('Service', {
  name: 'foo',
  dnsRecordType: servicediscovery.DnsRecordType.A,
  dnsTtl: cdk.Duration.seconds(30),
  healthCheck: {
    type: servicediscovery.HealthCheckType.HTTPS,
    resourcePath: '/healthcheck',
    failureThreshold: 2,
  },
});

service.registerIpInstance('IpInstance', {
  ipv4: '54.239.25.192',
  port: 443,
});

app.synth();

```

For DNS namespaces, you can also register instances to services with CNAME records:

Adapted (not in the official docs): the imports of the CDK source tree (`../../core`, `../lib`) were replaced with the public `aws-cdk-lib` imports.

```ts lit=aws-servicediscovery/test/integ.service-with-cname-record.lit.ts
import * as cdk from 'aws-cdk-lib';
import * as servicediscovery from 'aws-cdk-lib/aws-servicediscovery';

const app = new cdk.App();
const stack = new cdk.Stack(app, 'aws-servicediscovery-integ');

const namespace = new servicediscovery.PublicDnsNamespace(stack, 'Namespace', {
  name: 'foobar.com',
});

const service = namespace.createService('Service', {
  name: 'foo',
  dnsRecordType: servicediscovery.DnsRecordType.CNAME,
  dnsTtl: cdk.Duration.seconds(30),
});

service.registerCnameInstance('CnameInstance', {
  instanceCname: 'service.pizza',
});

app.synth();

```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_servicediscovery-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012); the wording is unchanged.
- Adapted (not in the official docs): in the four integration test examples, the CDK source tree imports `../../core`, `../lib`, `../../aws-ec2` and `../../aws-elasticloadbalancingv2` were replaced with `aws-cdk-lib`, `aws-cdk-lib/aws-servicediscovery`, `aws-cdk-lib/aws-ec2` and `aws-cdk-lib/aws-elasticloadbalancingv2`, because the relative paths resolve only inside the aws-cdk repository.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnHttpNamespace ↔ AWS::ServiceDiscovery::HttpNamespace, CfnInstance ↔ AWS::ServiceDiscovery::Instance, CfnPrivateDnsNamespace ↔ AWS::ServiceDiscovery::PrivateDnsNamespace, CfnPublicDnsNamespace ↔ AWS::ServiceDiscovery::PublicDnsNamespace, CfnService ↔ AWS::ServiceDiscovery::Service
- Distance: AWS Cloud Map here is the AWS service; Google Cloud Service Directory is covered by the gcp-networking skill. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [aws-ecs-1](./aws-ecs-1.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

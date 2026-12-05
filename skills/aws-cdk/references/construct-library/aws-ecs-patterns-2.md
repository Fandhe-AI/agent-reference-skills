---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ecs_patterns-readme.html
---

# CDK Construct library for higher-level ECS Constructs (part 2 of 2)

## Signature / Usage

### Additional Examples

#### Network Load Balancer

You can use dualstack Network Load Balancer for Fargate and EC2 services.

Adapted (not in the official docs): the cluster gets EC2 capacity through `cluster.addCapacity`, and the EC2 service sets `memoryLimitMiB`; `NetworkLoadBalancedEc2Service` requires both.

```ts
import * as elbv2 from 'aws-cdk-lib/aws-elasticloadbalancingv2';

// The VPC and subnet must have associated IPv6 CIDR blocks.
const vpc = new ec2.Vpc(this, 'Vpc', {
  ipProtocol: ec2.IpProtocol.DUAL_STACK,
});
const cluster = new ecs.Cluster(this, 'EcsCluster', { vpc });
cluster.addCapacity('DefaultAutoScalingGroup', {
  instanceType: new ec2.InstanceType('t3.micro'),
});

const networkLoadbalancedFargateService = new ecsPatterns.NetworkLoadBalancedFargateService(this, 'NlbFargateService', {
  cluster,
  taskImageOptions: {
    image: ecs.ContainerImage.fromRegistry('amazon/amazon-ecs-sample'),
  },
  minHealthyPercent: 100,
  ipAddressType: elbv2.IpAddressType.DUAL_STACK,
});

const networkLoadbalancedEc2Service = new ecsPatterns.NetworkLoadBalancedEc2Service(this, 'NlbEc2Service', {
  cluster,
  memoryLimitMiB: 512,
  taskImageOptions: {
    image: ecs.ContainerImage.fromRegistry('amazon/amazon-ecs-sample'),
  },
  minHealthyPercent: 100,
  ipAddressType: elbv2.IpAddressType.DUAL_STACK,
});
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ecs_patterns-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 2 of 2 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ecs_patterns-readme.html
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012); `*` list markers are written as `-` (MD004); the wording is unchanged. Part 2 holds the source lines 1265-1296. The heading "Additional Examples" of the source is repeated at the top of this part so that its subsections keep their parent.
- Distance: CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.
- Adapted (not in the official docs): the source's Network Load Balancer example creates a `NetworkLoadBalancedEc2Service` in a cluster without EC2 capacity, and https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-ecs/lib/ec2/ec2-service.ts (tag v2.278.0, checked 2026-12-06) validates `Cluster for this service needs Ec2 capacity. Call addXxxCapacity() on the cluster.`, so `cluster.addCapacity(...)` with a `t3.micro` instance type is added, and `memoryLimitMiB: 512` is set because an EC2 container definition needs `memoryLimitMiB` or `memoryReservationMiB`.

## Related

- [construct-library](./README.md)
- [CDK Construct library for higher-level ECS Constructs (part 1 of 2)](./aws-ecs-patterns-1.md)
- [Amazon ECS Construct Library (part 1 of 3)](./aws-ecs-1.md)

---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ecs-readme.html
---

# Amazon ECS Construct Library (part 3 of 3)

## Signature / Usage

### Buil-in Linear and Canary Deployments

#### Canary Deployment

Canary deployment strategy shifts a fixed percentage of traffic to the new service revision for testing, then shifts the remaining traffic after a bake period:

```ts
declare const cluster: ecs.Cluster;
declare const taskDefinition: ecs.TaskDefinition;
declare const blueTargetGroup: elbv2.ApplicationTargetGroup;
declare const greenTargetGroup: elbv2.ApplicationTargetGroup;
declare const prodListenerRule: elbv2.ApplicationListenerRule;

const service = new ecs.FargateService(this, 'Service', {
  cluster,
  taskDefinition,
  deploymentStrategy: ecs.DeploymentStrategy.CANARY,
  canaryConfiguration: {
    stepPercent: 5.0,
    stepBakeTime: Duration.minutes(10),
  },
});

const target = service.loadBalancerTarget({
  containerName: 'web',
  containerPort: 80,
  alternateTarget: new ecs.AlternateTarget('AlternateTarget', {
    alternateTargetGroup: greenTargetGroup,
    productionListener: ecs.ListenerRuleConfiguration.applicationListenerRule(prodListenerRule),
  }),
});

target.attachToApplicationTargetGroup(blueTargetGroup);
```

Valid values:
- `stepPercent`: 0.1 to 100.0 (multiples of 0.1). Default: 5.0
- `stepBakeTime`: 0 to 1440 minutes (24 hours). Default: 10 minutes

### Daemon Scheduling Strategy
You can specify whether service use Daemon scheduling strategy by specifying `daemon` option in Service constructs. See [differences between Daemon and Replica scheduling strategy](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html)

```ts
declare const cluster: ecs.Cluster;
declare const taskDefinition: ecs.TaskDefinition;

new ecs.Ec2Service(this, 'Ec2Service', {
  cluster,
  taskDefinition,
  daemon: true,
});

new ecs.ExternalService(this, 'ExternalService', {
  cluster,
  taskDefinition,
  daemon: true,
});
```

#### Force New Deployment

You can force a new deployment of a service without changing the task definition or desired count.
This is useful when you want ECS to pull the latest container image with the same tag or to trigger a redeployment.

When called without a nonce, a timestamp is generated automatically. This means every `cdk synth`
produces a different template and every `cdk deploy` triggers a new deployment, regardless of
whether any code has changed. To control when deployments happen, provide a stable nonce that only
changes when you intentionally want to redeploy (e.g., an image digest or a version string).

```ts
declare const cluster: ecs.Cluster;
declare const taskDefinition: ecs.TaskDefinition;

const service = new ecs.FargateService(this, 'Service', {
  cluster,
  taskDefinition,
});

// Force a new deployment with an auto-generated nonce (deploys on every `cdk deploy`)
service.forceNewDeployment();

// Or provide your own nonce to control when deployments are triggered
service.forceNewDeployment('my-custom-nonce-v2');
```

Alternatively, you can configure `forceNewDeployment` declaratively as a constructor option.
This approach also allows you to explicitly disable the feature with `enabled: false`.

```ts
declare const cluster: ecs.Cluster;
declare const taskDefinition: ecs.TaskDefinition;

// Force a new deployment on every `cdk deploy` by using a time-based nonce
const service = new ecs.FargateService(this, 'Service', {
  cluster,
  taskDefinition,
  forceNewDeployment: {
    enabled: true,
    nonce: Date.now().toString(),
  },
});
```

Calling the `forceNewDeployment()` method takes precedence over the constructor option. The nonce passed
to the method (or the auto-generated one when none is provided) overrides any value configured through the
`forceNewDeployment` property.

### Mixins

ECS provides [mixins](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib-readme.html#mixins) that can be applied to L1 and L2 constructs.

#### ClusterSettings

Applies one or more cluster settings to an ECS cluster. If a setting with the same name already exists, its value is replaced:

```ts
new ecs.CfnCluster(this, 'Cluster')
  .with(new ecs.mixins.ClusterSettings([{ name: 'containerInsights', value: 'enhanced' }]));
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ecs-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 3 of 3 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ecs-readme.html
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012); `*` list markers are written as `-` (MD004); the wording is unchanged. Part 3 holds the source lines 2492-2609. The heading "Buil-in Linear and Canary Deployments" of the source is repeated at the top of this part so that its subsections keep their parent.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnCapacityProvider ↔ AWS::ECS::CapacityProvider, CfnCluster ↔ AWS::ECS::Cluster, CfnClusterCapacityProviderAssociations ↔ AWS::ECS::ClusterCapacityProviderAssociations, CfnDaemon ↔ AWS::ECS::Daemon, CfnDaemonTaskDefinition ↔ AWS::ECS::DaemonTaskDefinition, CfnExpressGatewayService ↔ AWS::ECS::ExpressGatewayService, CfnGateway ↔ AWS::ECS::Gateway, CfnGatewayClusterAssociations ↔ AWS::ECS::GatewayClusterAssociations, CfnPrimaryTaskSet ↔ AWS::ECS::PrimaryTaskSet, CfnService ↔ AWS::ECS::Service, CfnTaskDefinition ↔ AWS::ECS::TaskDefinition, CfnTaskSet ↔ AWS::ECS::TaskSet.
- Distance: CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [Amazon ECS Construct Library (part 1 of 3)](./aws-ecs-1.md)
- [Amazon ECS Construct Library (part 2 of 3)](./aws-ecs-2.md)
- [Amazon ECR Construct Library](./aws-ecr.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2-readme.html
---

# Amazon EC2 Construct Library (part 1 of 3)

## Signature / Usage

The `aws-cdk-lib/aws-ec2` package contains primitives for setting up networking and
instances.

```ts nofixture
import * as ec2 from 'aws-cdk-lib/aws-ec2';
```

### VPC

Most projects need a Virtual Private Cloud to provide security by means of
network partitioning. This is achieved by creating an instance of
`Vpc`:

```ts
const vpc = new ec2.Vpc(this, 'VPC');
```

All default constructs require EC2 instances to be launched inside a VPC, so
you should generally start by defining a VPC whenever you need to launch
instances for your project.

#### Subnet Types

A VPC consists of one or more subnets that instances can be placed into. CDK
distinguishes three different subnet types:

- **Public (`SubnetType.PUBLIC`)** - public subnets connect directly to the Internet using an
  Internet Gateway. If you want your instances to have a public IP address
  and be directly reachable from the Internet, you must place them in a
  public subnet.
- **Private with Internet Access (`SubnetType.PRIVATE_WITH_EGRESS`)** - instances in private subnets are not directly routable from the
  Internet, and you must provide a way to connect out to the Internet.
  By default, a NAT gateway is created in every public subnet for maximum availability. Be
  aware that you will be charged for NAT gateways.
  Alternatively you can set `natGateways:0` and provide your own egress configuration (i.e through Transit Gateway)
- **Isolated (`SubnetType.PRIVATE_ISOLATED`)** - isolated subnets do not route from or to the Internet, and
  as such do not require NAT gateways. They can only connect to or be
  connected to from other instances in the same VPC. A default VPC configuration
  will not include isolated subnets,

A default VPC configuration will create public and **private** subnets. However, if
`natGateways:0` **and** `subnetConfiguration` is undefined, default VPC configuration
will create public and **isolated** subnets. See [*Advanced Subnet Configuration*](#advanced-subnet-configuration)
below for information on how to change the default subnet configuration.

Constructs using the VPC will "launch instances" (or more accurately, create
Elastic Network Interfaces) into one or more of the subnets. They all accept
a property called `subnetSelection` (sometimes called `vpcSubnets`) to allow
you to select in what subnet to place the ENIs, usually defaulting to
*private* subnets if the property is omitted.

If you would like to save on the cost of NAT gateways, you can use
*isolated* subnets instead of *private* subnets (as described in Advanced
*Subnet Configuration*). If you need private instances to have
internet connectivity, another option is to reduce the number of NAT gateways
created by setting the `natGateways` property to a lower value (the default
is one NAT gateway per availability zone). Be aware that this may have
availability implications for your application.

[Read more about
subnets](https://docs.aws.amazon.com/AmazonVPC/latest/UserGuide/VPC_Subnets.html).

#### Control over availability zones

By default, a VPC will spread over at most 3 Availability Zones available to
it. To change the number of Availability Zones that the VPC will spread over,
specify the `maxAzs` property when defining it.

The number of Availability Zones that are available depends on the *region*
and *account* of the Stack containing the VPC. If the [region and account are
specified](https://docs.aws.amazon.com/cdk/latest/guide/environments.html) on
the Stack, the CLI will [look up the existing Availability
Zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html#using-regions-availability-zones-describe)
and get an accurate count. The result of this operation will be written to a file
called `cdk.context.json`. You must commit this file to source control so
that the lookup values are available in non-privileged environments such
as CI build steps, and to ensure your template builds are repeatable.

If region and account are not specified, the stack
could be deployed anywhere and it will have to make a safe choice, limiting
itself to 2 Availability Zones.

Therefore, to get the VPC to spread over 3 or more availability zones, you
must specify the environment where the stack will be deployed.

You can gain full control over the availability zones selection strategy by overriding the Stack's [`get availabilityZones()`](https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/core/lib/stack.ts) method:

```text
// This example is only available in TypeScript

class MyStack extends Stack {

  constructor(scope: Construct, id: string, props?: StackProps) {
    super(scope, id, props);

    // ...
  }

  get availabilityZones(): string[] {
    return ['us-west-2a', 'us-west-2b'];
  }

}
```

Note that overriding the `get availabilityZones()` method will override the default behavior for all constructs defined within the Stack.

#### Choosing subnets for resources

When creating resources that create Elastic Network Interfaces (such as
databases or instances), there is an option to choose which subnets to place
them in. For example, a VPC endpoint by default is placed into a subnet in
every availability zone, but you can override which subnets to use. The property
is typically called one of `subnets`, `vpcSubnets` or `subnetSelection`.

The example below will place the endpoint into two AZs (`us-east-1a` and `us-east-1c`),
in Isolated subnets:

```ts
declare const vpc: ec2.Vpc;

new ec2.InterfaceVpcEndpoint(this, 'VPC Endpoint', {
  vpc,
  service: new ec2.InterfaceVpcEndpointService('com.amazonaws.vpce.us-east-1.vpce-svc-uuddlrlrbastrtsvc', 443),
  subnets: {
    subnetType: ec2.SubnetType.PRIVATE_ISOLATED,
    availabilityZones: ['us-east-1a', 'us-east-1c']
  }
});
```

You can also specify specific subnet objects for granular control:

```ts
declare const vpc: ec2.Vpc;
declare const subnet1: ec2.Subnet;
declare const subnet2: ec2.Subnet;

new ec2.InterfaceVpcEndpoint(this, 'VPC Endpoint', {
  vpc,
  service: new ec2.InterfaceVpcEndpointService('com.amazonaws.vpce.us-east-1.vpce-svc-uuddlrlrbastrtsvc', 443),
  subnets: {
    subnets: [subnet1, subnet2]
  }
});
```

Which subnets are selected is evaluated as follows:

- `subnets`: if specific subnet objects are supplied, these are selected, and no other
  logic is used.
- `subnetType`/`subnetGroupName`: otherwise, a set of subnets is selected by
  supplying either type or name:
  - `subnetType` will select all subnets of the given type.
  - `subnetGroupName` should be used to distinguish between multiple groups of subnets of
    the same type (for example, you may want to separate your application instances and your
    RDS instances into two distinct groups of Isolated subnets).
  - If neither are given, the first available subnet group of a given type that
    exists in the VPC will be used, in this order: Private, then Isolated, then Public.
    In short: by default ENIs will preferentially be placed in subnets not connected to
    the Internet.
- `availabilityZones`/`onePerAz`: finally, some availability-zone based filtering may be done.
  Filtering by literal availability zone names requires the subnet availability zones
  to be known at synthesis time, for example from an environment-specific lookup or
  explicit `VpcProps.availabilityZones`. Literal names do not match unresolved AZ
  tokens, such as those returned by `Fn.getAzs()` in an environment-agnostic stack.
  - `availabilityZones`: only the specific subnets from the selected subnet groups that are
    in the given availability zones will be returned.
  - `onePerAz`: per availability zone, a maximum of one subnet will be returned (Useful for resource
    types that do not allow creating two ENIs in the same availability zone).
- `subnetFilters`: additional filtering on subnets using any number of user-provided filters which
  extend `SubnetFilter`.  The following methods on the `SubnetFilter` class can be used to create
  a filter:
  - `byIds`: chooses subnets from a list of ids
  - `availabilityZones`: chooses subnets in the provided list of availability zones
  - `onePerAz`: chooses at most one subnet per availability zone
  - `containsIpAddresses`: chooses a subnet which contains *any* of the listed ip addresses
  - `byCidrMask`: chooses subnets that have the provided CIDR netmask
  - `byCidrRanges`: chooses subnets which are inside any of the specified CIDR ranges

For example, to select a subnet by its AZ in a newly created VPC, specify the AZs
explicitly when creating the VPC. Use AZ names that are available in the account
and Region where you deploy:

```ts
const vpc = new ec2.Vpc(this, 'VpcWithExplicitAzs', {
  availabilityZones: ['us-east-1a', 'us-east-1b'],
  natGateways: 0,
  subnetConfiguration: [{
    name: 'Application',
    subnetType: ec2.SubnetType.PRIVATE_ISOLATED,
  }],
});

const selectedSubnets = vpc.selectSubnets({
  subnetType: ec2.SubnetType.PRIVATE_ISOLATED,
  availabilityZones: ['us-east-1a'],
});
```

Deploying a VPC in another stack does not resolve tokens in the CDK application.
If you pass that VPC construct to a second stack, its AZ values can still be
unresolved at synthesis time.

#### Using Regional NAT Gateways

[Regional NAT Gateways](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) provide automatic multi-AZ redundancy with a single gateway that scales across availability zones.
Unlike zonal NAT gateways, a regional NAT gateway does not require public subnets and is created at the VPC level.

```ts
// Basic usage
// Creates a single Regional NAT Gateway for the VPC and automatically allocate Elastic IPs
new ec2.Vpc(this, 'Vpc', {
  natGatewayProvider: ec2.NatProvider.regionalGateway(),
});
```

You can specify an existing EIP from a `CfnEIP` resource or an allocation ID:

Adapted (not in the official docs): the source shows both ways in one block with the same EIP for `Vpc1` and `Vpc2`; they are split into two alternative blocks so that one EIP is not given to two NAT gateways.

```ts
const eip = new ec2.CfnEIP(this, 'NatEip');

new ec2.Vpc(this, 'Vpc1', {
  natGatewayProvider: ec2.NatProvider.regionalGateway({
    eip,
  }),
});
```

Adapted (not in the official docs): the second alternative of the block above, with its own `CfnEIP` line from the source.

```ts
const eip = new ec2.CfnEIP(this, 'NatEip');

new ec2.Vpc(this, 'Vpc2', {
  natGatewayProvider: ec2.NatProvider.regionalGateway({
    allocationId: eip.attrAllocationId,
  }),
});
```

For manual control over AZ coverage and EIP allocation, use `availabilityZoneAddresses`:

```ts
const eip1 = new ec2.CfnEIP(this, 'NatEip1');
const eip2 = new ec2.CfnEIP(this, 'NatEip2');

new ec2.Vpc(this, 'Vpc', {
  availabilityZones: ['us-east-1a', 'us-east-1b'],
  natGatewayProvider: ec2.NatProvider.regionalGateway({
    availabilityZoneAddresses: [
      { allocationIds: [eip1.attrAllocationId], availabilityZone: 'us-east-1a' },
      { allocationIds: [eip2.attrAllocationId], availabilityZone: 'us-east-1b' },
    ],
  }),
});
```

Each Availability Zone may only appear once in `availabilityZoneAddresses`.

In this manual mode the gateway only serves the listed Availability Zones and does not
expand to other zones automatically, so every Availability Zone that contains a private
subnet must be listed. When the zone names are known at synthesis time, a private subnet
in an unlisted zone is rejected with an error. Entries that use `availabilityZoneId` or
unresolved tokens cannot be checked at synthesis time.

The `natGateways` property is ignored when using a Regional NAT Gateway, since a single
gateway already covers every Availability Zone. Values below 1, as well as unresolved
tokens, are rejected because they would silently disable the gateway you explicitly
configured; omit `natGatewayProvider` instead if you do not want a NAT gateway.

You can also configure the maximum drain duration:

```ts
new ec2.Vpc(this, 'Vpc', {
  natGatewayProvider: ec2.NatProvider.regionalGateway({
    maxDrainDuration: Duration.minutes(10),
  }),
});
```

#### Using NAT instances

By default, the `Vpc` construct will create NAT *gateways* for you, which
are managed by AWS. If you would prefer to use your own managed NAT
*instances* instead, specify a different value for the `natGatewayProvider`
property, as follows:

The construct will automatically selects the latest version of Amazon Linux 2023.
If you prefer to use a custom AMI, use `machineImage:
MachineImage.genericLinux({ ... })` and configure the right AMI ID for the
regions you want to deploy to.

> [!WARNING]
> The NAT instances created using this method will be **unmonitored**.
> They are not part of an Auto Scaling Group,
> and if they become unavailable or are terminated for any reason,
> will not be restarted or replaced.

By default, the NAT instances will route all traffic. To control what traffic
gets routed, pass a custom value for `defaultAllowedTraffic` and access the
`NatInstanceProvider.connections` member after having passed the NAT provider to
the VPC:

```ts
declare const instanceType: ec2.InstanceType;

const provider = ec2.NatProvider.instanceV2({
  instanceType,
  defaultAllowedTraffic: ec2.NatTrafficDirection.OUTBOUND_ONLY,
});
new ec2.Vpc(this, 'TheVPC', {
  natGatewayProvider: provider,
});
provider.connections.allowFrom(ec2.Peer.ipv4('1.2.3.4/8'), ec2.Port.HTTP);
```

You can also customize the characteristics of your NAT instances, including their security group,
as well as their initialization scripts:

Adapted (not in the official docs): the custom `userData` is passed to the NAT instance provider so that it is applied to the NAT instances.

```ts
declare const bucket: s3.Bucket;

const userData = ec2.UserData.forLinux();
userData.addCommands(
  ...ec2.NatInstanceProviderV2.DEFAULT_USER_DATA_COMMANDS,
  'echo "hello world!" > hello.txt',
  `aws s3 cp hello.txt s3://${bucket.bucketName}`,
);

const provider = ec2.NatProvider.instanceV2({
  instanceType: new ec2.InstanceType('t3.small'),
  creditSpecification: ec2.CpuCredits.UNLIMITED,
  userData,
  defaultAllowedTraffic: ec2.NatTrafficDirection.NONE,
});

const vpc = new ec2.Vpc(this, 'TheVPC', {
  natGatewayProvider: provider,
  natGateways: 2,
});

const securityGroup = new ec2.SecurityGroup(this, 'SecurityGroup', { vpc });
    securityGroup.addEgressRule(ec2.Peer.anyIpv4(), ec2.Port.tcp(443));
for (const gateway of provider.gatewayInstances) {
  bucket.grants.write(gateway);
  gateway.addSecurityGroup(securityGroup);
}
```

```ts lit=aws-ec2/test/integ.nat-instances.lit.ts
    // Configure the `natGatewayProvider` when defining a Vpc
    const natGatewayProvider = ec2.NatProvider.instance({
      instanceType: new ec2.InstanceType('t3.small'),
    });

    const vpc = new ec2.Vpc(this, 'MyVpc', {
      natGatewayProvider,

      // The 'natGateways' parameter now controls the number of NAT instances
      natGateways: 2,
    });
```

The V1 `NatProvider.instance` construct will use the AWS official NAT instance AMI, which has already
reached EOL on Dec 31, 2023. For more information, see the following blog post:
[Amazon Linux AMI end of life](https://aws.amazon.com/blogs/aws/update-on-amazon-linux-ami-end-of-life/).

```ts
declare const instanceType: ec2.InstanceType;

const provider = ec2.NatProvider.instance({
  instanceType,
  defaultAllowedTraffic: ec2.NatTrafficDirection.OUTBOUND_ONLY,
});
new ec2.Vpc(this, 'TheVPC', {
  natGatewayProvider: provider,
});
provider.connections.allowFrom(ec2.Peer.ipv4('1.2.3.4/8'), ec2.Port.HTTP);
```

#### Associate Public IP Address to NAT Instance

You can choose to associate public IP address to a NAT instance V2 by specifying `associatePublicIpAddress`
like the following:

```ts
const natGatewayProvider = ec2.NatProvider.instanceV2({
  instanceType: new ec2.InstanceType('t3.small'),
  associatePublicIpAddress: true,
});
```

In certain scenarios where the public subnet has set `mapPublicIpOnLaunch` to `false`, NAT instances does not
get public IP addresses assigned which would result in non-working NAT instance as NAT instance requires a public
IP address to enable outbound internet connectivity. Users can specify `associatePublicIpAddress` to `true` to
solve this problem.

#### Ip Address Management

The VPC spans a supernet IP range, which contains the non-overlapping IPs of its contained subnets. Possible sources for this IP range are:

- You specify an IP range directly by specifying a CIDR
- You allocate an IP range of a given size automatically from AWS IPAM

By default the Vpc will allocate the `10.0.0.0/16` address range which will be exhaustively spread across all subnets in the subnet configuration. This behavior can be changed by passing an object that implements `IIpAddresses` to the `ipAddresses` property of a Vpc. See the subsequent sections for the options.

Be aware that if you don't explicitly reserve subnet groups in `subnetConfiguration`, the address space will be fully allocated! If you predict you may need to add more subnet groups later, add them early on and set `reserved: true` (see the "Advanced Subnet Configuration" section for more information).

##### Specifying a CIDR directly

Use `IpAddresses.cidr` to define a Cidr range for your Vpc directly in code:

```ts
import { IpAddresses } from 'aws-cdk-lib/aws-ec2';

new ec2.Vpc(this, 'TheVPC', {
  ipAddresses: IpAddresses.cidr('10.0.1.0/20')
});
```

Space will be allocated to subnets in the following order:

- First, spaces is allocated for all subnets groups that explicitly have a `cidrMask` set as part of their configuration (including reserved subnets).
- Afterwards, any remaining space is divided evenly between the rest of the subnets (if any).

The argument to `IpAddresses.cidr` may not be a token, and concrete Cidr values are generated in the synthesized CloudFormation template.

##### Allocating an IP range from AWS IPAM

Amazon VPC IP Address Manager (IPAM) manages a large IP space, from which chunks can be allocated for use in the Vpc. For information on Amazon VPC IP Address Manager please see the [official documentation](https://docs.aws.amazon.com/vpc/latest/ipam/what-it-is-ipam.html). An example of allocating from AWS IPAM looks like this:

```ts
import { IpAddresses } from 'aws-cdk-lib/aws-ec2';

declare const pool: ec2.CfnIPAMPool;

new ec2.Vpc(this, 'TheVPC', {
  ipAddresses: IpAddresses.awsIpamAllocation({
    ipv4IpamPoolId: pool.ref,
    ipv4NetmaskLength: 18,
    defaultSubnetIpv4NetmaskLength: 24
  })
});
```

`IpAddresses.awsIpamAllocation` requires the following:

- `ipv4IpamPoolId`, the id of an IPAM Pool from which the VPC range should be allocated.
- `ipv4NetmaskLength`, the size of the IP range that will be requested from the Pool at deploy time.
- `defaultSubnetIpv4NetmaskLength`, the size of subnets in groups that don't have `cidrMask` set.

With this method of IP address management, no attempt is made to guess at subnet group sizes or to exhaustively allocate the IP range. All subnet groups must have an explicit `cidrMask` set as part of their subnet configuration, or `defaultSubnetIpv4NetmaskLength` must be set for a default size. If not, synthesis will fail and you must provide one or the other.

##### Allocating a subnet CIDR from AWS IPAM

A standalone `Subnet` (or `PublicSubnet`/`PrivateSubnet`) can also have its IPv4 CIDR block allocated from an IPAM pool at deploy time instead of taking a concrete `cidrBlock`. Pass the pool and the netmask length of the block to allocate in `ipv4IpamAllocation`; exactly one of `cidrBlock` and `ipv4IpamAllocation` must be set:

```ts
declare const vpc: ec2.Vpc;
declare const ipam: ec2.CfnIPAM;

const pool = new ec2.CfnIPAMPool(this, 'SubnetPool', {
  addressFamily: 'ipv4',
  ipamScopeId: ipam.attrPrivateDefaultScopeId,
  locale: this.region,
  sourceResource: {
    resourceId: vpc.vpcId,
    resourceOwner: this.account,
    resourceRegion: this.region,
    resourceType: 'vpc',
  },
  provisionedCidrs: [{ cidr: vpc.vpcCidrBlock }],
});

const subnet = new ec2.Subnet(this, 'IpamSubnet', {
  vpcId: vpc.vpcId,
  availabilityZone: vpc.availabilityZones[0],
  ipv4IpamAllocation: {
    ipamPool: pool,
    netmaskLength: 24,
  },
});
```

The pool must be a resource planning pool for the subnet's VPC: its `sourceResource` is the VPC, and the CIDR block allocated from it must lie within the CIDR of the VPC. If the VPC's own CIDR is allocated from IPAM (`IpAddresses.awsIpamAllocation()`), also set the planning pool's `sourceIpamPoolId` to the pool that the VPC's CIDR comes from (see [Use VPC IP Address Manager to manage subnet CIDRs](https://aws.amazon.com/blogs/networking-and-content-delivery/use-vpc-ip-address-manager-to-manage-subnet-cidrs/)). Pools in a private scope require the [IPAM Advanced Tier](https://docs.aws.amazon.com/vpc/latest/ipam/mod-ipam-tier.html). To use a pool that is not defined in your CDK app (for example one shared with your account through AWS RAM), reference it by ID with `ec2.CfnIPAMPool.fromIpamPoolId(this, 'Pool', 'ipam-pool-0123456789abcdef0')`. If the pool's address space is provisioned through separate `CfnIPAMPoolCidr` resources, add a dependency from the subnet on them so the pool has space to allocate from when the subnet is created.

IPAM must discover the VPC before a planning pool can be created for it, and for a new VPC this takes several minutes. Creating a new VPC and its planning pool in the same deployment therefore fails with "The source resource ... is not monitored in the IPAM scope". Create the pool after IPAM has discovered the VPC, for example in a later deployment, once IPAM has discovered the VPC (a stack deployed right after the VPC's stack, such as by the same `cdk deploy --all`, can still start before discovery finishes), or make the pool depend on a custom resource that waits until `GetIpamResourceCidrs` lists the VPC in the pool's IPAM scope.

Because the CIDR block is only known at deploy time, `subnet.ipv4CidrBlock` is a CloudFormation attribute reference rather than a concrete string. Subnet filters that parse the CIDR (`SubnetFilter.byCidrMask()`, `SubnetFilter.byCidrRanges()` and `SubnetFilter.containsIpAddresses()`) therefore cannot be used with IPAM-allocated subnets. Subnets created by `Vpc` from `subnetConfiguration` are not affected by this option; they keep getting their CIDRs from the VPC's `IpAddresses` provider.

#### Dual Stack configuration

To allocate both IPv4 and IPv6 addresses in your VPC, you can configure your VPC to have a dual stack protocol.

```ts
new ec2.Vpc(this, 'DualStackVpc', {
  ipProtocol: ec2.IpProtocol.DUAL_STACK,
})
```

By default, a dual stack VPC will create an Amazon provided IPv6 /56 CIDR block associated to the VPC. It will then assign /64 portions of the block to each subnet. For each subnet, auto-assigning an IPv6 address will be enabled, and auto-asigning a public IPv4 address will be disabled. An egress only internet gateway will be created for `PRIVATE_WITH_EGRESS` subnets, and IPv6 routes will be added for IGWs and EIGWs.

Disabling the auto-assigning of a public IPv4 address by default can avoid the cost of public IPv4 addresses starting 2/1/2024. For use cases that need an IPv4 address, the `mapPublicIpOnLaunch` property in `subnetConfiguration` can be set to auto-assign the IPv4 address. Note that private IPv4 address allocation will not be changed.

See [Advanced Subnet Configuration](#advanced-subnet-configuration) for all IPv6 specific properties.

#### Reserving availability zones

There are situations where the IP space for availability zones will
need to be reserved. This is useful in situations where availability
zones would need to be added after the vpc is originally deployed,
without causing IP renumbering for availability zones subnets. The IP
space for reserving `n` availability zones can be done by setting the
`reservedAzs` to `n` in vpc props, as shown below:

```ts
const vpc = new ec2.Vpc(this, 'TheVPC', {
  cidr: '10.0.0.0/21',
  maxAzs: 3,
  reservedAzs: 1,
});
```

In the example above, the subnets for reserved availability zones is not
actually provisioned but its IP space is still reserved. If, in the future,
new availability zones needs to be provisioned, then we would decrement
the value of `reservedAzs` and increment the `maxAzs` or `availabilityZones`
accordingly. This action would not cause the IP address of subnets to get
renumbered, but rather the IP space that was previously reserved will be
used for the new availability zones subnets.

#### Advanced Subnet Configuration

If the default VPC configuration (public and private subnets spanning the
size of the VPC) don't suffice for you, you can configure what subnets to
create by specifying the `subnetConfiguration` property. It allows you
to configure the number and size of all subnets. Specifying an advanced
subnet configuration could look like this:

Adapted (not in the official docs): the `cidrMask` comment counts the 5 addresses that AWS reserves in each subnet (`- 5 reserved addresses = 251`) instead of 2, and the `subnetConfiguration` comment counts the 6 subnets that are created (`2 groups × 3 AZs = 6`) because the 'Database' group is reserved.

```ts
const vpc = new ec2.Vpc(this, 'TheVPC', {
  // 'IpAddresses' configures the IP range and size of the entire VPC.
  // The IP space will be divided based on configuration for the subnets.
  ipAddresses: ec2.IpAddresses.cidr('10.0.0.0/21'),

  // 'maxAzs' configures the maximum number of availability zones to use.
  // If you want to specify the exact availability zones you want the VPC
  // to use, use `availabilityZones` instead.
  maxAzs: 3,

  // 'subnetConfiguration' specifies the "subnet groups" to create.
  // Every subnet group will have a subnet for each AZ, so this
  // configuration will create `2 groups × 3 AZs = 6` subnets (the reserved
  // 'Database' group only reserves three /28 ranges).
  subnetConfiguration: [
    {
      // 'subnetType' controls Internet access, as described above.
      subnetType: ec2.SubnetType.PUBLIC,

      // 'name' is used to name this particular subnet group. You will have to
      // use the name for subnet selection if you have more than one subnet
      // group of the same type.
      name: 'Ingress',

      // 'cidrMask' specifies the IP addresses in the range of individual
      // subnets in the group. Each of the subnets in this group will contain
      // `2^(32 address bits - 24 subnet bits) - 5 reserved addresses = 251`
      // usable IP addresses.
      //
      // If 'cidrMask' is left out the available address space is evenly
      // divided across the remaining subnet groups.
      cidrMask: 24,
    },
    {
      cidrMask: 24,
      name: 'Application',
      subnetType: ec2.SubnetType.PRIVATE_WITH_EGRESS,
    },
    {
      cidrMask: 28,
      name: 'Database',
      subnetType: ec2.SubnetType.PRIVATE_ISOLATED,

      // 'reserved' can be used to reserve IP address space. No resources will
      // be created for this subnet, but the IP range will be kept available for
      // future creation of this subnet, or even for future subdivision.
      reserved: true
    }
  ],
});
```

The example above is one possible configuration, but the user can use the
constructs above to implement many other network configurations.

The `Vpc` from the above configuration in a Region with three
availability zones will be the following:

Subnet Name       |Type      |IP Block      |AZ|Features
------------------|----------|--------------|--|--------
IngressSubnet1    |`PUBLIC`  |`10.0.0.0/24` |#1|NAT Gateway
IngressSubnet2    |`PUBLIC`  |`10.0.1.0/24` |#2|NAT Gateway
IngressSubnet3    |`PUBLIC`  |`10.0.2.0/24` |#3|NAT Gateway
ApplicationSubnet1|`PRIVATE` |`10.0.3.0/24` |#1|Route to NAT in IngressSubnet1
ApplicationSubnet2|`PRIVATE` |`10.0.4.0/24` |#2|Route to NAT in IngressSubnet2
ApplicationSubnet3|`PRIVATE` |`10.0.5.0/24` |#3|Route to NAT in IngressSubnet3

##### Dual Stack Configurations

Here is a break down of IPv4 and IPv6 specific `subnetConfiguration` properties in a dual stack VPC:

```ts
const vpc = new ec2.Vpc(this, 'TheVPC', {
  ipProtocol: ec2.IpProtocol.DUAL_STACK,

  subnetConfiguration: [
    {
      // general properties
      name: 'Public',
      subnetType: ec2.SubnetType.PUBLIC,
      reserved: false,

      // IPv4 specific properties
      mapPublicIpOnLaunch: true,
      cidrMask: 24,

      // new IPv6 specific property
      ipv6AssignAddressOnCreation: true,
    },
  ],
});
```

The property `mapPublicIpOnLaunch` controls if a public IPv4 address will be assigned. This defaults to `false` for dual stack VPCs to avoid inadvertant costs of having the public address. However, a public IP must be enabled (or otherwise configured with BYOIP or IPAM) in order for services that rely on the address to function.

The `ipv6AssignAddressOnCreation` property controls the same behavior for the IPv6 address. It defaults to true.

Using IPv6 specific properties in an IPv4 only VPC will result in errors.

#### Accessing the Internet Gateway

If you need access to the internet gateway, you can get its ID like so:

```ts
declare const vpc: ec2.Vpc;

const igwId = vpc.internetGatewayId;
```

For a VPC with only `ISOLATED` subnets, this value will be undefined.

This is only supported for VPCs created in the stack - currently you're
unable to get the ID for imported VPCs. To do that you'd have to specifically
look up the Internet Gateway by name, which would require knowing the name
beforehand.

This can be useful for configuring routing using a combination of gateways:
for more information see [Routing](#routing) below.

#### Disabling the creation of the default internet gateway

If you need to control the creation of the internet gateway explicitly,
you can disable the creation of the default one using the `createInternetGateway`
property:

```ts
const vpc = new ec2.Vpc(this, "VPC", {
  createInternetGateway: false,
  subnetConfiguration: [{
      subnetType: ec2.SubnetType.PUBLIC,
      name: 'Public',
    }]
});
```

##### Routing

It's possible to add routes to any subnets using the `addRoute()` method. If for
example you want an isolated subnet to have a static route via the default
Internet Gateway created for the public subnet - perhaps for routing a VPN
connection - you can do so like this:

```ts
const vpc = new ec2.Vpc(this, "VPC", {
  subnetConfiguration: [{
      subnetType: ec2.SubnetType.PUBLIC,
      name: 'Public',
    },{
      subnetType: ec2.SubnetType.PRIVATE_ISOLATED,
      name: 'Isolated',
    }]
});

(vpc.isolatedSubnets[0] as ec2.Subnet).addRoute("StaticRoute", {
    routerId: vpc.internetGatewayId!,
    routerType: ec2.RouterType.GATEWAY,
    destinationCidrBlock: "8.8.8.8/32",
})
```

*Note that we cast to `Subnet` here because the list of subnets only returns an
`ISubnet`.*

#### Reserving subnet IP space

There are situations where the IP space for a subnet or number of subnets
will need to be reserved. This is useful in situations where subnets would
need to be added after the vpc is originally deployed, without causing IP
renumbering for existing subnets. The IP space for a subnet may be reserved
by setting the `reserved` subnetConfiguration property to true, as shown
below:

```ts
const vpc = new ec2.Vpc(this, 'TheVPC', {
  natGateways: 1,
  subnetConfiguration: [
    {
      cidrMask: 26,
      name: 'Public',
      subnetType: ec2.SubnetType.PUBLIC,
    },
    {
      cidrMask: 26,
      name: 'Application1',
      subnetType: ec2.SubnetType.PRIVATE_WITH_EGRESS,
    },
    {
      cidrMask: 26,
      name: 'Application2',
      subnetType: ec2.SubnetType.PRIVATE_WITH_EGRESS,
      reserved: true,   // <---- This subnet group is reserved
    },
    {
      cidrMask: 27,
      name: 'Database',
      subnetType: ec2.SubnetType.PRIVATE_ISOLATED,
    }
  ],
});
```

In the example above, the subnet for Application2 is not actually provisioned
but its IP space is still reserved. If in the future this subnet needs to be
provisioned, then the `reserved: true` property should be removed. Reserving
parts of the IP space prevents the other subnets from getting renumbered.

#### Sharing VPCs between stacks

If you are creating multiple `Stack`s inside the same CDK application, you
can reuse a VPC defined in one Stack in another by simply passing the VPC
instance around:

```ts lit=aws-ec2/test/integ.share-vpcs.lit.ts
/**
 * Stack1 creates the VPC
 */
class Stack1 extends cdk.Stack {
  public readonly vpc: ec2.Vpc;

  constructor(scope: cdk.App, id: string, props?: cdk.StackProps) {
    super(scope, id, props);

    this.vpc = new ec2.Vpc(this, 'VPC');
  }
}

interface Stack2Props extends cdk.StackProps {
  vpc: ec2.IVpc;
}

/**
 * Stack2 consumes the VPC
 */
class Stack2 extends cdk.Stack {
  constructor(scope: cdk.App, id: string, props: Stack2Props) {
    super(scope, id, props);

    // Pass the VPC to a construct that needs it
    new ConstructThatTakesAVpc(this, 'Construct', {
      vpc: props.vpc,
    });
  }
}

const stack1 = new Stack1(app, 'Stack1');
const stack2 = new Stack2(app, 'Stack2', {
  vpc: stack1.vpc,
});
```

> Note: If you encounter an error like "Delete canceled. Cannot delete export ..."
> when using a cross-stack reference to a VPC, it's likely due to CloudFormation
> export/import constraints. In such cases, it's safer to use Vpc.fromLookup()
> in the consuming stack instead of directly referencing the VPC object, more details
> is provided in [Importing an existing VPC](#importing-an-existing-vpc). This
> avoids creating CloudFormation exports and gives more flexibility, especially
> when stacks need to be deleted or updated independently.

#### Importing an existing VPC

If your VPC is created outside your CDK app, you can use `Vpc.fromLookup()`.
The CDK CLI will search for the specified VPC in the stack's region and
account, and import the subnet configuration. Looking up can be done by VPC
ID, but more flexibly by searching for a specific tag on the VPC.

Subnet types will be determined from the `aws-cdk:subnet-type` tag on the
subnet if it exists, or the presence of a route to an Internet Gateway
otherwise. Subnet names will be determined from the `aws-cdk:subnet-name` tag
on the subnet if it exists, or will mirror the subnet type otherwise (i.e.
a public subnet will have the name `"Public"`).

The result of the `Vpc.fromLookup()` operation will be written to a file
called `cdk.context.json`. You must commit this file to source control so
that the lookup values are available in non-privileged environments such
as CI build steps, and to ensure your template builds are repeatable.

Here's how `Vpc.fromLookup()` can be used:

```ts lit=aws-ec2/test/integ.import-default-vpc.lit.ts
const vpc = ec2.Vpc.fromLookup(stack, 'VPC', {
  // This imports the default VPC but you can also
  // specify a 'vpcName' or 'tags'.
  isDefault: true,
});
```

`Vpc.fromLookup` is the recommended way to import VPCs. If for whatever
reason you do not want to use the context mechanism to look up a VPC at
synthesis time, you can also use `Vpc.fromVpcAttributes`. This has the
following limitations:

- Every subnet group in the VPC must have a subnet in each availability zone
  (for example, each AZ must have both a public and private subnet). Asymmetric
  VPCs are not supported.
- All VpcId, SubnetId, RouteTableId, ... parameters must either be known at
  synthesis time, or they must come from deploy-time list parameters whose
  deploy-time lengths are known at synthesis time.

Using `Vpc.fromVpcAttributes()` looks like this:

```ts
const vpc = ec2.Vpc.fromVpcAttributes(this, 'VPC', {
  vpcId: 'vpc-1234',
  availabilityZones: ['us-east-1a', 'us-east-1b'],

  // Either pass literals for all IDs
  publicSubnetIds: ['s-12345', 's-67890'],

  // OR: import a list of known length
  privateSubnetIds: Fn.importListValue('PrivateSubnetIds', 2),

  // OR: split an imported string to a list of known length
  isolatedSubnetIds: Fn.split(',', ssm.StringParameter.valueForStringParameter(this, `MyParameter`), 2),
});
```

For each subnet group the import function accepts optional parameters for subnet
names, route table ids and IPv4 CIDR blocks. When supplied, the length of these
lists are required to match the length of the list of subnet ids, allowing the
lists to be zipped together to form `ISubnet` instances.

Public subnet group example (for private or isolated subnet groups, use the properties with the respective prefix):

```ts
const vpc = ec2.Vpc.fromVpcAttributes(this, 'VPC', {
  vpcId: 'vpc-1234',
  availabilityZones: ['us-east-1a', 'us-east-1b', 'us-east-1c'],
  publicSubnetIds: ['s-12345', 's-34567', 's-56789'],
  publicSubnetNames: ['Subnet A', 'Subnet B', 'Subnet C'],
  publicSubnetRouteTableIds: ['rt-12345', 'rt-34567', 'rt-56789'],
  publicSubnetIpv4CidrBlocks: ['10.0.0.0/24', '10.0.1.0/24', '10.0.2.0/24'],
});
```

The above example will create an `IVpc` instance with three public subnets:

| Subnet id | Availability zone | Subnet name | Route table id | IPv4 CIDR   |
| --------- | ----------------- | ----------- | -------------- | ----------- |
| s-12345   | us-east-1a        | Subnet A    | rt-12345       | 10.0.0.0/24 |
| s-34567   | us-east-1b        | Subnet B    | rt-34567       | 10.0.1.0/24 |
| s-56789   | us-east-1c        | Subnet C    | rt-56789       | 10.0.2.0/24 |

#### Restricting access to the VPC default security group

AWS Security best practices recommend that the [VPC default security group should
not allow inbound and outbound
traffic](https://docs.aws.amazon.com/securityhub/latest/userguide/ec2-controls.html#ec2-2).
When the `@aws-cdk/aws-ec2:restrictDefaultSecurityGroup` feature flag is set to
`true` (default for new projects) this will be enabled by default. If you do not
have this feature flag set you can either set the feature flag *or* you can set
the `restrictDefaultSecurityGroup` property to `true`.

```ts
new ec2.Vpc(this, 'VPC', {
  restrictDefaultSecurityGroup: true,
});
```

If you set this property to `true` and then later remove it or set it to `false`
the default ingress/egress will be restored on the default security group.

### Allowing Connections

In AWS, all network traffic in and out of **Elastic Network Interfaces** (ENIs)
is controlled by **Security Groups**. You can think of Security Groups as a
firewall with a set of rules. By default, Security Groups allow no incoming
(ingress) traffic and all outgoing (egress) traffic. You can add ingress rules
to them to allow incoming traffic streams. To exert fine-grained control over
egress traffic, set `allowAllOutbound: false` on the `SecurityGroup`, after
which you can add egress traffic rules.

You can manipulate Security Groups directly:

```ts fixture=with-vpc
const mySecurityGroup = new ec2.SecurityGroup(this, 'SecurityGroup', {
  vpc,
  description: 'Allow ssh access to ec2 instances',
  allowAllOutbound: true   // Can be set to false
});
mySecurityGroup.addIngressRule(ec2.Peer.anyIpv4(), ec2.Port.tcp(22), 'allow ssh access from the world');
```

All constructs that create ENIs on your behalf (typically constructs that create
EC2 instances or other VPC-connected resources) will all have security groups
automatically assigned. Those constructs have an attribute called
**connections**, which is an object that makes it convenient to update the
security groups. If you want to allow connections between two constructs that
have security groups, you have to add an **Egress** rule to one Security Group,
and an **Ingress** rule to the other. The connections object will automatically
take care of this for you:

```ts
declare const loadBalancer: elbv2.ApplicationLoadBalancer;
declare const appFleet: autoscaling.AutoScalingGroup;
declare const dbFleet: autoscaling.AutoScalingGroup;

// Allow connections from anywhere
loadBalancer.connections.allowFromAnyIpv4(ec2.Port.HTTPS, 'Allow inbound HTTPS');

// The same, but an explicit IP address
loadBalancer.connections.allowFrom(ec2.Peer.ipv4('1.2.3.4/32'), ec2.Port.HTTPS, 'Allow inbound HTTPS');

// Allow connection between AutoScalingGroups
appFleet.connections.allowTo(dbFleet, ec2.Port.HTTPS, 'App can call database');
```

#### Connection Peers

There are various classes that implement the connection peer part:

```ts
declare const appFleet: autoscaling.AutoScalingGroup;
declare const dbFleet: autoscaling.AutoScalingGroup;

// Simple connection peers
let peer = ec2.Peer.ipv4('10.0.0.0/16');
peer = ec2.Peer.anyIpv4();
peer = ec2.Peer.ipv6('::0/0');
peer = ec2.Peer.anyIpv6();
appFleet.connections.allowTo(peer, ec2.Port.HTTPS, 'Allow outbound HTTPS');
```

Any object that has a security group can itself be used as a connection peer:

```ts
declare const fleet1: autoscaling.AutoScalingGroup;
declare const fleet2: autoscaling.AutoScalingGroup;
declare const appFleet: autoscaling.AutoScalingGroup;

// These automatically create appropriate ingress and egress rules in both security groups
fleet1.connections.allowTo(fleet2, ec2.Port.HTTP, 'Allow between fleets');

appFleet.connections.allowFromAnyIpv4(ec2.Port.HTTP, 'Allow from load balancer');
```

A managed prefix list is also a connection peer:

``` ts
declare const appFleet: autoscaling.AutoScalingGroup;

const prefixList = new ec2.PrefixList(this, 'PrefixList', { maxEntries: 10 });
appFleet.connections.allowFrom(prefixList, ec2.Port.HTTPS);
```

##### Rule Configuration Interfaces

The `IPeer` interface provides type-safe methods for generating security group rule configurations.
The `toIngressRuleConfig()` and `toEgressRuleConfig()` methods return strongly-typed interfaces
instead of `any`, enabling better IDE autocompletion and compile-time type checking:

- `IngressRuleConfig`: Configuration for ingress rules with properties like `cidrIp`, `cidrIpv6`,
  `sourcePrefixListId`, `sourceSecurityGroupId`, and `sourceSecurityGroupOwnerId`
- `EgressRuleConfig`: Configuration for egress rules with properties like `cidrIp`, `cidrIpv6`,
  `destinationPrefixListId`, and `destinationSecurityGroupId`

#### Port Ranges

The connections that are allowed are specified by port ranges. A number of classes provide
the connection specifier:

```ts
ec2.Port.tcp(80)
ec2.Port.HTTPS
ec2.Port.tcpRange(60000, 65535)
ec2.Port.allTcp()
ec2.Port.allIcmp()
ec2.Port.allIcmpV6()
ec2.Port.allTraffic()
```

> NOTE: Not all protocols have corresponding helper methods. In the absence of a helper method,
> you can instantiate `Port` yourself with your own settings. You are also welcome to contribute
> new helper methods.

#### Default Ports

Some Constructs have default ports associated with them. For example, the
listener of a load balancer does (it's the public port), or instances of an
RDS database (it's the port the database is accepting connections on).

If the object you're calling the peering method on has a default port associated with it, you can call
`allowDefaultPortFrom()` and omit the port specifier. If the argument has an associated default port, call
`allowDefaultPortTo()`.

For example:

```ts
declare const listener: elbv2.ApplicationListener;
declare const appFleet: autoscaling.AutoScalingGroup;
declare const rdsDatabase: rds.DatabaseCluster;

// Port implicit in listener
listener.connections.allowDefaultPortFromAnyIpv4('Allow public');

// Port implicit in peer
appFleet.connections.allowDefaultPortTo(rdsDatabase, 'Fleet can access database');
```

#### Security group rules

By default, security group wills be added inline to the security group in the output cloud formation
template, if applicable.  This includes any static rules by ip address and port range.  This
optimization helps to minimize the size of the template.

In some environments this is not desirable, for example if your security group access is controlled
via tags. You can disable inline rules per security group or globally via the context key
`@aws-cdk/aws-ec2.securityGroupDisableInlineRules`.

```ts fixture=with-vpc
const mySecurityGroupWithoutInlineRules = new ec2.SecurityGroup(this, 'SecurityGroup', {
  vpc,
  description: 'Allow ssh access to ec2 instances',
  allowAllOutbound: true,
  disableInlineRules: true
});
//This will add the rule as an external cloud formation construct
mySecurityGroupWithoutInlineRules.addIngressRule(ec2.Peer.anyIpv4(), ec2.Port.SSH, 'allow ssh access from the world');
```

#### Importing an existing security group

If you know the ID and the configuration of the security group to import, you can use `SecurityGroup.fromSecurityGroupId`:

```ts
const sg = ec2.SecurityGroup.fromSecurityGroupId(this, 'SecurityGroupImport', 'sg-1234', {
  allowAllOutbound: true,
});
```

Alternatively, use lookup methods to import security groups if you do not know the ID or the configuration details. Method `SecurityGroup.fromLookupByName` looks up a security group if the security group ID is unknown.

```ts fixture=with-vpc
const sg = ec2.SecurityGroup.fromLookupByName(this, 'SecurityGroupLookup', 'security-group-name', vpc);
```

If the security group ID is known and configuration details are unknown, use method `SecurityGroup.fromLookupById` instead. This method will lookup property `allowAllOutbound` from the current configuration of the security group.

```ts
const sg = ec2.SecurityGroup.fromLookupById(this, 'SecurityGroupLookup', 'sg-1234');
```

The result of `SecurityGroup.fromLookupByName` and `SecurityGroup.fromLookupById` operations will be
written to a file called `cdk.context.json`.
You must commit this file to source control so that the lookup values are available in non-privileged
environments such as CI build steps, and to ensure your template builds are repeatable.

#### Cross Stack Connections

If you are attempting to add a connection from a peer in one stack to a peer in a different stack, sometimes it is necessary to ensure that you are making the connection in
a specific stack in order to avoid a cyclic reference. If there are no other dependencies between stacks then it will not matter in which stack you make
the connection, but if there are existing dependencies (i.e. stack1 already depends on stack2), then it is important to make the connection in the dependent stack (i.e. stack1).

Whenever you make a `connections` function call, the ingress and egress security group rules will be added to the stack that the calling object exists in.
So if you are doing something like `peer1.connections.allowFrom(peer2)`, then the security group rules (both ingress and egress) will be created in `peer1`'s Stack.

As an example, if we wanted to allow a connection from a security group in one stack (egress) to a security group in a different stack (ingress),
we would make the connection like:

**If Stack1 depends on Stack2**

```ts fixture=with-vpc
// Stack 1
declare const stack1: Stack;
declare const stack2: Stack;

const sg1 = new ec2.SecurityGroup(stack1, 'SG1', {
  allowAllOutbound: false, // if this is `true` then no egress rule will be created
  vpc,
});

// Stack 2
const sg2 = new ec2.SecurityGroup(stack2, 'SG2', {
  allowAllOutbound: false, // if this is `true` then no egress rule will be created
  vpc,
});


// `connections.allowTo` on `sg1` since we want the
// rules to be created in Stack1
sg1.connections.allowTo(sg2, ec2.Port.tcp(3333));
```

In this case both the Ingress Rule for `sg2` and the Egress Rule for `sg1` will both be created
in `Stack 1` which avoids the cyclic reference.

**If Stack2 depends on Stack1**

```ts fixture=with-vpc
// Stack 1
declare const stack1: Stack;
declare const stack2: Stack;

const sg1 = new ec2.SecurityGroup(stack1, 'SG1', {
  allowAllOutbound: false, // if this is `true` then no egress rule will be created
  vpc,
});

// Stack 2
const sg2 = new ec2.SecurityGroup(stack2, 'SG2', {
  allowAllOutbound: false, // if this is `true` then no egress rule will be created
  vpc,
});


// `connections.allowFrom` on `sg2` since we want the
// rules to be created in Stack2
sg2.connections.allowFrom(sg1, ec2.Port.tcp(3333));
```

In this case both the Ingress Rule for `sg2` and the Egress Rule for `sg1` will both be created
in `Stack 2` which avoids the cyclic reference.

### Machine Images (AMIs)

AMIs control the OS that gets launched when you start your EC2 instance. The EC2
library contains constructs to select the AMI you want to use.

Depending on the type of AMI, you select it a different way. Here are some
examples of images you might want to use:

```ts lit=aws-ec2/test/example.images.lit.ts
// Pick the right Amazon Linux edition. All arguments shown are optional
// and will default to these values when omitted.
const amznLinux = ec2.MachineImage.latestAmazonLinux({
  generation: ec2.AmazonLinuxGeneration.AMAZON_LINUX,
  edition: ec2.AmazonLinuxEdition.STANDARD,
  virtualization: ec2.AmazonLinuxVirt.HVM,
  storage: ec2.AmazonLinuxStorage.GENERAL_PURPOSE,
  cpuType: ec2.AmazonLinuxCpuType.X86_64,
});

// Pick a Windows edition to use
const windows = ec2.MachineImage.latestWindows(ec2.WindowsVersion.WINDOWS_SERVER_2019_ENGLISH_FULL_BASE);

// Read AMI id from SSM parameter store
const ssm = ec2.MachineImage.fromSsmParameter('/my/ami', { os: ec2.OperatingSystemType.LINUX });

// Look up the most recent image matching a set of AMI filters.
// In this case, look up the NAT instance AMI, by using a wildcard
// in the 'name' field:
const natAmi = ec2.MachineImage.lookup({
  name: 'amzn-ami-vpc-nat-*',
  owners: ['amazon'],
});

// For other custom (Linux) images, instantiate a `GenericLinuxImage` with
// a map giving the AMI to in for each region:
const linux = ec2.MachineImage.genericLinux({
  'us-east-1': 'ami-97785bed',
  'eu-west-1': 'ami-12345678',
  // ...
});

// For other custom (Windows) images, instantiate a `GenericWindowsImage` with
// a map giving the AMI to in for each region:
const genericWindows = ec2.MachineImage.genericWindows({
  'us-east-1': 'ami-97785bed',
  'eu-west-1': 'ami-12345678',
  // ...
});
```

> NOTE: The AMIs selected by `MachineImage.lookup()` will be cached in
> `cdk.context.json`, so that your AutoScalingGroup instances aren't replaced while
> you are making unrelated changes to your CDK app.
>
> To query for the latest AMI again, remove the relevant cache entry from
> `cdk.context.json`, or use the `cdk context` command. For more information, see
> [Runtime Context](https://docs.aws.amazon.com/cdk/latest/guide/context.html) in the CDK
> developer guide.
>
> To customize the cache key, use the `additionalCacheKey` parameter.
> This allows you to have multiple lookups with the same parameters
> cache their values separately. This can be useful if you want to
> scope the context variable to a construct (ie, using `additionalCacheKey: this.node.path`),
> so that if the value in the cache needs to be updated, it does not need to be updated
> for all constructs at the same time.
>
> `MachineImage.genericLinux()`, `MachineImage.genericWindows()` will use `CfnMapping` in
> an agnostic stack.

### Special VPC configurations

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 1 of 3 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2-readme.html
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012, MD049); the Warning in the source (NAT instances are unmonitored) is written as a `[!WARNING]` alert; the wording is unchanged. Part 1 holds the source lines 1-1225 (up to the "Special VPC configurations" heading, whose subsections start in part 2).
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnApplicationStatusCheck ↔ AWS::EC2::ApplicationStatusCheck, CfnCapacityManagerDataExport ↔ AWS::EC2::CapacityManagerDataExport, CfnCapacityReservation ↔ AWS::EC2::CapacityReservation, CfnCapacityReservationFleet ↔ AWS::EC2::CapacityReservationFleet, CfnCarrierGateway ↔ AWS::EC2::CarrierGateway, CfnClientVpnAuthorizationRule ↔ AWS::EC2::ClientVpnAuthorizationRule, CfnClientVpnEndpoint ↔ AWS::EC2::ClientVpnEndpoint, CfnClientVpnRoute ↔ AWS::EC2::ClientVpnRoute, CfnClientVpnTargetNetworkAssociation ↔ AWS::EC2::ClientVpnTargetNetworkAssociation, CfnCustomerGateway ↔ AWS::EC2::CustomerGateway, CfnDHCPOptions ↔ AWS::EC2::DHCPOptions, CfnEC2Fleet ↔ AWS::EC2::EC2Fleet, CfnEIP ↔ AWS::EC2::EIP, CfnEIPAssociation ↔ AWS::EC2::EIPAssociation, CfnEgressOnlyInternetGateway ↔ AWS::EC2::EgressOnlyInternetGateway, CfnEnclaveCertificateIamRoleAssociation ↔ AWS::EC2::EnclaveCertificateIamRoleAssociation, CfnFcaPolicy ↔ AWS::EC2::FcaPolicy, CfnFcaPolicyAssociation ↔ AWS::EC2::FcaPolicyAssociation, CfnFlowLog ↔ AWS::EC2::FlowLog, CfnFpgaImage ↔ AWS::EC2::FpgaImage, CfnGatewayRouteTableAssociation ↔ AWS::EC2::GatewayRouteTableAssociation, CfnHost ↔ AWS::EC2::Host, CfnIPAM ↔ AWS::EC2::IPAM, CfnIPAMAllocation ↔ AWS::EC2::IPAMAllocation, CfnIPAMPool ↔ AWS::EC2::IPAMPool, CfnIPAMPoolCidr ↔ AWS::EC2::IPAMPoolCidr, CfnIPAMPrefixListResolver ↔ AWS::EC2::IPAMPrefixListResolver, CfnIPAMPrefixListResolverTarget ↔ AWS::EC2::IPAMPrefixListResolverTarget, CfnIPAMResourceDiscovery ↔ AWS::EC2::IPAMResourceDiscovery, CfnIPAMResourceDiscoveryAssociation ↔ AWS::EC2::IPAMResourceDiscoveryAssociation, CfnIPAMScope ↔ AWS::EC2::IPAMScope, CfnIPv4Pool ↔ AWS::EC2::IPv4Pool, CfnInstance ↔ AWS::EC2::Instance, CfnInstanceConnectEndpoint ↔ AWS::EC2::InstanceConnectEndpoint, CfnInstanceEventWindow ↔ AWS::EC2::InstanceEventWindow, CfnInternetGateway ↔ AWS::EC2::InternetGateway, CfnIpPoolRouteTableAssociation ↔ AWS::EC2::IpPoolRouteTableAssociation, CfnIpamExternalResourceVerificationToken ↔ AWS::EC2::IpamExternalResourceVerificationToken, CfnIpamInternetRegistryAssociation ↔ AWS::EC2::IpamInternetRegistryAssociation, CfnKeyPair ↔ AWS::EC2::KeyPair, CfnLaunchTemplate ↔ AWS::EC2::LaunchTemplate, CfnLocalGatewayRoute ↔ AWS::EC2::LocalGatewayRoute, CfnLocalGatewayRouteTable ↔ AWS::EC2::LocalGatewayRouteTable, CfnLocalGatewayRouteTableVPCAssociation ↔ AWS::EC2::LocalGatewayRouteTableVPCAssociation, CfnLocalGatewayRouteTableVirtualInterfaceGroupAssociation ↔ AWS::EC2::LocalGatewayRouteTableVirtualInterfaceGroupAssociation, CfnLocalGatewayVirtualInterface ↔ AWS::EC2::LocalGatewayVirtualInterface, CfnLocalGatewayVirtualInterfaceGroup ↔ AWS::EC2::LocalGatewayVirtualInterfaceGroup, CfnNatGateway ↔ AWS::EC2::NatGateway, CfnNetworkAcl ↔ AWS::EC2::NetworkAcl, CfnNetworkAclEntry ↔ AWS::EC2::NetworkAclEntry, CfnNetworkInsightsAccessScope ↔ AWS::EC2::NetworkInsightsAccessScope, CfnNetworkInsightsAccessScopeAnalysis ↔ AWS::EC2::NetworkInsightsAccessScopeAnalysis, CfnNetworkInsightsAnalysis ↔ AWS::EC2::NetworkInsightsAnalysis, CfnNetworkInsightsPath ↔ AWS::EC2::NetworkInsightsPath, CfnNetworkInterface ↔ AWS::EC2::NetworkInterface, CfnNetworkInterfaceAttachment ↔ AWS::EC2::NetworkInterfaceAttachment, CfnNetworkInterfacePermission ↔ AWS::EC2::NetworkInterfacePermission, CfnNetworkPerformanceMetricSubscription ↔ AWS::EC2::NetworkPerformanceMetricSubscription, CfnPlacementGroup ↔ AWS::EC2::PlacementGroup, CfnPrefixList ↔ AWS::EC2::PrefixList, CfnRoute ↔ AWS::EC2::Route, CfnRouteServer ↔ AWS::EC2::RouteServer, CfnRouteServerAssociation ↔ AWS::EC2::RouteServerAssociation, CfnRouteServerEndpoint ↔ AWS::EC2::RouteServerEndpoint, CfnRouteServerPeer ↔ AWS::EC2::RouteServerPeer, CfnRouteServerPropagation ↔ AWS::EC2::RouteServerPropagation, CfnRouteTable ↔ AWS::EC2::RouteTable, CfnSecondaryNetwork ↔ AWS::EC2::SecondaryNetwork, CfnSecurityGroup ↔ AWS::EC2::SecurityGroup, CfnSecurityGroupEgress ↔ AWS::EC2::SecurityGroupEgress, CfnSecurityGroupIngress ↔ AWS::EC2::SecurityGroupIngress, CfnSecurityGroupVpcAssociation ↔ AWS::EC2::SecurityGroupVpcAssociation, CfnSnapshot ↔ AWS::EC2::Snapshot, CfnSnapshotBlockPublicAccess ↔ AWS::EC2::SnapshotBlockPublicAccess, CfnSpotFleet ↔ AWS::EC2::SpotFleet, CfnSqlHaStandbyDetectedInstance ↔ AWS::EC2::SqlHaStandbyDetectedInstance, CfnSubnet ↔ AWS::EC2::Subnet, CfnSubnetCidrBlock ↔ AWS::EC2::SubnetCidrBlock, CfnSubnetCidrReservation ↔ AWS::EC2::SubnetCidrReservation, CfnSubnetNetworkAclAssociation ↔ AWS::EC2::SubnetNetworkAclAssociation, CfnSubnetRouteTableAssociation ↔ AWS::EC2::SubnetRouteTableAssociation, CfnTrafficMirrorFilter ↔ AWS::EC2::TrafficMirrorFilter, CfnTrafficMirrorFilterRule ↔ AWS::EC2::TrafficMirrorFilterRule, CfnTrafficMirrorSession ↔ AWS::EC2::TrafficMirrorSession, CfnTrafficMirrorTarget ↔ AWS::EC2::TrafficMirrorTarget, CfnTransitGateway ↔ AWS::EC2::TransitGateway, CfnTransitGatewayAttachment ↔ AWS::EC2::TransitGatewayAttachment, CfnTransitGatewayAttachmentNatConfiguration ↔ AWS::EC2::TransitGatewayAttachmentNatConfiguration, CfnTransitGatewayConnect ↔ AWS::EC2::TransitGatewayConnect, CfnTransitGatewayConnectPeer ↔ AWS::EC2::TransitGatewayConnectPeer, CfnTransitGatewayMeteringPolicy ↔ AWS::EC2::TransitGatewayMeteringPolicy, CfnTransitGatewayMeteringPolicyEntry ↔ AWS::EC2::TransitGatewayMeteringPolicyEntry, CfnTransitGatewayMulticastDomain ↔ AWS::EC2::TransitGatewayMulticastDomain, CfnTransitGatewayMulticastDomainAssociation ↔ AWS::EC2::TransitGatewayMulticastDomainAssociation, CfnTransitGatewayMulticastGroupMember ↔ AWS::EC2::TransitGatewayMulticastGroupMember, CfnTransitGatewayMulticastGroupSource ↔ AWS::EC2::TransitGatewayMulticastGroupSource, CfnTransitGatewayNetworkFunctionAttachment ↔ AWS::EC2::TransitGatewayNetworkFunctionAttachment, CfnTransitGatewayPeeringAttachment ↔ AWS::EC2::TransitGatewayPeeringAttachment, CfnTransitGatewayPolicyTable ↔ AWS::EC2::TransitGatewayPolicyTable, CfnTransitGatewayPolicyTableAssociation ↔ AWS::EC2::TransitGatewayPolicyTableAssociation, CfnTransitGatewayPolicyTableEntry ↔ AWS::EC2::TransitGatewayPolicyTableEntry, CfnTransitGatewayRoute ↔ AWS::EC2::TransitGatewayRoute, CfnTransitGatewayRouteTable ↔ AWS::EC2::TransitGatewayRouteTable, CfnTransitGatewayRouteTableAssociation ↔ AWS::EC2::TransitGatewayRouteTableAssociation, CfnTransitGatewayRouteTablePropagation ↔ AWS::EC2::TransitGatewayRouteTablePropagation, CfnTransitGatewayVpcAttachment ↔ AWS::EC2::TransitGatewayVpcAttachment, CfnVPC ↔ AWS::EC2::VPC, CfnVPCBlockPublicAccessExclusion ↔ AWS::EC2::VPCBlockPublicAccessExclusion, CfnVPCBlockPublicAccessOptions ↔ AWS::EC2::VPCBlockPublicAccessOptions, CfnVPCCidrBlock ↔ AWS::EC2::VPCCidrBlock, CfnVPCDHCPOptionsAssociation ↔ AWS::EC2::VPCDHCPOptionsAssociation, CfnVPCEncryptionControl ↔ AWS::EC2::VPCEncryptionControl, CfnVPCEndpoint ↔ AWS::EC2::VPCEndpoint, CfnVPCEndpointConnectionNotification ↔ AWS::EC2::VPCEndpointConnectionNotification, CfnVPCEndpointService ↔ AWS::EC2::VPCEndpointService, CfnVPCEndpointServicePermissions ↔ AWS::EC2::VPCEndpointServicePermissions, CfnVPCGatewayAttachment ↔ AWS::EC2::VPCGatewayAttachment, CfnVPCPeeringConnection ↔ AWS::EC2::VPCPeeringConnection, CfnVPNConcentrator ↔ AWS::EC2::VPNConcentrator, CfnVPNConnection ↔ AWS::EC2::VPNConnection, CfnVPNConnectionRoute ↔ AWS::EC2::VPNConnectionRoute, CfnVPNGateway ↔ AWS::EC2::VPNGateway, CfnVPNGatewayRoutePropagation ↔ AWS::EC2::VPNGatewayRoutePropagation, CfnVerifiedAccessEndpoint ↔ AWS::EC2::VerifiedAccessEndpoint, CfnVerifiedAccessGroup ↔ AWS::EC2::VerifiedAccessGroup, CfnVerifiedAccessInstance ↔ AWS::EC2::VerifiedAccessInstance, CfnVerifiedAccessTrustProvider ↔ AWS::EC2::VerifiedAccessTrustProvider, CfnVolume ↔ AWS::EC2::Volume, CfnVolumeAttachment ↔ AWS::EC2::VolumeAttachment
<!-- markdownlint-disable-next-line MD049 -->
- Corrected from the official docs: the source says "_or_"; the emphasis is written with asterisks (`*or*`) because the repository lint (MD049) requires one emphasis style; the wording is unchanged.
- Caution: the Security Group examples open SSH and other ports to the whole Internet (`ec2.Peer.anyIpv4()` with `ec2.Port.tcp(22)` / `ec2.Port.SSH`, "allow ssh access from the world"), use `allowFromAnyIpv4()` / `allowDefaultPortFromAnyIpv4()` for the load balancer and listener examples, use `allowAllOutbound: true` and `addEgressRule(ec2.Peer.anyIpv4(), ...)`, and give a NAT instance a public IP with `associatePublicIpAddress: true`; these are illustrative, so narrow the source CIDR and the ports for real use.
- Distance: CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.
- Adapted (not in the official docs): the source says "- 2 reserved addresses = 254"; AWS reserves 5 addresses in each subnet (the first four and the last one), so a /24 subnet has 251 usable addresses and the comment in the subnet `cidrMask` example is written as `- 5 reserved addresses = 251` (https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html, retrieved 2026-12-05).
- Adapted (not in the official docs): the custom User Data NAT instance example created `userData` but never passed it to the provider; `userData,` is added to the `NatProvider.instanceV2` properties so that the commands are applied to the NAT instances.
- Corrected from the official docs: the source says "https://github.com/aws/aws-cdk/blob/main/packages/@aws-cdk/core/lib/stack.ts"; that CDK v1 path returns 404 on the main branch, and https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/core/lib/stack.ts (tag v2.278.0, checked 2026-12-05) defines `public get availabilityZones(): string[]`, so the `get availabilityZones()` link points there.
- Corrected from the official docs: the source says "to the `ipAddress` property"; https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-ec2/lib/vpc.ts (tag v2.278.0, checked 2026-12-05) declares the VpcProps property as `readonly ipAddresses?: IIpAddresses`, so the text says `ipAddresses`.
- Corrected from the official docs: the source lists the reserved Database subnet group in the result table as "DatabaseSubnet1   |`ISOLATED`|`10.0.6.0/28` |#1|Only routes within the VPC" (and DatabaseSubnet2 `10.0.6.16/28`, DatabaseSubnet3 `10.0.6.32/28`); https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-ec2/lib/vpc.ts (tag v2.278.0, checked 2026-12-05) documents `reserved` as "When true, the IP space for the subnet is reserved but no actual resources are provisioned", as the example's own comment says, so the three rows are removed from the table of created subnets; the /28 ranges `10.0.6.0/28`, `10.0.6.16/28` and `10.0.6.32/28` stay reserved for the Database group.
- Adapted (not in the official docs): the source says "new ec2.Vpc(this, 'Vpc2', {"; it is in the same block as `Vpc1`, so the regional NAT gateways of both VPCs get the same `CfnEIP`; an Elastic IP address is associated with one resource at a time (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html, retrieved 2026-12-05: "You can disassociate an Elastic IP address from a resource, and then associate it with a different resource"), so the `eip` and `allocationId` ways are shown as two alternative blocks, each with the source line `const eip = new ec2.CfnEIP(this, 'NatEip');`.
- Adapted (not in the official docs): the source says "configuration will create `3 groups × 3 AZs = 9` subnets."; the third group ('Database') sets `reserved: true`, and https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-ec2/lib/vpc.ts (tag v2.278.0, checked 2026-12-05) documents `reserved` as "When true, the IP space for the subnet is reserved but no actual resources are provisioned", so the comment in the Advanced Subnet Configuration example says that the configuration creates `2 groups × 3 AZs = 6` subnets and that the reserved 'Database' group only reserves three /28 ranges (consistent with the result table, from which the reserved Database rows are removed).
- Corrected from the official docs: the source says "s-56789   | us-east-1c        | Subnet B"; in the result table of the `fromVpcAttributes` example the third row is named `Subnet B`, but the example passes `publicSubnetNames: ['Subnet A', 'Subnet B', 'Subnet C']` with `publicSubnetIds: ['s-12345', 's-34567', 's-56789']`, and the text says the lists are "zipped together", so the third subnet is named `Subnet C`.
- Caution: the `IpAddresses.cidr('10.0.1.0/20')` example gives an address that is not the start of a /20 block. https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-ec2/lib/network-util.ts (tag v2.278.0, checked 2026-12-05) says for `CidrBlock`: "If the given `cidr` or `ipAddress` is not the beginning of the block, then the next available block will be returned", and `IpAddresses.cidr` passes that block to the VPC, so the synthesized VPC CIDR is `10.0.16.0/20`, not `10.0.0.0/20`; give a CIDR that starts on the block boundary to get the range you write.

## Related

- [construct-library](./README.md)
- [Amazon EC2 Construct Library (part 2 of 3)](./aws-ec2-2.md)
- [Amazon EC2 Construct Library (part 3 of 3)](./aws-ec2-3.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

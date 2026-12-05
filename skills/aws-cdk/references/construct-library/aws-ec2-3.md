---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2-readme.html
---

# Amazon EC2 Construct Library (part 3 of 3)

## Signature / Usage

### Instances

#### Enabling Termination Protection

You can enable [Termination Protection](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_ChangingDisableAPITermination.html) for
your EC2 instances by setting the `disableApiTermination` property to `true`. Termination Protection controls whether the instance can be terminated using the AWS Management Console, AWS Command Line Interface (AWS CLI), or API.

```ts
declare const vpc: ec2.Vpc;

const instance = new ec2.Instance(this, 'Instance', {
  instanceType: ec2.InstanceType.of(ec2.InstanceClass.M5, ec2.InstanceSize.XLARGE),
  machineImage: new ec2.AmazonLinuxImage(),
  vpc: vpc,
  disableApiTermination: true,
});
```

#### Enabling Instance Hibernation

You can enable [Instance Hibernation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Hibernate.html) for
your EC2 instances by setting the `hibernationEnabled` property to `true`. Instance Hibernation saves the
instance's in-memory (RAM) state when an instance is stopped, and restores that state when the instance is started.

```ts
declare const vpc: ec2.Vpc;

const instance = new ec2.Instance(this, 'Instance', {
  instanceType: ec2.InstanceType.of(ec2.InstanceClass.M5, ec2.InstanceSize.XLARGE),
  machineImage: new ec2.AmazonLinuxImage(),
  vpc: vpc,
  hibernationEnabled: true,
  blockDevices: [{
    deviceName: '/dev/xvda',
    volume: ec2.BlockDeviceVolume.ebs(30, {
      volumeType: ec2.EbsDeviceVolumeType.GP3,
      encrypted: true,
      deleteOnTermination: true,
    }),
  }],
});
```

> NOTE: You must use an instance and a volume that meet the requirements for hibernation.
> For more information, see [Prerequisites for Amazon EC2 instance hibernation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html).

### VPC Flow Logs

VPC Flow Logs is a feature that enables you to capture information about the IP traffic going to and from network interfaces in your VPC. Flow log data can be published to Amazon CloudWatch Logs and Amazon S3. After you've created a flow log, you can retrieve and view its data in the chosen destination. (<https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html>).

By default, a flow log will be created with CloudWatch Logs as the destination.

You can create a flow log like this:

```ts
declare const vpc: ec2.Vpc;

new ec2.FlowLog(this, 'FlowLog', {
  resourceType: ec2.FlowLogResourceType.fromVpc(vpc)
})
```

Or you can add a Flow Log to a VPC by using the addFlowLog method like this:

```ts
const vpc = new ec2.Vpc(this, 'Vpc');

vpc.addFlowLog('FlowLog');
```

You can also add multiple flow logs with different destinations.

```ts
const vpc = new ec2.Vpc(this, 'Vpc');

vpc.addFlowLog('FlowLogS3', {
  destination: ec2.FlowLogDestination.toS3()
});

// Only reject traffic and interval every minute.
vpc.addFlowLog('FlowLogCloudWatch', {
  trafficType: ec2.FlowLogTrafficType.REJECT,
  maxAggregationInterval: ec2.FlowLogMaxAggregationInterval.ONE_MINUTE,
});
```

To create a Transit Gateway flow log, you can use the `fromTransitGatewayId` method:

```ts
declare const tgw: ec2.CfnTransitGateway;

new ec2.FlowLog(this, 'TransitGatewayFlowLog', {
  resourceType: ec2.FlowLogResourceType.fromTransitGatewayId(tgw.ref)
})
```

To create a Transit Gateway Attachment flow log, you can use the `fromTransitGatewayAttachmentId` method:

```ts
declare const tgwAttachment: ec2.CfnTransitGatewayAttachment;

new ec2.FlowLog(this, 'TransitGatewayAttachmentFlowLog', {
  resourceType: ec2.FlowLogResourceType.fromTransitGatewayAttachmentId(tgwAttachment.ref)
})
```

For flow logs targeting TransitGateway and TransitGatewayAttachment, specifying the `trafficType` is not possible.

#### Custom Formatting

You can also custom format flow logs.

Adapted (not in the official docs): each `addFlowLog` call uses a unique construct ID, because calling it three times with the same ID on one VPC fails synthesis with a duplicate construct ID error; the three variants are alternatives to each other.

```ts
const vpc = new ec2.Vpc(this, 'Vpc');

vpc.addFlowLog('FlowLogCustom', {
  logFormat: [
    ec2.LogFormat.DST_PORT,
    ec2.LogFormat.SRC_PORT,
  ],
});

// If you just want to add a field to the default field
vpc.addFlowLog('FlowLogDefaultPlus', {
  logFormat: [
    ec2.LogFormat.VERSION,
    ec2.LogFormat.ALL_DEFAULT_FIELDS,
  ],
});

// If AWS CDK does not support the new fields
vpc.addFlowLog('FlowLogNewField', {
  logFormat: [
    ec2.LogFormat.SRC_PORT,
    ec2.LogFormat.custom('${new-field}'),
  ],
});
```

By default, the CDK will create the necessary resources for the destination. For the CloudWatch Logs destination
it will create a CloudWatch Logs Log Group as well as the IAM role with the necessary permissions to publish to
the log group. In the case of an S3 destination, it will create the S3 bucket.

If you want to customize any of the destination resources you can provide your own as part of the `destination`.

*CloudWatch Logs*

```ts
declare const vpc: ec2.Vpc;

const logGroup = new logs.LogGroup(this, 'MyCustomLogGroup');

const role = new iam.Role(this, 'MyCustomRole', {
  assumedBy: new iam.ServicePrincipal('vpc-flow-logs.amazonaws.com')
});

new ec2.FlowLog(this, 'FlowLog', {
  resourceType: ec2.FlowLogResourceType.fromVpc(vpc),
  destination: ec2.FlowLogDestination.toCloudWatchLogs(logGroup, role)
});
```

*S3*

```ts
declare const vpc: ec2.Vpc;

const bucket = new s3.Bucket(this, 'MyCustomBucket');

new ec2.FlowLog(this, 'FlowLog', {
  resourceType: ec2.FlowLogResourceType.fromVpc(vpc),
  destination: ec2.FlowLogDestination.toS3(bucket)
});

new ec2.FlowLog(this, 'FlowLogWithKeyPrefix', {
  resourceType: ec2.FlowLogResourceType.fromVpc(vpc),
  destination: ec2.FlowLogDestination.toS3(bucket, 'prefix/')
});
```

*Amazon Data Firehose*

```ts
import * as firehose from 'aws-cdk-lib/aws-kinesisfirehose';

declare const vpc: ec2.Vpc;
declare const deliveryStream: firehose.IDeliveryStream;

vpc.addFlowLog('FlowLogsFirehose', {
  destination: ec2.FlowLogDestination.toFirehose(deliveryStream),
});
```

When the S3 destination is configured, AWS will automatically create an S3 bucket policy
that allows the service to write logs to the bucket. This makes it impossible to later update
that bucket policy. To have CDK create the bucket policy so that future updates can be made,
the `@aws-cdk/aws-s3:createDefaultLoggingPolicy` [feature flag](https://docs.aws.amazon.com/cdk/v2/guide/featureflags.html) can be used. This can be set
in the `cdk.json` file.

```json
{
  "context": {
    "@aws-cdk/aws-s3:createDefaultLoggingPolicy": true
  }
}
```

### User Data

User data enables you to run a script when your instances start up.  In order to configure these scripts you can add commands directly to the script
 or you can use the UserData's convenience functions to aid in the creation of your script.

A user data could be configured to run a script found in an asset through the following:

```ts
import { Asset } from 'aws-cdk-lib/aws-s3-assets';

declare const instance: ec2.Instance;

const asset = new Asset(this, 'Asset', {
  path: './configure.sh'
});

const localPath = instance.userData.addS3DownloadCommand({
  bucket:asset.bucket,
  bucketKey:asset.s3ObjectKey,
  region: 'us-east-1', // Optional
});
instance.userData.addExecuteFileCommand({
  filePath:localPath,
  arguments: '--verbose -y'
});
asset.grantRead(instance.role);
```

#### Persisting user data

By default, EC2 UserData is run once on only the first time that an instance is started. It is possible to make the
user data script run on every start of the instance.

When creating a Windows UserData you can use the `persist` option to set whether or not to add
`<persist>true</persist>` [to the user data script](https://docs.aws.amazon.com/AWSEC2/latest/WindowsGuide/ec2-windows-user-data.html#user-data-scripts). it can be used as follows:

```ts
const windowsUserData = ec2.UserData.forWindows({ persist: true });
```

For a Linux instance, this can be accomplished by using a Multipart user data to configure cloud-config as detailed
in: https://aws.amazon.com/premiumsupport/knowledge-center/execute-user-data-ec2/

#### Multipart user data

In addition, to above the `MultipartUserData` can be used to change instance startup behavior. Multipart user data are composed
from separate parts forming archive. The most common parts are scripts executed during instance set-up. However, there are other
kinds, too.

The advantage of multipart archive is in flexibility when it's needed to add additional parts or to use specialized parts to
fine tune instance startup. Some services (like AWS Batch) support only `MultipartUserData`.

The parts can be executed at different moment of instance start-up and can serve a different purpose. This is controlled by `contentType` property.
For common scripts, `text/x-shellscript; charset="utf-8"` can be used as content type.

In order to create archive the `MultipartUserData` has to be instantiated. Than, user can add parts to multipart archive using `addPart`. The `MultipartBody` contains methods supporting creation of body parts.

If the very custom part is required, it can be created using `MultipartBody.fromRawBody`, in this case full control over content type,
transfer encoding, and body properties is given to the user.

Below is an example for creating multipart user data with single body part responsible for installing `awscli` and configuring maximum size
of storage used by Docker containers:

Adapted (not in the official docs): removed two stray Japanese characters from the `echo` text in the `setupCommands.addCommands` command string, removed `sudo` (user data runs as root), added `-y` to `yum install` (user data runs non-interactively), and gave the `LaunchTemplate` the construct ID `'LaunchTemplate'` instead of `''`.

```ts
const bootHookConf = ec2.UserData.forLinux();
bootHookConf.addCommands('cloud-init-per once docker_options echo \'OPTIONS="${OPTIONS} --storage-opt dm.basesize=40G"\' >> /etc/sysconfig/docker');

const setupCommands = ec2.UserData.forLinux();
setupCommands.addCommands('yum install -y awscli && echo Packages installed > /var/tmp/setup');

const multipartUserData = new ec2.MultipartUserData();
// The docker has to be configured at early stage, so content type is overridden to boothook
multipartUserData.addPart(ec2.MultipartBody.fromUserData(bootHookConf, 'text/cloud-boothook; charset="us-ascii"'));
// Execute the rest of setup
multipartUserData.addPart(ec2.MultipartBody.fromUserData(setupCommands));

new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  userData: multipartUserData,
  blockDevices: [
    // Block device configuration rest
  ]
});
```

For more information see
[Specifying Multiple User Data Blocks Using a MIME Multi Part Archive](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/bootstrap_container_instance.html#multi-part_user_data)

##### Using add*Command on MultipartUserData

To use the `add*Command` methods, that are inherited from the `UserData` interface, on `MultipartUserData` you must add a part
to the `MultipartUserData` and designate it as the receiver for these methods. This is accomplished by using the `addUserDataPart()`
method on `MultipartUserData` with the `makeDefault` argument set to `true`:

```ts
const multipartUserData = new ec2.MultipartUserData();
const commandsUserData = ec2.UserData.forLinux();
multipartUserData.addUserDataPart(commandsUserData, ec2.MultipartBody.SHELL_SCRIPT, true);

// Adding commands to the multipartUserData adds them to commandsUserData, and vice-versa.
multipartUserData.addCommands('touch /root/multi.txt');
commandsUserData.addCommands('touch /root/userdata.txt');
```

When used on an EC2 instance, the above `multipartUserData` will create both `multi.txt` and `userdata.txt` in `/root`.

### Importing existing subnet

To import an existing Subnet, call `Subnet.fromSubnetAttributes()` or
`Subnet.fromSubnetId()`. Only if you supply the subnet's Availability Zone
and Route Table Ids when calling `Subnet.fromSubnetAttributes()` will you be
able to use the CDK features that use these values (such as selecting one
subnet per AZ).

Importing an existing subnet looks like this:

```ts
// Supply all properties
const subnet1 = ec2.Subnet.fromSubnetAttributes(this, 'SubnetFromAttributes', {
  subnetId: 's-1234',
  availabilityZone: 'pub-az-4465',
  routeTableId: 'rt-145'
});

// Supply only subnet id
const subnet2 = ec2.Subnet.fromSubnetId(this, 'SubnetFromId', 's-1234');
```

### Launch Templates

A Launch Template is a standardized template that contains the configuration information to launch an instance.
They can be used when launching instances on their own, through Amazon EC2 Auto Scaling, EC2 Fleet, and Spot Fleet.
Launch templates enable you to store launch parameters so that you do not have to specify them every time you launch
an instance. For information on Launch Templates please see the
[official documentation](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-launch-templates.html).

The following demonstrates how to create a launch template with an Amazon Machine Image, security group, and an instance profile.

```ts
declare const vpc: ec2.Vpc;

const role = new iam.Role(this, 'Role', {
  assumedBy: new iam.ServicePrincipal('ec2.amazonaws.com'),
});
const instanceProfile = new iam.InstanceProfile(this, 'InstanceProfile', {
  role,
});

const template = new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  launchTemplateName: 'MyTemplateV1',
  versionDescription: 'This is my v1 template',
  machineImage: ec2.MachineImage.latestAmazonLinux2023(),
  securityGroup: new ec2.SecurityGroup(this, 'LaunchTemplateSG', {
    vpc: vpc,
  }),
  instanceProfile,
});
```

And the following demonstrates how to enable metadata options support.

```ts
new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  httpEndpoint: true,
  httpProtocolIpv6: true,
  httpPutResponseHopLimit: 1,
  httpTokens: ec2.LaunchTemplateHttpTokens.REQUIRED,
  instanceMetadataTags: true,
});
```

And the following demonstrates how to add one or more security groups to launch template.

```ts
declare const vpc: ec2.Vpc;

const sg1 = new ec2.SecurityGroup(this, 'sg1', {
  vpc: vpc,
});
const sg2 = new ec2.SecurityGroup(this, 'sg2', {
  vpc: vpc,
});

const launchTemplate = new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  machineImage: ec2.MachineImage.latestAmazonLinux2023(),
  securityGroup: sg1,
});

launchTemplate.addSecurityGroup(sg2);
```

To use [AWS Systems Manager parameters instead of AMI IDs](https://docs.aws.amazon.com/autoscaling/ec2/userguide/using-systems-manager-parameters.html) in launch templates and resolve the AMI IDs at instance launch time:

```ts
const launchTemplate = new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  machineImage: ec2.MachineImage.resolveSsmParameterAtLaunch('parameterName'),
});
```

To specify the EBS Provisioned Rate for Volume Initialization for a snapshot-backed EBS volume in a launch template, use the `volumeInitializationRate` property. The snapshot can be specified explicitly with `BlockDeviceVolume.ebsFromSnapshot(...)` or inherited from the AMI block device mapping when overriding an existing AMI device such as the root volume.

```ts
const launchTemplate = new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  blockDevices: [
    {
      deviceName: 'deviceName',
      volume: ec2.BlockDeviceVolume.ebsFromSnapshot('snap-1234567890abcdef0', {
        volumeSize: 150,
        volumeInitializationRate: Size.mebibytes(200),
      }),
    },
  ],
});
```

#### CPU Options

Specify `cpuOptions` to configure the CPU options for the instances launched with the template.
This is useful, for example, to enable [nested virtualization](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-optimize-cpu.html)
or to customize the number of CPU cores and threads per core:

```ts
new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  machineImage: ec2.MachineImage.latestAmazonLinux2023(),
  cpuOptions: {
    coreCount: 4,
    threadsPerCore: 1,
    nestedVirtualization: true,
  },
});
```

#### Placement Group

Specify `placementGroup` to enable the placement group support:

```ts fixture=with-vpc
declare const instanceType: ec2.InstanceType;

const pg = new ec2.PlacementGroup(this, 'test-pg', {
  strategy: ec2.PlacementGroupStrategy.SPREAD,
});

new ec2.LaunchTemplate(this, 'LaunchTemplate', {
  instanceType,
  machineImage: ec2.MachineImage.latestAmazonLinux2023(),
  placementGroup: pg,
});
```

Please note this feature does not support Launch Configurations.

### Detailed Monitoring

The following demonstrates how to enable [Detailed Monitoring](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-cloudwatch-new.html) for an EC2 instance. Keep in mind that Detailed Monitoring results in [additional charges](https://aws.amazon.com/cloudwatch/pricing/).

```ts
declare const vpc: ec2.Vpc;
declare const instanceType: ec2.InstanceType;

new ec2.Instance(this, 'Instance1', {
  vpc,
  instanceType,
  machineImage: ec2.MachineImage.latestAmazonLinux2023(),
  detailedMonitoring: true,
});
```

### Connecting to your instances using SSM Session Manager

SSM Session Manager makes it possible to connect to your instances from the
AWS Console, without preparing SSH keys.

To do so, you need to:

- Use an image with [SSM agent](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent.html) installed
  and configured. [Many images come with SSM Agent
  preinstalled](https://docs.aws.amazon.com/systems-manager/latest/userguide/ami-preinstalled-agent.html), otherwise you
  may need to manually put instructions to [install SSM
  Agent](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-manual-agent-install.html) into your
  instance's UserData or use EC2 Init).
- Create the instance with `ssmSessionPermissions: true`.

If these conditions are met, you can connect to the instance from the EC2 Console. Example:

```ts
declare const vpc: ec2.Vpc;
declare const instanceType: ec2.InstanceType;

new ec2.Instance(this, 'Instance1', {
  vpc,
  instanceType,

  // Amazon Linux 2023 comes with SSM Agent by default
  machineImage: ec2.MachineImage.latestAmazonLinux2023(),

  // Turn on SSM
  ssmSessionPermissions: true,
});
```

### Managed Prefix Lists

Create and manage customer-managed prefix lists. If you don't specify anything in this construct, it will manage IPv4 addresses.

You can also create an empty Prefix List with only the maximum number of entries specified, as shown in the following code. If nothing is specified, maxEntries=1.

```ts
new ec2.PrefixList(this, 'EmptyPrefixList', {
  maxEntries: 100,
});
```

`maxEntries` can also be omitted as follows. In this case `maxEntries: 2`, will be set.

```ts
new ec2.PrefixList(this, 'PrefixList', {
  entries: [
    { cidr: '10.0.0.1/32' },
    { cidr: '10.0.0.2/32', description: 'sample1' },
  ],
});
```

To import AWS-managed prefix list, you can use `PrefixList.fromLookup()`.

``` ts
ec2.PrefixList.fromLookup(this, 'PrefixListFromName', {
  prefixListName: 'com.amazonaws.global.cloudfront.origin-facing',
});
```

For more information see [Work with customer-managed prefix lists](https://docs.aws.amazon.com/vpc/latest/userguide/working-with-managed-prefix-lists.html).

#### IAM instance profile

Use `instanceProfile` to apply specific IAM Instance Profile. Cannot be used with role

```ts
declare const instanceType: ec2.InstanceType;
declare const vpc: ec2.Vpc;

const role = new iam.Role(this, 'Role', {
  assumedBy: new iam.ServicePrincipal('ec2.amazonaws.com'),
});
const instanceProfile = new iam.InstanceProfile(this, 'InstanceProfile', {
  role,
});

new ec2.Instance(this, 'Instance', {
  vpc,
  instanceType,
  machineImage: ec2.MachineImage.latestAmazonLinux2023(),
  instanceProfile,
});
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 3 of 3 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_ec2-readme.html
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012, MD049); the wording is unchanged. Part 3 holds the source lines 2492-3054 (from "Enabling Termination Protection" to the end); the "Instances" heading of the source is repeated at the top of this part so that its subsections keep their parent.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnApplicationStatusCheck ↔ AWS::EC2::ApplicationStatusCheck, CfnCapacityManagerDataExport ↔ AWS::EC2::CapacityManagerDataExport, CfnCapacityReservation ↔ AWS::EC2::CapacityReservation, CfnCapacityReservationFleet ↔ AWS::EC2::CapacityReservationFleet, CfnCarrierGateway ↔ AWS::EC2::CarrierGateway, CfnClientVpnAuthorizationRule ↔ AWS::EC2::ClientVpnAuthorizationRule, CfnClientVpnEndpoint ↔ AWS::EC2::ClientVpnEndpoint, CfnClientVpnRoute ↔ AWS::EC2::ClientVpnRoute, CfnClientVpnTargetNetworkAssociation ↔ AWS::EC2::ClientVpnTargetNetworkAssociation, CfnCustomerGateway ↔ AWS::EC2::CustomerGateway, CfnDHCPOptions ↔ AWS::EC2::DHCPOptions, CfnEC2Fleet ↔ AWS::EC2::EC2Fleet, CfnEIP ↔ AWS::EC2::EIP, CfnEIPAssociation ↔ AWS::EC2::EIPAssociation, CfnEgressOnlyInternetGateway ↔ AWS::EC2::EgressOnlyInternetGateway, CfnEnclaveCertificateIamRoleAssociation ↔ AWS::EC2::EnclaveCertificateIamRoleAssociation, CfnFcaPolicy ↔ AWS::EC2::FcaPolicy, CfnFcaPolicyAssociation ↔ AWS::EC2::FcaPolicyAssociation, CfnFlowLog ↔ AWS::EC2::FlowLog, CfnFpgaImage ↔ AWS::EC2::FpgaImage, CfnGatewayRouteTableAssociation ↔ AWS::EC2::GatewayRouteTableAssociation, CfnHost ↔ AWS::EC2::Host, CfnIPAM ↔ AWS::EC2::IPAM, CfnIPAMAllocation ↔ AWS::EC2::IPAMAllocation, CfnIPAMPool ↔ AWS::EC2::IPAMPool, CfnIPAMPoolCidr ↔ AWS::EC2::IPAMPoolCidr, CfnIPAMPrefixListResolver ↔ AWS::EC2::IPAMPrefixListResolver, CfnIPAMPrefixListResolverTarget ↔ AWS::EC2::IPAMPrefixListResolverTarget, CfnIPAMResourceDiscovery ↔ AWS::EC2::IPAMResourceDiscovery, CfnIPAMResourceDiscoveryAssociation ↔ AWS::EC2::IPAMResourceDiscoveryAssociation, CfnIPAMScope ↔ AWS::EC2::IPAMScope, CfnIPv4Pool ↔ AWS::EC2::IPv4Pool, CfnInstance ↔ AWS::EC2::Instance, CfnInstanceConnectEndpoint ↔ AWS::EC2::InstanceConnectEndpoint, CfnInstanceEventWindow ↔ AWS::EC2::InstanceEventWindow, CfnInternetGateway ↔ AWS::EC2::InternetGateway, CfnIpPoolRouteTableAssociation ↔ AWS::EC2::IpPoolRouteTableAssociation, CfnIpamExternalResourceVerificationToken ↔ AWS::EC2::IpamExternalResourceVerificationToken, CfnIpamInternetRegistryAssociation ↔ AWS::EC2::IpamInternetRegistryAssociation, CfnKeyPair ↔ AWS::EC2::KeyPair, CfnLaunchTemplate ↔ AWS::EC2::LaunchTemplate, CfnLocalGatewayRoute ↔ AWS::EC2::LocalGatewayRoute, CfnLocalGatewayRouteTable ↔ AWS::EC2::LocalGatewayRouteTable, CfnLocalGatewayRouteTableVPCAssociation ↔ AWS::EC2::LocalGatewayRouteTableVPCAssociation, CfnLocalGatewayRouteTableVirtualInterfaceGroupAssociation ↔ AWS::EC2::LocalGatewayRouteTableVirtualInterfaceGroupAssociation, CfnLocalGatewayVirtualInterface ↔ AWS::EC2::LocalGatewayVirtualInterface, CfnLocalGatewayVirtualInterfaceGroup ↔ AWS::EC2::LocalGatewayVirtualInterfaceGroup, CfnNatGateway ↔ AWS::EC2::NatGateway, CfnNetworkAcl ↔ AWS::EC2::NetworkAcl, CfnNetworkAclEntry ↔ AWS::EC2::NetworkAclEntry, CfnNetworkInsightsAccessScope ↔ AWS::EC2::NetworkInsightsAccessScope, CfnNetworkInsightsAccessScopeAnalysis ↔ AWS::EC2::NetworkInsightsAccessScopeAnalysis, CfnNetworkInsightsAnalysis ↔ AWS::EC2::NetworkInsightsAnalysis, CfnNetworkInsightsPath ↔ AWS::EC2::NetworkInsightsPath, CfnNetworkInterface ↔ AWS::EC2::NetworkInterface, CfnNetworkInterfaceAttachment ↔ AWS::EC2::NetworkInterfaceAttachment, CfnNetworkInterfacePermission ↔ AWS::EC2::NetworkInterfacePermission, CfnNetworkPerformanceMetricSubscription ↔ AWS::EC2::NetworkPerformanceMetricSubscription, CfnPlacementGroup ↔ AWS::EC2::PlacementGroup, CfnPrefixList ↔ AWS::EC2::PrefixList, CfnRoute ↔ AWS::EC2::Route, CfnRouteServer ↔ AWS::EC2::RouteServer, CfnRouteServerAssociation ↔ AWS::EC2::RouteServerAssociation, CfnRouteServerEndpoint ↔ AWS::EC2::RouteServerEndpoint, CfnRouteServerPeer ↔ AWS::EC2::RouteServerPeer, CfnRouteServerPropagation ↔ AWS::EC2::RouteServerPropagation, CfnRouteTable ↔ AWS::EC2::RouteTable, CfnSecondaryNetwork ↔ AWS::EC2::SecondaryNetwork, CfnSecurityGroup ↔ AWS::EC2::SecurityGroup, CfnSecurityGroupEgress ↔ AWS::EC2::SecurityGroupEgress, CfnSecurityGroupIngress ↔ AWS::EC2::SecurityGroupIngress, CfnSecurityGroupVpcAssociation ↔ AWS::EC2::SecurityGroupVpcAssociation, CfnSnapshot ↔ AWS::EC2::Snapshot, CfnSnapshotBlockPublicAccess ↔ AWS::EC2::SnapshotBlockPublicAccess, CfnSpotFleet ↔ AWS::EC2::SpotFleet, CfnSqlHaStandbyDetectedInstance ↔ AWS::EC2::SqlHaStandbyDetectedInstance, CfnSubnet ↔ AWS::EC2::Subnet, CfnSubnetCidrBlock ↔ AWS::EC2::SubnetCidrBlock, CfnSubnetCidrReservation ↔ AWS::EC2::SubnetCidrReservation, CfnSubnetNetworkAclAssociation ↔ AWS::EC2::SubnetNetworkAclAssociation, CfnSubnetRouteTableAssociation ↔ AWS::EC2::SubnetRouteTableAssociation, CfnTrafficMirrorFilter ↔ AWS::EC2::TrafficMirrorFilter, CfnTrafficMirrorFilterRule ↔ AWS::EC2::TrafficMirrorFilterRule, CfnTrafficMirrorSession ↔ AWS::EC2::TrafficMirrorSession, CfnTrafficMirrorTarget ↔ AWS::EC2::TrafficMirrorTarget, CfnTransitGateway ↔ AWS::EC2::TransitGateway, CfnTransitGatewayAttachment ↔ AWS::EC2::TransitGatewayAttachment, CfnTransitGatewayAttachmentNatConfiguration ↔ AWS::EC2::TransitGatewayAttachmentNatConfiguration, CfnTransitGatewayConnect ↔ AWS::EC2::TransitGatewayConnect, CfnTransitGatewayConnectPeer ↔ AWS::EC2::TransitGatewayConnectPeer, CfnTransitGatewayMeteringPolicy ↔ AWS::EC2::TransitGatewayMeteringPolicy, CfnTransitGatewayMeteringPolicyEntry ↔ AWS::EC2::TransitGatewayMeteringPolicyEntry, CfnTransitGatewayMulticastDomain ↔ AWS::EC2::TransitGatewayMulticastDomain, CfnTransitGatewayMulticastDomainAssociation ↔ AWS::EC2::TransitGatewayMulticastDomainAssociation, CfnTransitGatewayMulticastGroupMember ↔ AWS::EC2::TransitGatewayMulticastGroupMember, CfnTransitGatewayMulticastGroupSource ↔ AWS::EC2::TransitGatewayMulticastGroupSource, CfnTransitGatewayNetworkFunctionAttachment ↔ AWS::EC2::TransitGatewayNetworkFunctionAttachment, CfnTransitGatewayPeeringAttachment ↔ AWS::EC2::TransitGatewayPeeringAttachment, CfnTransitGatewayPolicyTable ↔ AWS::EC2::TransitGatewayPolicyTable, CfnTransitGatewayPolicyTableAssociation ↔ AWS::EC2::TransitGatewayPolicyTableAssociation, CfnTransitGatewayPolicyTableEntry ↔ AWS::EC2::TransitGatewayPolicyTableEntry, CfnTransitGatewayRoute ↔ AWS::EC2::TransitGatewayRoute, CfnTransitGatewayRouteTable ↔ AWS::EC2::TransitGatewayRouteTable, CfnTransitGatewayRouteTableAssociation ↔ AWS::EC2::TransitGatewayRouteTableAssociation, CfnTransitGatewayRouteTablePropagation ↔ AWS::EC2::TransitGatewayRouteTablePropagation, CfnTransitGatewayVpcAttachment ↔ AWS::EC2::TransitGatewayVpcAttachment, CfnVPC ↔ AWS::EC2::VPC, CfnVPCBlockPublicAccessExclusion ↔ AWS::EC2::VPCBlockPublicAccessExclusion, CfnVPCBlockPublicAccessOptions ↔ AWS::EC2::VPCBlockPublicAccessOptions, CfnVPCCidrBlock ↔ AWS::EC2::VPCCidrBlock, CfnVPCDHCPOptionsAssociation ↔ AWS::EC2::VPCDHCPOptionsAssociation, CfnVPCEncryptionControl ↔ AWS::EC2::VPCEncryptionControl, CfnVPCEndpoint ↔ AWS::EC2::VPCEndpoint, CfnVPCEndpointConnectionNotification ↔ AWS::EC2::VPCEndpointConnectionNotification, CfnVPCEndpointService ↔ AWS::EC2::VPCEndpointService, CfnVPCEndpointServicePermissions ↔ AWS::EC2::VPCEndpointServicePermissions, CfnVPCGatewayAttachment ↔ AWS::EC2::VPCGatewayAttachment, CfnVPCPeeringConnection ↔ AWS::EC2::VPCPeeringConnection, CfnVPNConcentrator ↔ AWS::EC2::VPNConcentrator, CfnVPNConnection ↔ AWS::EC2::VPNConnection, CfnVPNConnectionRoute ↔ AWS::EC2::VPNConnectionRoute, CfnVPNGateway ↔ AWS::EC2::VPNGateway, CfnVPNGatewayRoutePropagation ↔ AWS::EC2::VPNGatewayRoutePropagation, CfnVerifiedAccessEndpoint ↔ AWS::EC2::VerifiedAccessEndpoint, CfnVerifiedAccessGroup ↔ AWS::EC2::VerifiedAccessGroup, CfnVerifiedAccessInstance ↔ AWS::EC2::VerifiedAccessInstance, CfnVerifiedAccessTrustProvider ↔ AWS::EC2::VerifiedAccessTrustProvider, CfnVolume ↔ AWS::EC2::Volume, CfnVolumeAttachment ↔ AWS::EC2::VolumeAttachment
- Adapted (not in the official docs): the source says "sudo yum install awscli" and has two stray Japanese characters after `Packages installed` in the same command string; the two stray characters after `Packages installed` are removed, `sudo` is dropped and `-y` is added because https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html (retrieved 2026-12-05) says "Scripts entered as user data are run as the root user, so do not use the **sudo** command in the script" and "because the script is not run interactively, you cannot include commands that require user feedback (such as **yum update** without the `-y` flag)", so that the command reads `yum install -y awscli && echo Packages installed > /var/tmp/setup`.
- Adapted (not in the official docs): the source says "new ec2.LaunchTemplate(this, '', {"; https://github.com/aws/constructs/blob/v10.5.0/src/construct.ts (tag v10.5.0, the `constructs` version required by aws-cdk-lib 2.278.0; checked 2026-12-05) throws "Only root constructs may have an empty ID" for a construct with a scope and an empty ID, so the Multipart User Data example uses the construct ID `'LaunchTemplate'` (the ID used by the other LaunchTemplate examples of this page).
- Corrected from the official docs: the source says "https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave.html#nitro-enclave-reqs"; that link text names the hibernation prerequisites but the URL is the Nitro Enclaves requirements page, and https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hibernating-prerequisites.html (checked 2026-12-05) is the EC2 hibernation prerequisites page, so the link points there.
- Distance: CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.
- Corrected from the official docs: the source says "`MultipartUserData.fromRawBody`"; https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-ec2/lib/user-data.ts (tag v2.278.0, checked 2026-12-05) defines `public static fromRawBody(opts: MultipartBodyOptions): MultipartBody` in `export abstract class MultipartBody`, so the text names `MultipartBody.fromRawBody`.
- Adapted (not in the official docs): the source says "vpc.addFlowLog('FlowLog', {" for all three Custom Formatting calls on the same VPC; construct IDs must be unique among the children of a scope, so the calls use `FlowLogCustom`, `FlowLogDefaultPlus` and `FlowLogNewField` (the three calls are alternatives to each other).

## Related

- [construct-library](./README.md)
- [Amazon EC2 Construct Library (part 1 of 3)](./aws-ec2-1.md)
- [Amazon EC2 Construct Library (part 2 of 3)](./aws-ec2-2.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

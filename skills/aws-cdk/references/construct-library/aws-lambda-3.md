---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html
---

# AWS Lambda Construct Library (part 3 of 3)

## Signature / Usage

### WebFunction

#### Endpoints

A WebFunction creates one endpoint. Its auth type is `defaultEndpointAuth`, and its other
settings (`endpointLocation`, `endpointName`, `rateLimit`, ...) go in `defaultEndpoint`. It is
available as `endpoint`, with the domain clients send requests to and grants for invoking it:

```ts
declare const fn: lambda.WebFunction;
declare const caller: iam.IGrantable;

new CfnOutput(this, 'Url', { value: `https://${fn.endpoint.domainName}` });
fn.endpoint.grants.invoke(caller);
```

Add more endpoints with `addEndpoint()`, for example to serve the same function under a
different auth type or endpoint type. Each endpoint has its own settings, auth type included,
and its own domain and grants, and serves the function's revision:

```ts
declare const fn: lambda.WebFunction;

const internal = fn.addEndpoint('Internal', {
  authType: lambda.WebFunctionAuthType.IAM_AUTH,
});
```

To reference an endpoint defined elsewhere, import it with its ARN, domain name, type and auth
type. The domain name is assigned by the service, so it cannot be derived from the ARN:

```ts
const endpoint = lambda.WebFunctionEndpoint.fromWebFunctionEndpointAttributes(this, 'Endpoint', {
  endpointArn: 'arn:aws:lambda:us-west-2:123456789012:web-function/my-function/endpoint/prod',
  domainName: 'abcd1234.lambda-web.us-west-2.on.aws',
  endpointType: lambda.WebFunctionEndpointType.HOME_REGION,
  authType: lambda.WebFunctionAuthType.IAM_AUTH,
});
```

#### Granting Access to Other Accounts and Services

`grants.invoke()` gives a role or user in the same account the permission in its own policy.
Any other grantee, such as another account or a service principal, gets a statement in the
WebFunction's resource-based policy instead. For example, to let a CloudFront distribution
with origin access control call an endpoint:

```ts
declare const fn: lambda.WebFunction;
declare const distributionArn: string;

fn.endpoint.grants.invoke(new iam.ServicePrincipal('cloudfront.amazonaws.com', {
  conditions: { ArnLike: { 'aws:SourceArn': distributionArn } },
}));
```

A web function has a single resource-based policy, so every statement for it, from any of its
endpoints or from `addToResourcePolicy()`, goes into one `AWS::Lambda::ResourcePolicy`. Do not
define another policy for the same function: a second `AWS::Lambda::ResourcePolicy` fails with
"already exists", and so does this one when the function already has a policy set outside
CloudFormation. To move from such a policy, or from a `CfnResourcePolicy` of your own, to
`grants.invoke()`, deploy twice: first remove the old policy, then add the grants. For the same
reason the policy of an imported WebFunction cannot be added to; CDK warns instead.

The policy is in the WebFunction's stack. If the distribution is in another stack, the
condition on its ARN makes the function's stack depend on the distribution's, while the
distribution reads the endpoint's domain name from the function's stack, so the two
reference each other. Define the distribution in the function's stack, or in another stack
condition the statement on `aws:SourceAccount` and an `ArnLike` on
`arn:<partition>:cloudfront::<account>:distribution/*` instead, which names no single
distribution.

An endpoint created with `new WebFunctionEndpoint()` in another stack from its function can
be granted on as well: the statement names it by the function's ARN and the endpoint name, so
that the function's stack does not depend on the endpoint's. Its `endpointName` must then be
a literal.

#### Multi-Region Deployment

Deploy globally with latency-based routing:

```ts
import * as s3 from 'aws-cdk-lib/aws-s3';

declare const codeBucket: s3.IBucket;

new lambda.WebFunction(this, 'GlobalApi', {
  code: lambda.WebFunctionCode.fromBucket(codeBucket, 'app.zip', 'version-id'),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
  defaultEndpoint: {
    endpointLocation: lambda.WebFunctionEndpointLocation.multiRegion(['us-east-1', 'eu-west-1', 'ap-northeast-1']),
  },
});
```

The stack's own region always serves traffic, so listing it has no effect, and at least one
other region is required. The list is treated as a set, so order and duplicates do not
matter. Adding or removing a region replaces the endpoint, which gives it a new `domainName`.

For a separate regional endpoint per region (instead of managed latency-based
routing), use `WebFunctionEndpointLocation.perRegion()`, which takes replica regions the
same way:

```ts
import * as s3 from 'aws-cdk-lib/aws-s3';

declare const codeBucket: s3.IBucket;

new lambda.WebFunction(this, 'PerRegionApi', {
  code: lambda.WebFunctionCode.fromBucket(codeBucket, 'app.zip', 'version-id'),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
  defaultEndpoint: {
    endpointLocation: lambda.WebFunctionEndpointLocation.perRegion(['us-east-1', 'us-west-2']),
  },
});
```

#### Changing an endpoint

An endpoint's `endpointName` and `endpointLocation`, its type and replica regions, are
create-only on the underlying endpoint resource. Changing either replaces the endpoint, and the
replacement gets a new `domainName`, so every client that uses the old hostname
breaks. Adding a replica region later therefore means a new URL; decide the
region set up front where you can. Changing `webFunctionName` replaces the whole
WebFunction, with the same effect.

CloudFormation cannot replace a resource that keeps the same name. When you leave
`endpointName` unset, the name is derived from `endpointLocation` (`prod` for a
home-Region endpoint), so changing it renames the endpoint too and the replacement goes
through. If you set `endpointName`, change it together with the location, or the
deployment fails. The same applies to a list of replica regions that is only known at
deployment, such as a `CfnParameter`, since its value cannot feed the name.

Renaming the construct id has the same effect as changing `webFunctionName`: the
generated name derives from the construct's path, so CloudFormation creates a new
WebFunction with a new URL and deletes the old one. With a fixed `webFunctionName` the
rename fails instead, because the old function still holds that name. Keep the construct
id stable once an endpoint is in use.

Changes to the revision (code, runtime, environment variables, `kmsKey`,
`timeout`, `role`, logging) create a new revision and repoint the existing
endpoint to it in place, and the auth type is updated in place. `domainName` does
not change in either case.

The new revision receives all traffic as soon as the endpoint is repointed, and the
previous revision is deleted when the deployment completes. Creating a revision does
not check that its code starts, so code that fails at startup still deploys
successfully and only fails once requests arrive.

#### Rolling back

The construct keeps one revision. Once a deployment completes, the previous revision
is deleted, and so is the code object it read, so there is no earlier revision left to
point the endpoint back at. How to go back depends on when:

- **During the deployment.** If any resource in the stack fails, CloudFormation rolls
  back: the endpoint returns to the previous revision, which is untouched, as is its code.
- **Shortly after it.** Deploy with CloudFormation
  [rollback triggers](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-rollback-triggers.html):
  a CloudWatch alarm and a monitoring period. CloudFormation keeps the previous revision
  until the monitoring period ends, so an alarm in that window rolls the stack back and
  returns traffic to it.
- **Later.** Deploy the previous code again, for example by reverting the change and
  running `cdk deploy`. This creates a new revision from that code rather than restoring
  the old one.

Repointing the endpoint outside CloudFormation, for example in the console, is not a
supported way back: the previous revision no longer exists, and the next deployment would
overwrite the change.

The construct does not model more than one live revision or weighted traffic between
revisions. `resourceRevision` and `endpoint.resource` are for overriding properties of the
resources the construct creates; they do not add revisions. To keep several revisions
addressable or split traffic between them, use the L1 constructs directly (see
[Escape Hatches](#escape-hatches)).

#### Environment Variables and Logging

```ts
import * as s3 from 'aws-cdk-lib/aws-s3';

declare const codeBucket: s3.IBucket;

new lambda.WebFunction(this, 'MyWebFunction', {
  code: lambda.WebFunctionCode.fromBucket(codeBucket, 'app.zip', 'version-id'),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
  environment: {
    TABLE_NAME: 'my-table',
  },
  applicationLogLevel: lambda.ApplicationLogLevel.INFO,
  systemLogLevel: lambda.SystemLogLevel.WARN,
});
```

Logs go to the log group passed in `logGroup`. Without one, the construct creates a log
group, named by CloudFormation and retained when the stack is deleted. The `logGroup`
attribute returns whichever is used, for example to output its name:

```ts
declare const fn: lambda.WebFunction;

new CfnOutput(this, 'LogGroupName', { value: fn.logGroup.logGroupRef.logGroupName });
```

By default the runtime executes `index.js` at the root of the deployment
package. Use `entryPoint` to point it at a different file (surfaced to the
runtime via the reserved `AWS_LAMBDA_NODEJS_ENTRYPOINT` environment variable):

```ts
import * as s3 from 'aws-cdk-lib/aws-s3';

declare const codeBucket: s3.IBucket;

new lambda.WebFunction(this, 'MyWebFunction', {
  code: lambda.WebFunctionCode.fromBucket(codeBucket, 'app.zip', 'version-id'),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
  entryPoint: 'src/server.js',
});
```

#### VPC Access with a Network Connector

A WebFunction reaches resources in a VPC through a `NetworkConnector`: a Lambda resource
that holds the network configuration and owns the network interfaces in your VPC. The
interfaces are provisioned when the connector is created, so creating or updating the
function does not wait on them.

```ts
import * as ec2 from 'aws-cdk-lib/aws-ec2';

declare const vpc: ec2.Vpc;
declare const code: lambda.WebFunctionCode;

const securityGroup = new ec2.SecurityGroup(this, 'EgressSecurityGroup', { vpc });

const connector = new lambda.NetworkConnector(this, 'Egress', {
  configuration: lambda.NetworkConnectorConfiguration.vpcEgress({
    computeType: lambda.NetworkConnectorComputeType.WEB_FUNCTION,
    vpc,
    vpcSubnets: { subnetType: ec2.SubnetType.PRIVATE_WITH_EGRESS },
    securityGroups: [securityGroup],
  }),
});

new lambda.WebFunction(this, 'MyWebFunction', {
  code,
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
  egressNetworkConnector: connector,
});
```

A connector serves one compute type, so a WebFunction needs one created for
`NetworkConnectorComputeType.WEB_FUNCTION`. The connector only initiates connections; the
security groups' outbound rules decide what the function can reach.

A function with a connector can only be served by home-Region endpoints: its default
endpoint, any endpoint added with `addEndpoint()` and any `WebFunctionEndpoint` for it must
use `WebFunctionEndpointLocation.homeRegion()`, and synthesis fails otherwise.

The Lambda service manages the network interfaces through the connector's `operatorRole`.
By default a role with the AWS managed policy `AWSLambdaNetworkConnectorOperatorPolicy` is
created. If you pass your own role, that policy is attached to it when the role is defined in
the same app; a role imported by ARN or name cannot be modified, so a warning is emitted and
it must already carry the policy or equivalent permissions.

Use a role dedicated to the connector. The service assumes it without presenting a source
account or ARN, so its trust policy cannot be conditioned, and whatever else uses the role
gains the permissions to manage network interfaces in the VPC. A function's execution role,
for example, already trusts `lambda.amazonaws.com`, so passing it as the operator role would
give that function's code those permissions.

##### Connector versions and how the function follows them

Every update to a connector produces a new, immutable version, and a WebFunction revision
pins to exactly one version. There are two ways to reference a connector, and they differ
in who decides when the function moves to a new version.

**A connector in the same stack** — as above — pins the revision to the connector's latest
version at deployment time. When you later update the connector, the same deployment
replaces the revision and shifts traffic to it, so the function moves to the new version
as part of that change, with CloudFormation's usual rollback if it fails. Nothing changes
outside of a deployment.

**A fixed version, imported by its ARN** — pins the function until you change the ARN in
your code. Updates to the connector do not touch the function.

```ts
declare const code: lambda.WebFunctionCode;

const connector = lambda.NetworkConnector.fromNetworkConnectorVersionArn(
  this, 'Egress', 'arn:aws:lambda:us-west-2:123456789012:network-connector:nc-0123abcd:3',
);

new lambda.WebFunction(this, 'MyWebFunction', {
  code,
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
  egressNetworkConnector: connector,
});
```

This is also the only way to use a connector that lives in another stack. A connector's
latest version ARN changes on every update, and CloudFormation does not let a stack change
an exported value while another stack imports it, so referencing a connector *defined* in
another stack is rejected at synthesis.

`NetworkConnector.fromNetworkConnectorArn()` imports a connector by its unqualified ARN,
which names the connector as a whole rather than a version. Use it for IAM policies; a
WebFunction cannot pin to it and refuses it.

##### Removing a subnet or security group

Earlier connector versions keep their network interfaces, and an update does not delete
them. A subnet or security group you remove from the connector is therefore still in use by
the previous version, and cannot be deleted in the same deployment.

#### Importing an Existing WebFunction

```ts
const imported = lambda.WebFunction.fromWebFunctionArn(
  this, 'Imported', 'arn:aws:lambda:us-west-2:123456789012:web-function/my-function',
);
```

#### Escape Hatches

The construct exposes its underlying L1 resources for advanced configuration:

```ts
import * as s3 from 'aws-cdk-lib/aws-s3';

declare const codeBucket: s3.IBucket;

const wf = new lambda.WebFunction(this, 'MyWebFunction', {
  code: lambda.WebFunctionCode.fromBucket(codeBucket, 'app.zip', 'version-id'),
  runtime: lambda.WebFunctionRuntime.NODEJS_24_X,
  defaultEndpointAuth: lambda.WebFunctionAuthType.IAM_AUTH,
});

wf.resource.addOverride('Properties.SomeField', 'value');
wf.resourceRevision.addOverride('Properties.SomeField', 'value');
wf.endpoint.resource.addOverride('Properties.SomeField', 'value');
```

For configurations the construct does not model, such as splitting traffic across multiple
revisions, use the L1 constructs (`CfnWebFunction`, `CfnWebFunctionRevision` and
`CfnWebFunctionEndpoint`) directly.

Metrics are not modeled yet. The endpoint publishes them in the `AWS/Lambda/Web` namespace with
the `FunctionName` and `EndpointName` dimensions; use `cloudwatch.Metric` to reference them.

### Mixins

Lambda provides [mixins](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib-readme.html#mixins) that can be applied to L1 and L2 constructs.

#### FunctionRuntimeConfig

Runs a function on a [customer-managed runtime](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html#customer-managed-runtimes) by setting its `RuntimeConfig`. The function's
runtime must be `custom`:

```ts
new lambda.Function(this, 'MyFunction', {
  runtime: new lambda.Runtime('custom', lambda.RuntimeFamily.OTHER),
  handler: 'index.handler',
  code: lambda.Code.fromAsset(path.join(__dirname, 'lambda-handler')),
}).with(new lambda.mixins.FunctionRuntimeConfig({
  runtimeArn: 'arn:aws:lambda:us-east-1:123456789012:runtime/my-python-runtime',
  runtimeAlias: 'stable',
}));

declare const role: iam.IRole;
new lambda.CfnFunction(this, 'MyCfnFunction', {
  runtime: 'custom',
  handler: 'index.handler',
  code: { s3Bucket: 'my-bucket', s3Key: 'function.zip' },
  role: role.roleArn,
}).with(new lambda.mixins.FunctionRuntimeConfig({
  runtimeArn: 'arn:aws:lambda:us-east-1:123456789012:runtime/my-python-runtime',
  runtimeAlias: 'stable',
}));
```

Applying the mixin:

- Sets `RuntimeConfig` on the function, replacing any existing `RuntimeConfig`.
- Fails synthesis if the function's runtime is not `custom`, or if the function is a container image function. The check
  runs at synthesis, so a runtime set after the mixin is applied is also checked. A runtime that is only known at
  deployment isn't checked.
- Applies to every function in the scope it is applied to, so apply it to the function rather than to a stack.
- Leaves the runtime's versions, architectures, and account access to be validated by the service at deployment.

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 3 of 3 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_lambda-readme.html
- Mechanical change: heading levels are shifted under the template sections; `*` list markers are written as `-` (MD004); consecutive blank lines outside code blocks are collapsed to one (MD012); part 3 holds the source lines 2516-2909; the "WebFunction" heading of the source is repeated at the top of this part so that the subsection keeps its parent; the in-page link to the customer-managed runtimes section is written with the absolute URL of the source page (MD051), because that section is in part 2; the wording is unchanged.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnAlias ↔ AWS::Lambda::Alias, CfnCapacityProvider ↔ AWS::Lambda::CapacityProvider, CfnCodeSigningConfig ↔ AWS::Lambda::CodeSigningConfig, CfnEventInvokeConfig ↔ AWS::Lambda::EventInvokeConfig, CfnEventSourceMapping ↔ AWS::Lambda::EventSourceMapping, CfnFunction ↔ AWS::Lambda::Function, CfnLayerVersion ↔ AWS::Lambda::LayerVersion, CfnLayerVersionPermission ↔ AWS::Lambda::LayerVersionPermission, CfnMicrovmImage ↔ AWS::Lambda::MicrovmImage, CfnNetworkConnector ↔ AWS::Lambda::NetworkConnector, CfnPermission ↔ AWS::Lambda::Permission, CfnResourcePolicy ↔ AWS::Lambda::ResourcePolicy, CfnRuntime ↔ AWS::Lambda::Runtime, CfnRuntimeAlias ↔ AWS::Lambda::RuntimeAlias, CfnRuntimeVersion ↔ AWS::Lambda::RuntimeVersion, CfnUrl ↔ AWS::Lambda::Url, CfnVersion ↔ AWS::Lambda::Version, CfnWebFunction ↔ AWS::Lambda::WebFunction, CfnWebFunctionEndpoint ↔ AWS::Lambda::WebFunctionEndpoint, CfnWebFunctionRevision ↔ AWS::Lambda::WebFunctionRevision
- Caution: the source states that `WebFunctionAuthType.APPLICATION_MANAGED` makes the endpoint public and that the handler code must validate every request; prefer an IAM-authenticated endpoint unless the handler does that validation.
- Caution: the account IDs and ARNs in the examples (for example `123456789012`, `111122223333`) are placeholders. Changing or removing an endpoint or network connector affects live resources; review the change set before deploying.
- Distance: Lambda functions are the aws-lambda skill; running code on Cloudflare Workers, Vercel or Google Cloud Run functions is the cloudflare-workers, vercel and gcp-run skills. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [AWS Lambda Construct Library (part 1 of 3)](./aws-lambda-1.md)
- [AWS Lambda Construct Library (part 2 of 3)](./aws-lambda-2.md)
- [Amazon Lambda Destinations Library](./aws-lambda-destinations.md)
- [AWS Lambda Event Sources](./aws-lambda-event-sources.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

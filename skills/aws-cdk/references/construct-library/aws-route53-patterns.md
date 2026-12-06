---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_route53_patterns-readme.html
---

# CDK Construct library for higher-level Route 53 Constructs

## Signature / Usage

This library provides higher-level Amazon Route 53 constructs which follow common
architectural patterns.

### HTTPS Redirect

If you want to speed up delivery of your web content, you can use Amazon CloudFront,
the AWS content delivery network (CDN). CloudFront can deliver your entire website
—including dynamic, static, streaming, and interactive content—by using a global
network of edge locations. Requests for your content are automatically routed to the
edge location that gives your users the lowest latency.

This construct allows creating a redirect from domainA to domainB using Amazon
CloudFront and Amazon S3. You can specify multiple domains to be redirected.
[Learn more](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/routing-to-cloudfront-distribution.html) about routing traffic to a CloudFront web distribution.

The `HttpsRedirect` constructs creates:

- Amazon CloudFront distribution - makes website available from data centres
  around the world
- Amazon S3 bucket - empty bucket used for website hosting redirect (`websiteRedirect`) capabilities.
- Amazon Route 53 A/AAAA Alias records - routes traffic to the CloudFront distribution
- AWS Certificate Manager certificate - SSL/TLS certificate used by
  CloudFront for your domain

⚠️ The stack/construct can be used in any region for configuring an HTTPS redirect.
The certificate created in Amazon Certificate Manager (ACM) will be in US East (N. Virginia)
region. If you use an existing certificate, the AWS region of the certificate
must be in US East (N. Virginia).

The following example creates an HTTPS redirect from `foo.example.com` to `bar.example.com`
As an existing certificate is not provided, one will be created in `us-east-1` by the CDK.

```ts
new patterns.HttpsRedirect(this, 'Redirect', {
  recordNames: ['foo.example.com'],
  targetDomain: 'bar.example.com',
  zone: route53.HostedZone.fromHostedZoneAttributes(this, 'HostedZone', {
    hostedZoneId: 'ID',
    zoneName: 'example.com',
  }),
});
```

To have `HttpsRedirect` use the `Certificate` construct as the default
created certificate instead of the deprecated `DnsValidatedCertificate`
construct, enable the `@aws-cdk/aws-route53-patterns:useCertificate`
feature flag. If you are creating the stack in a region other than `us-east-1`
you must also enable `crossRegionReferences` on the stack.

Adapted (not in the official docs): `HttpsRedirect` is created in `stack` (the stack with `crossRegionReferences` and a Region) instead of `this`.

```ts
declare const app: App;
const stack = new Stack(app, 'Stack', {
  crossRegionReferences: true,
  env: {
    region: 'us-east-2',
  },
});

new patterns.HttpsRedirect(stack, 'Redirect', {
  recordNames: ['foo.example.com'],
  targetDomain: 'bar.example.com',
  zone: route53.HostedZone.fromHostedZoneAttributes(this, 'HostedZone', {
    hostedZoneId: 'ID',
    zoneName: 'example.com',
  }),
});
```

It is safe to upgrade to `@aws-cdk/aws-route53-patterns:useCertificate` since
the new certificate will be created and updated on the CloudFront distribution
before the old certificate is deleted.

To have `HttpsRedirect` use the `Distribution` construct as the default
created CloudFront distribution instead of the deprecated `CloudFrontWebDistribution`
construct, enable the `@aws-cdk/aws-route53-patterns:useDistribution` [feature flag].

[feature flag]: https://docs.aws.amazon.com/cdk/latest/guide/featureflags.html

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_route53_patterns-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Corrected from the official docs: the source says "aws-route53-patters"; https://github.com/aws/aws-cdk/tree/v2.278.0/packages/aws-cdk-lib/aws-route53-patterns (retrieved 2026-12-06) shows the module and feature flag name `@aws-cdk/aws-route53-patterns:useCertificate`.
- Adapted from the official docs: in the `crossRegionReferences` example the source creates `HttpsRedirect` in `this` and leaves `stack` unused; the README fixture https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/rosetta/aws_route53_patterns/default.ts-fixture (retrieved 2026-12-06) makes `this` a separate `Stack` with no `env`, and `HttpsRedirect` uses `Stack.of(this)` to choose the certificate stack and requires a Region on it when `@aws-cdk/aws-route53-patterns:useCertificate` is enabled (https://github.com/aws/aws-cdk/blob/v2.278.0/packages/aws-cdk-lib/aws-route53-patterns/lib/website-redirect.ts, retrieved 2026-12-06), so the example passes `stack` as the scope. The `HostedZone.fromHostedZoneAttributes(this, ...)` import is kept verbatim (it creates no resource).
- Mechanical change: heading levels are shifted under the template sections; `*` list markers are written as `-` (MD004); consecutive blank lines outside code blocks are collapsed to one (MD012); the wording is unchanged.
- Distance: Google Cloud DNS is the gcp-networking skill (Cloud DNS). CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [AWS Identity and Access Management Construct Library](./aws-iam.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)

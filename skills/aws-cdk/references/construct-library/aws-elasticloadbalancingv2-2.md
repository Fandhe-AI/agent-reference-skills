---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_elasticloadbalancingv2-readme.html
---

# Amazon Elastic Load Balancing V2 Construct Library (part 2 of 2)

## Signature / Usage

### Configuring Mutual authentication with TLS in Application Load Balancer

You can configure Mutual authentication with TLS (mTLS) for Application Load Balancer.

To set mTLS, you must create an instance of `TrustStore` and set it to `ApplicationListener`.

For more information, see [Mutual authentication with TLS in Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/mutual-authentication.html)

```ts
import * as acm from 'aws-cdk-lib/aws-certificatemanager';

declare const certificate: acm.Certificate;
declare const lb: elbv2.ApplicationLoadBalancer;
declare const bucket: s3.Bucket;

const trustStore = new elbv2.TrustStore(this, 'Store', {
  bucket,
  key: 'rootCA_cert.pem',
});

lb.addListener('Listener', {
  port: 443,
  protocol: elbv2.ApplicationProtocol.HTTPS,
  certificates: [certificate],
  // mTLS settings
  mutualAuthentication: {
    advertiseTrustStoreCaNames: true,
    ignoreClientCertificateExpiry: false,
    mutualAuthenticationMode: elbv2.MutualAuthenticationMode.VERIFY,
    trustStore,
  },
  defaultAction: elbv2.ListenerAction.fixedResponse(200,
    { contentType: 'text/plain', messageBody: 'Success mTLS' }),
});
```

Optionally, you can create a certificate revocation list for a trust store by creating an instance of `TrustStoreRevocation`.

```ts
declare const trustStore: elbv2.TrustStore;
declare const bucket: s3.Bucket;

new elbv2.TrustStoreRevocation(this, 'Revocation', {
  trustStore,
  revocationContents: [
    {
      revocationType: elbv2.RevocationType.CRL,
      bucket,
      key: 'crl.pem',
    },
  ],
});
```

### Targets for AWS Elastic Load Balancing V2

This package contains targets for ELBv2. See the README of the `aws-cdk-lib/aws-elasticloadbalancingv2` library.

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_elasticloadbalancingv2-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_elasticloadbalancingv2_targets-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)): merged as "Targets for AWS Elastic Load Balancing V2"; the module README has no code of its own and only refers to this README (decision 2026-12-02).
- Part 2 of 2 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_elasticloadbalancingv2-readme.html
- Mechanical change: heading levels are shifted under the template sections; `*` list markers are written as `-` (MD004); consecutive blank lines outside code blocks are collapsed to one (MD012); part 2 holds the source lines 1230-1283; the README of the aws_elasticloadbalancingv2_targets module is merged as the last subsection (see the second Source line); the wording is unchanged.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnListener ↔ AWS::ElasticLoadBalancingV2::Listener, CfnListenerCertificate ↔ AWS::ElasticLoadBalancingV2::ListenerCertificate, CfnListenerRule ↔ AWS::ElasticLoadBalancingV2::ListenerRule, CfnLoadBalancer ↔ AWS::ElasticLoadBalancingV2::LoadBalancer, CfnTargetGroup ↔ AWS::ElasticLoadBalancingV2::TargetGroup, CfnTrustStore ↔ AWS::ElasticLoadBalancingV2::TrustStore, CfnTrustStoreRevocation ↔ AWS::ElasticLoadBalancingV2::TrustStoreRevocation
- Caution: the mutual TLS (TrustStore) examples read the CA certificates bundle from an S3 bucket; use a bucket you control, and treat the bucket and key names in the examples as placeholders.
- Distance: Google Cloud load balancing is the gcp-load-balancing skill. Lambda functions as targets are the aws-lambda skill; running code on Cloudflare Workers, Vercel or Google Cloud Run is the cloudflare-workers, vercel and gcp-run skills. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [Amazon Elastic Load Balancing V2 Construct Library (part 1 of 2)](./aws-elasticloadbalancingv2-1.md)
- [Actions for AWS Elastic Load Balancing V2](./aws-elasticloadbalancingv2-actions.md)

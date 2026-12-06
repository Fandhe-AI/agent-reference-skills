---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.lambda_layer_node_proxy_agent-readme.html
---

# AWS Lambda Layer with the NPM dependency proxy-agent

## Signature / Usage

This module exports a single class called `NodeProxyAgentLayer` which is a `lambda.Layer` that bundles the NPM dependency [`proxy-agent`](https://www.npmjs.com/package/proxy-agent).

> - proxy-agent Version: 5.0.0

Usage:

```ts
import { NodeProxyAgentLayer } from 'aws-cdk-lib/lambda-layer-node-proxy-agent';
import * as lambda from 'aws-cdk-lib/aws-lambda';

declare const fn: lambda.Function;
fn.addLayers(new NodeProxyAgentLayer(this, 'NodeProxyAgentLayer'));
```

[`proxy-agent`](https://www.npmjs.com/package/proxy-agent) will be installed under `/nodejs/node_modules`.

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.lambda_layer_node_proxy_agent-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Mechanical change: heading levels are shifted under the template sections; the wording is unchanged.
- Distance: Lambda functions are the aws-lambda skill; running code on Cloudflare Workers, Vercel or Google Cloud Run functions is the cloudflare-workers, vercel and gcp-run skills.

## Related

- [construct-library](./README.md)
- [AWS Lambda Construct Library (part 1 of 3)](./aws-lambda-1.md)

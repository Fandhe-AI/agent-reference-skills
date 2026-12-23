---
source: https://developers.cloudflare.com/workers/configuration/federated-credentials/aws/
---

# AWS federated credentials

Connect a Worker to AWS without storing IAM access keys. Cloudflare exchanges a short-lived OIDC token for a 15-minute AWS STS session, signs outbound requests with Signature Version 4 (SigV4), and keeps all credentials outside your Worker.

## Signature / Usage

Prerequisites: an AWS account with permission to create IAM OIDC identity providers and roles, your Cloudflare account ID (`<ACCOUNT_ID>`), and the deployed Worker ID (`<WORKER_ID>`). Deploy a new Worker once to get its ID ([oidc-identity.md](./oidc-identity.md)).

### 1. Configure IAM trust in AWS

Register Cloudflare's federated OIDC provider:

```sh
aws iam create-open-id-connect-provider \
  --url "https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated" \
  --client-id-list "sts.amazonaws.com"
```

Save a trust policy (`trust-policy.json`) restricted to the exact Worker subject and audience:

```json
{
	"Version": "2012-10-17",
	"Statement": [
		{
			"Effect": "Allow",
			"Principal": {
				"Federated": "arn:aws:iam::<AWS_ACCOUNT_ID>:oidc-provider/oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated"
			},
			"Action": "sts:AssumeRoleWithWebIdentity",
			"Condition": {
				"StringEquals": {
					"oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated:aud": "sts.amazonaws.com",
					"oidc.cloudflare.com/accounts/<ACCOUNT_ID>/federated:sub": "worker:<WORKER_ID>"
				},
				"Bool": {
					"sts:RoleAuthorizedByIdp": "true"
				}
			}
		}
	]
}
```

Create the role and copy the returned ARN:

```sh
aws iam create-role \
  --role-name orders-worker \
  --assume-role-policy-document file://trust-policy.json \
  --query 'Role.Arn' \
  --output text
```

Attach only the permissions the Worker needs (`permissions-policy.json`). The S3 examples use `s3:GetObject` to read an object. Grant `s3:PutObject` only if your Worker also uploads objects:

Adapted (not in the official docs): the official policy allows both `s3:GetObject` and `s3:PutObject`; this one allows only `s3:GetObject`. Add `s3:PutObject` to `Action` for a Worker that uploads.

```json
{
	"Version": "2012-10-17",
	"Statement": [
		{
			"Effect": "Allow",
			"Action": ["s3:GetObject"],
			"Resource": "arn:aws:s3:::orders-bucket/*"
		}
	]
}
```

```sh
aws iam put-role-policy \
  --role-name orders-worker \
  --policy-name orders-bucket-access \
  --policy-document file://permissions-policy.json
```

Keep the `/federated` issuer URL and an exact `StringEquals` match on `worker:<WORKER_ID>`. The `sts:RoleAuthorizedByIdp` condition lets AWS enforce that only the binding can use the role: AWS binding tokens name the role in the `https://aws.amazon.com/roles` claim, and tokens without it (such as tokens from an `oidc_tokens` binding) are refused even if the role also trusts the base account issuer by mistake.

### 2. Configure the binding

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "name": "orders-worker",
  "main": "src/index.ts",
  // Set this to today's date
  "compatibility_date": "2026-12-23",
  "federated_credentials": [
    {
      "binding": "ORDERS_AWS",
      "provider": "aws",
      "role_arn": "arn:aws:iam::123456789012:role/orders-worker",
      "region": "eu-west-1"
    }
  ]
}
```

### 3. Call AWS with `fetch()`

For services with HTTPS REST APIs (such as S3, SQS, SNS, and Lambda Function URLs), call `env.<BINDING>.fetch()` directly.

Snippet taken from https://developers.cloudflare.com/workers/configuration/federated-credentials/

```ts
export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const s3Response = await env.ORDERS_AWS.fetch(
			"https://orders-bucket.s3.eu-west-1.amazonaws.com/latest.json",
		);

		return Response.json({ s3Status: s3Response.status });
	},
} satisfies ExportedHandler<Env>;
```

Non-S3 services that accept a request body require an `X-Amz-Content-Sha256` header containing the lowercase hex SHA-256 hash of the body. The Amazon Bedrock Converse API example below requires `bedrock:InvokeModel` for the model you call, which the S3 policy above does not grant:

```ts
async function sha256Hex(body: string): Promise<string> {
	const digest = await crypto.subtle.digest(
		"SHA-256",
		new TextEncoder().encode(body),
	);
	return [...new Uint8Array(digest)]
		.map((b) => b.toString(16).padStart(2, "0"))
		.join("");
}

export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const body = JSON.stringify({
			messages: [
				{ role: "user", content: [{ text: "Summarize order status." }] },
			],
		});

		return env.ORDERS_AWS.fetch(
			"https://bedrock-runtime.eu-west-1.amazonaws.com/model/amazon.nova-micro-v1:0/converse",
			{
				method: "POST",
				headers: {
					"Content-Type": "application/json",
					"X-Amz-Content-Sha256": await sha256Hex(body),
				},
				body,
			},
		);
	},
} satisfies ExportedHandler<Env>;
```

### Use AWS SDK v3 with `handle()`

Pass placeholder credentials and spread the SDK request into a plain object (`{ ...req }`) so it can serialize across the binding RPC boundary. The binding discards the placeholder signature and re-signs with real STS credentials outside your Worker.

Install the AWS SDK client package:

```sh
npm i @aws-sdk/client-s3
```

Alias `@aws-sdk/xml-builder` to its CommonJS build, because the browser build used by Workers relies on `DOMParser`. In a Wrangler configuration file:

```jsonc
{
  "alias": {
    "@aws-sdk/xml-builder": "@aws-sdk/xml-builder/dist-cjs/index.js"
  }
}
```

With the Cloudflare CLI and Vite 8, add the alias in `vite.config.ts` and apply `resolve.mainFields` and `optimizeDeps` settings only to the Worker environment (`ssr` here):

```ts
import { cloudflare } from "@cloudflare/vite-plugin";
import { defineConfig } from "vite";

export default defineConfig({
	plugins: [cloudflare()],
	environments: {
		ssr: {
			resolve: { mainFields: ["browser", "module", "main"] },
			optimizeDeps: {
				rolldownOptions: { resolve: { aliasFields: [["browser"]] } },
			},
		},
	},
	resolve: {
		alias: {
			"@aws-sdk/xml-builder": "@aws-sdk/xml-builder/dist-cjs/index.js",
		},
	},
});
```

```ts
import { GetObjectCommand, S3Client } from "@aws-sdk/client-s3";

export default {
	async fetch(_request: Request, env: Env): Promise<Response> {
		const s3 = new S3Client({
			region: "eu-west-1",
			// Placeholder credentials required by the SDK; replaced by the binding.
			credentials: {
				accessKeyId: "binding",
				secretAccessKey: "binding",
			},
			requestChecksumCalculation: "WHEN_REQUIRED",
			requestHandler: {
				// Spread req into a plain object so it can serialize across RPC.
				handle: (req: AwsCredentialBindingRequest) =>
					env.ORDERS_AWS.handle({ ...req }),
			},
		});

		const output = await s3.send(
			new GetObjectCommand({
				Bucket: "orders-bucket",
				Key: "latest.json",
			}),
		);

		if (!output.Body) throw new Error("Missing object body");
		return new Response(await output.Body.transformToString(), {
			headers: { "Content-Type": "application/json" },
		});
	},
} satisfies ExportedHandler<Env>;
```

Set `region` to the bucket's region, which can differ from the STS `region` on the binding. The example reads the whole object into memory with `transformToString()`, so use a small file. For uploads, `requestChecksumCalculation: "WHEN_REQUIRED"` lets S3 use `UNSIGNED-PAYLOAD` instead of `aws-chunked` encoding.

## Options / Props

| Wrangler key | `cloudflare.config.ts` | Required | Description |
| --- | --- | --- | --- |
| `binding` | Property key under `worker.env` | Yes | Name of the binding on `env`. |
| `provider` | `provider` | Yes | Must be `"aws"`. |
| `role_arn` | `roleArn` | Yes | Full IAM role ARN (`arn:aws:iam::<12-digit-account-id>:role/<role-name>`). |
| `region` | `region` | Yes | AWS region for the STS exchange. If you use an opt-in AWS region, activate STS in that region. |
| `audience` | `audience` | No | Overrides the JWT `aud` claim. Defaults to `sts.amazonaws.com`. |

### Host rules and sessions

- Allowed hosts: HTTPS URLs under `*.amazonaws.com`, `*.api.aws`, and `*.on.aws`, excluding any `sts` or `sts-fips` host (including VPC endpoints), so Worker code cannot chain roles or mint raw credentials.
- WebSockets: `env.<BINDING>.fetch()` with an `Upgrade: websocket` header opens a WebSocket to services that authorize the handshake with SigV4. The binding sends `Upgrade` but leaves it out of the signature.
- Every STS session sets `RoleSessionName` to `worker-<WORKER_ID>` (up to 64 characters). Sessions last 15 minutes and refresh when fewer than five minutes remain.
- Before signing, the binding strips caller-supplied `Authorization`, `X-Amz-Date`, `X-Amz-Security-Token`, `Accept-Encoding`, hop-by-hop headers, and SigV4 presigned query parameters. URLs with custom ports or userinfo are rejected.

### Error codes

| Error code | Cause and resolution |
| --- | --- |
| `aws_assume_role_denied` | STS rejected `AssumeRoleWithWebIdentity` (`AccessDenied` or `IDPRejectedClaim`). The message includes the exact `iss`, `sub`, and `aud` claims to match in the trust policy. |
| `aws_identity_provider_invalid` | The Cloudflare federated OIDC issuer is not registered as an IAM OIDC identity provider in the account, or the configured audience is missing. |
| `aws_assume_role_failed` | STS rejected the request with another 4xx error. Inspect the included STS error code and request ID. |
| `aws_unavailable` | STS returned a 5xx response, throttled the request, or timed out, or the target service did not respond within the 60-minute response timeout. |
| `aws_host_not_allowed` | The URL is not HTTPS, includes a port or userinfo, targets a non-AWS domain, or targets an `sts` / `sts-fips` host. |
| `aws_service_unknown` | The signing service name cannot be determined from the hostname (for example, `*.api.aws` with raw `fetch()`). Use AWS SDK v3 with `handle()`. |
| `aws_payload_hash_required` | A raw `fetch()` to a non-S3 service included a body without `X-Amz-Content-Sha256`. Compute the SHA-256 hex digest or use `handle()`. |
| `aws_sigv4a_unsupported` | The request needs a multi-Region SigV4a signature (for example, an S3 Multi-Region Access Point). |
| `aws_s3express_session_unsupported` | An S3 Express One Zone `CreateSession` request. Create the S3 client with `disableS3ExpressSessionAuth: true` so the binding signs each request. |
| `aws_request_invalid` | The argument passed to `handle()` is not a valid plain AWS SDK v3 request object (`handle({ ...req })`). |

### Limitations

Not supported: presigned URLs, SigV4a, bidirectional HTTP/2 event streams, AWS China (`aws-cn`) and AWS GovCloud (`aws-us-gov`) partitions, custom domains outside AWS-owned hostnames, and role chaining via STS. For these, use an `oidc_tokens` binding inside a [custom provider gateway](./custom-provider-gateways.md) with a **separate** IAM OIDC provider and role trusting the base account issuer (`https://oidc.cloudflare.com/accounts/<ACCOUNT_ID>`). Keep any role used by `federated_credentials` trusting only `/federated`.

## Notes

- Public beta.
- The official page also has a `fetch()` example that uses the request path as the S3 key for GET and PUT; it is omitted here because, as the page itself warns, anyone who can reach such a Worker can read and write any object in the bucket. Authenticate callers and restrict keys before forwarding requests. That example streams S3 uploads with `UNSIGNED-PAYLOAD`.
- Adapted from the official docs: the example permissions policy is narrowed to `s3:GetObject` because the examples on this page only read objects.
- `s3:ListBucket` (on the bucket ARN, not the object ARN) is required only for ListObjectsV2.
- In the AWS console, add an OpenID Connect provider with the `/federated` URL and audience `sts.amazonaws.com`, then create a role with a custom trust policy. Older AWS CLI, Terraform, or CloudFormation versions may still ask for a thumbprint.
- IAM and S3 themselves are covered by the aws-iam and aws-s3 skills.
- Source: https://developers.cloudflare.com/workers/configuration/federated-credentials/aws/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [overview.md](./overview.md)
- [oidc-identity.md](./oidc-identity.md)
- [custom-provider-gateways.md](./custom-provider-gateways.md)

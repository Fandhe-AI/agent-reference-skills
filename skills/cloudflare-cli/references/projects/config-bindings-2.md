---
source: https://developers.cloudflare.com/cf/projects/config-explorer/
---

# Binding builder reference

## Signature / Usage

Binding builders are the methods of `bindings`, imported from `cf/config`. Each call creates one entry of `worker.env`, and the key is the binding name in Worker code.

Snippet taken from https://developers.cloudflare.com/cf/projects/cloudflare-config/

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };
type Job = {
	id: string;
	operation: "index" | "delete";
};

export default defineConfig({
	worker: {
		name: "example-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		env: {
			API_ORIGIN: bindings.text("https://api.example.com"),
			FEATURES: bindings.json({ search: true }),
			DATABASE: bindings.d1({ name: "application-db" }),
			JOBS: bindings.queue<Job>({ name: "application-jobs" }),
			API_KEY: bindings.secret(),
		},
	},
});
```

### Builders

| Builder | Signature | Description |
| --- | --- | --- |
| `agentMemory` | `agentMemory(options: AgentMemoryBindingOptions): AgentMemoryBinding` | A binding to an [Agent Memory](https://developers.cloudflare.com/agent-memory/api/workers-api/) namespace, which agents use to persist and recall memory. |
| `ai` | `ai<TAiModelList extends AiModelListType = AiModels>(options?: AiBindingOptions): TypedAiBinding<TAiModelList>` | A binding to [Workers AI](https://developers.cloudflare.com/workers-ai/configuration/bindings/). |
| `aiSearch` | `aiSearch(options: AiSearchBindingOptions): AiSearchBinding` | A binding to an [AI Search](https://developers.cloudflare.com/ai-search/api/search/workers-binding/) instance in the `"default"` namespace. |
| `aiSearchNamespace` | `aiSearchNamespace(options: AiSearchNamespaceBindingOptions): AiSearchNamespaceBinding` | A binding to an [AI Search namespace](https://developers.cloudflare.com/ai-search/api/namespaces/workers-binding/), which can create and manage the instances in it. |
| `analyticsEngineDataset` | `analyticsEngineDataset(options?: AnalyticsEngineDatasetBindingOptions): AnalyticsEngineDatasetBinding` | A binding to an [Analytics Engine](https://developers.cloudflare.com/analytics/analytics-engine/) dataset. |
| `artifacts` | `artifacts(options: ArtifactsBindingOptions): ArtifactsBinding` | A binding to an [Artifacts](https://developers.cloudflare.com/artifacts/api/workers-binding/) namespace, which provides Git-compatible file storage. |
| `assets` | `assets(): AssetsBinding` | A binding to the Worker's [static assets](https://developers.cloudflare.com/workers/static-assets/binding/). |
| `browser` | `browser(options?: BrowserBindingOptions): BrowserBinding` | A binding to a headless browser in [Browser Run](https://developers.cloudflare.com/browser-run/reference/browser-binding-api/). |
| `analyticsSql` | `analyticsSql(options?: AnalyticsSqlBindingOptions): AnalyticsSqlBinding` | A binding to [Analytics SQL](https://developers.cloudflare.com/workers/runtime-apis/bindings/analytics-sql/) for querying analytics datasets. |
| `d1` | `d1(options?: D1BindingOptions): D1Binding` | A binding to a [D1 database](https://developers.cloudflare.com/d1/worker-api/). |
| `dispatchNamespace` | `dispatchNamespace(options?: DispatchNamespaceBindingOptions): DispatchNamespaceBinding` | A binding to a [Workers for Platforms](https://developers.cloudflare.com/cloudflare-for-platforms/workers-for-platforms/configuration/dynamic-dispatch/) dispatch namespace. |
| `durableObject` | `durableObject<TWorker extends WorkerReference, TExportName extends DurableObjectExportName<TWorker>>(options: DurableObjectBindingOptions<TWorker, TExportName>): DurableObjectBinding<TWorker, NoInfer<TExportName>>` | A binding to a [Durable Object](https://developers.cloudflare.com/durable-objects/api/) class. |
| `federatedCredential` | `federatedCredential<TProvider extends FederatedCredentialProvider>(options: FederatedCredentialBindingOptions<TProvider>): FederatedCredentialBinding<TProvider>` | A binding that sends requests to a provider's API with credentials that the platform gets by exchanging the Worker's OIDC identity. `provider` picks the other options and the runtime type, such as `AwsCredentialBinding` for `"aws"`. |
| `flagship` | `flagship(options?: FlagshipBindingOptions): FlagshipBinding` | A binding to a [Flagship](https://developers.cloudflare.com/flagship/binding/) app for evaluating feature flags. |
| `realtimeKit` | `realtimeKit(options: RealtimeKitBindingOptions): RealtimeKitBinding$1` | A binding to a [RealtimeKit](https://developers.cloudflare.com/realtime/realtimekit/) app. |
| `hyperdrive` | `hyperdrive(options: HyperdriveBindingOptions): HyperdriveBinding` | A binding to a [Hyperdrive](https://developers.cloudflare.com/hyperdrive/) configuration. |
| `images` | `images(options?: ImagesBindingOptions): ImagesBinding$1` | A binding to [Cloudflare Images](https://developers.cloudflare.com/images/optimization/binding/). |
| `json` | `json<T extends Json>(value: T): JsonBinding<T>` | A JSON [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/). |
| `kv` | `kv<TKey extends string = string>(options?: KvBindingOptions): TypedKvBinding<TKey>` | A binding to a [Workers KV](https://developers.cloudflare.com/kv/api/) namespace. |
| `logfwdr` | `logfwdr(options: LogfwdrBindingOptions): LogfwdrBinding` | A binding that forwards logs to logfwdr. |
| `media` | `media(options?: MediaBindingOptions): MediaBinding$1` | A binding to [Media Transformations](https://developers.cloudflare.com/stream/transform-videos/bindings/). |
| `otlp` | `otlp(options?: OtlpBindingOptions): OtlpBinding` | Binding that sends OpenTelemetry (OTLP) traces from the Worker to Observability. |
| `mtlsCertificate` | `mtlsCertificate(options: MtlsCertificateBindingOptions): MtlsCertificateBinding` | A binding to an uploaded [mTLS certificate](https://developers.cloudflare.com/workers/runtime-apis/bindings/mtls/). |
| `pipeline` | `pipeline<TRecord extends PipelineRecord = PipelineRecord>(options: PipelineBindingOptions): TypedPipelineBinding<TRecord>` | A binding that writes to a [Pipelines stream](https://developers.cloudflare.com/basin-pipelines/streams/writing-to-streams/). |
| `k2` | `k2(options: K2BindingOptions): K2Binding` | A producer binding to a [K2](https://developers.cloudflare.com/k2/features/produce/#produce-from-a-worker) stream. |
| `oidcToken` | `oidcToken(options: OidcTokenBindingOptions): OidcTokenBinding$1` | A binding that issues short-lived OpenID Connect tokens for the Worker's identity. |
| `queue` | `queue<TBody = unknown>(options?: QueueBindingOptions): TypedQueueBinding<TBody>` | A producer binding to a [queue](https://developers.cloudflare.com/queues/configuration/javascript-apis/). |
| `r2` | `r2(options?: R2BindingOptions): R2Binding` | A binding to an [R2 bucket](https://developers.cloudflare.com/r2/api/workers/workers-api-reference/). |
| `rateLimit` | `rateLimit(options: RateLimitBindingOptions): RateLimitBinding` | A binding to a [rate limiter](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/). |
| `secret` | `secret(): SecretBinding` | A [secret](https://developers.cloudflare.com/workers/configuration/secrets/) that the Worker requires. Secret values are set outside the config. |
| `secretsStoreSecret` | `secretsStoreSecret(options: SecretsStoreSecretBindingOptions): SecretsStoreSecretBinding` | A binding to a [Secrets Store](https://developers.cloudflare.com/secrets-store/integrations/workers/) secret. |
| `sendEmail` | `sendEmail(options?: SendEmailBindingOptions): SendEmailBinding` | A binding for [sending email](https://developers.cloudflare.com/email-service/configuration/send-bindings/) from the Worker. |
| `stream` | `stream(options?: StreamBindingOptions): StreamBinding$1` | A binding to [Cloudflare Stream](https://developers.cloudflare.com/stream/manage-video-library/bindings/). |
| `text` | `text<T extends string>(value: T): TextBinding<T>` | A text [environment variable](https://developers.cloudflare.com/workers/configuration/environment-variables/). |
| `vectorize` | `vectorize(options: VectorizeBindingOptions): VectorizeBinding` | A binding to a [Vectorize](https://developers.cloudflare.com/vectorize/reference/client-api/) index. |
| `versionMetadata` | `versionMetadata(): VersionMetadataBinding` | A binding to the Worker version's [metadata](https://developers.cloudflare.com/workers/runtime-apis/bindings/version-metadata/). |
| `vpcNetwork` | `vpcNetwork(options: VpcNetworkBindingOptions): VpcNetworkBinding` | A binding to a [VPC network](https://developers.cloudflare.com/workers-vpc/configuration/vpc-networks/). |
| `vpcService` | `vpcService(options: VpcServiceBindingOptions): VpcServiceBinding` | A binding to a [VPC service](https://developers.cloudflare.com/workers-vpc/configuration/vpc-services/). |
| `worker` | `worker<TWorker extends WorkerReference, TExportName extends WorkerEntrypointExportName<TWorker> \| undefined = undefined>(options: WorkerBindingOptions<TWorker, TExportName>): WorkerBinding<TWorker, NoInfer<TExportName>>` | A binding to a [Worker](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/). |
| `workerLoader` | `workerLoader(): WorkerLoaderBinding` | A binding to a [Worker Loader](https://developers.cloudflare.com/workers/runtime-apis/bindings/worker-loader/). |
| `workflow` | `workflow<TWorker extends WorkerReference, TExportName extends WorkflowExportName<TWorker>>(options: WorkflowBindingOptions<TWorker, TExportName>): WorkflowBinding<TWorker, NoInfer<TExportName>>` | A binding to a [Workflow](https://developers.cloudflare.com/workflows/build/workers-api/). |

## Options / Props

### Builder options

Most builders accept `dev?: BindingDevOptions`, "Options that only apply during local development." `BindingDevOptions` has one property, `remote?: boolean`: whether the binding connects to the remote resource instead of a local simulation ([Remote bindings](https://developers.cloudflare.com/workers/local-development/#remote-bindings)). The option table lists `dev` only where the type or description differs. Builders that accept `dev`: `agentMemory`, `ai`, `aiSearch`, `aiSearchNamespace`, `analyticsEngineDataset`, `artifacts`, `browser`, `analyticsSql`, `d1`, `dispatchNamespace`, `flagship`, `realtimeKit`, `hyperdrive`, `images`, `kv`, `media`, `otlp`, `mtlsCertificate`, `pipeline`, `k2`, `oidcToken`, `queue`, `r2`, `sendEmail`, `stream`, `vectorize`, `vpcNetwork`, `vpcService`, `worker`, `federatedCredential`.

| Builder | Option | Description |
| --- | --- | --- |
| `agentMemory` | `namespace: string` (required) | The name of the namespace, which must exist when the Worker is deployed. |
| `aiSearch` | `name: string` (required) | The name of the instance, which must exist when the Worker is deployed. |
| `aiSearchNamespace` | `namespace: string` (required) | The name of the namespace, which must exist when the Worker is deployed. |
| `analyticsEngineDataset` | `name: string` (optional) | The name of the dataset to write to. |
| `artifacts` | `namespace: string` (required) | The name of the namespace. |
| `d1` | `id: string` (optional) | The ID of the database. |
| `d1` | `name: string` (optional) | The name of the database. |
| `d1` | `jurisdiction: string` (optional) | The jurisdiction that an automatically provisioned database is created in. |
| `dispatchNamespace` | `namespace: string` (optional) | The name of the dispatch namespace. |
| `dispatchNamespace` | `outbound: object` (optional) | The [outbound Worker](https://developers.cloudflare.com/cloudflare-for-platforms/workers-for-platforms/configuration/outbound-workers/) that handles outbound requests from Workers in the namespace. |
| `dispatchNamespace` | `outbound.worker: string` (required) | The name of the outbound Worker. |
| `dispatchNamespace` | `outbound.parameters: string[]` (optional) | The names of parameters that the dispatch Worker can send to the outbound Worker. |
| `durableObject` | `worker: TWorker` (required) | The name or definition of the Worker that exports the class. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead. |
| `durableObject` | `exportName: TExportName` (required) | The exported class name of the Durable Object. |
| `federatedCredential` | `provider: "aws" \| "gcp" \| "anthropic" \| "openai"` (required) | The provider whose credentials the binding uses, which picks its other options and runtime type. |
| `federatedCredential` | `audience: string` (optional) | The `aud` claim of the OIDC token the binding exchanges. Default: the provider's usual audience |
| `federatedCredential` | `dev: BindingDevOptions` (optional) | Options that only apply during local development. There's no local signer: with `remote: true`, the binding gets real credentials through a remote dev session of the deployed Worker, by exchanging a token with the subject `worker:<script tag>:dev`. |
| `federatedCredential` | `roleArn: string` (`aws`, required) | The IAM role to assume, such as `arn:aws:iam::123456789012:role/orders-worker`. |
| `federatedCredential` | `region: string` (`aws`, required) | The AWS region of the STS endpoint that the role is assumed in, such as `us-east-1`. |
| `federatedCredential` | `workloadIdentityProvider: string` (`gcp`, required) | The workload identity pool provider that trusts the Worker: `projects/<number>/locations/global/workloadIdentityPools/<pool>/providers/<provider>`. |
| `federatedCredential` | `serviceAccount: string` (`gcp` form 1, optional) | The service account to impersonate. Without it, requests use the federated token directly. |
| `federatedCredential` | `scopes: string[]` (`gcp` form 1, optional) | The OAuth scopes of the access token. Default: `["https://www.googleapis.com/auth/cloud-platform"]` |
| `federatedCredential` | `serviceAccount: string` (`gcp` form 2, required) | The service account that acts for `subject` through domain-wide delegation. |
| `federatedCredential` | `scopes: string[]` (`gcp` form 2, required) | The OAuth scopes a Workspace admin authorized for the service account. |
| `federatedCredential` | `subject: string` (`gcp` form 2, required) | The Google Workspace user to act as through domain-wide delegation. |
| `federatedCredential` | `serviceAccount: string` (`gcp` form 3, required) | The service account whose ID token the Cloud Run service gets. |
| `federatedCredential` | `targetUrl: string` (`gcp` form 3, required) | The private Cloud Run service URL to call, such as `https://orders-123456789012.us-central1.run.app`; the binding sends only to it. |
| `federatedCredential` | `organizationId: string` (`anthropic`, required) | The Anthropic organization's ID, a UUID. |
| `federatedCredential` | `federationRuleId: string` (`anthropic`, required) | The federation rule that trusts the Worker, `fdrl_…`. |
| `federatedCredential` | `serviceAccountId: string` (`anthropic`, optional) | The service account that the rule targets, `svac_…`. |
| `federatedCredential` | `workspaceId: string` (`anthropic`, optional) | The workspace to use, `wrkspc_…`; required when the rule covers several. |
| `federatedCredential` | `identityProviderId: string` (`openai`, required) | The OpenAI workload identity provider that trusts the Worker. |
| `federatedCredential` | `serviceAccountId: string` (`openai`, required) | The OpenAI service account to act as. |
| `flagship` | `id: string` (optional) | The ID of the Flagship app. |
| `realtimeKit` | `id: string` (required) | The ID of the RealtimeKit app. |
| `realtimeKit` | `dev: BindingDevOptions` (optional) | Options that only apply during local development. RealtimeKit has no local simulator, so set `remote` to `true` to use the remote app. |
| `hyperdrive` | `id: string` (required) | The ID of the Hyperdrive configuration. |
| `hyperdrive` | `dev: BindingDevOptions & object` (optional) | Options that only apply during local development. |
| `hyperdrive` | `dev.connectionString: string` (optional) | The database connection string used during local development. |
| `kv` | `id: string` (optional) | The ID of the KV namespace. |
| `logfwdr` | `destination: string` (required) | The destination to forward logs to. |
| `otlp` | `dev: BindingDevOptions` (optional) | OTLP has no local simulator. Set remote to true to send traces to Observability during development. |
| `mtlsCertificate` | `id: string` (required) | The ID of the uploaded certificate. |
| `pipeline` | `streamId: string` (required) | The ID of the stream to write to. |
| `k2` | `id: string` (required) | The ID of the stream to write to. |
| `k2` | `dev: BindingDevOptions` (optional) | Options that only apply during local development. The binding always uses the remote stream, so set `remote` to `true` to suppress the warning. `false` is not supported. |
| `oidcToken` | `audience: string` (required) | The audience (`aud` claim) of the tokens that the binding issues. It must be 1 to 2048 printable ASCII characters, with no whitespace. |
| `oidcToken` | `alg: "ES256" \| "RS256"` (optional) | The JWS algorithm that signs the tokens. Use `"RS256"` for verifiers that only accept RS256. Default: `"ES256"` |
| `oidcToken` | `dev: BindingDevOptions` (optional) | Options that only apply during local development. There's no local signer: with `remote: true`, the binding signs real tokens through a remote dev session of the deployed Worker, with the subject `worker:<script tag>:dev`. |
| `queue` | `name: string` (optional) | The name of the queue. |
| `queue` | `deliveryDelay: number` (optional) | The number of seconds to wait before delivering a message. |
| `r2` | `name: string` (optional) | The name of the bucket. |
| `r2` | `jurisdiction: string` (optional) | The jurisdiction that the bucket is in. |
| `r2` | `dev: BindingDevOptions & object` (optional) | Options that only apply during local development. |
| `r2` | `dev.experimentalS3Credentials: object` (optional) | Credentials for the local S3-compatible endpoint. This option is experimental. |
| `r2` | `dev.experimentalS3Credentials.accessKeyId: string` (required) | The access key ID. |
| `r2` | `dev.experimentalS3Credentials.secretAccessKey: string` (required) | The secret access key. |
| `rateLimit` | `namespace: string` (required) | The ID of the rate limiting namespace. |
| `rateLimit` | `simple: object` (required) | The rate limit to apply. |
| `rateLimit` | `simple.limit: number` (required) | The maximum number of requests allowed in the time period. |
| `rateLimit` | `simple.period: 10 \| 60` (required) | The length of the period, in seconds. |
| `rateLimit` | `scope: "global"` (optional) | `"global"` counts requests across all Cloudflare locations. When omitted, requests are counted per location. |
| `secretsStoreSecret` | `storeId: string` (required) | The ID of the Secrets Store. |
| `secretsStoreSecret` | `secretName: string` (required) | The name of the secret. |
| `sendEmail` | `destinationAddress: string` (optional) | The only verified address that the binding can send email to. |
| `sendEmail` | `allowedDestinationAddresses: string[]` (optional) | The only verified addresses that the binding can send email to. |
| `sendEmail` | `allowedSenderAddresses: string[]` (optional) | The only addresses that the binding can send email from. |
| `vectorize` | `name: string` (required) | The name of the index. |
| `vpcNetwork` | `tunnelId: string` (one of the two required) | The ID of the Cloudflare Tunnel to route traffic through. Mutually exclusive with `networkId`. |
| `vpcNetwork` | `networkId: string` (one of the two required) | The ID of the network to route traffic through. Mutually exclusive with `tunnelId`. |
| `vpcService` | `id: string` (required) | The ID of the VPC service. |
| `worker` | `worker: TWorker` (required) | The name or definition of the Worker to bind to. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead. |
| `worker` | `exportName: TExportName` (optional) | The name of the export to bind to. Defaults to the default export. |
| `worker` | `props: Record<string, unknown>` (optional) | Properties made available to the bound Worker as `ctx.props`. |
| `workflow` | `name: string` (required) | The name of the Workflow. |
| `workflow` | `worker: TWorker` (required) | The name or definition of the Worker that exports the Workflow. Pass the definition for typed bindings. For this Worker's own exports, use `ctx.exports` instead. |
| `workflow` | `exportName: TExportName` (required) | The exported class name of the Workflow. |

## Notes

- Source: https://developers.cloudflare.com/cf/projects/config-explorer/ (Generated from `@cloudflare/config` 1.3.1, retrieved 2026-12-23)
- Source: https://registry.npmjs.org/@cloudflare/config/-/config-1.3.1.tgz (`@cloudflare/config` 1.3.1, `dist/public-sxv8fecx.d.mts`, MIT) for nested option properties, for the `oidcToken` `alg` default (`"ES256"`), and for the `federatedCredential` options, which the explorer does not list.
- Mutually exclusive options: `sendEmail` takes at most one of `destinationAddress` and `allowedDestinationAddresses` (the published types also allow neither), and `vpcNetwork` takes exactly one of `tunnelId` and `networkId`.
- For `gcp` credentials, `workloadIdentityProvider` is combined with one of three forms: an optional service account with scopes, domain-wide delegation with `subject`, or a Cloud Run `targetUrl`.

## Related

- [Declare bindings](./config-bindings-1.md)
- [Configure the Worker](./config-worker.md)
- [Configuration types](./config-explorer.md)

# Adapters API Reference

Reference for the `NextAdapter` interface methods: `modifyConfig`, `getCapabilities`, and `onBuildComplete`.

## Signature / Usage

```typescript
async modifyConfig(
  config: NextConfigComplete,
  context: { phase: string; nextVersion: string; projectDir: string }
): Promise<NextConfigComplete>

getCapabilities(context: { config: NextConfigComplete }): NextAdapterCapabilities

async onBuildComplete(context: {
  routing: RoutingInfo
  outputs: AdapterOutputs
  projectDir: string
  repoRoot: string
  distDir: string
  config: NextConfigComplete
  nextVersion: string
  buildId: string
}): Promise<void>
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| config | NextConfigComplete | The complete Next.js configuration object (`modifyConfig`). |
| context.phase | string | Current build phase (`modifyConfig`). |
| context.nextVersion | string | Version of Next.js being used. |
| context.projectDir | string | Absolute path to the Next.js project directory (`modifyConfig`). |
| context.config (`getCapabilities`) | NextConfigComplete | The final Next.js configuration, with `modifyConfig` applied. |
| context.routing | object | Routing phases/metadata: `beforeMiddleware`, `middlewareMatchers` (middleware matcher definitions for this build, used to decide whether middleware is invoked for a request), `beforeFiles`, `afterFiles`, `dynamicRoutes`, `onMatch`, `fallback`, `shouldNormalizeNextData`, `rsc`. |
| context.outputs | AdapterOutputs | Build outputs organized by type. |
| context.projectDir | string | Absolute path to the Next.js project directory. |
| context.repoRoot | string | Absolute path to the detected repository root. |
| context.distDir | string | Absolute path to the build output directory. |
| context.config | NextConfigComplete | Final config with `modifyConfig` applied. |
| context.buildId | string | Unique identifier for the current build. |

## Notes

- `modifyConfig` runs for any CLI command that loads `next.config.js`.
- `getCapabilities` is optional and synchronous; it is called before Next.js creates the adapter outputs. It returns an object of optional capabilities; an omitted or `false` capability keeps the default output behavior.
  - `supportsHtmlLimitedBotPrerenders`: the target honors the configured `htmlLimitedBots` pattern when serving prerendered pages, so matching user agents receive complete metadata in the initial HTML `<head>`. Next.js then omits the user agent condition from `config.bypassFor` on prerender outputs.
  - `supportsPrerenderMethodBypass`: the target supports HTTP method conditions in prerender cache bypass rules. Next.js then replaces the Server Action header and multipart conditions in `config.bypassFor` with one `{ type: 'method', value: 'POST' }` condition.
- `onBuildComplete` runs once after the build process completes.

## Related

- [Creating an Adapter](./adapters-creating-an-adapter.md)
- [Output Types](./adapters-output-types.md)
- [Routing Information](./adapters-routing-information.md)

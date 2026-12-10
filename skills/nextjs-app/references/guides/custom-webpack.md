# Custom Webpack

Use the webpack installed in your application instead of the version bundled with Next.js when building with `--webpack`.

## Signature / Usage

```bash
npm install -D webpack@^5.98.0
npx next dev --custom-webpack
npx next build --custom-webpack
```

```yaml
# pnpm-workspace.yaml — pnpm with restricted hoisting
hoistPattern:
  - '*eslint*' # Example existing pattern; keep your own patterns.
  - webpack
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `--custom-webpack` | CLI flag (`next dev`, `next build`) | Resolves webpack from the application's own installation instead of the bundled copy; the official examples pass `--custom-webpack` alone |

## Notes

- Source: https://nextjs.org/docs/app/guides/custom-webpack (v16.5.1)
- By default, `--webpack` uses the webpack version bundled with Next.js. Run the development and production commands separately; `next dev` keeps running until stopped. Package-manager variants (pnpm, yarn, bun) follow the same pattern as the npm commands above.
- Use a custom webpack version at your own risk: Next.js does not validate the installed webpack version and compatibility with other versions is not guaranteed. The official examples use `^5.98.0`; the feature is tested with webpack 5.98.0 and 5.111.0.
- Run the install command from your application's directory. The custom version is available when Next.js evaluates `next.config.js`, so your webpack configuration and plugins can import it. If webpack is not installed in the application, `--custom-webpack` reports how to install it.
- pnpm with restricted hoisting: Next.js resolves webpack directly from your application even when pnpm does not hoist it, but custom webpack plugins or other workspace tooling may resolve webpack from their own package locations. If they cannot find it, add `webpack` to your existing `hoistPattern` in the workspace root's `pnpm-workspace.yaml`, keeping any patterns the project already uses. With pnpm's default `hoistPattern` (`['*']`) no setting is needed; if hoisting is disabled with `hoist: false`, enable it before using `hoistPattern`.
- Verified: the `next@16.5.1` package's `dist/cli/next-dev` and `next-build` contain the `--custom-webpack` option.

## Related

- [Development Environment](./local-development.md)
- [Package Bundling](./package-bundling.md)

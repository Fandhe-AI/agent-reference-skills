---
source: https://developers.cloudflare.com/workers/vite-plugin/vite-plus/
---

# Vite+ on Workers

Use Vite+ (Vite combined with formatting, linting, type checking and testing, via the `vp` command) with the Cloudflare Vite plugin for new Workers and supported Vite-based apps.

## Signature / Usage

To lint a Worker with Oxlint (Vite+ 1.7.0 or later), install `@cloudflare/oxlint-config` as a development dependency, extend the preset under `lint` in the root `vite.config.ts` (keeping existing plugins and settings), and run `vp lint` from the project root.

```ts
import preset from "@cloudflare/oxlint-config/vite-plus";
import { cloudflare } from "@cloudflare/vite-plugin";
import { defineConfig } from "vite-plus";

export default defineConfig({
	plugins: [cloudflare()],
	fmt: { useTabs: true },
	lint: {
		extends: [preset],
		env: preset.env,
		ignorePatterns: preset.ignorePatterns,
		overrides: [
			{
				files: ["cloudflare.config.ts"],
				rules: { "import/no-namespace": "off" },
			},
			{
				files: ["src/**/*.{js,ts}"],
				rules: {
					"no-console": ["error", { allow: ["log", "warn", "error"] }],
				},
			},
		],
	},
});
```

## Notes

- The plugin runs your Worker code in the Workers runtime during development; Vite+ provides the project toolchain through the `vp` command.
- New project: to create a standalone Worker with `cf init`, follow https://developers.cloudflare.com/cf/get-started/first-worker/ (the `cf` CLI itself is not covered by this skill). For a framework application, start with the framework guide and preserve framework-specific build steps when adopting Vite+.
- Existing project: follow the Vite+ migration guide (https://viteplus.dev/guide/migrate). If the project does not yet use the Cloudflare Vite plugin, follow the plugin setup guide (`get-started.md`). Keep your framework scripts and Cloudflare deployment command; adopting Vite+ does not require changing your Cloudflare configuration format.
- Oxlint catches floating promises, which the runtime can cancel after a Worker returns a response. If the project already has a linter, you can keep it and enable `no-floating-promises` instead. The example allows the Worker entrypoint namespace import only in `cloudflare.config.ts`, and `console.log` / `console.warn` / `console.error` for Workers Logs in `src/`.
- Use the generated Vite+ scripts for checks, formatting and tests alongside `cf dev`, `cf build` and `cf deploy`.
- Vite itself (config, build): see the vite skill; Vitest: see the vitest skill.
- Keep the Vite alias and Vitest override aligned with your Vite+ release, and use `defineConfig` from `vite-plus` in your Vite configuration.
- To run the project's `build` script, use `vp run build`; the `vp build` command runs Vite without additional steps from that script.
- Source: https://developers.cloudflare.com/workers/vite-plugin/vite-plus/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [overview.md](./overview.md)
- [get-started.md](./get-started.md)

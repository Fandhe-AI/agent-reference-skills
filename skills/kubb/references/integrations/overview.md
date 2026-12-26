# Integrations overview

## Signature / Usage

Every integration runs the same `kubb.config.ts` in a different place.

```mermaid
flowchart LR
  config[kubb.config.ts]:::core
  ai[AI assistants] --> cli
  config --> cli[kubb generate]
  config --> runner[kubb studio]
  config --> ci[CI build]
  config --> build[Build tools]
  config --> ts[openapi-import]
  runner --> studio[Kubb Studio]
  ci --> studio
```

### Pick an integration

- [Kubb Studio](https://kubb.studio/docs/runners/connect-a-project): Connect a local project and review generated files in the browser.
- [CI builds](https://kubb.studio/docs/builds/publish-from-ci): Publish an installable package per pull request from GitHub Actions, GitLab CI, or any CI.
- [Build tools](../helpers/unplugin.md): Generate when a Vite, webpack, Rollup, Rolldown, Rspack, esbuild, Farm, Nuxt, or Astro build starts.
- [openapi-import](./openapi-import.md): Import a `*.openapi.yaml` spec in TypeScript and type-check the plugin output, without generated files.
- [AI assistants](../ai/overview.md): Run Kubb from Claude Code, Cursor, or another assistant through the CLI or Kubb Studio.

## Notes

- Migration (5.20 → 5.40): The official overview became a page of only cards and diagrams, the three cards CI snapshots / GitHub Actions / GitLab CI were merged into "CI builds", and an AI assistants card was added. The "experimental" label for openapi-import is not in the 5.40.0 card text. The "Import a spec" section below and the import paths keep the 5.20.0 overview's wording (not in the 5.40.0 overview); for the latest, see the openapi-import page and the official build-tools pages. Not recorded individually in the changelog
- Migration (5.11 → 5.20): the 5.11.0 docs said bundler integrations apply fewer defaults than the CLI (no Markdown parser, no reporters, no `output.postGenerate`); the 5.20.0 docs state the opposite for defaults and `postGenerate` as above. The changelog records generating once per build in every bundler (5.9.0, #4266) and the `kubb generate` summary after a build (5.9.4, #4293), but not the defaults change itself.
- Source: https://kubb.dev/docs/5.x/integrations/overview (`docs/5.x/integrations/overview.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [studio.md](./studio.md)
- [ci.md](./ci.md)
- [github-actions.md](./github-actions.md)
- [gitlab.md](./gitlab.md)
- [openapi-import.md](./openapi-import.md)
- [unplugin.md](../helpers/unplugin.md)

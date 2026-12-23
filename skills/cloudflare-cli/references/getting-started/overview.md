---
source: https://developers.cloudflare.com/cf/
---

# Cloudflare CLI overview

## Signature / Usage

The Cloudflare CLI, `cf`, is one command-line interface for the public Cloudflare API and for Workers projects. Use it to manage zones, DNS, storage, and security settings, and to create, develop, and deploy Workers. Coding agents run the same commands you do.

Install `cf` globally:

```sh
npm install --global cf
```

## Options / Props

What `cf` provides:

| Feature | Description |
| --- | --- |
| Commands for the public API | More than 2,900 commands, most of them generated from the schemas that describe the Cloudflare API. |
| Typed project configuration | Workers projects use [`cloudflare.config.ts`](https://developers.cloudflare.com/cf/projects/cloudflare-config/), so editors and agents can autocomplete bindings and triggers. |
| Project commands | `cf dev`, `cf build`, and `cf deploy` run your framework's own command, the [Cloudflare Vite plugin](https://developers.cloudflare.com/workers/vite-plugin/), or Wrangler, depending on the project. Refer to [How cf runs your project](https://developers.cloudflare.com/cf/projects/#how-cf-runs-your-project). |
| Command search | `cf cli search` finds commands from a plain-language description of a task. |

## Notes

- Source: https://developers.cloudflare.com/cf/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- [Wrangler](https://developers.cloudflare.com/workers/wrangler/) is the CLI for Workers projects configured with `wrangler.jsonc` or `wrangler.toml`. `cf` covers the public Cloudflare API and uses `cloudflare.config.ts` for Workers projects. For Wrangler itself, see the cloudflare-wrangler skill.
- You can run `cf` resource commands alongside an existing Wrangler project without changing it. Before you run `cf dev`, `cf build`, or `cf deploy` in a Wrangler project, convert it with `cf migrate`.
- For help updating commands that read local files, refer to [Known issues](./known-issues.md).
- The official page also shows yarn and pnpm variants of the install command.

## Related

- [get-started.md](./get-started.md)
- [first-worker.md](./first-worker.md)
- [resources.md](./resources.md)
- [wrangler.md](../wrangler-migration/wrangler.md)

---
source: https://tanstack.com/start/latest/docs/framework/react/getting-started
---

# Create Project

Scaffold a new TanStack Start project via the official CLI, or start from an official example.

## TanStack CLI scaffold

```bash
npx @tanstack/cli@latest create
```

Prompts for package manager and optional additions (Tailwind CSS, ESLint).

## Clone an official example

```bash
npx gitpick TanStack/router/tree/main/examples/react/start-basic start-basic
cd start-basic
npm install
npm run dev
```

Available examples include Basic, Basic + Rsbuild, Basic + Auth, Counter variants, React Query / Clerk Auth / Convex / Supabase / WorkOS integrations, Material UI, and Trellaux (full-featured). Replace `start-basic` in the path with the desired example's directory name.

## Create an app for Railway

```bash
npx @tanstack/cli@latest create my-app --deployment railway
```

Adds Nitro and a production start script. Source: https://github.com/TanStack/router/blob/release-2026-12-23-1819/docs/start/framework/react/guide/hosting.md (tag `release-2026-12-23-1819`, fetched 2026-12-26)

## Next.js migration codemod (experimental, third-party)

> [!WARNING]
> `next-to-tanstack-start` is a third-party codemod published through Codemod. TanStack does not maintain it and has not validated its output. Apply it on a separate branch and keep the original Next.js app runnable for comparison.

Requires Node 22 or newer and a clean Git tree (Next.js 16 App Router apps). Start with the report, which does not change your source or install dependencies:

```sh
npx codemod@latest next-to-tanstack-start --param reportOnly=true
```

Apply the migration (asks before executing shell commands; coding agents should get the user's approval first):

```sh
npx codemod@latest next-to-tanstack-start
```

See [migrate-from-next-js.md](../references/getting-started/migrate-from-next-js.md) for what to check afterwards. Source: https://github.com/TanStack/router/blob/release-2026-12-23-1819/docs/start/framework/react/migrate-from-next-js.md (tag `release-2026-12-23-1819`, fetched 2026-12-26)

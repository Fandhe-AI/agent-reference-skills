# Installation

## Signature / Usage

To learn with a sample spec first, follow [Generate your first client](./quick-start.md).

### Prerequisites

- [Node.js](https://nodejs.org/) 22.22 or later.
- TypeScript 5 or later, including TypeScript 7, to type-check the generated code.

### Set up with the wizard

`kubb init` installs `kubb` and your chosen plugins, writes `kubb.config.ts`, adds a `generate` script if `package.json` has none, and runs Kubb once. It uses the package manager from `packageManager` or your lockfile, or npm.

```shell [pnpm]
pnpm dlx kubb init
```

```shell [npm]
npx kubb init
```

```shell [yarn]
yarn dlx kubb init
```

```shell [bun]
bunx kubb init
```

[`kubb init`](../commands/init.md) lists its flags, such as `--yes` and `--plugins`.

### Install by hand

#### Install Kubb and your plugins

Install `kubb` and one [plugin](https://kubb.dev/extensions/kind/plugins) per output:

```shell [pnpm]
pnpm add -D kubb @kubb/plugin-ts typescript
```

```shell [npm]
npm install -D kubb @kubb/plugin-ts typescript
```

```shell [yarn]
yarn add -D kubb @kubb/plugin-ts typescript
```

```shell [bun]
bun add -d kubb @kubb/plugin-ts typescript
```

#### Create the config

Write `kubb.config.ts` in the project root with your spec as `input`, an `output.path`, and your plugins, starting from [Pick a stack](../guides/recipes.md#pick-a-stack).

#### Generate

Run `npx kubb generate` or `pnpm exec kubb generate`. Kubb writes to `output.path`.

### Install runtime libraries

> [!IMPORTANT]
> Install the libraries your generated code imports, listed on each plugin page. `kubb init`, `kubb add`, and `kubb update` install those in a plugin's manifest, such as `axios`. Add the rest, such as `react`, by hand, or all of them after a manual install.

### Add plugins later

Manage [registry](https://kubb.dev/extensions) extensions once `kubb.config.ts` exists:

| Command                                                         | What it does                                                             |
| --------------------------------------------------------------- | ------------------------------------------------------------------------ |
| [`kubb add plugin-zod`](../commands/add.md)       | Installs the plugin at its pinned version and adds it to the config      |
| [`kubb update`](../commands/update.md)            | Moves extensions to pinned versions and summarizes changes. Run `kubb generate` afterward |
| [`kubb remove plugin-zod`](../commands/remove.md) | Removes and uninstalls the plugin                                        |

## Notes

- Migration (5.40 → 5.42): `kubb search` / `kubb list` were removed (5.41.7, #5030) and `kubb update` no longer regenerates (5.41.6, #5010).
- Migration (5.20 → 5.40): the official path moved from `how-to/installation` to `introduction/installation`. The description of `kubb init` adding the `generate` script, the addition of `kubb search` (5.34.0, #4912), and installation of `runtimeDependencies` (5.33.0, #4902) are reflected.
- Migration (5.11 → 5.20): the Node.js requirement is 22.22+ (was 22.12+); the 5.13.0 changelog records "Require Node.js 22.22+" for `@kubb/adapter-oas` (#4426). The 5.20.0 installation page no longer lists what the `kubb` package ships, while the 5.20.0 `kubb remove` page states that `@kubb/adapter-oas`, `@kubb/parser-ts`, `@kubb/parser-md` and `@kubb/plugin-barrel` ship with `kubb`.
- Corrected from the official docs: the installation page says `kubb update` regenerates. The changelog (5.41.6, #5010) and `packages/cli/src/runners/update/run.ts` show it does not.
- Source: https://kubb.dev/docs/5.x/introduction/installation (`docs/5.x/introduction/installation.md` of `kubb@5.43.0`, retrieved 2026-12-26)

## Related

- [introduction.md](./introduction.md)
- [quick-start.md](./quick-start.md)

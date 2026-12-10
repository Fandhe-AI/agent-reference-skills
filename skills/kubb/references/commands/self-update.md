# kubb self-update

`kubb self-update` updates the Kubb CLI to the latest npm version. It automatically uses the package manager that installed Kubb (`npm` / `pnpm` / `yarn` / `bun`).

## Signature / Usage

```shell
kubb self-update
```

```text
◇  Installed kubb v5.34.0 with pnpm in 4.2s
└  Updated Kubb v5.14.2 → v5.34.0
```

When a newer version exists, every command except `generate` and `self-update` ends with the following line on stderr.

```text
Update available: v5.14.2 → v5.34.0. Run kubb self-update to update.
```

For when the check runs, see Update check in Diagnostics (official `/docs/5.x/reference/diagnostics#update-check`).

## Options / Props

| Name | Default | Description |
| --- | --- | --- |
| `--dry-run` | `false` | Print the install command without running it |

### How Kubb finds the install

It reads the path of the running `kubb` and updates the same package (`kubb` or `@kubb/cli`).

| Installed with | What `self-update` runs |
| --- | --- |
| `npm install -g` | `npm i -g kubb@latest` |
| `pnpm add -g` | `pnpm add -g kubb@latest` |
| `yarn global add` | `yarn global add kubb@latest` |
| `bun add -g` | `bun add -g kubb@latest` |
| A project dependency | Installs `kubb@latest` with the project's package manager into the nearest `package.json` that lists `kubb` |
| Volta | Does nothing. Prints the `volta install kubb@latest` you should run |
| `npx` / `pnpm dlx` / `yarn dlx` / `bunx` | Does nothing. Prints the `npx kubb@latest` you should run |

For a project dependency, the package manager is read from the `packageManager` field or from the lockfile in that `package.json` or above (in a monorepo, the repository's). At a pnpm workspace root it adds `-w`, and at a Yarn 1 workspace root `-W`. After updating the project, run `kubb update` to update the extensions too.

### Exit codes

| Code | When |
| --- | --- |
| `0` | Updated, already up to date, or printed the command to run |
| `1` | npm is unreachable, the install failed, or a project install found no `package.json` that lists Kubb |
| `2` | An unknown flag |

## Notes

- Migration (5.20 → 5.40): `kubb self-update` has no introduction record in the changelog (5.21.0 to 5.34.0), and 5.20.0 had no matching page under `commands/`. The version that introduced it is not confirmed by the official docs.
- Source: https://kubb.dev/docs/5.x/reference/commands/self-update (kubb@5.40.0, docs/5.x/reference/commands/self-update.md, retrieved 2026-12-10)

## Related

- [update](./update.md)
- [init](./init.md)

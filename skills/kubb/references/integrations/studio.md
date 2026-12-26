# Kubb Studio

## Signature / Usage

Pair a local Kubb project with Kubb Studio, choose what Studio may read and write, review generated code in the browser, and keep a runner connected.

In [Kubb Studio](https://kubb.studio) you generate and review code in the browser. Kubb itself runs on a runner, a process on your machine or server. `kubb studio` needs Kubb 5.31.0 or later, and Studio refuses older runners.

Watch [Connect your local Kubb project to Kubb Studio](https://www.youtube.com/watch?v=xIOeUzN2c4E) on YouTube.

| Start with | Runs on | Use it for |
| --- | --- | --- |
| `kubb studio start` | Your machine | A local runner for your own project |
| [Docker image](https://kubb.studio/docs/runners/self-host-a-runner) | Your infrastructure | A self-hosted runner for your team. An owner or admin approves its pairing. |
| [Cloud Runner](https://kubb.studio/docs/runners/runner-types#types) | A container that Kubb hosts | A runner without a machine of your own, on Pro and Enterprise |
| Browser sandbox | Your browser | An account-free trial. The spec stays on your device. |
| `kubb studio build` | CI | A package per pull request: [CI builds](https://kubb.studio/docs/builds/publish-from-ci) |

The Docker image starts with no plugins. [Self-host a runner](https://kubb.studio/docs/runners/self-host-a-runner#pair) shows how to add them. For MCP clients such as Claude, see [Connect Claude to Kubb Studio](https://kubb.studio/docs/integrations/mcp).

### Connect your project

#### Start the runner

Run `kubb studio start` in the project folder. Add a flag for each [permission](#choose-permissions) you grant, or let the CLI ask you. Each folder pairs as its own runner.

```shell
npx kubb studio start --allow-read --allow-write
```

The CLI prints a pairing code and the address of the pairing page. The code expires after five minutes.

#### Enter the pairing code

Open the pairing page in a browser where you are signed in to Studio, and type the code. When you type the last character, the pairing request opens.

#### Review and approve

Check that the request names your project folder and your machine. Pick the [Studio project](https://kubb.studio/docs/projects/create-a-project) the runner joins, or keep default, then choose Approve. Deny refuses the request.

#### Open the editor

Studio opens the Runners page, where the runner shows as Connected. Choose Open editor, then Generate. [Generate in the editor](https://kubb.studio/docs/editor/generate) covers what comes next.

The connection runs in the background. `kubb studio list` shows it, and `kubb studio stop` ends it. To keep the connection in your terminal instead, use `kubb studio run`. See [Background connection](../commands/studio.md#background-connection) for worker states, logs, and restarts.

Outside an interactive terminal, such as in a script, the CLI does not ask for permissions. Pass a flag for each permission you need. The CLI cannot pair in CI. There, use [`kubb studio build`](https://kubb.studio/docs/builds/publish-from-ci) with a CI token.

### Review and save generated files

Connect with `--allow-read --allow-write` to view diffs and save files.

- Without `--allow-write`, Kubb stages files in a temporary folder and leaves your output unchanged.
- With `--allow-read`, Studio opens your existing output before you generate, and compares each generation with the previous one.
- The runner keeps recent generations in `node_modules/.cache/kubb`, within the [limits](../helpers/cli.md#environment-variables) you set.

### Build from Studio

A connected runner builds packages like `kubb studio build` in CI. [Build from Studio](https://kubb.studio/docs/builds/build-from-studio) shows each step. A build needs:

- `--allow-write`.
- `--allow-exec`, if the build must run the formatter, the linter, and `output.postGenerate`.
- `@kubb/build` at the same version as `kubb`. Install it in your project with `npm i -D @kubb/build`, or add it to the Docker image. Without it, the build fails with `Missing dependency: @kubb/build`.

You do not create a token for these builds. Studio gives the runner a CI token that works for this run only, and revokes it when the run ends.

### Keep packages in your own bucket

On the Pro and Enterprise plans, Studio can keep a project's build packages in your own S3-compatible bucket, such as Amazon S3, Cloudflare R2, DigitalOcean Spaces, or MinIO. Studio does not store your OpenAPI documents.

1. At your storage provider, create an access key that can only put, get, list, and delete objects in that bucket. If you keep packages in one folder, limit the key to that folder.
1. In Studio, open Settings › Organization › Integrations › S3 storage and choose Add bucket. The endpoint must use https and point to a public address. Studio writes, reads, lists, and deletes one small test file before it saves the bucket.
1. On the project, choose Edit, and under Package storage pick the bucket.

New builds go to that bucket. Studio stores the secret key encrypted and never shows it again.

## Options / Props

### Choose permissions

Every permission is off by default, so Studio sees only file paths, progress, and file hashes, and never a local spec. The CLI asks once for each permission you pass no flag for, and remembers your answers per project folder. [Permissions](https://kubb.studio/docs/runners/permissions) lists every flag, such as `--allow-config-edit`.

| Flag | Lets Studio |
| --- | --- |
| `--allow-read` | Read generated contents and diffs. |
| `--allow-read-input` | Read the input spec as Kubb parsed it. |
| `--allow-write` | Write to your output folder. |
| `--allow-exec` | Run the formatter, linter, and `output.postGenerate`. Needs `--allow-write`. |

## Notes

- The official page moved from kubb.dev to kubb.studio (#5040). This page follows the kubb.studio page, which has no version pin.
- Migration (5.20 → 5.40): Studio terminology changed from agent to runner (5.34.0, #4918) and from `snapshot` to `build` (`kubb studio build`, 5.38.0, #4952). `kubb studio login` / `logout` became `pair` / `unpair`, `connect` became `run` / `start`, and `status` became `list` (official pages from 5.34.0; the handling of the old names is not confirmed officially). `--allow-read-ast` was renamed to `--allow-read-input`, `--allow-install` to `--allow-add`, and `--allow-save-input` to `--allow-input-edit` (confirmed in `renamedStudioPermissions` of `@kubb/cli` 5.40.0; the old flags were later removed (#5010)). `--allow-file-refs` was removed in 5.29.0 and replaced by `security` (#4842). The minimum version for `kubb studio` rose from 5.11.6 to 5.30.1 (docs diff), and the current page requires 5.31.0. The Docker image changed from `kubblabs/kubb-agent` to `kubblabs/kubb-runner`
- Source: https://kubb.studio/docs/runners/connect-a-project (unversioned product docs, retrieved 2026-12-26)

## Related

- [overview.md](./overview.md)
- [ci.md](./ci.md)
- [permissions](../reference/permissions.md)

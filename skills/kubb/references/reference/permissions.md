# Permissions

[Kubb Studio](https://kubb.studio) が `kubb studio` を動かすマシン上でできることを個別に許可する仕組み。フラグがマシン単位で 1 つずつ付与する。runner は接続時に自分の permission を報告し自身で強制するため、Studio 側から有効にすることはできない。

## Signature / Usage

```shell
npx kubb studio start --allow-read --allow-write
```

- permission は既定でオフ。フラグで渡さなかったものは CLI がプロジェクトごとに 1 回尋ねる
- 対話端末の外では何も尋ねないため、実行に必要なフラグを渡す
- 各 permission は、その操作自体に必要な `kubb.config.ts` の変更を含む。`--allow-config-edit` は Studio エディターからの他のすべての config 編集（plugin オプションの変更、plugin の追加など）を含む
- どのファイル・ホストを spec が読めるかは `kubb.config.ts` の [security](./security.md) が決める

## Options / Props

### Flags

| Flag | Lets Studio |
|------|-------------|
| `--allow-read` | 生成ファイルの内容を読む |
| `--allow-read-input` | パース済みの input spec（Kubb AST）と、生成元の OpenAPI ドキュメントを読む |
| `--allow-write` | 生成ファイルをディスクに書く |
| `--allow-config-edit` | `kubb.config.ts` の plugin オプションを変更する |
| `--allow-add` | `kubb add` で extension と、それが列挙する runtime ライブラリを追加する（`kubb.config.ts` にも追加される） |
| `--allow-update` | `kubb update` で extension を更新し、それが列挙する runtime ライブラリをインストールする（config は変更しない） |
| `--allow-remove` | `kubb remove` で extension を削除する（`kubb.config.ts` からも削除される） |
| `--allow-input-edit` | `kubb studio push` または Studio エディターが送る input spec を保存し、`input` をそれに向ける |
| `--allow-exec` | formatter・linter・`output.postGenerate` を実行する |

### 各 permission が変えること

- `--allow-read` なしでも生成とファイルパスの報告は行われるが、Studio は内容を表示できない
- `--allow-read` では、接続時に `output.path` 内の既存ファイルを読み込むため、**Generate** の前に閲覧できる
- `--allow-config-edit` は plugin オプションを含む。Studio は `security` オプションをどの permission でも変更できない
- `--allow-input-edit` は Studio が送る input spec を保存し `input` をそれに向ける。貼り付けたドキュメントは `openapi.yaml`（JSON なら `openapi.json`、後続の config エントリは `openapi-<entry>`）に保存される。URL や git ファイルは、ホストが `localhost` のように public でない場合を除き、そのまま `input` に入る
- runner は直近の生成を `KUBB_RUNNER_MAX_GENERATIONS` の上限まで保持し、初回出力には別の予算を持つ。変更のない出力は再接続しても ID を保つ

## Notes

- Source: https://kubb.dev/docs/5.x/reference/permissions （kubb@5.40.0 の docs/5.x/reference/permissions.md、取得日 2026-12-10）
- 古いフラグ `--allow-install` / `--allow-save-input` / `--allow-read-ast` は動作し続け、CLI は新しいフラグ名を示す deprecation 警告を出す（公式記載）。`@kubb/cli` 5.40.0 の `dist/shared-*.js` の `renamedStudioPermissions` で確認: `allowInstall` → `allowAdd`、`allowSaveInput` → `allowInputEdit`、`allowReadAst` → `allowReadInput`。旧フラグは help に表示されず、旧名で保存済みの回答も有効
- Migration (5.20 → 5.40): 5.20 のページは `--allow-install` / `--allow-save-input` / `--allow-read-ast` を使っていた。新名は `--allow-add`（旧 `--allow-install`）、`--allow-input-edit`（旧 `--allow-save-input`）、`--allow-read-input`（旧 `--allow-read-ast`）。`--allow-update` / `--allow-remove` は名前が同じ。5.35 以降の改名は docs の changelog（v5.34.0 で終わる）に記載がなく、docs diff 5.20 → 5.40 と `@kubb/cli` の dist による。`--allow-file-refs` は 5.29.0 で削除され `security` オプションに置き換わった（#4842）
- Migration (5.20 → 5.40): Kubb Studio は agent を runner と呼ぶ。`Agent*` export は `Runner*` に、`KUBB_AGENT_MAX_GENERATIONS` は `KUBB_RUNNER_MAX_GENERATIONS` に改名された。アップグレードは環境変数を改名し、各プロジェクトで `kubb studio pair` をやり直す（#4918, 5.34.0）
- permission を後から外す: フラグは追加するだけで、`pair` は保存済みの permission をリセットする。外すには `kubb studio permissions` を実行し、動作中の接続を再起動する（古い permission を保持したままのため）。再起動は同じ `--url` と `--config` で、その permission の `--allow-*` フラグを付けずに行う（付けると再度付与される）
- hosted（managed）runner は、起動時に与えられた permission を保つ

## Related

- [security](./security.md)
- [configuration](./configuration.md)
- [studio (integrations)](../integrations/studio.md)

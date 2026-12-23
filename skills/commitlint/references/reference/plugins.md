# Plugins

> Source: https://commitlint.js.org/reference/plugins

commitlint のプラグインシステム。eslint のプラグイン実装に基づいている。

## プラグイン命名規則

- 標準形式: `commitlint-plugin-<plugin-name>`（例: `commitlint-plugin-jquery`）
- スコープ付き: `@<scope>/commitlint-plugin-<plugin-name>`（例: `@myorg/commitlint-plugin-custom`）

## ルールの実装

プラグインは `rules` オブジェクトをエクスポートし、ルール ID とルール関数のマッピングを公開する。ルール ID には命名要件はない。

```javascript
export default {
  rules: {
    "dollar-sign": (parsed, when, value = "$") => {
      const inHeader = (parsed.header ?? "").includes(value);
      const bodyLines = (parsed.body ?? "").split("\n").filter((line) => line.startsWith(value));
      const found = inHeader && bodyLines.length >= 2;
      const negated = when === "never";
      return [
        found !== negated,
        `${value} ${negated ? "must not" : "must"} be in the header and start at least two body lines`,
      ];
    },
  },
};
```

### ルール関数の引数

| 引数 | 説明 |
|------|------|
| `parsed` | パースされたコミット。パーサーの `headerCorrespondence` のフィールド（既定は `type` / `scope` / `subject`）と `header` / `body` / `footer` / `notes` / `references` / `mentions` / `merge` / `revert` / `raw`。`revert` は revert コミットで `header` と `hash` を持つオブジェクト。パーサーが見つけなかった部分は `null`、リストは空 |
| `when` | 設定の条件 `"always"` または `"never"`。有効なルールに条件が無いと commitlint が拒否するため常に設定される。`"never"` の意味（通常は逆の検査）はルール自身が決める |
| `value` | ルール設定の 3 番目の要素。未設定なら `undefined` |

### ルール関数の戻り値

```javascript
[
  boolean, // true = パス、false = 失敗
  string   // 失敗時のメッセージ（省略可。失敗時に無いと undefined と報告される）
]
```

`[valid, message]` またはその Promise を返す。`valid` が `false` のとき、設定のレベルとルール ID 付きで `message` を報告する。型 `RuleImplementation` / `RuleOutcome` は lint API（`../api/lint.md`）を参照。

## 設定でのプラグインルール参照

ルールはルール ID で参照する。commitlint はプラグイン名を ID に付加しない（v21.3.0 の docs で記述が訂正された）。

例: `commitlint-plugin-myplugin` に `dollar-sign` ルールがある場合:

```json
{
  "plugins": ["commitlint-plugin-myplugin"],
  "rules": {
    "dollar-sign": [2, "always", "$"]
  }
}
```

組み込みルールや他プラグインと同じ ID のルールはそのルールを置き換え、`plugins` リストで後ろのプラグインが優先される。衝突を避けるにはプラグインが接頭辞付きキー（例: `"myplugin/dollar-sign"`）でルールをエクスポートし、設定側でそのキーをそのまま使う。

## ピア依存関係

プラグインの `package.json` で `@commitlint/lint` をピア依存関係として宣言する必要がある:

```json
{
  "peerDependencies": {
    "@commitlint/lint": ">=7.6.0"
  }
}
```

## 公開時のキーワード

npm で公開する場合、`package.json` の `keywords` に以下を含めることが推奨される:

- `commitlint`
- `commitlintplugin`

## ローカルプラグイン

プラグインを公開せずにプロジェクト内でローカルに定義できる。複数のローカルプラグインを宣言できる（v21.3.0 で「1 つのみ」の制約が docs から削除。release note: `fix(load): keep every local plugin instead of only the last one`）。

```javascript
export default {
  rules: {
    "hello-world-rule": [2, "always"],
  },
  plugins: [
    {
      rules: {
        "hello-world-rule": ({ subject }) => {
          const HELLO_WORLD = "Hello World";
          return [
            (subject ?? "").includes(HELLO_WORLD),
            `Your subject should contain ${HELLO_WORLD} message`,
          ];
        },
      },
    },
  ],
};
```

### テスト

Adapted (not in the official docs): the leading "> " prompt marker is removed from both commands.

```bash
echo "feat: random subject" | commitlint # fails
echo "feat: Hello World" | commitlint # passes
```

### 別ファイルのローカルプラグイン

`plugins` の文字列要素は npm パッケージとして読み込まれるため、`"./plugins/my-plugin.js"` のようなパスは `Cannot find module 'commitlint-plugin-./plugins/my-plugin.js'` で失敗する。ファイルは import して渡す。

```javascript
// commitlint.config.js
import myPlugin from "./plugins/my-plugin.js";

export default {
  rules: {
    "hello-world-rule": [2, "always"],
  },
  plugins: [myPlugin],
};
```

```javascript
// plugins/my-plugin.js
export default {
  rules: {
    "hello-world-rule": ({ subject }) => {
      const HELLO_WORLD = "Hello World";
      return [
        (subject ?? "").includes(HELLO_WORLD),
        `Your subject should contain ${HELLO_WORLD} message`,
      ];
    },
  },
};
```

複数ファイルの場合は各々 import して `plugins: [first, second]` に並べる。

### JSON / YAML 設定でのローカルプラグイン

JSON / YAML は関数を持てない。ローカルプラグインを JavaScript ファイルからエクスポートし、そのファイルを `extends` に追加する。

```javascript
// local-plugins.js
import myPlugin from "./plugins/my-plugin.js";

export default { plugins: [myPlugin] };
```

```json
{
  "extends": ["./local-plugins.js"],
  "rules": { "hello-world-rule": [2, "always"] }
}
```

## Notes

- Source: https://commitlint.js.org/reference/plugins (docs of v21.3.0, retrieved 2026-12-24)
- Corrected upstream in v21.3.0: the docs previously said rules are referenced as `pluginname/rulename` and that only one local plugin can be declared. v21.3.0 docs say the rule ID is used as-is and several local plugins work.
- Type shapes (`PluginRecords`, `Rule` returning `Readonly<[boolean, string?]>`) were checked against `@commitlint/types/src/load.ts` and `rules.ts` at tag v21.3.0.
- Adapted in the test example: docs/reference/plugins.md prefixes both commands with `> `. Pasted into a shell, `>` is a redirection that writes a file named `echo` and runs the quoted subject as a command, so nothing reaches commitlint.

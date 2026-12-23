# Examples

> Source: https://commitlint.js.org/reference/examples

commitlint の一般的な設定例集。

## 例 1: Issue / チケット番号の検証

コミットメッセージにチケット番号（例: `PROJ-123`）の参照を必須にする。

### package.json での設定

```json
{
  "commitlint": {
    "rules": {
      "references-empty": [2, "never"]
    },
    "parserPreset": {
      "parserOpts": {
        "issuePrefixes": ["PROJ-"]
      }
    }
  }
}
```

`parserOpts.issuePrefixes` でチケット番号のプレフィックスパターンを指定する。`references-empty` を `[2, "never"]` に設定することで、references が空でないことを error レベルで強制する。

### 結果

```bash
# 成功
echo "feat: add login PROJ-123" | commitlint

# 失敗（チケット番号なし）
echo "feat: add login" | commitlint
# => references may not be empty
```

## 例 2: VS Code での絵文字配置の調整

### 問題

一部のターミナルでは Unicode 絵文字の幅計算が正しく行われず、絵文字の後にスペースが欠落してテキストの配置がずれることがある。

### 解決策

絵文字の後にトレーリングスペースを追加する。

```typescript
import { type UserConfig } from "@commitlint/types";

export default {
  extends: ["@commitlint/config-conventional"],
  prompt: {
    questions: {
      type: {
        enum: {
          build: { emoji: "🛠️ " },
          chore: { emoji: "♻️ " },
          ci: { emoji: "⚙️ " },
          revert: { emoji: "🗑️ " },
        },
      },
    },
  },
} satisfies UserConfig;
```

絵文字文字列の末尾にスペースを追加することで、プロンプトインターフェースでの配置の問題を修正する。

## 例 3: コミットメッセージに絵文字を含める

実際のコミットメッセージに絵文字を含め、かつ commitlint の検証をパスさせるための設定。`emojiInHeader: true` を使用し、カスタムパーサープリセットで絵文字プレフィックス付きの header を検証する。

### 完全な設定 (commitlint.config.ts)

Adapted (not in the official docs): `headerWithEmoji` is replaced with `emojiInHeader`, the option that v21.3.0 reads. `\uFE0F?` is added after the emoji group in both header patterns so that emojis followed by the variation selector U+FE0F match.

```typescript
import type { ParserPreset, UserConfig } from "@commitlint/types";
import config from "@commitlint/config-conventional";
import createPreset from "conventional-changelog-conventionalcommits";
import { merge } from "lodash-es";

// A helper function to create the custom emoji parser preset.
async function createEmojiParser(): Promise<ParserPreset> {
  // Generates the regex from the emojis defined in the conventional config.
  const emojiRegexPart = Object.values(config.prompt.questions.type.enum)
    .map((value) => value.emoji.trim())
    .join("|");

  const parserOpts = {
    // This regular expression validates commit headers with an emoji.
    breakingHeaderPattern: new RegExp(`^(?:${emojiRegexPart})\\uFE0F?\\s+(\\w*)(?:\\((.*)\\))?!:\\s+(.*)$`),
    headerPattern: new RegExp(`^(?:${emojiRegexPart})\\uFE0F?\\s+(\\w*)(?:\\((.*)\\))?!?:\\s+(.*)$`),
  };

  const emojiParser = merge({}, await createPreset(), {
    conventionalChangelog: { parserOpts },
    parserOpts,
    recommendedBumpOpts: { parserOpts },
  });

  return emojiParser;
}

const emojiParser = await createEmojiParser();

export default {
  extends: ["@commitlint/config-conventional"],
  parserPreset: emojiParser,
  prompt: {
    questions: {
      type: {
        enum: {
          // Customize emojis and add the extra space for better alignment.
          build: { emoji: "🛠️ " },
          chore: { emoji: "♻️ " },
          ci: { emoji: "⚙️ " },
          revert: { emoji: "🗑️ " },
        },
        // This setting includes the emoji in the final commit header.
        emojiInHeader: true,
      },
    },
  },
} satisfies UserConfig;
```

### 仕組み

1. `@commitlint/config-conventional` の `prompt.questions.type.enum` から全絵文字を取得
2. 絵文字を正規表現パターンに変換し、カスタム `headerPattern` と `breakingHeaderPattern` を生成
3. `conventional-changelog-conventionalcommits` プリセットとマージしてカスタムパーサーを作成
4. `emojiInHeader: true` により、`@commitlint/cz-commitlint` がコミットメッセージに絵文字を挿入

### 出力例

```
⚙️ ci(scope): short

🛠 build(scope): short

🐛 fix(scope): short

✨ feat(scope): short
```

## Notes

- Source: https://commitlint.js.org/reference/examples (docs of v21.3.0, retrieved 2026-12-24)
- Source inconsistency: `docs/reference/examples.md` at tag v21.3.0 sets `headerWithEmoji`, which the implementation does not read. The option is `emojiInHeader` (`@commitlint/types/src/prompt.ts`, `@commitlint/cz-commitlint/src/services/getRuleQuestionConfig.ts`).
- Adapted in example 3: the regular expression is built from the `config-conventional` emojis, where 🛠 and 🗑 have no variation selector (U+FE0F), while the overridden `build` / `revert` values include it. Without `\uFE0F?`, `🛠️ build(scope): short` and `🗑️ revert(scope): short` fail with `type-empty` and `subject-empty` (checked with `@commitlint/cli` 21.3.0).

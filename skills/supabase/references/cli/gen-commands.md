# Supabase CLI: 型生成コマンド

## Signature / Usage

```bash
supabase gen types [<language>] [flags]
```

詳細は以下の節に記載する。

## supabase gen types typescript

データベーススキーマから TypeScript の型定義ファイルを生成する。

```bash
supabase gen types typescript
```

### フラグ

| フラグ | 説明 |
|-------|------|
| `--remote` | リモート（リンク済みプロジェクト）から型生成（CLI v3）。`--remote=<ref>` で別プロジェクト、`--remote=<url>` で DB URL を指定 |
| `--schema <schemas>` | 対象スキーマ（カンマ区切り。デフォルト: `public`）。名前を指定したスキーマが出力に無いと v3.2.0 以降は stderr に警告する |
| `--lang <lang>` | 出力言語（`typescript` / `go` / `python` / `swift` / `dart` / `csharp` / `json`、既定 `typescript`）。位置引数 `<language>` でも指定できる |
| `--csharp-namespace <name>` | C# 型の namespace。既定はカレントの唯一の `.csproj` の `<RootNamespace>.Database`（`.csproj` が無い、または複数ある場合は指定が必要）。C# の生成には `Supabase` 8.17.0 以降と、同じ版の `Supabase.Typegen`（`dotnet tool install`）が要る |
| `--query-timeout <duration>` | DB クエリの最大タイムアウト（既定 `15s`） |
| `--swift-access-control <internal\|public>` | Swift 型のアクセス制御（既定 `internal`） |
| `--swift-typegen-source <version\|branch\|sha\|path>` | 実行する `supabase-typegen` の指定。supabase-swift の版は検証済みの prebuilt binary をダウンロードし、branch / 完全な commit SHA / ローカル checkout はソースからビルドする。省略時は最寄りの `Package.resolved` の pin、無ければ最新の 3.x リリース |
| `--linked` | deprecated（v3、v4 で削除）。`--remote` を使用 |
| `--local` | deprecated（v3、v4 で削除）。v3 ではローカルが既定のため no-op |
| `--db-url <url>` | deprecated（v3、v4 で削除）。`--remote=<url>` を使用 |
| `--project-id <ref>` | deprecated（v3、v4 で削除）。`--remote=<ref>` を使用 |

### ソース別の使い方

CLI v3 ではローカルデータベースが既定。リモートを対象にするときは `--remote` が必要。

#### ローカルデータベースから生成

```bash
supabase gen types typescript > src/types/database.types.ts
```

#### リモートプロジェクトから生成

```bash
# リンク済みプロジェクトから
supabase gen types typescript --remote > src/types/database.types.ts

# プロジェクトID直接指定
supabase gen types typescript --remote=<ref> > src/types/database.types.ts
```

#### DB URL を直接指定

```bash
supabase gen types typescript --remote="postgresql://postgres:password@host:5432/postgres" > src/types/database.types.ts
```

v2 の `--local` / `--linked` / `--project-id` / `--db-url` は v3 で deprecated（v4 で削除）。

### 複数スキーマ

```bash
supabase gen types typescript --schema public,auth > src/types/database.types.ts
```

### 出力例

```typescript
export type Json =
  | string
  | number
  | boolean
  | null
  | { [key: string]: Json | undefined }
  | Json[]

export type Database = {
  public: {
    Tables: {
      users: {
        Row: {
          id: string
          name: string
          email: string
          created_at: string
        }
        Insert: {
          id?: string
          name: string
          email: string
          created_at?: string
        }
        Update: {
          id?: string
          name?: string
          email?: string
          created_at?: string
        }
        Relationships: [
          {
            foreignKeyName: "users_team_id_fkey"
            columns: ["team_id"]
            isOneToOne: false
            referencedRelation: "teams"
            referencedColumns: ["id"]
          }
        ]
      }
      posts: {
        Row: {
          id: string
          title: string
          content: string | null
          user_id: string
          created_at: string
        }
        Insert: {
          id?: string
          title: string
          content?: string | null
          user_id: string
          created_at?: string
        }
        Update: {
          id?: string
          title?: string
          content?: string | null
          user_id?: string
          created_at?: string
        }
        Relationships: [
          {
            foreignKeyName: "posts_user_id_fkey"
            columns: ["user_id"]
            isOneToOne: false
            referencedRelation: "users"
            referencedColumns: ["id"]
          }
        ]
      }
    }
    Views: {
      [_ in never]: never
    }
    Functions: {
      get_user_posts: {
        Args: {
          user_id: string
        }
        Returns: {
          id: string
          title: string
          content: string | null
        }[]
      }
    }
    Enums: {
      user_role: "admin" | "editor" | "viewer"
    }
    CompositeTypes: {
      [_ in never]: never
    }
  }
}
```

## 型定義の活用

### Supabase Client での使用

```typescript
import { createClient } from "@supabase/supabase-js"
import type { Database } from "./types/database.types"

const supabase = createClient<Database>(
  process.env.NEXT_PUBLIC_SUPABASE_URL!,
  process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY!
)

// 型安全なクエリ
const { data, error } = await supabase
  .from("users")  // テーブル名が補完される
  .select("id, name, email")  // カラム名が補完される
  .eq("id", userId)  // フィルタの値も型チェック
  .single()

// data の型: { id: string; name: string; email: string } | null
```

### ヘルパー型

```typescript
import type { Database } from "./types/database.types"

// テーブルの行型
type User = Database["public"]["Tables"]["users"]["Row"]

// Insert 用の型
type NewUser = Database["public"]["Tables"]["users"]["Insert"]

// Update 用の型
type UserUpdate = Database["public"]["Tables"]["users"]["Update"]

// Enum 型
type UserRole = Database["public"]["Enums"]["user_role"]

// 関数の引数型
type GetUserPostsArgs = Database["public"]["Functions"]["get_user_posts"]["Args"]

// 関数の戻り値型
type GetUserPostsReturn = Database["public"]["Functions"]["get_user_posts"]["Returns"]
```

### Tables ヘルパー

```typescript
import type { Tables, TablesInsert, TablesUpdate } from "./types/database.types"

type User = Tables<"users">
type NewUser = TablesInsert<"users">
type UserUpdate = TablesUpdate<"users">
```

## CI/CD での自動生成

### GitHub Actions 例

Adapted (not in the official docs): this workflow is written for this page; all actions are pinned to commit SHAs, the `SUPABASE_PROJECT_ID` secret is passed through `PROJECT_ID`, and the variable is quoted.

```yaml
name: Generate Types
on:
  push:
    branches: [main]

jobs:
  generate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2
      - uses: supabase/setup-cli@689adcfb80d947100a1eab127289b97d1fb07b13 # v3.2.0
      - run: supabase gen types typescript --remote="$PROJECT_ID" > src/types/database.types.ts
        env:
          SUPABASE_ACCESS_TOKEN: ${{ secrets.SUPABASE_ACCESS_TOKEN }}
          PROJECT_ID: ${{ secrets.SUPABASE_PROJECT_ID }}
      - uses: stefanzweifel/git-auto-commit-action@b863ae1933cb653a53c021fe36dbb774e1fb9403 # v5
        with:
          commit_message: "chore: update database types"
```

## package.json スクリプト例

```json
{
  "scripts": {
    "gen:types": "supabase gen types typescript > src/types/database.types.ts",
    "gen:types:remote": "supabase gen types typescript --remote > src/types/database.types.ts"
  }
}
```

## Notes

- 言語は位置引数（`gen types typescript`）か `--lang` で指定する（CLI 3.8.0 の `gen types -h`、取得日 2026-12-24）。`typegen` の C# 出力は 3.7.0 で追加: https://github.com/supabase/cli/releases/tag/v3.7.0
- Source: https://github.com/supabase/cli/releases/tag/v3.3.0（Swift 型生成の変更）、v3.2.0（`--schema` の警告、`RETURNS TABLE` / Postgres 14 の型の改善）、取得日 2026-12-10
- Adapted workflow (Generate Types): written for this page, not copied from the official docs; all actions are pinned to commit SHAs (`supabase/setup-cli` at v3.2.0), and the `SUPABASE_PROJECT_ID` secret is passed through a quoted `PROJECT_ID` variable.

## Related

- [型生成](../data-api/generating-types.md) — TypeScript 型活用
- [JS クライアント初期化](../client-js/initialization.md) — 型付きクライアント

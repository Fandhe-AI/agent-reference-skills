# Generate

データベーススキーマからの型定義生成コマンド。

## TypeScript 型定義をローカル DB から生成

```sh
supabase gen types typescript > src/types/database.types.ts
```

`supabase start` でローカル環境を起動した状態で実行する。

## TypeScript 型定義をリンク済みリモート DB から生成

```sh
supabase gen types typescript --remote > src/types/database.types.ts
```

## TypeScript 型定義をプロジェクト ID 直接指定で生成

```sh
supabase gen types typescript --remote=<project-ref> > src/types/database.types.ts
```

`SUPABASE_ACCESS_TOKEN` 環境変数が必要。

## TypeScript 型定義を DB URL 直接指定で生成

```sh
supabase gen types typescript --remote="postgresql://postgres:<password>@<host>:5432/postgres" > src/types/database.types.ts
```

## 複数スキーマを対象に型生成

```sh
supabase gen types typescript --schema public,auth > src/types/database.types.ts
```

## C# 型定義の生成（CLI 3.7.0 以降）

前提: `Supabase` NuGet パッケージ 8.17.0 以降と、同じ版の `Supabase.Typegen` をプロジェクトの local tool として導入しておく。

```sh
dotnet new tool-manifest
dotnet tool install Supabase.Typegen --version YOUR_SUPABASE_VERSION
```

```sh
supabase gen types --lang csharp > Database.g.cs
```

リンク済みプロジェクトからは `supabase gen types --lang csharp --remote > Database.g.cs`。namespace は `--csharp-namespace <name>` で指定できる（カレントに `.csproj` が無い、または複数ある場合は必須）。Source: https://supabase.com/docs/guides/api/rest/generating-csharp-types.md （取得日 2026-12-24）

## JWT 署名鍵の生成

```sh
supabase gen signing-key
```

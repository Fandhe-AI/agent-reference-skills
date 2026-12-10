# plugin-guides

| Name | Description | Path |
|------|-------------|------|
| plugin-axios: Authentication | 生成クライアントに `auth` resolver を設定する。operation は OpenAPI の security scheme を使い… | [axios-authentication.md](./axios-authentication.md) |
| plugin-axios: Base URL | `baseURL` をクライアントプラグインまたは生成クライアントに設定する。 | [axios-base-url.md](./axios-base-url.md) |
| plugin-axios: Calling operations | 生成クライアントは各 operation でグループ化されたリクエストオプションを受け取り、既定で型付き… | [axios-calling-operations.md](./axios-calling-operations.md) |
| plugin-axios: Error handling | 生成クライアントの失敗を扱う。`ResponseError` を catch する、`throwOnError` でエラー結果の… | [axios-error-handling.md](./axios-error-handling.md) |
| plugin-axios: Interceptors | `client.interceptors.request` / `.response` / `.error` にハンドラーを登録し、呼び出し全体に… | [axios-interceptors.md](./axios-interceptors.md) |
| plugin-axios: Migrate to v6 | `@kubb/plugin-axios` 6 の共有クライアント core への移行。再生成・`tsc --noEmit`・template import / media type / stream /… | [axios-migrate-to-v6.md](./axios-migrate-to-v6.md) |
| plugin-axios: Serialization | 生成クライアントは OpenAPI の `style` / `explode` でパラメーターをエンコードし、content type… | [axios-serialization.md](./axios-serialization.md) |
| plugin-axios: Server-sent events | `text/event-stream` を返す operation は `RequestResult` ではなく型付きストリームを返す。 | [axios-server-sent-events.md](./axios-server-sent-events.md) |
| plugin-axios: Transport | 実行時に transport を設定して、ネットワーク送信を置き換える。クライアントは引き続き URL 構築… | [axios-transport.md](./axios-transport.md) |
| plugin-client: Authentication | 認証は自前の `client` 内にある。`@kubb/plugin-client` は資格情報を送らず、各 operation が… | [client-authentication.md](./client-authentication.md) |
| plugin-client: Calling operations | 各生成関数はグループ化された 1 つのオプションオブジェクトを受け取り、client の promise を返す。 | [client-calling-operations.md](./client-calling-operations.md) |
| plugin-client: Migrate to v6 | `@kubb/plugin-client` 6 の移行。自前 client のジェネリック化・`stream` メソッド・新しい `RequestConfig` フィールドなど。 | [client-migrate-to-v6.md](./client-migrate-to-v6.md) |
| plugin-client: Stream Server-Sent Events and JSON Lines | `client.stream` と関連する型を自前 client に追加し、ストリーム operation がコンパイルされ型付き event / 行を返すようにする。 | [client-streaming.md](./client-streaming.md) |
| plugin-client: Validate requests and responses | `@kubb/plugin-client` 自体は検証しない。`validator` を設定すると schema を自前 client に渡し… | [client-validate-requests-and-responses.md](./client-validate-requests-and-responses.md) |
| plugin-client: Write your client | 生成関数は `importPath` 経由で自前モジュールを import する。そのモジュールが生成関数の呼ぶ唯一の… | [client-write-your-client.md](./client-write-your-client.md) |
| plugin-fetch: Authentication | 生成クライアントに `auth` resolver を設定する。operation は OpenAPI の security scheme を使い… | [fetch-authentication.md](./fetch-authentication.md) |
| plugin-fetch: Base URL | `baseURL` をクライアントプラグインまたは生成クライアントに設定する。 | [fetch-base-url.md](./fetch-base-url.md) |
| plugin-fetch: Calling operations | 生成クライアントは各 operation でグループ化されたリクエストオプションを受け取り、既定で型付き… | [fetch-calling-operations.md](./fetch-calling-operations.md) |
| plugin-fetch: Error handling | 生成クライアントの失敗を扱う。`ResponseError` を catch する、`throwOnError` でエラー結果の… | [fetch-error-handling.md](./fetch-error-handling.md) |
| plugin-fetch: Interceptors | `client.interceptors.request` / `.response` / `.error` にハンドラーを登録し、呼び出し全体に… | [fetch-interceptors.md](./fetch-interceptors.md) |
| plugin-fetch: Migrate to v6 | `@kubb/plugin-fetch` 6 の共有クライアント core への移行。再生成・`tsc --noEmit`・template import / media type / stream /… | [fetch-migrate-to-v6.md](./fetch-migrate-to-v6.md) |
| plugin-fetch: Serialization | 生成クライアントは OpenAPI の `style` / `explode` でパラメーターをエンコードし、content type… | [fetch-serialization.md](./fetch-serialization.md) |
| plugin-fetch: Server-sent events | 生成された Fetch クライアントで型付き server-sent events と JSON Lines… | [fetch-server-sent-events.md](./fetch-server-sent-events.md) |
| plugin-fetch: Transport | 生成された Fetch クライアントのネットワーク送信を、別の HTTP ライブラリまたは自前の関数に置き換え… | [fetch-transport.md](./fetch-transport.md) |
| plugin-mcp: Server | OpenAPI spec から MCP サーバーを生成して起動し、Claude Code や Claude D… | [mcp-server.md](./mcp-server.md) |
| plugin-msw: Mock API | 型付き MSW ハンドラーを生成し、テストまたはブラウザー worker に登録する。 | [msw-mock-api.md](./msw-mock-api.md) |
| plugin-react-query: Calling operations | `@kubb/plugin-react-query` が生成する TanStack Query の facto… | [react-query-calling-operations.md](./react-query-calling-operations.md) |
| plugin-react-query: Infinite queries | ページネーション付きエンドポイントに `useInfiniteQuery` フックを生成し… | [react-query-infinite-queries.md](./react-query-infinite-queries.md) |
| plugin-react-query: Query keys | 生成された React Query フックが使う query key を示す。 | [react-query-query-keys.md](./react-query-query-keys.md) |
| plugin-swr: Calling operations | `@kubb/plugin-swr` が生成する `useSWR` / `useSWRMutation` フッ… | [swr-calling-operations.md](./swr-calling-operations.md) |
| plugin-swr: Keys | 生成された `useSWR` / `useSWRMutation` フックが渡す key を示す。 | [swr-query-keys.md](./swr-query-keys.md) |
| plugin-ts: Customization | 生成される型をカスタマイズする。 | [ts-customization.md](./ts-customization.md) |
| plugin-ts: Migrate to v6 | `@kubb/plugin-ts` を v5 から v6 へ上げる。 | [ts-migrate-to-v6.md](./ts-migrate-to-v6.md) |
| plugin-vue-query: Calling operations | `@kubb/plugin-vue-query` が生成する TanStack Query の factory… | [vue-query-calling-operations.md](./vue-query-calling-operations.md) |
| plugin-vue-query: Infinite queries | ページネーション付きエンドポイントに `useInfiniteQuery` composable を生成し… | [vue-query-infinite-queries.md](./vue-query-infinite-queries.md) |
| plugin-vue-query: Query keys | 生成された Vue Query composable が使う query key を示す。 | [vue-query-query-keys.md](./vue-query-query-keys.md) |
| plugin-zod: Coercion | `coercion` を設定すると、フォームデータやクエリ文字列を Zod が検証する前に… | [zod-coercion.md](./zod-coercion.md) |
| plugin-zod: Compiled schemas | `compile` を設定すると生成 schema を `z.compile(...)` で包み… | [zod-compiled-schemas.md](./zod-compiled-schemas.md) |
| plugin-zod: Customization | 生成される schema をカスタマイズする。 | [zod-customization.md](./zod-customization.md) |
| plugin-zod: Format mappings | OpenAPI の type / format ごとに Kubb が書く Zod v4 の呼び出し（例:… | [zod-format-mappings.md](./zod-format-mappings.md) |
| plugin-zod: Inferred types | `inferred` を設定すると各 Zod schema の隣に `z.infer` 型（codec では… | [zod-inferred-types.md](./zod-inferred-types.md) |

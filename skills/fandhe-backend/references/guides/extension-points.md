# 拡張点自作ガイド

fandhe-backend のコアは、拡張点を 4 種の trait（`Middleware` / `UpgradeHandler` / `RequestGate`（定義は `crates/core/src/extension.rs`）と `Interceptor`（定義は `crates/core/src/interceptor.rs`、feature ゲート無しでコアに常駐）に集約する。

> v0.3.0 BREAKING: `RequestGate::check` のシグネチャに `ctx: &GateContext` が追加された。`GateOutcome::Reject` は `{ status, body }` から `{ response: Response }` に変更され、ヘルパー `GateOutcome::reject(status, body)` が新設された。
>
> v0.6.0 BREAKING: `RequestGate::check` に第 3 引数 `extensions: &mut RequestExtensions` が追加され `fn check(&self, head: &RequestHead, ctx: &GateContext, extensions: &mut RequestExtensions) -> GateOutcome` になった（issue #924）。値を渡さない既存ゲートは `_extensions: &mut RequestExtensions` を足すだけで移行できる。

## Signature / Usage

```rust,ignore
use fandhe_backend_core::{GateContext, GateOutcome, RequestExtensions, RequestGate};
use fandhe_backend_http::request::RequestHead;

/// `X-Api-Key` ヘッダの有無だけを見る例（フェイルクローズ）。
struct ApiKeyGate;

impl RequestGate for ApiKeyGate {
    fn name(&self) -> &'static str {
        "api-key-gate"
    }

    fn check(&self, head: &RequestHead, _ctx: &GateContext, _extensions: &mut RequestExtensions) -> GateOutcome {
        match head.header("x-api-key") {
            Some(_) => GateOutcome::Allow,
            None => GateOutcome::reject(401, Vec::new()),
        }
    }
}

let server = Server::new().handler(router).gate(ApiKeyGate);
```

```rust,ignore
use fandhe_backend_core::UpgradeHandler;
use fandhe_backend_http::request::RequestHead;

struct WebSocketUpgrade;

impl UpgradeHandler for WebSocketUpgrade {
    fn name(&self) -> &'static str {
        "websocket-upgrade"
    }

    fn matches(&self, head: &RequestHead) -> bool {
        head.header("upgrade")
            .is_some_and(|v| v.eq_ignore_ascii_case("websocket"))
    }
}
```

```rust,ignore
use fandhe_backend_core::Interceptor;
use fandhe_backend_http::request::RequestHead;
use fandhe_backend_http::response::Response;

/// 両メソッドとも既定実装（`intercept` は `None`、`map_response` は恒等）を持つため
/// 必要な方だけ override すればよい。
struct MaintenanceRedirect;

impl Interceptor for MaintenanceRedirect {
    fn name(&self) -> &'static str {
        "maintenance-redirect"
    }

    fn intercept(&self, _head: &RequestHead, _body: &[u8]) -> Option<Response> {
        None
    }

    fn map_response(&self, _head: &RequestHead, response: Response) -> Response {
        response
    }
}

let server = Server::new().handler(router).interceptor(MaintenanceRedirect);
```

## Options / Props

| trait | 呼ばれるタイミング | できること | できないこと | 登録メソッド | 複数登録時の評価 | 実例プラグイン |
|-------|-------------------|-----------|-------------|-------------|-----------------|---------------|
| `RequestGate` | ルーティング・アップグレード判定より前 | `GateOutcome::Allow` / `Reject { response }` による早期拒否（認証・認可・同意ゲート等）。`check` は `&GateContext` と `&mut RequestExtensions`（v0.6.0 追加）を受け取る | 許可経路のレスポンス内容の加工（拒否時の `Response` は自由に組み立て可能） | `Server::gate` | 登録順に評価し、最初の `Reject` を優先 | `plugin-hub-wiring`（`TenantGate`） |
| `UpgradeHandler` | `RequestGate` 通過後、既定 `Handler` より前 | 長時間接続（WebSocket 等）への委譲判定（`matches` が `bool` を返す） | フレーミング・接続奪取後の読み書き（プラグイン側の責務） | `Server::upgrade_handler` | 登録順に `matches` を評価 | `plugin-websocket` |
| `Interceptor` | `intercept`: `UpgradeHandler` 通過後・パスインターセプト型プラグインより前 / `map_response`: 応答の確定後（`intercept`・プラグイン・`Handler` のどれが決めたかを問わない）・CORS/圧縮等のレスポンス後処理型プラグインより前 | `intercept`: `Some(Response)` によるリダイレクト等の早期応答確定 / `map_response`: レスポンスの書き換え（body・ヘッダの変更を含む） | `RequestGate` の拒否・パースエラー・Upgrade の 501・503 には適用されない（フェイルクローズ、既存の `finalize_response` と同一の除外方針） | `Server::interceptor` | `intercept` は登録順に評価し最初の `Some` を優先。`map_response` は登録順に逐次適用 | `examples/with-interceptor` |
| `Middleware` | `on_request`: ヘッド受理後・ルーティング前 / `on_response_with_status`（v0.4.2 追加）: レスポンス送出後（`on_response` は既定実装が委譲される従来フック） | ロギング・メトリクス等の観測（`on_response_with_status` では実際に送出した最終ステータスコードも参照可） | リクエスト・レスポンスの変更（`head` は不変参照のみ） | `Server::middleware` | 登録順に `on_request` / `on_response` を呼ぶ | `plugin-tracing` |

## Notes

- 4 trait はいずれも同期 API である。`async fn` を trait に持ち込むと `Box<dyn Middleware>` 等の trait object としてコアループが拡張点を保持する構成（dyn 互換性）が壊れる。既定ハンドラ（`Handler::handle`）のみが async 契約であり、この非対称は意図的な設計である
- 4 trait とも `Send + Sync` 境界が必須。拡張点の実装は複数ワーカースレッドから共有参照される
- 拡張点の評価順序（`RequestGate` → `UpgradeHandler` → `Interceptor::intercept` → パスインターセプト型プラグイン → 既定 `Handler` → `Interceptor::map_response` → レスポンス後処理型プラグイン）は固定であり、利用者側で変更できない
- `RequestGate`: 判定に必要な情報が欠落・不正・判定不能な場合は必ず `Reject` を返す（フェイルクローズ）。v0.3.0 で `Reject` は `{ status, body }` から `{ response: Response }` に変更され、`check` の第 2 引数 `&GateContext` と合わせて拒否時のレスポンス構築の自由度を上げた（ヘッダ付与等が可能になった）。単純な status/body 指定にはヘルパー `GateOutcome::reject(status, body)` を使う（内部で `Response` を組み立てる）。拒否レスポンス送出後も登録済み `Middleware` の `on_response` は呼ばれる。`GateOutcome` は許可/拒否の判定結果のみを運び、JWT クレーム等のプラグイン固有データをコアへ持ち込まない（依存方向は常に「プラグイン → コア」の一方向）。検証結果をハンドラへ渡す場合は v0.6.0 で追加された `extensions: &mut RequestExtensions` に `extensions.insert(value)` で入れ（`Err` = 同じ型を先のゲートが入れ済みなら拒否を返す）、ハンドラは `head.extensions().get::<T>()` で読む。コアは全ゲートが `Allow` を返したときだけ器を `RequestHead` へ移す。Migration (v0.5 → v0.6): `check` に第 3 引数 `_extensions: &mut RequestExtensions` を足す。`check` を直接呼ぶテストは `gate.check(&head, &ctx, &mut RequestExtensions::new())` とする。詳細は [RequestGate](../core/request-gate.md)・[RequestExtensions](../http/extensions.md)
- method で判定するゲートは `HEAD` も `GET` と同じに扱う（`Router` は `GET` のルートで `HEAD` にも応答する）。`matches!(head.method(), "GET" | "HEAD")` のように判定する
- 拒否応答のステータスは 200〜999 にする。それ以外はコアが空の 500 に変える（`Handler`・`Interceptor`・プラグインの応答も同じ）
- `UpgradeHandler`: 実例の `websocket` feature では利用者は `UpgradeHandler` を直接書かず `Server::websocket(config)` を呼ぶ。`matches` が `true` を返したのに委譲先の Upgrade 型プラグインが存在しない場合（feature 無効・未登録）、コアは黙って落とさず 501 を返して接続を閉じる。委譲が成立した接続では `Middleware::on_response` は呼ばれない（`Middleware` 実装側は「`on_request` が必ず `on_response` を伴う」と仮定してはならない）
- `Interceptor`: `intercept` / `map_response` はいずれも既定実装（`intercept` は常に `None`、`map_response` は恒等関数）を持つため、必要な方だけ override すればよい。ストリーミングレスポンス（`StreamingResponse`）に対する `map_response` は status / ヘッダのみが適用対象で、body（chunk 列）は書き換え対象外。GraphQL / WebRTC 等の feature フラグを持たず、コアに常駐する（feature ゲート無し）
- `Middleware`: 実装内で同期ブロッキング I/O を行ってはならない（実測で最大 25% のスループット劣化を確認済み）。ロギング等で I/O が必要な場合はチャネル送信パターン（`on_request` / `on_response` では非同期チャネルへの送信・アトミック操作等の非ブロッキング操作に留め、実際の I/O は別タスクで行う）に従う。`head` を変更してはならない契約だが、コアはこれを型では強制しない（実装者が守る規約）。`name()` が返す識別名・ログ出力にリクエスト内容（トークン・PII）を含めない
- `Middleware::on_response_with_status`（v0.4.2 追加、issue #721）: シグネチャは `fn on_response_with_status(&self, head: &RequestHead, status: u16, elapsed: Duration)`。`status` はクライアントへ実際に送出したステータスコード（`Interceptor::map_response` 等のレスポンス改変適用後の最終値）。コアが呼ぶのはこの新フックのみで、既定実装は `status` を無視して `on_response` へ委譲するため、`on_response` だけを実装した既存コードは無変更で動作する（非破壊追加）。両方を override した場合、コアから `on_response` は呼ばれなくなる。`on_response` にも既定実装（no-op）が付いたため、必須メソッドは `name` と `on_request` のみ。呼ばれる条件は `on_response` と同じく応答が完走した場合に限り、Upgrade 委譲・委譲失敗時の 501・write 失敗・ストリーミング打ち切り/タイムアウト・パースエラー応答では呼ばれない。ステータス付きアクセスログが必要な場合はこちらを override する
- `Diagnostics`（v0.4.2 追加、issue #720）は上記 4 trait とは別の、ライブラリ内部の実行時診断（accept 失敗・TCP_NODELAY 設定失敗・graceful shutdown / rebind の grace 超過強制クローズ）の送り先を差し替える仕組みで、`Server::diagnostics(sink)` で登録する。未登録時は `StderrDiagnostics`（従来の stderr 出力と互換）が使われ、クロージャ（引数の型注釈 `&DiagnosticEvent<'_>` は必須）も登録できる。詳細は [diagnostics](../core/diagnostics.md) を参照
- 各 trait の完全な実装例（doc test として `cargo test --doc -p fandhe-backend-core` で検証）は `Middleware` / `UpgradeHandler` / `RequestGate` が `crates/core/src/extension.rs`、`Interceptor` が `crates/core/src/interceptor.rs` の doc comment を正とする
- Source: https://github.com/Fandhe-AI/fandhe-backend/blob/285983d2d/docs/guide/extension-points.md （v0.8.1、2026-12-22 取得）

## Related

- [tutorial](./tutorial.md)
- [feature-samples](./feature-samples.md)
- [streaming](./streaming.md)

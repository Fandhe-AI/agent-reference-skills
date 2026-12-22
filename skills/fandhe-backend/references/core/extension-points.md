# Extension Points（拡張点の全体像）

コアが公開する拡張点は 4 種（`Middleware` / `RequestGate` / `UpgradeHandler` / `Interceptor`）に集約される（`Interceptor` は v0.2.0 で追加、イシュー #420）。プラグイン（`crates/plugin-*`）はこれらの trait を実装する側であり、コアからプラグインへの依存は発生しない（`server → routes → http::*` の一方向依存）。

## Signature / Usage

1 接続あたりの処理フロー（`crates/core/src/server.rs` の `handle_connection` 概要）:

```text
loop {
  read_request_head → read_request_body（タイムアウト付き。`Expect: 100-continue` には本文の前に 100 Continue）
    Ok(None)          → 正常クローズ
    Err(e)            → e に応じた 4xx/5xx（またはエラー応答なし）を返しクローズ
    Ok(Some(req)) →
      1. Middleware::on_request（登録順）
      2. RequestGate::check（登録順、最初の Reject を優先。フェイルクローズ。v0.6.0 で第 3 引数 extensions: &mut RequestExtensions を追加。全ゲートが Allow のときだけ器を RequestHead へ移す）
      3. UpgradeHandler::matches（登録順。マッチしたら読み取りバッファを明示解放してから try_handle_upgrade へ委譲）
      3.5. Interceptor::intercept（ユーザー向けインターセプト拡張点。登録順、最初の Some(response) なら以降の plugin::try_intercept・Handler::handle をスキップ）
      4. plugin::try_intercept（パスインターセプト型プラグイン。3.5 で確定済みならスキップ。Some(response) なら以降の Handler::handle をスキップ）
      5. Handler::respond（3.5/4 が None の場合。未登録時は 404。認証免除プリフライトは handle_exempt_preflight のみ）
      5.4. Interceptor::map_response（登録順に逐次適用。gate 拒否・パースエラー・upgrade 失敗のレスポンスは対象外）
      5.5. plugin::finalize_response（レスポンス後処理型プラグイン）
      6. レスポンス書き込み → Middleware::on_response_with_status（送出ステータス付き。既定実装が on_response へ委譲。v0.4.2）
      7. should_keep_alive(head) が false なら接続を閉じる
}
```

## Notes

- v0.7.0 以降: `HEAD` の本文は送らない（ヘッダは `GET` と同じ）、応答には `Date` を付ける、200 未満のステータスは 500 に変える
- v0.8.0: `Handler::respond` と `handle_exempt_preflight`（v0.7.0）が `Handler` に加わった。ストリーミング判定は `respond` に一本化（[Handler](./handler.md)）
- v0.4.2 で `Middleware` に `on_response_with_status(head, status, elapsed)` が追加された（issue #721）。`status` は `Interceptor::map_response` 適用後にクライアントへ実際に送出した値で、コアが呼ぶのはこの新フックのみ（既定実装が `on_response` へ委譲するため既存実装は無変更で動作）。詳細は [Middleware](./middleware.md)
- v0.6.0 で `RequestGate::check` に第 3 引数 `extensions: &mut RequestExtensions` が追加された（BREAKING、issue #924）。ゲートが得た検証結果を同じリクエストのハンドラ・`Interceptor` へ渡す経路で、`Reject` 後・keep-alive の後続リクエスト・ゲート未登録時には届かない。移行は [RequestGate](./request-gate.md) の Notes を参照
- `RequestGate` を `UpgradeHandler` より先に評価するのは、将来の hub TenantGate が WebSocket アップグレードも既定拒否でゲートできるようにするため
- `Interceptor::intercept` を `RequestGate` より後・`UpgradeHandler` より後に評価するのは、ユーザーコードがゲートの既定拒否を迂回できないようにするため（フェイルクローズ維持）
- 4 拡張点は dyn 互換性のため同期 API として定義される。`Handler::handle` のみ非対称に async 化されている（イシュー #315）。`Interceptor` の実装内でも同期ブロッキング I/O は禁止（実測でスループット最大 25% 劣化）
- コア自身の接続ループ本体（`handle_connection`）は `#[cfg(feature = "...")]` を一切持たない。プラグインの介入余地は `plugin::try_intercept` / `plugin::try_handle_upgrade` / `plugin::finalize_response`（いずれも `crates/core` 非公開の `plugin` モジュール）の 3 種の固定シグネチャのヘルパーに閉じる
- `plugin::try_intercept`: リクエスト/レスポンス完結型プラグイン（WebRTC シグナリングプロキシ、GraphQL、OpenAPI 配信、静的ファイル配信等）へのパスインターセプト
- `plugin::try_handle_upgrade`: 長時間接続（WebSocket 等）への委譲。`UpgradeHandler` 経由で検知後に完全委譲する
- `plugin::finalize_response`: レスポンス後処理型プラグイン（CORS・圧縮等）への委譲。`Middleware::on_response` がレスポンスへの参照を持たない観測専用契約のため使えない場合の受け皿
- `Interceptor` はプラグイン（`crates/plugin-*`）ではなくユーザーコード向けの拡張点。「既存 3 拡張点では表現できないリダイレクト返却・確定レスポンスの差し替え」を意図した追加で、feature ゲートなし・未登録時は空 `Vec` 走査のみでゼロコスト
- 個々のプラグイン固有 API（WebSocket / GraphQL / OpenAPI / CORS / 圧縮 / 静的配信等）は各 `crates/plugin-*` 側の責務であり、本 core スコープの対象外
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/server.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Middleware](./middleware.md)
- [RequestGate](./request-gate.md)
- [UpgradeHandler](./upgrade-handler.md)
- [Server](./server.md)
- [Interceptor](./interceptor.md)

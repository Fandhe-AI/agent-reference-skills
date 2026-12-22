# ガイドの読み方

fandhe-backend のガイド群は「どう使うか」に特化し、内部要件・設計記録とは責務を分離している。3層の対象読者を想定し、全読者にまず Getting Started から読み始めることを推奨する。

## 対象読者

1. **一次消費者**: Fandhe 内部のサービスチームがフレームワークを採用する層
2. **二次消費者**: 一次消費者が構築したサービスを利用するチーム
3. **外部ユーザー**: OSS 公開後に直接リポジトリを利用するコミュニティユーザー

## ガイド構成

| ドキュメント | 内容 |
| --- | --- |
| Getting Started | 依存追加から最小サーバ起動まで |
| Feature Samples | Cargo feature 別（websocket / graphql 等）の最小実装例 |
| Tutorial | 段階的な学習パス（拡張点実装まで） |
| Extension Points | カスタム拡張の構築ガイド |
| Response Streaming | ストリーミング機能の実装 |
| Graceful Shutdown | 適切なシャットダウン処理 |
| 推奨ビルド設定と PGO | release profile・PGO・アロケータ |
| per-core の容量計画と切り戻し | 実験 feature `unstable-per-core` の運用 |

## Notes

- サンプルコードの二重管理をしない方針。実行可能なサンプルは `crates/core/examples/` と `crates/core/src/lib.rs` の doctest を正とし、ガイドはそれらへの導線と実行手順のみを提供する（サンプル更新時のドキュメントドリフト防止）。ガイドと `docs/api` の Rust のコード例は独立クレート `tools/doc-examples` が CI でコンパイル検査する（一部の例は除外）
- 追加情報源として `examples/`（Next.js 風の独立サンプル）と `templates/app/`（実運用向け雛形）がある
- Source: https://github.com/Fandhe-AI/fandhe-backend/blob/285983d2d/docs/guide/README.md （v0.8.1、2026-12-22 取得）

## Related

- [tutorial](./tutorial.md)
- [feature-samples](./feature-samples.md)
- [extension-points](./extension-points.md)
- [streaming](./streaming.md)
- [graceful-shutdown](./graceful-shutdown.md)
- [build-optimization](./build-optimization.md)
- [per-core-capacity](./per-core-capacity.md)

---
source: https://fandhe-ai.github.io/fandhe-ai/getting-started/
---

# インストール

crates.io に v0.18.3（2026-12-21 公開）として公開済み。Rust の `stable` チャンネルを前提とする（edition 2024、toolchain は `rust-toolchain.toml` の `channel = "stable"`）。

## Signature / Usage

```toml
[dependencies]
fandhe-ai = "0.18.3"
```

開発版（main）を試す場合は、submodule なしで clone して path 依存で参照する。

```bash
# --recurse-submodules は付けない（docs/spec は非公開 submodule のため不要）
git clone https://github.com/Fandhe-AI/fandhe-ai.git
```

```toml
[dependencies]
fandhe-ai = { path = "<clone 先>/crates/facade" }
```

## Notes

- 利用者が直接依存すべきクレートは `fandhe-ai` だけ。`fandhe-ai-tensor-core` / `fandhe-ai-autodiff` / `fandhe-ai-backend-cpu` / `fandhe-ai-backend-cuda` / `fandhe-ai-backend-metal` / `fandhe-ai-backend-rocm` / `fandhe-ai-onnx-interop` は内部クレートであり、直接の依存・利用はサポート対象外（詳細は [crate-layout.md](./crate-layout.md)）
- リポジトリ内のパスは `crates/facade` だが、公開クレート名は `fandhe-ai`
- Git 依存（`fandhe-ai = { git = "https://github.com/Fandhe-AI/fandhe-ai" }`）は使えない。cargo は git 依存の submodule も再帰取得するため、非公開の `docs/spec` を取得できない環境では `failed to update submodule docs/spec` で依存解決に失敗する（README の注意書き）
- main の `Cargo.toml` の版は次の公開まで直前の公開版（v0.18.3 タグの README 時点の記述は 0.18.2）のままで、crates.io の同じ版とは中身が異なり公開版にない API を含むことがある。外部プロジェクトの `Cargo.lock` は cargo が新しく解決するため推移的依存の版はリポジトリの `Cargo.lock` と一致しない。CI が検証した版で試す場合は、初回の `cargo build` の前にリポジトリの `Cargo.lock` を自分のプロジェクトのルートへコピーする（既存の `Cargo.lock` は上書きされる。コピー直後の `--locked` 付きビルドはプロジェクト自身の項目がないため失敗する）
- 公開ドキュメントは https://docs.rs/fandhe-ai/0.18.3/fandhe_ai/
- Linux では、HTTPS によるモデル取得に使う TLS 依存（`ureq`。`cfg(unix)` 限定・OpenSSL を静的に同梱）のため `perl`・`make`・C ツールチェーンが必要（`libssl-dev` は不要）。macOS は `security-framework` 経路でこの要件はなく、Windows の依存ツリーには入らない（README の「ビルド要件」）
- ROCm（AMD GPU）バックエンドは HIP を実行時に動的ロードするため、ROCm 非搭載環境でもビルドできる（`Device::Rocm(0)` の利用は条件付き・実験的。詳細は guides の backends）
- HF Hub 連携の補助が必要な場合は、別クレート `fandhe-ai-hf-hub`（0.18.3）を追加で依存に加える（`crate-layout.md`）
- 公式サイトの getting-started と README（v0.18.3 タグ）は `fandhe-ai = "0.18.2"`（2026-12-21 公開）と書くが、crates.io の最新は 0.18.3（2026-12-21 公開）。版数は crates.io の値を正とする
- Migration (v0.17 → v0.18): 0.x の Cargo は `"0.17"` の指定から 0.18.x へ自動では上がらないので、`Cargo.toml` の版を書き換える。facade の公開面の破壊的変更はない（`docs/migration/0.18.0.md`）
- `fandhe-ai-hf-hub` 0.17.2 は yank された `serde =1.0.229` を通常依存に固定しているため、`Cargo.lock` が無い環境では依存を解決できない。0.17.3 以降（`serde =1.0.230`）を使う（`docs/migration/0.17.3.md`）
- Source: https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/docs/migration/0.17.3.md、https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/docs/migration/0.18.0.md（v0.18.3, 取得日 2026-12-22）
- Source: https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/README.md、https://raw.githubusercontent.com/Fandhe-AI/fandhe-ai/v0.18.3/site/getting-started.md、https://crates.io/crates/fandhe-ai/0.18.3（v0.18.3, 取得日 2026-12-22）

## Related

- [overview.md](./overview.md)
- [quick-start.md](./quick-start.md)
- [crate-layout.md](./crate-layout.md)

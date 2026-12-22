# 推奨ビルド設定と PGO

自分のサーババイナリを速くしたい利用者向けの release profile 推奨設定・PGO 手順・BOLT とアロケータの扱い。数値は公式の測定レポートからの転記で、単発計測（VM 1 組・1 日）・最小ハンドラ・2 コア固定という条件の値。自分の負荷で測って確かめる。

## Signature / Usage

`templates/app/Cargo.toml` の release profile:

```toml
[profile.release]
lto = "fat"
codegen-units = 1
```

PGO は計装ビルド → 学習負荷 → 正常終了 → 統合 → 再ビルドの順:

```bash
rustup component add llvm-tools
HOST=$(rustc -vV | sed -n 's/^host: //p')
PROFDATA="$(rustc --print sysroot)/lib/rustlib/$HOST/bin/llvm-profdata"
PGO_DIR=$(mktemp -d)   # 絶対パスのディレクトリ。profdata は後で保管する
```

```bash
cd templates/app
RUSTFLAGS="-Cprofile-generate=$PGO_DIR" cargo build --release --target "$HOST"
```

```bash
PORT=3000 ./target/$HOST/release/fandhe-backend-template-app &
APP_PID=$!
until curl -s -o /dev/null http://127.0.0.1:3000/todos; do sleep 0.1; done
for i in $(seq 1 300); do
  curl -s -X POST http://127.0.0.1:3000/todos -d '{"title":"t"}' >/dev/null
  curl -s http://127.0.0.1:3000/todos >/dev/null
  curl -s http://127.0.0.1:3000/todos/1 >/dev/null
done
```

```bash
kill -INT "$APP_PID"
wait "$APP_PID"
```

```bash
"$PROFDATA" merge -o "$PGO_DIR/merged.profdata" "$PGO_DIR"
```

```bash
RUSTFLAGS="-Cprofile-use=$PGO_DIR/merged.profdata -Cllvm-args=-pgo-warn-missing-function" \
  cargo build --release --target "$HOST"
```

## Options / Props

| 項目 | 推奨 | 効果 | 代償 |
|------|------|------|------|
| LTO fat・`codegen-units = 1` | 推奨（`templates/app` に入っている） | 未測定 | ビルド時間の増加 |
| PGO | 任意 | CPU/req が最大約 1.5% 減（確定とは言えない小ささ） | 学習手順、profdata の保管、rustc 更新ごとの採り直し |
| BOLT | 非推奨 | 単独では効果を確定できない | ファイルサイズ 4.4 倍、再現に実行時パスの固定が要る |
| アロケータ（mimalloc・jemalloc） | 任意（自分の負荷で測って決める） | 差を確認できたのは約 3.5 KB の応答だけ（keep-alive で CPU/req 7〜9% 減、毎回張り直しで RPS 7.6〜8.7% 増） | RSS 増、unsafe と C 本体の増分、バイナリサイズ増 |
| `MALLOC_ARENA_MAX` | 変更の推奨なし | 約 3.5 KB・毎回張り直しで `=1` は RPS が既定の 0.739 倍。`=2` は差が見えない | `=1` で大きく遅くなりうる |

## Notes

- `panic = "abort"` にしない。コアは利用側コードの panic を `catch_unwind` で境界内に留めるため、`abort` では 1 件の panic でプロセスが落ちる
- `opt-level` は release 既定（3）のままでよい
- 学習負荷は本番に近いリクエストにする。本番の実トークンや個人情報を使わない
- プロファイル（`.profraw`）は正常終了時にしか書かれない。`templates/app` は SIGINT / SIGTERM で `run_until` を抜ける。SIGKILL では書かれない
- 学習と評価が同じ経路の計測値は上限寄りの見積もり。rustc を更新したら profdata を採り直す。profdata は成果物として保管し sha256 を記録する
- アロケータはフレームワークの既定依存に入らない。使う場合は自分の `main.rs` に `#[global_allocator]` を 1 つだけ書く（mimalloc 0.1 / tikv-jemallocator 0.8）
- Source: https://github.com/Fandhe-AI/fandhe-backend/blob/285983d2d/docs/guide/build-optimization.md （v0.8.1、2026-12-22 取得）

## Related

- [per-core-capacity](./per-core-capacity.md)

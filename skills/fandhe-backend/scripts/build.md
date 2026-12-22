# build

fandhe-backend を組み込んだアプリのリリースビルド設定と PGO の手順（公式 `docs/guide/build-optimization.md`、v0.7.0 で追加）。

## 推奨 release profile

```toml
[profile.release]
lto = "fat"
codegen-units = 1
```

`panic = "abort"` は指定しない（コアは診断シンクなどの panic を `catch_unwind` で境界内に留める）。

## PGO でビルドする

`templates/app` を例にした手順。学習には本番に近い要求を使い、本番の実トークンや個人情報は使わない。

```sh
# 1. 準備
rustup component add llvm-tools
HOST=$(rustc -vV | sed -n 's/^host: //p')
PROFDATA="$(rustc --print sysroot)/lib/rustlib/$HOST/bin/llvm-profdata"
PGO_DIR=$(mktemp -d)   # 絶対パスのディレクトリ。profdata は後で保管する

# 2. 計装ビルド
cd templates/app
RUSTFLAGS="-Cprofile-generate=$PGO_DIR" cargo build --release --target "$HOST"

# 3. 起動して学習負荷を流す
PORT=3000 ./target/$HOST/release/fandhe-backend-template-app &
APP_PID=$!
until curl -s -o /dev/null http://127.0.0.1:3000/todos; do sleep 0.1; done
for i in $(seq 1 300); do
  curl -s -X POST http://127.0.0.1:3000/todos -d '{"title":"t"}' >/dev/null
  curl -s http://127.0.0.1:3000/todos >/dev/null
  curl -s http://127.0.0.1:3000/todos/1 >/dev/null
done

# 4. 正常終了させる（.profraw は正常終了時にだけ書かれる。SIGKILL は不可）
kill -INT "$APP_PID"
wait "$APP_PID"

# 5. 統合して再ビルド
"$PROFDATA" merge -o "$PGO_DIR/merged.profdata" "$PGO_DIR"
RUSTFLAGS="-Cprofile-use=$PGO_DIR/merged.profdata -Cllvm-args=-pgo-warn-missing-function" \
  cargo build --release --target "$HOST"
```

## Notes

- profdata はビルドの入力になる。再現性が必要なら成果物として保管し sha256 を記録する。rustc の更新やコードの大きな変更の後は採り直す
- 公式の測定（Linux x86_64、keep-alive）では PGO 単独の効果は小さい。アロケータの選択肢を含む詳細は [推奨ビルド設定と PGO](../references/guides/build-optimization.md) を参照
- 出典: https://github.com/Fandhe-AI/fandhe-backend/blob/v0.8.1/docs/guide/build-optimization.md

# Test

ZMK の自動テスト実行コマンド。通常テスト（`west test`）と BabbleSim を使う BLE テスト（`run-ble-test.sh`）の 2 系統。

## 通常テストの実行

`app/` ディレクトリ内で実行する。

```sh
cd zmk/app
```

```sh
# Runs all regular tests
west test
# Runs a particular regular test
west test tests/toggle-layer/normal
# Runs all tests for a particular test set
west test tests/toggle-layer
```

## BabbleSim の準備

BLE テストの前提。`make` は west workspace のルートで実行する。

```sh
west update --group-filter +babblesim

# From the root of your West workspace - use west topdir if uncertain
make -C tools/bsim everything
```

## 環境変数の設定

パスは絶対パスで指定する。

```sh
export BSIM_OUT_PATH=/absolute/path/to/tools/bsim
export BSIM_COMPONENTS_PATH=/absolute/path/to/tools/bsim/components
```

## BLE テストの実行

`app/` ディレクトリ内で実行する。

```sh
# A single test case
./run-ble-test.sh tests/ble/split/basic

# All BLE tests
./run-ble-test.sh all
```

## snapshot の自動生成

`app/` ディレクトリ内で実行する。生成された snapshot は内容を読み、テストが意図どおりに動いていることを確認する。

通常テスト:

```sh
ZMK_TESTS_AUTO_ACCEPT=1 ./run-test.sh tests/none/normal
```

BLE テスト:

```sh
ZMK_TESTS_AUTO_ACCEPT=1 ./run-ble-test.sh tests/ble/split/basic
```

出典: <https://zmk.dev/docs/development/local-toolchain/tests>（zmkfirmware/zmk `main`、commit `603bc3c`、2026-12-06 時点、取得日 2026-12-23）
